#!/usr/bin/env python3
"""Generate a technical QA report and contact sheets for a video.

Requires ffmpeg and ffprobe in PATH. OpenCV is optional for per-frame checks.
This script measures and flags review candidates; it does not replace watching
or listening to the final export.
"""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def require(name):
    if shutil.which(name) is None:
        raise SystemExit(f"Required executable not found in PATH: {name}")


def parse_loudness(text):
    out = {}
    patterns = {
        "integrated_lufs": r"Integrated loudness:\s*I:\s*(-?[0-9.]+) LUFS",
        "lra_lu": r"Loudness range:\s*LRA:\s*([0-9.]+) LU",
        "true_peak_dbfs": r"True peak:\s*Peak:\s*(-?[0-9.]+) dBFS",
    }
    for k, p in patterns.items():
        m = re.search(p, text, re.S)
        if m: out[k] = float(m.group(1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--sample-fps", type=float, default=2.0, help="Contact-sheet samples per second")
    ap.add_argument("--tile", default="4x4", help="Contact-sheet grid, e.g. 4x4")
    args = ap.parse_args()
    video = args.video.resolve()
    if not video.exists(): raise SystemExit(f"Video not found: {video}")
    require("ffprobe"); require("ffmpeg")
    out = (args.out or (video.parent / (video.stem + "_qa"))).resolve()
    out.mkdir(parents=True, exist_ok=True)

    p = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)])
    if p.returncode: raise SystemExit(p.stderr or "ffprobe failed")
    meta = json.loads(p.stdout)
    (out / "ffprobe.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    def ffmpeg_filter(name, filt):
        q = run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf" if name in ("blackdetect", "freezedetect") else "-af", filt, "-an" if name in ("blackdetect", "freezedetect") else "-vn", "-f", "null", "-"])
        log = q.stderr
        (out / f"{name}.log").write_text(log, encoding="utf-8")
        return log

    black = ffmpeg_filter("blackdetect", "blackdetect=d=0.1:pix_th=0.10")
    freeze = ffmpeg_filter("freezedetect", "freezedetect=n=-50dB:d=1")
    silence = ffmpeg_filter("silencedetect", "silencedetect=noise=-45dB:d=0.35")
    loud = ffmpeg_filter("ebur128", "ebur128=peak=true")

    # Contact sheets are emitted in a numbered sequence; each image is a tile grid.
    pattern = out / "contact-%03d.jpg"
    contact = run(["ffmpeg", "-hide_banner", "-y", "-i", str(video), "-vf", f"fps={args.sample_fps},scale=270:-1,tile={args.tile}", "-q:v", "3", str(pattern)])
    (out / "contact-sheets.log").write_text(contact.stderr, encoding="utf-8")

    report = {
        "video": str(video),
        "metadata": meta,
        "checks": {
            "black_frame_log_has_detections": "black_start:" in black,
            "freeze_candidates_log_has_detections": "freeze_start:" in freeze,
            "silence_log_has_detections": "silence_start:" in silence,
            "audio_loudness": parse_loudness(loud),
            "contact_sheet_sample_fps": args.sample_fps,
            "contact_sheet_grid": args.tile,
            "opencv_scan": "not_run"
        },
        "limitations": [
            "A freeze detector can flag intentional static holds; inspect candidates at normal speed.",
            "Loudness measurement does not replace listening to the final mix.",
            "Contact sheets are sampled frames, not a complete subjective visual review."
        ]
    }
    try:
        import cv2
        import numpy as np
        cap = cv2.VideoCapture(str(video))
        n = 0; exact = 0; near_black = 0; prev = None; min_diff = None
        while True:
            ok, frame = cap.read()
            if not ok: break
            n += 1
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            if gray.mean() < 5 and (gray < 16).mean() > .98: near_black += 1
            if prev is not None:
                diff = float(cv2.absdiff(gray, prev).mean())
                min_diff = diff if min_diff is None else min(min_diff, diff)
                if diff == 0: exact += 1
            prev = gray
        cap.release()
        report["checks"]["opencv_scan"] = {
            "decoded_frames": n,
            "exact_adjacent_duplicates": exact,
            "near_black_frames": near_black,
            "minimum_adjacent_mean_absolute_difference": min_diff
        }
    except Exception as e:
        report["checks"]["opencv_scan"] = f"not available: {type(e).__name__}: {e}"

    (out / "media-qa.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    lines = [f"# Media QA — {video.name}", "", f"Output folder: `{out}`", "", "## Checks", ""]
    for k, v in report["checks"].items(): lines.append(f"- **{k}:** `{v}`")
    lines += ["", "## Limitations", ""] + [f"- {x}" for x in report["limitations"]]
    (out / "media-qa.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"QA report written to: {out / 'media-qa.md'}")
    print(f"Metadata JSON: {out / 'ffprobe.json'}")
    print("Review contact sheets and listen to the final mix before approval.")

if __name__ == "__main__": main()
