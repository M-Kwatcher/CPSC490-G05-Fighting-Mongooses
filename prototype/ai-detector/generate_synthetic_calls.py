"""
generate_synthetic_calls.py
Makes SYNTHETIC stand-in recordings so you can test the whole pipeline before you have enough
real data. The calls are rough approximations of published call shapes, not real recordings:
"""

import argparse
import csv
from pathlib import Path

import numpy as np

SPECIES = ("humpback", "blue", "right")


# ----------------------------------------------------------------------------
# Building blocks
# ----------------------------------------------------------------------------
def envelope(n, attack=0.1, release=0.2):
    """Raised-cosine fade in/out; attack and release are fractions of the length."""
    env = np.ones(n)
    a, r = max(1, int(n * attack)), max(1, int(n * release))
    env[:a] = 0.5 - 0.5 * np.cos(np.pi * np.arange(a) / a)
    env[-r:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(r) / r)
    return env


def tone(contour, sr, harmonics):
    """Sum of harmonics following an instantaneous-frequency contour (Hz per sample)."""
    contour = np.clip(contour, 1.0, 0.45 * sr)
    phase = 2 * np.pi * np.cumsum(contour) / sr
    sig = np.zeros(len(contour))
    for h, amp in enumerate(harmonics, start=1):
        if h * contour.max() < 0.47 * sr:          # skip harmonics that would alias
            sig += amp * np.sin(h * phase)
    return sig


def contour_from_points(points, n):
    """Smooth contour through control-point frequencies spread evenly over n samples."""
    x = np.linspace(0, 1, len(points))
    c = np.interp(np.linspace(0, 1, n), x, points)
    k = max(1, n // 40)                               # light smoothing of the corners
    return np.convolve(c, np.ones(k) / k, mode="same")


def vibrato(contour, sr, rng, depth=(0.02, 0.06), rate=(4, 8)):
    t = np.arange(len(contour)) / sr
    return contour * (1 + rng.uniform(*depth) * np.sin(2 * np.pi * rng.uniform(*rate) * t + rng.uniform(0, 6.28)))


def colored_noise(n, rng, alpha=1.0):
    """Noise with a 1/f^alpha power spectrum, normalised to RMS 1."""
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.maximum(np.arange(len(spec)), 1)
    spec /= f ** (alpha / 2)
    x = np.fft.irfft(spec, n)
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)


def rms(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-12)


# ----------------------------------------------------------------------------
# Species
# ----------------------------------------------------------------------------
def humpback_phrase(sr, rng):
    parts = []
    for _ in range(int(rng.integers(2, 5))):
        n = int(rng.uniform(0.8, 3.0) * sr)
        f0 = rng.uniform(100, 350)
        kind = rng.choice(["up", "down", "arch", "moan"])
        pts = {"up": [f0, f0 * rng.uniform(1.3, 2.2)],
               "down": [f0 * rng.uniform(1.3, 2.2), f0],
               "arch": [f0, f0 * rng.uniform(1.4, 2.0), f0 * rng.uniform(0.8, 1.2)],
               "moan": [f0, f0 * rng.uniform(0.95, 1.05)]}[kind]
        c = vibrato(contour_from_points(pts, n), sr, rng)
        unit = tone(c, sr, [1, 0.6, 0.4, 0.25, 0.15]) * envelope(n, 0.15, 0.25)
        parts += [unit, np.zeros(int(rng.uniform(0.2, 0.6) * sr))]
    return np.concatenate(parts[:-1])


def blue_call(sr, rng):
    if rng.random() < 0.6:                            # "B"-type: long, ~16 Hz, slight downdrift
        n = int(rng.uniform(12, 18) * sr)
        c = contour_from_points([rng.uniform(16, 17.5), rng.uniform(14.5, 16)], n)
        return tone(c, sr, [1, 0.5, 0.35]) * envelope(n, 0.15, 0.2)
    n = int(rng.uniform(1.5, 4.0) * sr)               # "D"-type: short downsweep
    f0, f1 = rng.uniform(80, 110), rng.uniform(28, 40)
    t = np.linspace(0, 1, n)
    c = f0 * (f1 / f0) ** t                           # exponential downsweep
    return tone(c, sr, [1, 0.3]) * envelope(n, 0.1, 0.3)


