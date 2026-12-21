"""
live_detector.py
Real-time (or file-replay) whale-call detector. Runs one or several per-species models
(model_humpback.pt, model_blue.pt, model_right.pt, ...) over the same audio stream.
"""
import argparse
import csv
import queue
import re
import time
from collections import deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import soundfile as sf

try:                                   # same helpers the training code used
    from boat_noise_class import is_usable, normalize, pcen_mel
except ImportError:                    # pragma: no cover
    from boat_converter import is_usable, normalize, pcen_mel

CSV_COLUMNS = ["wall_time", "species", "start_s", "end_s", "peak_prob", "clip"]


def species_from_path(path):
    """model_humpback.pt -> 'humpback'; anything else -> the file stem."""
    stem = Path(path).stem
    m = re.match(r"model[_-](.+)$", stem, re.IGNORECASE)
    return (m.group(1) if m else stem).lower()


# ----------------------------------------------------------------------------
# Scorer: one trained model
# ----------------------------------------------------------------------------
class Scorer:
    """Loads a model.pt. scorer(window_at_model_rate) -> whale probability (0..1)."""

    def __init__(self, path, device=None, species=None):
        import torch
        from whale_detector import WhaleCNN
        self._torch = torch
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        ck = torch.load(path, map_location=self.device)
        self.prep = ck["prep"]
        self.mean, self.std = ck["mean"], ck["std"]
        self.threshold = float(ck["threshold"])
        self.species = (species or ck.get("species") or species_from_path(path)).lower()
        self.model = WhaleCNN().to(self.device)
        self.model.load_state_dict(ck["state"])
        self.model.eval()

    def __call__(self, window):
        p = self.prep
        w = normalize(np.asarray(window, dtype=np.float32))
        spec = pcen_mel(w, p["sr"], n_mels=p["n_mels"], fmin=p["fmin"], fmax=p["fmax"])
        x = (spec - self.mean) / self.std
        t = self._torch.from_numpy(x.astype(np.float32))[None, None].to(self.device)
        with self._torch.no_grad():
            return float(self._torch.sigmoid(self.model(t)).item())


# ----------------------------------------------------------------------------
# Per-model running state
# ----------------------------------------------------------------------------
class _Track:
    def __init__(self, scorer, rate, hop_frac, smooth, threshold):
        self.scorer = scorer
        self.species = scorer.species
        self.sr = scorer.prep["sr"]
        self.win_n = int(round(scorer.prep["win"] * rate))      # samples at the INPUT rate
        self.hop_n = max(1, int(round(self.win_n * hop_frac)))
        self.next_end = self.win_n                               # end sample of next window
        self.thr = float(threshold if threshold is not None else scorer.threshold)
        self.scores = deque(maxlen=max(1, smooth))
        self.on = False
        self.t0 = self.t_last = 0.0                              # event start / last "high" end (s)
        self.peak = 0.0
        self.wall0 = None


# ----------------------------------------------------------------------------
# LiveDetector
# ----------------------------------------------------------------------------
class LiveDetector:
    def __init__(self, scorers, rate, events_csv="detections.csv", recordings="recordings",
                 hop_frac=0.5, smooth=3, threshold=None, pad_s=1.0, keep_s=180.0,
                 start_time=None, quiet=False):
        if not scorers:
            raise ValueError("need at least one model")
        self.rate = int(rate)
        self.tracks = [_Track(s, self.rate, hop_frac, smooth, threshold) for s in scorers]
        self.pad_s, self.quiet = pad_s, quiet
        self.keep_n = int(keep_s * self.rate)
        longest = max(t.win_n for t in self.tracks)
        self.keep_n = max(self.keep_n, 4 * longest)
        self.buf = np.zeros(0, dtype=np.float32)
        self.buf_start = 0                                       # absolute index of buf[0]
        self.total = 0                                           # samples received so far
        self.t_start = start_time or datetime.now(timezone.utc)
        self.rec_dir = Path(recordings)
        self.rec_dir.mkdir(parents=True, exist_ok=True)
        self.csv_path = Path(events_csv)
        new = not self.csv_path.exists() or self.csv_path.stat().st_size == 0
        self._fh = open(self.csv_path, "a", newline="")
        self._csv = csv.writer(self._fh, lineterminator="\n")
        if new:
            self._csv.writerow(CSV_COLUMNS)
            self._fh.flush()
        self.events = []                                         # list of dict, for callers/tests

    # -- input ---------------------------------------------------------------
    def feed(self, chunk):
        chunk = np.asarray(chunk, dtype=np.float32).reshape(-1)
        self.buf = np.concatenate([self.buf, chunk])
        self.total += len(chunk)
        for tr in self.tracks:
            while self.total >= tr.next_end:
                self._step(tr)
                tr.next_end += tr.hop_n
        extra = len(self.buf) - self.keep_n                       # trim old audio
        if extra > 0:
            self.buf = self.buf[extra:]
            self.buf_start += extra

    # -- one window for one model -------------------------------------------
    def _step(self, tr):
        end = tr.next_end
        a = end - tr.win_n - self.buf_start
        if a < 0:
            return
        w = self.buf[a:a + tr.win_n]
        t_win0, t_win1 = (end - tr.win_n) / self.rate, end / self.rate
        if not is_usable(w):
            prob = 0.0
        else:
            if tr.sr != self.rate:
                import librosa
                w = librosa.resample(w, orig_sr=self.rate, target_sr=tr.sr)
            prob = tr.scorer(w)
        tr.scores.append(prob)
        s = float(np.mean(tr.scores))

        if not tr.on and s >= tr.thr:
            tr.on, tr.t0, tr.t_last, tr.peak = True, t_win0, t_win1, s
            tr.wall0 = self.t_start + timedelta(seconds=t_win0)
            if not self.quiet:
                print(f"[{tr.wall0:%H:%M:%S}] {tr.species.upper()} whale detected "
                      f"(p={s:.2f}) at {t_win0:.1f}s", flush=True)
        elif tr.on:
            tr.peak = max(tr.peak, s)
            if s >= 0.7 * tr.thr:
                tr.t_last = t_win1
            else:
                self._close(tr)

    # -- finish an event: save clip + write csv row ---------------------------
    def _close(self, tr):
        tr.on = False
        c0 = max(int((tr.t0 - self.pad_s) * self.rate), self.buf_start, 0)
        c1 = min(int((tr.t_last + self.pad_s) * self.rate), self.total)
        clip = self.buf[c0 - self.buf_start:c1 - self.buf_start]
        name = f"{tr.species}_{tr.wall0:%Y%m%dT%H%M%S}_{tr.wall0.microsecond // 1000:03d}Z.wav"
        sf.write(str(self.rec_dir / name), np.clip(clip, -1, 1), self.rate, subtype="PCM_16")
        row = [tr.wall0.strftime("%Y-%m-%dT%H:%M:%S.") + f"{tr.wall0.microsecond // 1000:03d}Z",
               tr.species, f"{tr.t0:.1f}", f"{tr.t_last:.1f}", f"{tr.peak:.3f}", name]
        self._csv.writerow(row)
        self._fh.flush()
        self.events.append(dict(zip(CSV_COLUMNS, row)))
        if not self.quiet:
            print(f"    {tr.species} event ended: {tr.t0:.1f}-{tr.t_last:.1f}s, "
                  f"peak p={tr.peak:.2f}, saved recordings/{name}", flush=True)

    def close(self):
        """Call at end of stream: finishes any call still in progress."""
        for tr in self.tracks:
            if tr.on:
                self._close(tr)
        self._fh.close()


