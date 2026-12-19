#!/usr/bin/env python3
"""Validate 02_story/dramatization_plan.json — make the story happen on screen.

A dramatization plan turns each narrative beat into an actor + desire + obstacle +
visible action + reaction + consequence + before→after state + visible proof.
Typographic-only beats are allowed but capped; every shot must reference a beat
via storyboard.shot.dramatization_ref.

Usage:
    python scripts/check_dramatization.py templates/dramatization_plan.example.json --storyboard templates/storyboard.example.json
    python scripts/check_dramatization.py project/02_story/dramatization_plan.json --storyboard project/02_story/storyboard.json
"""
import argparse
import json
import sys
from collections import Counter

BEAT_FUNCTIONS = {"hook", "setup", "escalate", "evidence", "turn", "payoff", "breathe", "callback"}
TEXT_ROLES = {"keyword", "number", "quote", "subtitle", "label", "cta"}
DRAM_TYPES = {"physical_action", "object_transformation", "character_action", "spatial_journey", "experiment_demo", "data_physicalization", "metaphor_metamorphosis", "typography_only"}
BANNED_ACTIONS = {"展示", "说明", "介绍", "呈现", "展示信息", "放大", "滑入", "淡入", "出现文字", "介绍概念", "讲解", "演示", "说出", "提到", "标题出现", "文字出现", "信息展示", "概念呈现"}
BANNED_PREFIXES = ("展示", "说明", "介绍", "讲解", "演示", "标题出现", "文字出现", "画面出现文字", "用字幕")


def nonempty(v, n=1):
    return isinstance(v, str) and len(v.strip()) >= n


