#!/usr/bin/env python3
"""Validate 01_rewrite/story_actions.json — story is writable as visible action BEFORE stage 3.

This is the stage-0/1 structural gate added in v2.0.0:
every narrative beat must already have actor/desire/obstacle/visible_action/
reaction/consequence/state_before→state_after/proof and a screen text role.
It prevents "story strong on paper, but impossible to act on screen".

Usage:
    python scripts/check_story_actions.py templates/story_actions.example.json
    python scripts/check_story_actions.py project/01_rewrite/story_actions.json
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

REQUIRED_FUNCTIONS = ["hook", "setup", "turn", "escalate", "evidence", "payoff", "callback"]
ALLOWED_TYPES = {"physical_action", "object_transformation", "character_action", "spatial_journey", "experiment_demo", "data_physicalization", "metaphor_metamorphosis", "typography_only"}
TEXT_ROLES = {"keyword", "number", "quote", "subtitle", "label", "cta"}
BANNED_ACTIONS = {"展示", "说明", "介绍", "呈现", "放大", "滑入", "淡入", "讲解", "演示", "文字出现", "标题出现", "概念呈现"}
BANNED_PREFIXES = ("展示", "说明", "介绍", "讲解", "演示", "用字幕", "标题出现", "文字出现")


def nonempty(v, n=1):
    return isinstance(v, str) and len(v.strip()) >= n


def validate(doc):
    errs, warnings = [], []
    if not isinstance(doc, dict):
        return ["story_actions must be a JSON object"], warnings
    for k, n in [("story_premise", 8), ("protagonist", 2), ("audience_promise", 6)]:
        if not nonempty(doc.get(k), n):
            errs.append("story_actions.%s required and meaningful (>= %d chars)" % (k, n))
    ms = doc.get("memory_symbol")
    if not isinstance(ms, dict):
        errs.append("story_actions.memory_symbol must be an object")
    else:
        for k in ("name", "initial", "transmutation", "return_state"):
            if not nonempty(ms.get(k), 2):
                errs.append("memory_symbol.%s required (initial → transmutation → return state)" % k)
    beats = doc.get("beats")
    if not isinstance(beats, list) or not beats:
        return errs + ["story_actions.beats must be a non-empty array"], warnings
    if len(beats) < 7:
        errs.append("story_actions.beats must contain at least 7 beats (seven-beat arc); got %d" % len(beats))
    funcs, types = [], []
    seen_ids = set()
    for i, b in enumerate(beats):
        tag = "beats[%d]" % i
        if not isinstance(b, dict):
            errs.append(tag + " must be an object"); continue
        bid = b.get("beat_id")
        tag = "beat %s" % bid if bid else tag
        if not nonempty(bid):
            errs.append(tag + ": beat_id required")
        elif bid in seen_ids:
            errs.append("duplicate beat_id: " + bid)
        seen_ids.add(bid)
        for k, n in [("beat_function", 2), ("actor", 1), ("desire", 1), ("obstacle", 1), ("visible_action", 6), ("reaction", 2), ("consequence", 2), ("before_state", 1), ("after_state", 1), ("proof", 3)]:
            if not nonempty(b.get(k), n):
                errs.append("%s: missing/short field %s (must be visible, not a slogan)" % (tag, k))
        fn = b.get("beat_function")
        if fn not in REQUIRED_FUNCTIONS:
            errs.append("%s: beat_function %r not in %s" % (tag, fn, REQUIRED_FUNCTIONS))
        else:
            funcs.append(fn)
        bt = b.get("visual_type")
        if bt not in ALLOWED_TYPES:
            errs.append("%s: visual_type %r invalid" % (tag, bt))
        else:
            types.append(bt)
        if b.get("screen_text_role") not in TEXT_ROLES:
            errs.append("%s: screen_text_role %r invalid" % (tag, b.get("screen_text_role")))
        va = b.get("visible_action", "")
        if isinstance(va, str) and (va.strip() in BANNED_ACTIONS or any(va.strip().startswith(x) for x in BANNED_PREFIXES)):
            errs.append("%s: visible_action must be a visible action/transformation, not generic 展示/说明/讲解: %r" % (tag, va))
        if nonempty(b.get("before_state")) and nonempty(b.get("after_state")) and b["before_state"].strip() == b["after_state"].strip():
            errs.append("%s: before_state and after_state must differ (X→Y)" % tag)
        proof = b.get("proof", "")
        if isinstance(proof, str) and proof.strip() in ("字幕", "旁白", "文字说明", "标题", "口播", "关键词", "图表说明"):
            errs.append("%s: proof must be visible evidence, not only 字幕/旁白/文字说明" % tag)
    missing = [f for f in REQUIRED_FUNCTIONS if f not in funcs]
    if missing:
        errs.append("seven-beat arc missing beat_function(s): " + ", ".join(missing))
    dram = sum(1 for t in types if t != "typography_only")
    ratio = dram / len(types) if types else 0
    if ratio < 0.70 - 1e-9:
        errs.append("non-typography visible beats ratio %.2f < 0.70" % ratio)
    if len(types) >= 2 and all(t == "typography_only" for t in types[:3]):
        errs.append("first 3 beats cannot all be typography_only")
    for i in range(len(types) - 1):
        if types[i] == "typography_only" and types[i + 1] == "typography_only":
            errs.append("two consecutive typography_only beats at beats[%d..%d]" % (i, i + 1))
    # Director decision must record that full reference scan happened and how it was used.
    dd = doc.get("director_decision")
    if not isinstance(dd, dict):
        errs.append("director_decision object required (reference_scan_file/decision/basis/adopted_or_rejected)")
    else:
        if not nonempty(dd.get("reference_scan_file"), 4):
            errs.append("director_decision.reference_scan_file required (e.g. 00_brief/reference_scan_stage0.json)")
        if not nonempty(dd.get("decision"), 3):
            errs.append("director_decision.decision required (adopt / optimize / self_create / reference_only etc.)")
        if not nonempty(dd.get("basis"), 8):
            errs.append("director_decision.basis required (why reference was adopted/optimized/rejected/self-created)")
        arr = dd.get("adopted_or_rejected")
        if not isinstance(arr, list) or not arr:
            errs.append("director_decision.adopted_or_rejected must list at least one referenced asset decision")
        else:
            for j, x in enumerate(arr):
                if not isinstance(x, dict) or not nonempty(x.get("ref")) or not nonempty(x.get("decision")) or not nonempty(x.get("why")):
                    errs.append("director_decision.adopted_or_rejected[%d] requires ref/decision/why" % j)
    flags = doc.get("story_quality_flags")
    if not isinstance(flags, dict):
        errs.append("story_quality_flags required")
    else:
        for k in ("story_acted_not_told", "every_beat_has_visible_action", "every_beat_has_state_change", "every_beat_has_visible_proof", "every_beat_has_consequence", "has_story_question_and_answer", "has_memory_symbol_three_states"):
            if flags.get(k) is not True:
                errs.append("story_quality_flags.%s must be true (structural stage-0/1 self-check)" % k)
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    args = ap.parse_args()
    try:
        doc = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(doc)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    beats = doc.get("beats", [])
    print("OK: story_actions beats=%d, seven functions present, visible-beat ratio=%.2f, director_decision recorded" % (len(beats), sum(1 for b in beats if b.get("visual_type") != "typography_only") / len(beats)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