# ----------------------------------------------------------------------------
# Sources
# ----------------------------------------------------------------------------
def run_file(det, path, channel, realtime, chunk_s=1.0):
    with sf.SoundFile(path) as f:
        if f.samplerate != det.rate:
            raise SystemExit(f"{path} is {f.samplerate} Hz but detector rate is {det.rate}")
        n = int(chunk_s * f.samplerate)
        while True:
            block = f.read(n, dtype="float32", always_2d=True)
            if not len(block):
                break
            det.feed(block[:, min(channel, block.shape[1] - 1)])
            if realtime:
                time.sleep(len(block) / f.samplerate)


def run_mic(det, device, channel, channels, duration):
    import sounddevice as sd
    q = queue.Queue()

    def cb(indata, frames, t, status):
        if status:
            print(status, flush=True)
        q.put(indata[:, min(channel, indata.shape[1] - 1)].copy())

    t_end = time.time() + duration if duration else None
    with sd.InputStream(samplerate=det.rate, device=device, channels=channels,
                        dtype="float32", callback=cb):
        print("Listening... Ctrl+C to stop.", flush=True)
        try:
            while t_end is None or time.time() < t_end:
                try:
                    det.feed(q.get(timeout=0.5))
                except queue.Empty:
                    pass
        except KeyboardInterrupt:
            pass


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="list audio input devices and exit")
    ap.add_argument("--model", nargs="+", help="one or more model_<species>.pt files")
    ap.add_argument("--device", help="audio input device id/name (microphone mode)")
    ap.add_argument("--file", help="replay this audio file instead of the microphone")
    ap.add_argument("--realtime", action="store_true", help="pace --file playback at real speed")
    ap.add_argument("--rate", type=int, default=None,
                    help="input sample rate (default: highest model rate; files use their own)")
    ap.add_argument("--channel", type=int, default=0)
    ap.add_argument("--channels", type=int, default=1, help="channels to open on the device")
    ap.add_argument("--hop", type=float, default=0.5, help="hop as a fraction of the window")
    ap.add_argument("--smooth", type=int, default=3)
    ap.add_argument("--threshold", type=float, default=None, help="override every model's threshold")
    ap.add_argument("--events", default="detections.csv")
    ap.add_argument("--recordings", default="recordings", help="folder for saved clips")
    ap.add_argument("--pad", type=float, default=1.0, help="seconds of audio kept around an event")
    ap.add_argument("--duration", type=float, default=None, help="stop the microphone after N s")
    ap.add_argument("--torch_device", default=None, help="cpu or cuda for the models")
    a = ap.parse_args()

    if a.list:
        import sounddevice as sd
        print(sd.query_devices())
        return
    if not a.model:
        ap.error("--model is required")

    scorers = [Scorer(p, device=a.torch_device) for p in a.model]
    seen = [s.species for s in scorers]
    if len(set(seen)) != len(seen):
        ap.error(f"two models claim the same species: {seen}")

    rate = a.rate
    if a.file:
        rate = sf.info(a.file).samplerate
    rate = rate or max(s.prep["sr"] for s in scorers)
    low = [s.species for s in scorers if s.prep["sr"] > rate]
    if low:
        ap.error(f"input rate {rate} Hz is below the model rate of: {', '.join(low)}")

    det = LiveDetector(scorers, rate, a.events, a.recordings, a.hop, a.smooth, a.threshold, a.pad)
    print(f"Models: {', '.join(seen)} | input {rate} Hz | clips -> {a.recordings}/ | log -> {a.events}")
    try:
        if a.file:
            run_file(det, a.file, a.channel, a.realtime)
        else:
            run_mic(det, a.device, a.channel, a.channels, a.duration)
    finally:
        det.close()
    print(f"{len(det.events)} detections.")


if __name__ == "__main__":
    main()
