"""
inspect_detector.py
See what the detector is actually doing, so you can check what it misreads.
"""
import argparse
import csv
import html
import json
from pathlib import Path

import numpy as np


# ----------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------
def _meta_from_manifest(manifest, split, n):
    """Per-window metadata for one npz, in the same order the build scripts wrote it."""
    rows = [m for m in manifest if m.get("split") == split]
    if len(rows) != n:
        return [dict(source="?", start=None, kind=None) for _ in range(n)]
    out = []
    for m in rows:
        if "start_s" in m:
            start = m["start_s"]
        else:
            span = m.get("span_s")
            start = span[0] if span else None
        out.append(dict(source=m.get("source", "?"), start=start, kind=m.get("kind")))
    return out


def load_groups(split, boat, whale, extra_dirs):
    """Return a list of groups: dict(name, label, X, snr, audio, meta)."""
    groups = []

    def add(path, label, folder):
        d = np.load(path)
        n = len(d["X"])
        mp = Path(folder) / "manifest.json"
        manifest = json.loads(mp.read_text()) if mp.exists() else []
        name = Path(path).stem.rsplit("_", 1)[0]
        groups.append(dict(
            name=name, label=label, X=d["X"],
            snr=d["snr"] if "snr" in d.files else np.full(n, np.nan, np.float32),
            audio=d["audio"] if "audio" in d.files else None,
            meta=_meta_from_manifest(manifest, split, n)))

    p = Path(boat) / f"boat_noise_{split}.npz"
    if p.exists():
        add(p, 0, boat)
    p = Path(whale) / f"whale_call_{split}.npz"
    if p.exists():
        add(p, 1, whale)
    for d in extra_dirs or []:
        for q in sorted(Path(d).glob(f"*_{split}.npz")):
            add(q, 0, d)
    if not groups:
        raise SystemExit(f"No data found for split '{split}'")
    return groups


def load_model(path):
    import torch
    from whale_detector import WhaleCNN
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    ck = torch.load(path, map_location=dev)
    model = WhaleCNN().to(dev)
    model.load_state_dict(ck["state"])
    model.eval()
    return model, ck, dev


def score_windows(model, ck, dev, X, batch=128):
    import torch
    out = []
    with torch.no_grad():
        for i in range(0, len(X), batch):
            x = (X[i:i + batch] - ck["mean"]) / ck["std"]
            x = torch.from_numpy(x).float().unsqueeze(1).to(dev)
            out.append(torch.sigmoid(model(x)).cpu().numpy())
    return np.concatenate(out)


# ----------------------------------------------------------------------------
# Summaries
# ----------------------------------------------------------------------------
def summarize(groups, thr):
    """Rows of (label_text, n, rate_text, rate) for the per-group table."""
    rows = []
    for g in groups:
        s, flagged = g["scores"], g["scores"] >= thr
        if g["label"] == 0:
            rows.append((f"{g['name']} (not whale)", len(s),
                         "false-alarm rate", float(flagged.mean())))
        else:
            rows.append((f"{g['name']} (all)", len(s), "recall", float(flagged.mean())))
            kinds = np.array([m["kind"] or "?" for m in g["meta"]])
            for k in sorted(set(kinds)):
                m = kinds == k
                if k != "?" and m.sum():
                    rows.append((f"  {g['name']} / {k}", int(m.sum()), "recall", float(flagged[m].mean())))
            snr = g["snr"]
            edges = [-np.inf, -5, 0, 5, 10, np.inf]
            for lo, hi in zip(edges[:-1], edges[1:]):
                m = ~np.isnan(snr) & (snr >= lo) & (snr < hi)
                if m.sum():
                    rows.append((f"  {g['name']} / SNR [{lo}, {hi}) dB", int(m.sum()),
                                 "recall", float(flagged[m].mean())))
    return rows


def pooled(groups):
    """Flatten groups into per-window arrays plus back-references."""
    recs = []
    for gi, g in enumerate(groups):
        for i in range(len(g["X"])):
            recs.append((gi, i, g["label"], float(g["scores"][i])))
    return recs


