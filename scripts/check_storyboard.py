#!/usr/bin/env python3
"""Validate a shot-first storyboard.json for the Vibe Knowledge Video Workflow.

Checks required fields, motion layers, minimum shot-size / composition variety,
max consecutive repeats, change events and optional downbeat alignment against
a beatgrid.json (default fps 60, tolerance 1 frame).

Usage:
    python scripts/check_storyboard.py templates/storyboard.example.json
    python scripts/check_storyboard.py project/storyboard.json --beatgrid project/beatgrid.json
"""
import argparse
import json
import sys

REQUIRED = [
    "shot_id", "start", "duration", "copy_lines", "beat_index", "downbeat_index",
    "change_events", "shot_size", "composition", "subject_action", "bg_motion",
    "focus", "gaze_target", "text_role", "narrative_purpose", "narrative_link_to_next",
    "retention_task", "memory_point_refs", "memory_symbol_ref", "visual_peak",
    "depth_layers", "lighting", "lens",
    "motif_before", "motif_after", "visual_metaphor", "motion_verbs", "motion_plan",
    "motion_layers", "camera_move", "transition_in", "exit_transition",
    "sfx_layer", "sfx", "assets", "safe_note", "rewrite_ref",
]


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def max_run(items):
    best = 1
    cur = 1
    for i in range(1, len(items)):
        if items[i] == items[i - 1]:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    return best if items else 0


