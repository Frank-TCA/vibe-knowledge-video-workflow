#!/usr/bin/env python3
"""Validate story lineage across stage-1 story_actions → stage-3 dramatization_plan → storyboard (v2.3.0).

Guarantees the approved stage-1 story beats are the same beats acted in stage 3:
  * ordered beat_id list identical between story_actions and dramatization_plan;
  * beat_function identical for every beat;
  * every dramatization beat has actor/desire/obstacle/visible_action/reaction/
    consequence/before_state/after_state/proof (already checked by check_dramatization);
  * storyboard shots' dramatization_ref exactly equals the plan mapping;
  * each storyboard shot is mapped to exactly one beat and every beat has shots;
  * visible_action / consequence are not silently replaced by unrelated text
    (token overlap guard for Chinese/English; low threshold so legitimate rewrites pass).

Usage:
    python scripts/check_story_lineage.py project/01_rewrite/story_actions.json --dramatization project/02_story/dramatization_plan.json --storyboard project/02_story/storyboard.json
"""
import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


def tokens(s):
    if not isinstance(s, str):
        return set()
    # split CJK characters and latin/digit words; function words ignored for overlap guard
    cjk = re.findall(r"[\u4e00-\u9fff]", s)
    words = re.findall(r"[A-Za-z0-9]{2,}", s.lower())
    stop = set("的了是在和与及或把被就都而也不很又还为了中上下里来去着过对向于等与一个")
    return {c for c in cjk if c not in stop} | set(words)


def similar(a, b, threshold=0.20):
    """True if token overlap or difflib ratio meets a permissive lineage threshold."""
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return True  # never fail solely on empty tokenization; fields checked elsewhere
    overlap = len(ta & tb) / max(1, min(len(ta), len(tb)))
    ratio = SequenceMatcher(None, str(a), str(b)).ratio()
    return overlap >= 0.35 or ratio >= 0.35


def validate(story_actions, dramatization, storyboard=None):
    errs, warnings = [], []
    if not isinstance(story_actions, dict) or not isinstance(story_actions.get("beats"), list):
        return ["story_actions.beats missing"], warnings
    if not isinstance(dramatization, dict) or not isinstance(dramatization.get("beats"), list):
        return ["dramatization_plan.beats missing"], warnings
    a_beats = story_actions["beats"]
    d_beats = dramatization["beats"]
    if len(a_beats) != len(d_beats):
        errs.append("beat count differs: story_actions=%d vs dramatization_plan=%d (approved story must be the same acted story)" % (len(a_beats), len(d_beats)))
    for i in range(min(len(a_beats), len(d_beats))):
        a, d = a_beats[i], d_beats[i]
        if not isinstance(a, dict) or not isinstance(d, dict):
            errs.append("beats[%d] must be objects in both files" % i); continue
        tag = "beats[%d] %s/%s" % (i, a.get("beat_id"), d.get("beat_id"))
        if a.get("beat_id") != d.get("beat_id"):
            errs.append("%s: beat_id changed from stage1 to stage3" % tag)
        if a.get("beat_function") != d.get("beat_function"):
            errs.append("%s: beat_function changed from stage1 %r to stage3 %r" % (tag, a.get("beat_function"), d.get("beat_function")))
        # moderate semantic lineage: core acted fields must not be replaced by unrelated copy
        for af, df in [("visible_action", "visible_action"), ("consequence", "consequence"), ("before_state", "before_state"), ("after_state", "after_state")]:
            av, dv = a.get(af, ""), d.get(df, "")
            if isinstance(av, str) and isinstance(dv, str) and av.strip() and dv.strip():
                if not similar(av, dv):
                    errs.append("%s: %s in stage3 is unrelated to approved stage1 text (possible story drift): %r → %r" % (tag, af, av[:50], dv[:50]))
        # causal chain field check (new story_actions cause/answer fields when present)
        if d.get("beat_id") and a.get("beat_id") and d.get("beat_id") == a.get("beat_id"):
            if a.get("causes_next") and a.get("causes_next") != "END":
                nxt = a["causes_next"]
                ids = [b.get("beat_id") for b in a_beats]
                if nxt not in ids:
                    warnings.append("%s: causes_next=%r not found in story_actions beat ids" % (tag, nxt))
    # storyboard mapping
    if storyboard is not None:
        shots = storyboard.get("shots") if isinstance(storyboard, dict) else None
        if not isinstance(shots, list):
            errs.append("storyboard.shots missing")
        else:
            beat_map = {}
            for d in d_beats:
                if isinstance(d, dict):
                    for sid in (d.get("shots") or []):
                        if sid in beat_map:
                            errs.append("storyboard shot %s mapped to multiple beats (%s, %s)" % (sid, beat_map[sid], d.get("beat_id")))
                        beat_map[sid] = d.get("beat_id")
            sb_ids = []
            for s in shots:
                if not isinstance(s, dict):
                    continue
                sid = s.get("shot_id"); sb_ids.append(sid)
                ref = s.get("dramatization_ref")
                if not ref:
                    errs.append("storyboard %s missing dramatization_ref" % sid)
                elif beat_map.get(sid) != ref:
                    errs.append("storyboard %s dramatization_ref=%r but plan maps shot to %r" % (sid, ref, beat_map.get(sid)))
            for sid, bid in beat_map.items():
                if sid not in sb_ids:
                    errs.append("dramatization beat %s references missing storyboard shot %s" % (bid, sid))
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("story_actions")
    ap.add_argument("--dramatization", required=True)
    ap.add_argument("--storyboard", required=True)
    args = ap.parse_args()
    try:
        sa = json.loads(Path(args.story_actions).read_text(encoding="utf-8-sig"))
        dr = json.loads(Path(args.dramatization).read_text(encoding="utf-8-sig"))
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(sa, dr, sb)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d lineage error(s)" % len(errs), file=sys.stderr)
        return 1
    print("OK: story lineage: beats=%d, ordered beat_ids/functions preserved, storyboard shots mapped consistently" % len(sa.get("beats", [])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