# ----------------------------------------------------------------------------
# Images / audio
# ----------------------------------------------------------------------------
def save_spec(X, title, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(4.2, 2.4), dpi=90)
    ax.imshow(X, origin="lower", aspect="auto", cmap="magma")
    ax.set_title(title, fontsize=7)
    ax.set_xlabel("frame", fontsize=6); ax.set_ylabel("mel bin", fontsize=6)
    ax.tick_params(labelsize=6)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def save_mean_compare(panels, path):
    """panels: list of (title, stack of spectrograms). Shared color scale."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    panels = [(t, s) for t, s in panels if len(s)]
    if not panels:
        return False
    means = [(t, np.mean(s, axis=0), len(s)) for t, s in panels]
    vmin = min(m.min() for _, m, _ in means); vmax = max(m.max() for _, m, _ in means)
    fig, axes = plt.subplots(1, len(means), figsize=(4.2 * len(means), 2.8), dpi=90, squeeze=False)
    for ax, (t, m, n) in zip(axes[0], means):
        ax.imshow(m, origin="lower", aspect="auto", cmap="magma", vmin=vmin, vmax=vmax)
        ax.set_title(f"{t} (n={n})", fontsize=8); ax.tick_params(labelsize=6)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
    return True


def save_wav(w, sr, path):
    import soundfile as sf
    sf.write(str(path), w, sr)


# ----------------------------------------------------------------------------
# Mode 1: windows
# ----------------------------------------------------------------------------
def run_windows(a):
    model, ck, dev = load_model(a.model)
    thr = a.threshold if a.threshold is not None else ck["threshold"]
    sr = ck["prep"]["sr"]
    groups = load_groups(a.split, a.boat, a.whale, a.extra_neg)
    for g in groups:
        g["scores"] = score_windows(model, ck, dev, g["X"])

    out = Path(a.out); (out / "img").mkdir(parents=True, exist_ok=True)
    (out / "audio").mkdir(exist_ok=True)

    # all scores
    recs = pooled(groups)
    with open(out / "scores.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["group", "index", "label", "score", "flagged", "source", "start_s", "kind", "snr_db"])
        for gi, i, lab, sc in recs:
            g = groups[gi]; m = g["meta"][i]
            snr = g["snr"][i]
            w.writerow([g["name"], i, lab, f"{sc:.4f}", int(sc >= thr), m["source"],
                        "" if m["start"] is None else f"{m['start']:.1f}", m["kind"] or "",
                        "" if np.isnan(snr) else f"{snr:.1f}"])

    # ranked mistakes
    fps = sorted([r for r in recs if r[2] == 0], key=lambda r: -r[3])[:a.top]
    fns = sorted([r for r in recs if r[2] == 1], key=lambda r: r[3])[:a.top]

    def card(rec, prefix):
        gi, i, lab, sc = rec
        g = groups[gi]; m = g["meta"][i]
        stem = f"{prefix}_{g['name']}_{i}"
        start = "" if m["start"] is None else f" @ {m['start']:.1f}s"
        src = Path(m["source"]).name
        snr = g["snr"][i]
        extra = f" | SNR {snr:.1f} dB" if not np.isnan(snr) else ""
        title = f"{g['name']} | score {sc:.2f}{extra}\n{src}{start}"
        save_spec(g["X"][i], title, out / "img" / f"{stem}.png")
        audio_tag = ""
        if g["audio"] is not None:
            save_wav(g["audio"][i], sr, out / "audio" / f"{stem}.wav")
            audio_tag = f'<audio controls src="audio/{stem}.wav"></audio>'
        cap = html.escape(f"{g['name']} · score {sc:.3f} · {src}{start}{extra}")
        return (f'<div class="card"><img src="img/{stem}.png"><div class="cap">{cap}</div>'
                f'{audio_tag}</div>')

    # mean spectrogram comparison
    neg_fp, neg_ok, wh_ok, wh_miss = [], [], [], []
    for gi, i, lab, sc in recs:
        x = groups[gi]["X"][i]
        (neg_fp if sc >= thr else neg_ok).append(x) if lab == 0 else \
            (wh_ok if sc >= thr else wh_miss).append(x)
    have_mean = save_mean_compare(
        [("false alarms", neg_fp), ("negatives rejected", neg_ok),
         ("calls detected", wh_ok), ("calls missed", wh_miss)], out / "mean_compare.png")

    # console + HTML tables
    rows = summarize(groups, thr)
    print(f"\nSplit '{a.split}' | threshold {thr:.3f}")
    for name, n, what, rate in rows:
        print(f"  {name:<42s} n={n:<6d} {what}: {rate:.3f}")
    row_html = "".join(
        f"<tr><td>{html.escape(n)}</td><td>{k}</td><td>{w}</td><td>{r:.3f}</td></tr>"
        for n, k, w, r in rows)

    page = f"""<!doctype html><meta charset="utf-8"><title>Detector inspection</title>