def validate(plan, storyboard=None):
    errs, warnings = [], []
    if not isinstance(plan, dict):
        return ["dramatization_plan must be a JSON object"], warnings
    for k, n in [("story_premise", 8), ("protagonist", 2), ("stakes", 4)]:
        if not nonempty(plan.get(k), n):
            errs.append("missing/short field: " + k)
    if plan.get("rule") != "show_dont_tell":
        errs.append("rule must be 'show_dont_tell'")
    beats = plan.get("beats")
    if not isinstance(beats, list) or not beats:
        return errs + ["beats must be a non-empty array"], warnings
    beat_by_id, all_shots = {}, []
    types = []
    for i, b in enumerate(beats):
        tag = "beats[%d]" % i
        if not isinstance(b, dict):
            errs.append(tag + " must be an object")
            continue
        bid = b.get("beat_id")
        tag = "beat %s" % bid
        if not nonempty(bid):
            errs.append(tag + ": beat_id required")
        elif bid in beat_by_id:
            errs.append("duplicate beat_id: " + bid)
        beat_by_id[bid] = b
        for k, n in [("story_question", 3), ("actor", 1), ("desire", 1), ("obstacle", 1), ("visible_action", 4), ("reaction", 2), ("consequence", 2), ("before_state", 1), ("after_state", 1), ("proof", 3), ("motif_transition", 2)]:
            if not nonempty(b.get(k), n):
                errs.append("%s: missing/short field %s" % (tag, k))
        if b.get("beat_function") not in BEAT_FUNCTIONS:
            errs.append("%s: invalid beat_function %r" % (tag, b.get("beat_function")))
        if b.get("on_screen_text_role") not in TEXT_ROLES:
            errs.append("%s: invalid on_screen_text_role %r" % (tag, b.get("on_screen_text_role")))
        dt = b.get("dramatization_type")
        if dt not in DRAM_TYPES:
            errs.append("%s: invalid dramatization_type %r" % (tag, dt))
        types.append(dt)
        va = b.get("visible_action", "")
        if isinstance(va, str):
            if va.strip() in BANNED_ACTIONS or any(va.strip().startswith(x) for x in BANNED_PREFIXES):
                errs.append("%s: visible_action must be a visible action/transformation, not generic 展示/说明/放大: %r" % (tag, va))
        if nonempty(b.get("before_state")) and nonempty(b.get("after_state")) and b["before_state"].strip() == b["after_state"].strip():
            errs.append("%s: before_state and after_state must differ" % tag)
        proof = b.get("proof", "")
        if isinstance(proof, str) and proof.strip() in ("字幕", "旁白", "文字说明", "标题", "口播", "关键词", "图表说明"):
            errs.append("%s: proof must be a visible image/action, not only 字幕/旁白" % tag)
        shots = b.get("shots")
        if not isinstance(shots, list) or not shots or any(not nonempty(x) for x in shots):
            errs.append("%s: shots must be a non-empty array of shot ids" % tag)
        else:
            all_shots.extend(shots)
    dup = [sid for sid, n in Counter(all_shots).items() if n > 1]
    if dup:
        errs.append("shots mapped to more than one beat: " + ", ".join(dup))
    dramatized = sum(1 for t in types if t and t != "typography_only")
    ratio = dramatized / len(types) if types else 0
    if ratio < 0.70 - 1e-9:
        errs.append("dramatized beat ratio %.2f < 0.70 (non-typography_only beats / all beats)" % ratio)
    for i in range(len(types) - 1):
        if types[i] == "typography_only" and types[i + 1] == "typography_only":
            errs.append("two consecutive typography_only beats at beats[%d..%d]; turn one into a visible event" % (i, i + 1))
    if types and all(t == "typography_only" for t in types[:3]):
        errs.append("first 3 beats must be dramatized (cannot all be typography_only)")

    scenes = plan.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        errs.append("scenes must be a non-empty array (3–5 shot micro-scenes with micro_arc/question_answered)")
    else:
        seen_beats, seen_scene_shots = set(), set()
        for i, sc in enumerate(scenes):
            tag = "scenes[%d]" % i
            if not isinstance(sc, dict):
                errs.append(tag + " must be an object"); continue
            for k in ("scene_id", "beat_ids", "shots", "micro_arc", "question_answered"):
                if k not in sc:
                    errs.append("%s: missing %s" % (tag, k))
            for k, n in (("micro_arc", 6), ("question_answered", 3)):
                if not nonempty(sc.get(k), n):
                    errs.append("%s: %s must be a meaningful non-empty string" % (tag, k))
            bids = sc.get("beat_ids") if isinstance(sc.get("beat_ids"), list) else []
            if not bids:
                errs.append("%s: beat_ids must be a non-empty array" % tag)
            for bid in bids:
                if bid not in beat_by_id:
                    errs.append("%s: unknown beat_id %r" % (tag, bid))
                seen_beats.add(bid)
            sc_shots = sc.get("shots") if isinstance(sc.get("shots"), list) else []
            # 3–5 shot micro-scene; the final closing scene may use 2 shots.
            is_last = (i == len(scenes) - 1)
            lo = 2 if is_last else 3
            if len(sc_shots) < lo or len(sc_shots) > 5:
                errs.append("%s: scene has %d shots; requires %s–5 shots (micro-scene%s)" % (tag, len(sc_shots), "2" if is_last else "3", " / closing scene may use 2" if is_last else ""))
            for sid in sc_shots:
                if sid in seen_scene_shots:
                    errs.append("%s: shot %s is assigned to multiple scenes" % (tag, sid))
                seen_scene_shots.add(sid)
                if sid not in all_shots:
                    errs.append("%s: shot %s not mapped to any beat" % (tag, sid))
        missing = set(beat_by_id) - seen_beats
        if missing:
            errs.append("beats not covered by any scene: " + ", ".join(sorted(missing)))
        for sid in all_shots:
            if sid not in seen_scene_shots:
                errs.append("shot %s not covered by any scene" % sid)

    if storyboard is not None:
        shots = storyboard.get("shots") if isinstance(storyboard, dict) else None
        if not isinstance(shots, list):
            errs.append("storyboard.shots missing")
        else:
            sb_ids = [s.get("shot_id") for s in shots if isinstance(s, dict)]
            if sorted(sb_ids) != sorted(all_shots):
                errs.append("storyboard shot ids %r != dramatization_plan shots %r" % (sb_ids, all_shots))
            beat_of_shot = {sid: bid for bid, b in beat_by_id.items() if isinstance(b.get("shots"), list) for sid in b["shots"]}
            for s in shots:
                if not isinstance(s, dict):
                    continue
                sid = s.get("shot_id")
                ref = s.get("dramatization_ref")
                if not nonempty(ref):
                    errs.append("storyboard %s: missing dramatization_ref" % sid)
                elif ref not in beat_by_id:
                    errs.append("storyboard %s: dramatization_ref %r does not exist" % (sid, ref))
                elif beat_of_shot.get(sid) != ref:
                    errs.append("storyboard %s: dramatization_ref %r does not match its beat shots mapping (%r)" % (sid, ref, beat_of_shot.get(sid)))
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", help="path to dramatization_plan.json")
    ap.add_argument("--storyboard", help="optional storyboard.json for shot↔beat consistency")
    args = ap.parse_args()
    try:
        plan = json.loads(open(args.plan, encoding="utf-8-sig").read())
        sb = json.loads(open(args.storyboard, encoding="utf-8-sig").read()) if args.storyboard else None
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(plan, sb)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    beats = plan.get("beats", [])
    ratio = sum(1 for b in beats if b.get("dramatization_type") != "typography_only") / len(beats) if beats else 0
    print("OK: dramatization_plan beats=%d scenes=%d dramatized_beat_ratio=%.2f" % (len(beats), len(plan.get("scenes", [])), ratio))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