def validate(storyboard, beatgrid=None):
    errs = []
    warnings = []
    if not isinstance(storyboard, dict):
        return ["Top-level JSON must be an object."], warnings
    shots = storyboard.get("shots")
    if not isinstance(shots, list) or not shots:
        return ["shots must be a non-empty array."], warnings

    for i, s in enumerate(shots):
        tag = "shots[%d]" % i
        if not isinstance(s, dict):
            errs.append(tag + " must be an object.")
            continue
        sid = s.get("shot_id", "?")
        tag = "shot %s" % sid
        for k in REQUIRED:
            if k not in s:
                errs.append(tag + ": missing field " + k)
        if not is_num(s.get("start")) or s.get("start", -1) < 0:
            errs.append(tag + ": start must be a number >= 0")
        d = s.get("duration")
        if not is_num(d) or d <= 0:
            errs.append(tag + ": duration must be a number > 0")
        if not isinstance(s.get("visual_peak"), bool):
            errs.append(tag + ": visual_peak must be boolean")
        ml = s.get("motion_layers")
        if isinstance(ml, int) and not isinstance(ml, bool):
            if ml < 2:
                errs.append(tag + ": motion_layers must be >= 2")
        elif isinstance(ml, list):
            if len(ml) < 2:
                errs.append(tag + ": motion_layers must list at least 2 layers")
        else:
            errs.append(tag + ": motion_layers must be an integer >=2 or a list of layers")
        dl = s.get("depth_layers")
        if not isinstance(dl, list) or len(dl) < 3:
            errs.append(tag + ": depth_layers must list at least 3 layers (foreground/subject/background/atmosphere)")
        for k in ("gaze_target", "narrative_purpose", "narrative_link_to_next", "lighting", "lens", "memory_symbol_ref"):
            if not isinstance(s.get(k), str) or not s.get(k, "").strip():
                errs.append(tag + ": %s must be a non-empty string" % k)
        ev = s.get("change_events")
        if not isinstance(ev, list):
            errs.append(tag + ": change_events must be an array")
            ev = []
        for j, e in enumerate(ev):
            if not isinstance(e, dict):
                errs.append("%s: change_events[%d] must be an object" % (tag, j))
                continue
            if not is_num(e.get("time_sec")) or e.get("time_sec", -1) < 0:
                errs.append("%s: change_events[%d].time_sec invalid" % (tag, j))
            if not isinstance(e.get("type"), str) or not e.get("type"):
                errs.append("%s: change_events[%d].type missing" % (tag, j))
            if not isinstance(e.get("downbeat_index"), int) or isinstance(e.get("downbeat_index"), bool) or e.get("downbeat_index", -1) < 0:
                errs.append("%s: change_events[%d].downbeat_index invalid" % (tag, j))

    sizes = [s.get("shot_size") for s in shots if isinstance(s, dict)]
    comps = [s.get("composition") for s in shots if isinstance(s, dict)]
    if len(shots) >= 3:
        if len(set(sizes)) < 3:
            errs.append("Need at least 3 distinct shot_size values across the storyboard (got %d)." % len(set(sizes)))
        if len(set(comps)) < 3:
            errs.append("Need at least 3 distinct composition values across the storyboard (got %d)." % len(set(comps)))
    if max_run(sizes) > 2:
        errs.append("Same shot_size repeated more than 2 times consecutively (run=%d)." % max_run(sizes))
    if max_run(comps) > 2:
        errs.append("Same composition repeated more than 2 times consecutively (run=%d)." % max_run(comps))
    sym_shots = [s.get("memory_symbol_ref") for s in shots if isinstance(s, dict) and s.get("memory_symbol_ref")]
    from collections import Counter
    counts = Counter(sym_shots)
    if not counts:
        errs.append("memory_symbol_ref must appear in at least 3 shots (opening/mid/ending).")
    else:
        main_sym, main_n = counts.most_common(1)[0]
        if main_n < 3:
            errs.append("memory_symbol_ref %r appears in only %d shot(s); need >=3 (opening/mid/ending)." % (main_sym, main_n))

    if beatgrid is not None:
        dbs = beatgrid.get("downbeats", [])
        db_times = [x.get("time_sec") for x in dbs if isinstance(x, dict) and is_num(x.get("time_sec"))]
        if not db_times:
            errs.append("beatgrid has no valid downbeats; cannot verify change_events.")
        else:
            fps = storyboard.get("fps") or 60
            if not is_num(fps) or fps <= 0:
                fps = 60
            tol = 1.0 / fps + 1e-6
            for s in shots:
                if not isinstance(s, dict):
                    continue
                sid = s.get("shot_id", "?")
                for j, e in enumerate(s.get("change_events", []) or []):
                    if not isinstance(e, dict) or not is_num(e.get("time_sec")):
                        continue
                    t = e["time_sec"]
                    nearest_i, nearest_t = min(enumerate(db_times), key=lambda it: abs(t - it[1]))
                    if abs(t - nearest_t) > tol:
                        errs.append(
                            "shot %s change_events[%d] at %.4fs is %.4fs from nearest downbeat %.4fs (tol %.4fs)."
                            % (sid, j, t, abs(t - nearest_t), nearest_t, tol)
                        )
                    elif isinstance(e.get("downbeat_index"), int) and e["downbeat_index"] != nearest_i:
                        errs.append(
                            "shot %s change_events[%d].downbeat_index=%s but nearest downbeat index is %d."
                            % (sid, j, e.get("downbeat_index"), nearest_i)
                        )

    # Continuity of start times (warn only; manual overlapping shots may be intentional)
    for i in range(1, len(shots)):
        a, b = shots[i - 1], shots[i]
        if not isinstance(a, dict) or not isinstance(b, dict):
            continue
        if is_num(a.get("start")) and is_num(a.get("duration")) and is_num(b.get("start")):
            end = a["start"] + a["duration"]
            if b["start"] + 1e-4 < end:
                warnings.append("shot %s starts before previous shot ends (overlap or cross-dissolve)." % b.get("shot_id", "?"))
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="path to storyboard.json")
    ap.add_argument("--beatgrid", help="optional path to beatgrid.json")
    args = ap.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig") as f:
            sb = json.load(f)
        bg = None
        if args.beatgrid:
            with open(args.beatgrid, encoding="utf-8-sig") as f:
                bg = json.load(f)
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(sb, bg)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    shots = sb.get("shots", [])
    total = sum(s.get("duration", 0) for s in shots if is_num(s.get("duration")))
    print("OK: shots=%d duration_sum=%.2fs distinct_shot_size=%d distinct_composition=%d" % (
        len(shots), total, len(set(s.get("shot_size") for s in shots)),
        len(set(s.get("composition") for s in shots))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