<style>
body{{font-family:system-ui,sans-serif;margin:24px;max-width:1300px}}
table{{border-collapse:collapse}} td,th{{border:1px solid #bbb;padding:4px 10px;font-size:14px}}
.grid{{display:flex;flex-wrap:wrap;gap:12px}} .card{{width:300px;font-size:12px}}
.card img{{width:100%}} .cap{{margin:4px 0}} h2{{margin-top:32px}}
</style>
<h1>Detector inspection: {html.escape(a.split)} split</h1>
<p>Model: {html.escape(str(a.model))} &middot; threshold {thr:.3f} &middot; {len(recs)} windows</p>
<h2>Rates by group</h2>
<table><tr><th>group</th><th>windows</th><th>measure</th><th>value</th></tr>{row_html}</table>
{'<h2>Average spectrograms</h2><img src="mean_compare.png" style="max-width:100%">' if have_mean else ''}
<h2>Highest-scoring non-whale windows (false alarms)</h2>
<div class="grid">{''.join(card(r, 'fp') for r in fps)}</div>
<h2>Lowest-scoring whale windows (misses)</h2>
<div class="grid">{''.join(card(r, 'fn') for r in fns)}</div>
"""
    (out / "report.html").write_text(page)
    print(f"\nReport: {out / 'report.html'}   (scores.csv alongside)")


# ----------------------------------------------------------------------------
# Mode 2: timeline over a long recording
# ----------------------------------------------------------------------------
def run_timeline(a):
    import librosa
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from boat_noise_class import load_audio, make_windows, is_usable, normalize, pcen_mel

    model, ck, dev = load_model(a.model)
    p = ck["prep"]
    thr = a.threshold if a.threshold is not None else ck["threshold"]
    y = load_audio(a.audio, p["sr"])
    hop = a.hop or p["win"] / 2

    starts, feats = [], []
    for s, w in make_windows(y, p["sr"], p["win"], hop):
        if is_usable(w):
            feats.append(pcen_mel(normalize(w), p["sr"], n_mels=p["n_mels"], fmin=p["fmin"], fmax=p["fmax"]))
            starts.append(s / p["sr"])
    if not feats:
        raise SystemExit("No usable windows in the recording.")
    probs = score_windows(model, ck, dev, np.stack(feats))
    centers = np.array(starts) + p["win"] / 2

    spans = []
    if a.annotations:
        with open(a.annotations, newline="") as fh:
            for row in csv.DictReader(fh):
                if a.file_name is None or Path(row["file"]).name == Path(a.file_name).name:
                    spans.append((float(row["start_s"]), float(row["end_s"])))

    n_fft = int(0.25 * p["sr"])
    mel = librosa.feature.melspectrogram(y=y, sr=p["sr"], n_fft=n_fft, hop_length=n_fft // 4,
                                         n_mels=p["n_mels"], fmin=p["fmin"], fmax=p["fmax"])
    db = librosa.power_to_db(mel, ref=np.max)
    dur = len(y) / p["sr"]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 6), sharex=True,
                                   gridspec_kw={"height_ratios": [2, 1]})
    ax1.imshow(db, origin="lower", aspect="auto", cmap="magma", extent=[0, dur, 0, p["n_mels"]])
    ax1.set_ylabel("mel bin")
    ax2.plot(centers, probs, lw=1.2, label="P(whale)")
    ax2.axhline(thr, color="red", ls="--", lw=1, label=f"threshold {thr:.2f}")
    for k, (s, e) in enumerate(spans):
        for ax in (ax1, ax2):
            ax.axvspan(s, e, color="lime", alpha=0.25, label="annotated call" if (k == 0 and ax is ax2) else None)
    ax2.set_ylim(0, 1.02); ax2.set_xlim(0, dur)
    ax2.set_xlabel("time (s)"); ax2.set_ylabel("probability"); ax2.legend(loc="upper right", fontsize=8)
    fig.tight_layout(); fig.savefig(a.out, dpi=110); plt.close(fig)

    fired = probs >= thr
    print(f"{fired.sum()} of {len(probs)} windows above threshold; plot saved to {a.out}")


# ----------------------------------------------------------------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    w = sub.add_parser("windows")
    w.add_argument("--model", required=True)
    w.add_argument("--boat", required=True)
    w.add_argument("--whale", required=True)
    w.add_argument("--extra_neg", nargs="*")
    w.add_argument("--split", default="val", choices=["train", "val", "test"])
    w.add_argument("--out", default="inspect_out")
    w.add_argument("--top", type=int, default=24)
    w.add_argument("--threshold", type=float)
    w.set_defaults(fn=run_windows)

    t = sub.add_parser("timeline")
    t.add_argument("--model", required=True)
    t.add_argument("--audio", required=True)
    t.add_argument("--out", default="timeline.png")
    t.add_argument("--annotations", help="CSV file,start_s,end_s of known calls to shade")
    t.add_argument("--file_name", help="only use annotation rows for this file name")
    t.add_argument("--hop", type=float)
    t.add_argument("--threshold", type=float)
    t.set_defaults(fn=run_timeline)

    args = ap.parse_args()
    args.fn(args)
