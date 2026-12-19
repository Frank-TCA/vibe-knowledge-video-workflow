#!/usr/bin/env python3
"""Validate 02_story/toolchain_preflight.json — technical feasibility BEFORE gate 3 (v2.0.0).

Prevents approving a storyboard (gate 3) that later proves impossible on the actual
machine and silently degrades into title cards. Any proof_needed / blocked route makes
gate 3 provisional (provisional = allow stage 4 proof, but must return to gate 3 if the
visual route changes/downgrades).

Usage:
    python scripts/check_toolchain_preflight.py templates/toolchain_preflight.example.json --storyboard templates/storyboard.example.json
    python scripts/check_toolchain_preflight.py project/02_story/toolchain_preflight.json --storyboard project/02_story/storyboard.json
"""
import argparse
import json
import sys
from pathlib import Path

ENGINES = {"hyperframes", "remotion", "threejs", "three.js", "blender", "canvas2d", "canvas25d", "webgl", "webgpu", "gsap", "svg", "fframes", "kinetograph", "videoflow", "other"}
INTEGRATIONS = {"native", "embedded_canvas", "embedded_canvas25d", "embedded_webgl", "embedded_webgpu", "embedded_three", "pre_render_asset", "other"}
FEASIBILITY = {"ready", "proof_needed", "blocked"}
RISKS = {"low", "medium", "high"}


def nonempty(v, n=1):
    return isinstance(v, str) and len(v.strip()) >= n


def validate(doc, storyboard=None):
    errs, warnings = [], []
    if not isinstance(doc, dict):
        return ["toolchain_preflight must be a JSON object"], warnings
    for k, n in [("project", 1), ("gate3_mode", 2), ("local_probe", 999), ("shots", 999), ("routes", 999), ("director_note", 8)]:
        if k not in doc:
            errs.append("missing field: " + k)
    mode = doc.get("gate3_mode")
    if mode not in ("ready", "provisional"):
        errs.append("gate3_mode must be 'ready' or 'provisional' (got %r)" % mode)
    lp = doc.get("local_probe")
    if not isinstance(lp, dict) or not lp:
        errs.append("local_probe must be a non-empty object recording actual local tool availability")
    elif any(not nonempty(str(v)) for v in lp.values()):
        errs.append("local_probe values must be non-empty descriptions")
    shots = doc.get("shots")
    if not isinstance(shots, list) or not shots:
        errs.append("shots must be a non-empty array of shot ids")
        shots = []
    routes = doc.get("routes")
    if not isinstance(routes, list) or not routes:
        errs.append("routes must be a non-empty array")
        routes = []
    by_shot = {}
    any_risky = False
    for i, r in enumerate(routes):
        tag = "routes[%d]" % i
        if not isinstance(r, dict):
            errs.append(tag + " must be an object"); continue
        sid = r.get("shot_id")
        if not nonempty(sid):
            errs.append(tag + ": shot_id required"); continue
        if sid in by_shot:
            errs.append("duplicate route for shot %s" % sid)
        by_shot[sid] = r
        for k, n in [("planned_engine", 2), ("integration_mode", 2), ("feasibility", 2), ("risk", 2), ("notes", 4)]:
            if not nonempty(r.get(k), n):
                errs.append("%s (%s): missing/short %s" % (tag, sid, k))
        if r.get("planned_engine") not in ENGINES:
            errs.append("%s (%s): planned_engine %r not in known engines" % (tag, sid, r.get("planned_engine")))
        if r.get("integration_mode") not in INTEGRATIONS:
            errs.append("%s (%s): integration_mode %r invalid" % (tag, sid, r.get("integration_mode")))
        if r.get("feasibility") not in FEASIBILITY:
            errs.append("%s (%s): feasibility %r invalid" % (tag, sid, r.get("feasibility")))
        if r.get("risk") not in RISKS:
            errs.append("%s (%s): risk %r invalid" % (tag, sid, r.get("risk")))
        if r.get("feasibility") in ("proof_needed", "blocked") or r.get("risk") in ("medium", "high"):
            any_risky = True
        if r.get("feasibility") in ("proof_needed", "blocked"):
            if not nonempty(r.get("fallback_engine"), 2):
                errs.append("%s (%s): fallback_engine required when feasibility=%s" % (tag, sid, r.get("feasibility")))
            if r.get("planned_engine") == "other":
                errs.append("%s (%s): planned_engine 'other' cannot be proof_needed/blocked without explicit engine" % (tag, sid))
    missing = [s for s in shots if s not in by_shot]
    extra = [s for s in by_shot if s not in shots]
    if missing:
        errs.append("routes missing shots: " + ", ".join(map(str, missing)))
    if extra:
        errs.append("routes has shots not in shots[]: " + ", ".join(map(str, extra)))
    if any_risky:
        if mode != "provisional":
            errs.append("gate3_mode must be 'provisional' when any route is proof_needed/blocked/medium/high risk")
        if doc.get("return_to_gate3_if_downgraded") is not True:
            errs.append("return_to_gate3_if_downgraded must be true when gate3 is provisional: any engine/asset fallback that changes visible storytelling must return to gate 3")
    if storyboard is not None:
        sb_shots = storyboard.get("shots") if isinstance(storyboard, dict) else None
        if not isinstance(sb_shots, list):
            errs.append("storyboard.shots missing")
        else:
            sb_ids = [s.get("shot_id") for s in sb_shots if isinstance(s, dict)]
            if sb_ids != shots:
                errs.append("preflight shots order/subset differs from storyboard.shots")
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--storyboard")
    args = ap.parse_args()
    try:
        doc = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig")) if args.storyboard else None
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(doc, sb)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    print("OK: toolchain preflight shots=%d gate3_mode=%s provisional_or_ready_routes=%d" % (len(doc.get("shots", [])), doc.get("gate3_mode"), len(doc.get("routes", []))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
