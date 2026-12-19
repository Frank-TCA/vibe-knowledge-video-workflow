#!/usr/bin/env python3
"""Frame-based objective measurement for a rendered MP4 (v2.3.0).

Uses ffprobe/ffmpeg and the standard library only (no numpy/Pillow needed): samples
small grayscale frames, computes:
  * per-shot motion energy (frame difference between start/mid/end samples);
  * per-boundary frame pixel difference + grayscale histogram similarity;
  * simple ffmpeg/ffprobe summary.
Outputs 07_qa/measured_metrics.json. These are OBJECTIVE PROXIES (not semantic judgement,
not a replacement for independent review). anti_ppt_audit can cite measured_metrics_hash.

Usage:
    python scripts/measure_render.py video.mp4 --storyboard project/02_story/storyboard.json --out project/07_qa/measured_metrics.json
    python scripts/measure_render.py video.mp4 --storyboard project/02_story/storyboard.json --out out.json --size 64x36 --max-shots 60
"""
import argparse
import json
import shutil
import statistics
import subprocess
import sys
from pathlib import Path


def run(cmd, binary=False):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).decode("utf-8", "replace")[:500])
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def ffprobe(video):
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(video)])
    d = json.loads(out)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
    dur = float(d.get("format", {}).get("duration") or v.get("duration") or 0)
    fps_s = v.get("avg_frame_rate") or v.get("r_frame_rate") or "30/1"
    try:
        n, den = fps_s.split("/"); fps = float(n) / float(den or 1)
    except Exception:
        fps = 30.0
    return {"duration_s": round(dur, 4), "fps": round(fps, 4), "width": int(v.get("width") or 0), "height": int(v.get("height") or 0)}


def frame_gray(video, t, w, h):
    # fast seek, one frame, scale to tiny grayscale rawvideo bytes
    raw = run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.4f}", "-i", str(video), "-frames:v", "1", "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], binary=True)
    if len(raw) != w * h:
        if raw:
            raw = raw[: w * h] + b"\x00" * max(0, w * h - len(raw))
        else:
            raw = b"\x00" * (w * h)
    return raw


def pixel_diff(a, b):
    if not a or len(a) != len(b):
        return 0.0
    return sum(abs(x - y) for x, y in zip(a, b)) / (len(a) * 255.0)


def hist_sim(a, b, bins=16):
    def hist(x):
        h = [0] * bins
        for v in x:
            h[min(bins - 1, v * bins // 256)] += 1
        return h
    ha, hb = hist(a), hist(b)
    total = max(1, len(a))
    return sum(min(x, y) for x, y in zip(ha, hb)) / total


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--storyboard", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--size", default="64x36")
    ap.add_argument("--max-shots", type=int, default=80)
    args = ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("ERROR: ffmpeg/ffprobe not found in PATH", file=sys.stderr); return 2
    try:
        probe = ffprobe(args.video)
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig"))
        shots = sb.get("shots", [])
        if not shots:
            raise ValueError("storyboard has no shots")
        w, h = [int(x) for x in args.size.lower().split("x")]
    except Exception as exc:
        print("ERROR: %s" % exc, file=sys.stderr); return 2
    fps = max(1.0, probe["fps"])
    # storyboard might have start/duration or start_s/duration_s
    def st(s):
        v = s.get("start")
        if v is None: v = s.get("start_s", 0.0)
        return float(v)
    def dur(s):
        v = s.get("duration")
        if v is None: v = s.get("duration_s")
        if v is None:
            e = s.get("end_s")
            if e is not None: return float(e) - st(s)
        return float(v or 0.0)
    shots = shots[: max(1, args.max_shots)]
    motion = []
    frames = {}
    for s in shots:
        sid = s.get("shot_id")
        a = st(s); d = max(0.0, dur(s))
        ts = [a + 0.02, a + d * 0.5, max(a + 0.02, a + d - 1.0 / fps * 1.5)]
        try:
            fs = [frame_gray(args.video, min(max(0.0, t), max(0.0, probe["duration_s"] - 1.0 / fps)), w, h) for t in ts]
            e = 0.5 * (pixel_diff(fs[0], fs[1]) + pixel_diff(fs[1], fs[2]))
            frames[sid] = fs
        except Exception:
            e = 0.0; frames[sid] = []
        motion.append({"shot_id": sid, "start_s": round(a, 3), "duration_s": round(d, 3), "motion_energy": round(e, 5), "moving_proxy": e >= 0.004})
    boundaries = []
    for i in range(len(shots) - 1):
        sid = shots[i].get("shot_id"); nxt = shots[i + 1].get("shot_id")
        cut = st(shots[i + 1])
        try:
            f_end = frame_gray(args.video, max(0.0, cut - 1.0 / fps), w, h)
            f_start = frame_gray(args.video, min(cut + 1.0 / fps, max(0.0, probe["duration_s"] - 1.0 / fps)), w, h)
            boundaries.append({"from_shot": sid, "to_shot": nxt, "cut_time_s": round(cut, 4), "pixel_diff_mean": round(pixel_diff(f_end, f_start), 5), "hist_similarity": round(hist_sim(f_end, f_start), 5)})
        except Exception as exc:
            boundaries.append({"from_shot": sid, "to_shot": nxt, "cut_time_s": round(cut, 4), "error": str(exc)[:120]})
    out = {
        "schema_version": "2.3.0",
        "video": str(args.video),
        "video_size_bytes": Path(args.video).stat().st_size if Path(args.video).is_file() else 0,
        "ffprobe": probe,
        "sample_size": [w, h],
        "shot_count": len(shots),
        "shot_motion": motion,
        "boundary_metrics": boundaries,
        "summary": {
            "shot_count": len(shots),
            "moving_shot_ratio": round(sum(1 for m in motion if m["moving_proxy"]) / max(1, len(motion)), 4),
            "mean_motion_energy": round(statistics.mean([m["motion_energy"] for m in motion]) or 0.0, 5),
            "boundary_count": len(boundaries),
            "boundary_pixel_diff_mean": round(statistics.mean([b["pixel_diff_mean"] for b in boundaries if "pixel_diff_mean" in b]) if any("pixel_diff_mean" in b for b in boundaries) else 0.0, 5),
            "boundary_hist_similarity_mean": round(statistics.mean([b["hist_similarity"] for b in boundaries if "hist_similarity" in b]) if any("hist_similarity" in b for b in boundaries) else 0.0, 5),
        },
        "notes": "Objective proxies from sampled grayscale frames; do not treat as semantic story/PPT verdict. Independent review still required at gates.",
    }
    outp = Path(args.out); outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("OK: measured_metrics written %s; shots=%d boundaries=%d moving_ratio=%.2f" % (outp, len(shots), len(boundaries), out["summary"]["moving_shot_ratio"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
