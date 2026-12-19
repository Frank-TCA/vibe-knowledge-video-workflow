#!/usr/bin/env python3
"""Validate stage-4 toolchain_plan.json (multi-engine, per-shot routing).

Checks: master engine + reasoning/license, local probe, per-shot route coverage
(optionally compared with storyboard.json), allowed engine/integration modes,
license/availability/fallback fields, proof refs and fallback plan.

Usage:
    python scripts/check_toolchain_plan.py templates/toolchain_plan.example.json
    python scripts/check_toolchain_plan.py project/toolchain_plan.json --storyboard project/storyboard.json
"""
import argparse
import json
import sys

MASTER_ALLOWED = {"hyperframes", "remotion", "threejs", "blender", "canvas2d", "canvas25d", "webgl", "webgpu", "fframes", "kinetograph", "videoflow", "custom"}
ENGINE_ALLOWED = {"hyperframes", "remotion", "threejs", "blender", "canvas2d", "canvas25d", "webgl", "webgpu", "fframes", "kinetograph", "videoflow", "gsap", "canvas", "svg", "other"}
MODES = {"native", "embedded_canvas", "embedded_canvas25d", "embedded_webgl", "embedded_webgpu", "embedded_three", "pre_render_asset", "subcomposition", "external_pre_render"}


def validate(tp, storyboard=None):
    errs, warnings = [], []
    if not isinstance(tp, dict):
        return ["Top-level JSON must be an object."], warnings
    me = tp.get("master_engine")
    if me not in MASTER_ALLOWED:
        errs.append("master_engine must be one of %s" % sorted(MASTER_ALLOWED))
    if me in ("hyperframes", "remotion", "canvas2d", "canvas25d", "webgl", "webgpu") and me not in (tp.get("local_probe") or {}):
        warnings.append("local_probe has no explicit entry for master_engine %r; record real local availability." % me)
    for k in ("master_engine_why", "master_license_status", "fallback_plan"):
        if not isinstance(tp.get(k), str) or len(tp.get(k, "").strip()) < 5:
            errs.append("%s must be a non-empty string." % k)
    lp = tp.get("local_probe")
    if not isinstance(lp, dict) or not lp:
        errs.append("local_probe must be a non-empty object (real local probe).")
    else:
        for tool, info in lp.items():
            if tool == "checked_at":
                continue
            if not isinstance(info, dict) or "available" not in info:
                errs.append("local_probe.%s should contain available/version info." % tool)
    routes = tp.get("shot_routes")
    if not isinstance(routes, list) or not routes:
        errs.append("shot_routes must be a non-empty array.")
        routes = []
    seen = set()
    for i, r in enumerate(routes):
        if not isinstance(r, dict):
            errs.append("shot_routes[%d] must be an object." % i)
            continue
        sid = r.get("shot_id")
        if not isinstance(sid, str) or not sid:
            errs.append("shot_routes[%d].shot_id required." % i)
        elif sid in seen:
            errs.append("duplicate shot_routes for shot_id %r" % sid)
        else:
            seen.add(sid)
        for k in ("engine", "integration_mode", "purpose", "asset_ids", "render_cost_estimate", "local_ready", "license_status", "fallback_engine"):
            if k not in r:
                errs.append("shot_routes[%d].%s required." % (i, k))
        if r.get("engine") not in ENGINE_ALLOWED:
            errs.append("shot_routes[%d].engine must be one of %s" % (i, sorted(ENGINE_ALLOWED)))
        if r.get("integration_mode") not in MODES:
            errs.append("shot_routes[%d].integration_mode must be one of %s" % (i, sorted(MODES)))
        if not isinstance(r.get("asset_ids"), list):
            errs.append("shot_routes[%d].asset_ids must be an array." % i)
        if not isinstance(r.get("local_ready"), bool):
            errs.append("shot_routes[%d].local_ready must be boolean." % i)
        if r.get("local_ready") is False and not r.get("fallback_engine"):
            errs.append("shot_routes[%d] local_ready=false requires fallback_engine." % i)
        if not isinstance(r.get("purpose"), str) or len(r.get("purpose", "").strip()) < 2:
            errs.append("shot_routes[%d].purpose required." % i)
        vr = r.get("visual_role")
        if vr is not None and vr not in {"hero", "space", "data", "typography", "overlay", "environment", "other"}:
            errs.append("shot_routes[%d].visual_role invalid: %r" % (i, vr))
    if storyboard is not None:
        shots = storyboard.get("shots") if isinstance(storyboard, dict) else None
        if not isinstance(shots, list) or not shots:
            errs.append("storyboard.shots missing/empty.")
        else:
            missing = [s.get("shot_id") for s in shots if isinstance(s, dict) and s.get("shot_id") not in seen]
            if missing:
                errs.append("toolchain_plan has no shot_route for storyboard shots: %s" % ", ".join(missing))
    if not isinstance(tp.get("external_tools"), list):
        errs.append("external_tools must be an array (may be empty).")
    pr = tp.get("proof_refs")
    if not isinstance(pr, list) or not pr:
        errs.append("proof_refs must list at least one proof asset (engine route proof required).")
    db = tp.get("decision_basis")
    if not isinstance(db, list) or not db:
        errs.append("decision_basis must be a non-empty array.")
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--storyboard")
    args = ap.parse_args()
    try:
        tp = json.loads(open(args.file, encoding="utf-8-sig").read())
        sb = json.loads(open(args.storyboard, encoding="utf-8-sig").read()) if args.storyboard else None
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(tp, sb)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    routes = tp.get("shot_routes", [])
    engines = sorted(set(r.get("engine") for r in routes if isinstance(r, dict)))
    modes = sorted(set(r.get("integration_mode") for r in routes if isinstance(r, dict)))
    print("OK: master=%s routes=%d engines=%s integration_modes=%s" % (
        tp.get("master_engine"), len(routes), ",".join(engines), ",".join(modes)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
