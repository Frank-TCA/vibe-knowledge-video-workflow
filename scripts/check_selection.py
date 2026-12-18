#!/usr/bin/env python3
"""Validate a stage-4 selection scoring JSON (video-feel six dimensions).

Rules checked:
- dimension_max must be {video_feel_gain:30, shot_rhythm_fit:20,
  style_motif_fit:15, controllability:15, memorability:10, cost_performance:10}
- each eligible candidate's dimension scores are within range and its total matches
- primary_id exists; primary candidate is eligible; no ineligible candidate is primary
- primary_id is (one of) the highest-total eligible candidate(s)
- backup_ids, if present, must reference eligible candidates

Usage:
    python scripts/check_selection.py templates/selection/scoring.example.json
"""
import argparse
import json
import sys

DIM_MAX = {
    "video_feel_gain": 30,
    "shot_rhythm_fit": 20,
    "style_motif_fit": 15,
    "controllability": 15,
    "memorability": 10,
    "cost_performance": 10,
}


def validate(data):
    errs = []
    warnings = []
    if not isinstance(data, dict):
        return ["Top-level JSON must be an object."], warnings

    if data.get("dimension_max") != DIM_MAX:
        errs.append("dimension_max must equal %s" % json.dumps(DIM_MAX, ensure_ascii=False))
    if data.get("scoring_scale") != 100:
        errs.append("scoring_scale must be 100")

    cands = data.get("candidates")
    if not isinstance(cands, list) or not cands:
        errs.append("candidates must be a non-empty array")
        return errs, warnings

    by_id = {}
    totals = {}
    eligible = set()
    for i, c in enumerate(cands):
        cid = c.get("candidate_id") if isinstance(c, dict) else None
        if not isinstance(cid, str) or not cid:
            errs.append("candidates[%d] missing candidate_id" % i)
            continue
        if cid in by_id:
            errs.append("duplicate candidate_id: " + cid)
        by_id[cid] = c
        scores = c.get("scores")
        if not isinstance(scores, dict):
            errs.append(cid + ": scores must be an object")
            continue
        for k, mx in DIM_MAX.items():
            v = scores.get(k)
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                errs.append("%s: scores.%s must be a number" % (cid, k))
            elif v < 0 or v > mx:
                errs.append("%s: scores.%s=%.1f out of range 0..%d" % (cid, k, v, mx))
        computed = sum(scores.get(k, 0) for k in DIM_MAX)
        declared = c.get("total")
        if not isinstance(declared, (int, float)) or isinstance(declared, bool):
            errs.append(cid + ": total must be a number")
        elif abs(declared - computed) > 0.02:
            errs.append("%s: total %.2f != sum(scores) %.2f" % (cid, declared, computed))
        totals[cid] = computed
        if c.get("eligible") is True:
            eligible.add(cid)
        elif c.get("eligible") is not False:
            errs.append(cid + ": eligible must be boolean")
        if not isinstance(c.get("rationale"), str) or len(c.get("rationale", "").strip()) < 5:
            errs.append(cid + ": rationale is required (evidence/reason, not just numbers)")
        if c.get("eligible") is False and c.get("primary") is True:
            errs.append(cid + ": ineligible candidate cannot be marked primary=true")

    pid = data.get("primary_id")
    if pid not in by_id:
        errs.append("primary_id not found in candidates: %r" % pid)
    else:
        candidates_marked = [cid for cid, c in by_id.items() if c.get("primary") is True]
        if candidates_marked and pid not in candidates_marked:
            errs.append("primary_id must be marked primary=true (%s)" % candidates_marked)
        if len(candidates_marked) > 1:
            warnings.append("multiple candidates marked primary=true; only primary_id is used")
        if pid not in eligible:
            errs.append("primary_id %s is not eligible (license/payment gate)." % pid)
        elif eligible:
            best = max(totals[c] for c in eligible)
            if totals[pid] + 0.02 < best:
                best_ids = [c for c in eligible if abs(totals[c] - best) <= 0.02]
                errs.append(
                    "primary_id %s (%.1f) is not the highest eligible total %.1f (%s)"
                    % (pid, totals[pid], best, ", ".join(best_ids))
                )
    for bid in data.get("backup_ids", []) or []:
        if bid not in by_id:
            errs.append("backup id not found: %s" % bid)
        elif bid not in eligible:
            warnings.append("backup %s is not eligible; prefer an eligible backup for automatic fallback." % bid)
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="path to stage-4 scoring.json")
    args = ap.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig") as f:
            data = json.load(f)
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(data)
    for w in warnings:
        print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    print("OK: need=%s primary=%s candidates=%d eligible=%d" % (
        data.get("need_id"), data.get("primary_id"), len(data.get("candidates", [])),
        sum(1 for c in data.get("candidates", []) if c.get("eligible") is True)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