def right_upcall(sr, rng):
    n = int(rng.uniform(0.7, 1.3) * sr)
    f0, f1 = rng.uniform(50, 70), rng.uniform(120, 180)
    c = f0 + (f1 - f0) * np.linspace(0, 1, n) ** 1.3  # slightly convex upsweep
    return tone(c, sr, [1, 0.5, 0.25]) * envelope(n, 0.1, 0.2)


MAKERS = {"humpback": humpback_phrase, "blue": blue_call, "right": right_upcall}


# ----------------------------------------------------------------------------
# Noise-only recordings (for boat and ambient classes)
# ----------------------------------------------------------------------------
def make_boat(sr, dur, rng):
    n = int(dur * sr)
    x = 0.25 * colored_noise(n, rng, alpha=rng.uniform(1.5, 2.5))       # broadband rumble
    if rng.random() < 0.6:                                              # engine tones
        f0 = rng.uniform(18, 60)
        c = contour_from_points([f0, f0 * rng.uniform(0.97, 1.03), f0], n)
        x += tone(c, sr, [1, 0.7, 0.5, 0.35, 0.25, 0.15, 0.1]) * 0.5
    centre, width = rng.uniform(0.3, 0.7) * n, n / rng.uniform(4, 8)    # ship passes by
    x *= 0.2 + 0.8 * np.exp(-0.5 * ((np.arange(n) - centre) / width) ** 2)
    x += 0.05 * rms(x) * colored_noise(n, rng, 1.0)
    return x / rms(x) * rng.uniform(0.05, 0.2)


def make_ambient(sr, dur, rng):
    n = int(dur * sr)
    t = np.arange(n) / sr
    mod = 1 + 0.2 * np.sin(2 * np.pi * rng.uniform(0.05, 0.2) * t + rng.uniform(0, 6.28))
    return colored_noise(n, rng, alpha=rng.uniform(0.8, 1.4)) * mod * rng.uniform(0.003, 0.02)


# ----------------------------------------------------------------------------
# Whale recordings with annotations
# ----------------------------------------------------------------------------
def place_calls(duration, lengths, rng, margin=3.0, edge=2.0):
    """Random non-overlapping start times (seconds) for calls of the given lengths."""
    placed = []
    for L in lengths:
        for _ in range(200):
            s = rng.uniform(edge, duration - L - edge)
            if all(s + L + margin < ps or s > pe + margin for ps, pe in placed):
                placed.append((s, s + L)); break
    return placed


def make_whale_file(species, sr, duration, n_calls, snr_range, noise_rms, rng):
    n = int(duration * sr)
    bg = colored_noise(n, rng, 1.0) * noise_rms
    calls = [MAKERS[species](sr, rng) for _ in range(n_calls)]
    spans = place_calls(duration, [len(c) / sr for c in calls], rng)
    x, rows = bg.copy(), []
    for call, (s, e) in zip(calls, spans):
        snr = float(rng.uniform(*snr_range))
        call = call / rms(call) * noise_rms * 10 ** (snr / 20)
        i = int(s * sr)
        x[i:i + len(call)] += call
        rows.append((s, s + len(call) / sr, snr))
    peak = np.max(np.abs(x))
    if peak > 0.95:
        x *= 0.95 / peak
    return x.astype(np.float32), rows


def write_wav(path, x, sr):
    import soundfile as sf
    sf.write(str(path), x, sr, subtype="FLOAT")


