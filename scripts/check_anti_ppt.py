#!/usr/bin/env python3
"""Validate the anti-pseudo-PPT audit and renderer implementation trace (workflow 7.2).

Usage:
    python scripts/check_anti_ppt.py templates/anti_ppt_audit.example.json --trace templates/render_trace.example.json --storyboard templates/storyboard.example.json
    python scripts/check_anti_ppt.py project/07_qa/anti_ppt_audit.json --trace project/07_qa/render_trace.json --storyboard project/02_story/storyboard.json

The audit must be independent (self_assessed=false) and measured, not copied from
the storyboard's declared values. The trace proves the renderer actually consumed
the storyboard fields (shot_function/state_change/shot_link/motion_plan/subject_action).
"""
import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

CRITICAL_FIELDS = ["shot_function", "state_change", "shot_link", "motion_plan", "subject_action", "dramatization_ref", "light_time", "detail_notes"]
BY_CONSTRUCTION = {"by construction", "by_construction", "自报", "self-reported", "constructed", ""}


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def max_run(items):
    best, cur = (1, 1) if items else (0, 0)
    for i in range(1, len(items)):
        cur = cur + 1 if items[i] == items[i - 1] else 1
        best = max(best, cur)
    return best


def validate(audit, trace=None, storyboard=None):
    errs, warnings = [], []
    if not isinstance(audit, dict):
        return ["audit must be a JSON object"], warnings
    required = [
        "self_assessed", "independent_method", "shot_count", "distinct_layout_count",
        "max_template_share", "max_same_layout_run", "pure_text_card_ratio_measured",
        "background_only_motion_ratio", "hero_motion_shot_ratio", "boundary_visual_match_ratio",
        "depth_layers_measured_avg", "scene_cut_checked", "downbeat_method", "video_feel_score", "verdict",
        "dramatized_shot_ratio", "headline_card_ratio_measured", "max_visible_story_event_gap_s", "muted_story_pass",
    ]
    for k in required:
        if k not in audit:
            errs.append("audit missing field: " + k)
    if audit.get("self_assessed") is not False:
        errs.append("audit.self_assessed must be false; self-assessment cannot pass gate 5 (7.2).")
    if not isinstance(audit.get("independent_method"), str) or len(audit.get("independent_method", "").strip()) < 8:
        errs.append("audit.independent_method must describe the independent method (not empty/self-assessment).")
    sc = audit.get("shot_count")
    if not isinstance(sc, int) or isinstance(sc, bool) or sc < 1:
        errs.append("audit.shot_count must be a positive integer.")
        sc = 1
    if not isinstance(audit.get("distinct_layout_count"), int) or isinstance(audit.get("distinct_layout_count"), bool):
        errs.append("audit.distinct_layout_count must be an integer.")
    else:
        need = min(6, max(3, int(math.ceil(sc * 0.2))))
        if audit["distinct_layout_count"] < need:
            errs.append("audit.distinct_layout_count=%s < required %s (min(6,max(3,ceil(shot_count*0.2))))" % (audit["distinct_layout_count"], need))
    if not is_num(audit.get("max_template_share")) or not (0 <= audit["max_template_share"] <= 0.35 + 1e-9):
        errs.append("audit.max_template_share must be <= 0.35")
    if not isinstance(audit.get("max_same_layout_run"), int) or audit.get("max_same_layout_run", 99) > 2:
        errs.append("audit.max_same_layout_run must be integer <= 2")
    for key, mx in [("pure_text_card_ratio_measured", 0.25), ("background_only_motion_ratio", 0.35)]:
        v = audit.get(key)
        if not is_num(v) or v < 0 or v > mx + 1e-9:
            errs.append("audit.%s must be a ratio <= %.2f (got %r)" % (key, mx, v))
    for key, mn in [("hero_motion_shot_ratio", 0.40), ("boundary_visual_match_ratio", 0.70)]:
        v = audit.get(key)
        if not is_num(v) or v < mn - 1e-9:
            errs.append("audit.%s must be a ratio >= %.2f (got %r)" % (key, mn, v))
    if not is_num(audit.get("depth_layers_measured_avg")) or audit["depth_layers_measured_avg"] < 1:
        errs.append("audit.depth_layers_measured_avg must be a measured number >= 1 (real depth layers only).")
    if audit.get("scene_cut_checked") is not True:
        errs.append("audit.scene_cut_checked must be true (independent cut detection/frame-diff/manual per-cut evidence).")
    if not is_num(audit.get("dramatized_shot_ratio")) or audit["dramatized_shot_ratio"] < 0.70 - 1e-9:
        errs.append("audit.dramatized_shot_ratio must be >= 0.70 (story must be acted on screen, not only typography)")
    if not is_num(audit.get("headline_card_ratio_measured")) or audit["headline_card_ratio_measured"] > 0.20 + 1e-9:
        errs.append("audit.headline_card_ratio_measured must be <= 0.20")
    if not is_num(audit.get("max_visible_story_event_gap_s")) or audit["max_visible_story_event_gap_s"] > 12 + 1e-9:
        errs.append("audit.max_visible_story_event_gap_s must be <= 12 seconds")
    if audit.get("muted_story_pass") is not True:
        errs.append("audit.muted_story_pass must be true (watch muted: cause→effect is readable and retellable)")
    dm = audit.get("downbeat_method")
    if not isinstance(dm, str) or dm.strip().lower() in BY_CONSTRUCTION:
        errs.append("audit.downbeat_method cannot be 'by construction' / empty; provide independent method and evidence.")
    if not is_num(audit.get("video_feel_score")) or audit["video_feel_score"] < 80:
        errs.append("audit.video_feel_score must be >= 80")
    if audit.get("verdict") != "pass":
        errs.append("audit.verdict must be 'pass' for gate 5; otherwise FAIL.")

    if trace is not None:
        if not isinstance(trace, dict) or not isinstance(trace.get("shots"), list) or not trace["shots"]:
            errs.append("render_trace.shots must be a non-empty array")
            shots = []
        else:
            shots = [s for s in trace["shots"] if isinstance(s, dict)]
        if len(shots) != sc:
            errs.append("render_trace has %d shots but audit.shot_count=%d" % (len(shots), sc))
        layouts, templates = [], []
        for i, s in enumerate(shots):
            sid = s.get("shot_id", "shots[%d]" % i)
            for k in ("shot_id", "dramatization_ref", "visible_story_event", "template_id", "layout_id", "engine_route", "renderer_files", "consumed_fields", "subject_motion_layers", "background_motion_layers", "depth_layers_real", "text_area_ratio", "boundary_link"):
                if k not in s:
                    errs.append("render_trace %s missing %s" % (sid, k))
            if not isinstance(s.get("template_id"), str) or not s.get("template_id"):
                errs.append("render_trace %s template_id required" % sid)
            if not isinstance(s.get("layout_id"), str) or not s.get("layout_id"):
                errs.append("render_trace %s layout_id required" % sid)
            if not isinstance(s.get("engine_route"), str) or not s.get("engine_route"):
                errs.append("render_trace %s engine_route required" % sid)
            if not isinstance(s.get("dramatization_ref"), str) or not s.get("dramatization_ref"):
                errs.append("render_trace %s dramatization_ref required (story beat acted in this shot)" % sid)
            if not isinstance(s.get("visible_story_event"), str) or len(s.get("visible_story_event", "").strip()) < 4:
                errs.append("render_trace %s visible_story_event required (what visibly happens, not text)" % sid)
            cf = s.get("consumed_fields")
            if not isinstance(cf, dict):
                errs.append("render_trace %s consumed_fields must be an object" % sid)
                cf = {}
            for k in CRITICAL_FIELDS:
                if cf.get(k) is not True:
                    errs.append("render_trace %s: renderer did not consume storyboard.%s (consumed_fields.%s must be true; see 7.2)" % (sid, k, k))
            for k in ("subject_motion_layers", "background_motion_layers", "depth_layers_real"):
                if not is_num(s.get(k)) or s.get(k) < 0:
                    errs.append("render_trace %s.%s must be a number >= 0" % (sid, k))
            if not is_num(s.get("text_area_ratio")) or not (0 <= s["text_area_ratio"] <= 1):
                errs.append("render_trace %s.text_area_ratio must be a ratio 0..1" % sid)
            bl = s.get("boundary_link")
            if not isinstance(bl, dict):
                errs.append("render_trace %s.boundary_link must be an object" % sid)
            else:
                is_last = (i == len(shots) - 1)
                if is_last:
                    if bl.get("to_shot") is not None:
                        errs.append("render_trace last shot boundary_link.to_shot must be null")
                else:
                    if not bl.get("primary") or bl.get("primary") == "none":
                        errs.append("render_trace %s boundary_link.primary required for non-last shot" % sid)
                    if not isinstance(bl.get("frames"), list) or len(bl["frames"]) < 2:
                        errs.append("render_trace %s boundary_link.frames must list at least 2 boundary-frame images" % sid)
                    if not isinstance(bl.get("evidence"), str) or len(bl.get("evidence", "").strip()) < 3:
                        errs.append("render_trace %s boundary_link.evidence required" % sid)
            layouts.append(s.get("layout_id")); templates.append(s.get("template_id"))
        if layouts:
            computed_distinct = len(set(layouts))
            computed_share = max(Counter(templates).values()) / len(templates) if templates else 0
            computed_run = max_run(layouts)
            if audit.get("distinct_layout_count") != computed_distinct:
                errs.append("audit.distinct_layout_count=%r != render_trace measured %d" % (audit.get("distinct_layout_count"), computed_distinct))
            if is_num(audit.get("max_template_share")) and abs(audit["max_template_share"] - computed_share) > 0.02:
                errs.append("audit.max_template_share=%r != render_trace measured %.3f" % (audit.get("max_template_share"), computed_share))
            if audit.get("max_same_layout_run") != computed_run:
                errs.append("audit.max_same_layout_run=%r != render_trace measured %d" % (audit.get("max_same_layout_run"), computed_run))
        if storyboard is not None:
            sb_shots = storyboard.get("shots") if isinstance(storyboard, dict) else None
            if not isinstance(sb_shots, list):
                errs.append("storyboard.shots missing")
            else:
                sb_ids = [s.get("shot_id") for s in sb_shots if isinstance(s, dict)]
                tr_ids = [s.get("shot_id") for s in shots]
                if sb_ids != tr_ids:
                    errs.append("render_trace shot_id order differs from storyboard.shots")
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("audit", help="path to anti_ppt_audit.json")
    ap.add_argument("--trace", help="path to render_trace.json")
    ap.add_argument("--storyboard", help="optional path to storyboard.json for shot-id consistency")
    args = ap.parse_args()
    try:
        audit = json.loads(Path(args.audit).read_text(encoding="utf-8-sig"))
        trace = json.loads(Path(args.trace).read_text(encoding="utf-8-sig")) if args.trace else None
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig")) if args.storyboard else None
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(audit, trace, sb)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    print("OK: anti-PPT audit pass: shots=%s distinct_layouts=%s max_template_share=%s pure_text=%s bg_only_motion=%s hero_motion=%s boundary_match=%s score=%s self_assessed=%s" % (
        audit.get("shot_count"), audit.get("distinct_layout_count"), audit.get("max_template_share"),
        audit.get("pure_text_card_ratio_measured"), audit.get("background_only_motion_ratio"),
        audit.get("hero_motion_shot_ratio"), audit.get("boundary_visual_match_ratio"),
        audit.get("video_feel_score"), audit.get("self_assessed")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
