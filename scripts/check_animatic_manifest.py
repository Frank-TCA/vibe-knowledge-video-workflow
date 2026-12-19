#!/usr/bin/env python3
"""Validate stage-3 animatic_manifest.json (v2.3.0): playable animatic before gate 3.

The user must review actual moving animatic segments (4 compulsory: opening first 5 shots,
first climax, mid 5–8s, ending) plus key stills before confirming gate 3 — not only text markdown.

Usage:
    python scripts/check_animatic_manifest.py templates/animatic_manifest.example.json
    python scripts/check_animatic_manifest.py project/02_story/animatic/animatic_manifest.json --project-root project
"""
import argparse
import json
import sys
from pathlib import Path

REQUIRED_LABELS = ["开场", "高潮", "中段", "收尾"]


def nonempty(v, n=1):
    return isinstance(v, str) and len(v.strip()) >= n


def validate(doc, project_root=None):
    errs, warnings = [], []
    if not isinstance(doc, dict):
        return ["animatic_manifest must be a JSON object"], warnings
    segs = doc.get("segments")
    if not isinstance(segs, list) or len(segs) < 4:
        errs.append("animatic_manifest.segments must contain at least 4 segments（开场前5镜/首高潮/中段5–8s/收尾）")
        segs = segs if isinstance(segs, list) else []
    if len(segs) >= 4:
        labels = " ".join(str(s.get("label", "")) + " " + str(s.get("segment_id", "")) for s in segs if isinstance(s, dict))
        for req in REQUIRED_LABELS:
            if req not in labels:
                warnings.append("animatic segments labels do not mention %r; ensure four required segments exist" % req)
    seen = set()
    for i, s in enumerate(segs):
        tag = "segments[%d]" % i
        if not isinstance(s, dict):
            errs.append(tag + " must be an object"); continue
        for k, n in [("segment_id", 1), ("label", 1), ("file", 3)]:
            if not nonempty(s.get(k), n):
                errs.append("%s.%s required" % (tag, k))
        sid = s.get("segment_id")
        if sid in seen:
            errs.append("duplicate segment_id %r" % sid)
        seen.add(sid)
        for k in ("start_s", "end_s"):
            if not isinstance(s.get(k), (int, float)) or isinstance(s.get(k), bool):
                errs.append("%s.%s must be a number" % (tag, k))
        if isinstance(s.get("start_s"), (int, float)) and isinstance(s.get("end_s"), (int, float)) and s["end_s"] <= s["start_s"]:
            errs.append("%s: end_s must be > start_s" % tag)
        shots = s.get("shots")
        if not isinstance(shots, list) or not shots:
            errs.append("%s.shots must list the covered shot ids" % tag)
        if project_root is not None and nonempty(s.get("file")):
            p = Path(s["file"])
            if not p.is_absolute():
                p = Path(project_root) / p
            if not p.is_file() or p.stat().st_size < 1000:
                errs.append("%s.file missing or too small: %s" % (tag, p))
    if project_root is not None:
        if not nonempty(doc.get("key_stills_dir"), 2) and not isinstance(doc.get("key_stills"), list):
            warnings.append("no key_stills/key_stills_dir declared; gate 3 receipt should also show 6–10 key storyboard stills")
        elif isinstance(doc.get("key_stills"), list):
            for f in doc["key_stills"]:
                p = Path(str(f))
                if not p.is_absolute():
                    p = Path(project_root) / p
                if not p.is_file():
                    errs.append("key still missing: %s" % p)
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--project-root")
    args = ap.parse_args()
    try:
        doc = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr); return 2
    errs, warnings = validate(doc, args.project_root)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d animatic manifest error(s)" % len(errs), file=sys.stderr); return 1
    print("OK: animatic manifest segments=%d, files verified=%s" % (len(doc.get("segments", [])), bool(args.project_root)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