# ----------------------------------------------------------------------------
# Commands
# ----------------------------------------------------------------------------
def cmd_whale(a):
    rng = np.random.default_rng(a.seed)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    ann = Path(a.annotations) if a.annotations else out / "calls.csv"
    total = 0
    with open(ann, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "start_s", "end_s", "species", "snr_db"])
        for sp in a.species:
            for i in range(a.files_per_species):
                x, rows = make_whale_file(sp, a.sr, a.duration, a.calls_per_file,
                                          (a.snr_min, a.snr_max), a.noise_rms, rng)
                name = f"{sp}_{i:03d}.wav"
                write_wav(out / name, x, a.sr)
                for s, e, snr in rows:
                    w.writerow([name, f"{s:.2f}", f"{e:.2f}", sp, f"{snr:.1f}"])
                total += len(rows)
    print(f"Wrote {len(a.species) * a.files_per_species} files and {total} annotated calls to {out}")
    print(f"Annotations: {ann}")


def cmd_noise(a, maker, label):
    rng = np.random.default_rng(a.seed)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for i in range(a.files):
        write_wav(out / f"{label}_{i:03d}.wav", maker(a.sr, a.duration, rng).astype(np.float32), a.sr)
    print(f"Wrote {a.files} {label} files to {out}")


def cmd_preview(a):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(a.seed)
    sr = a.sr
    fig, axes = plt.subplots(3, 2, figsize=(13, 9))
    ylims = {"humpback": 1000, "blue": 60, "right": 300}
    for ax, sp in zip(axes[:, 0], SPECIES):
        call = MAKERS[sp](sr, rng)
        x = np.concatenate([np.zeros(int(2 * sr)), call / rms(call) * 0.05 * 10 ** (12 / 20), np.zeros(int(2 * sr))])
        x += colored_noise(len(x), rng, 1.0) * 0.05
        ax.specgram(x, NFFT=int(1.0 * sr), Fs=sr, noverlap=int(0.9 * sr), cmap="magma")
        ax.set_ylim(0, ylims[sp]); ax.set_title(f"{sp} (synthetic, 12 dB SNR)", fontsize=10)
        ax.set_ylabel("Hz")
    for ax, (title, y) in zip(axes[:2, 1], [("boat (synthetic)", make_boat(sr, 60, rng)),
                                            ("ambient water (synthetic)", make_ambient(sr, 60, rng))]):
        ax.specgram(y, NFFT=int(1.0 * sr), Fs=sr, noverlap=int(0.9 * sr), cmap="magma")
        ax.set_ylim(0, 500); ax.set_title(title, fontsize=10); ax.set_ylabel("Hz")
    axes[2, 1].axis("off")
    for ax in axes[:, 0]:
        ax.set_xlabel("time (s)")
    fig.tight_layout(); fig.savefig(a.out, dpi=100); plt.close(fig)
    print(f"Saved {a.out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, files_default=None):
        p.add_argument("--sr", type=int, default=2000)
        p.add_argument("--seed", type=int, default=0)
        p.add_argument("--out", required=True)

    w = sub.add_parser("whale"); common(w)
    w.add_argument("--species", nargs="+", choices=SPECIES, default=list(SPECIES))
    w.add_argument("--files_per_species", type=int, default=12)
    w.add_argument("--duration", type=float, default=90.0, help="seconds per file")
    w.add_argument("--calls_per_file", type=int, default=4)
    w.add_argument("--snr_min", type=float, default=0.0)
    w.add_argument("--snr_max", type=float, default=15.0)
    w.add_argument("--noise_rms", type=float, default=0.05)
    w.add_argument("--annotations", help="default: <out>/calls.csv")
    w.set_defaults(fn=cmd_whale)

    for name, maker in (("boat", make_boat), ("ambient", make_ambient)):
        p = sub.add_parser(name); common(p)
        p.add_argument("--files", type=int, default=20)
        p.add_argument("--duration", type=float, default=120.0)
        p.set_defaults(fn=lambda a, m=maker, n=name: cmd_noise(a, m, n))

    pv = sub.add_parser("preview"); common(pv)
    pv.set_defaults(fn=cmd_preview)

    args = ap.parse_args()
    args.fn(args)
