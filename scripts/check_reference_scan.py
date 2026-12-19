#!/usr/bin/env python3
"""Validate stage-0 / stage-4 full open-source reference scans.

Stage 0: 00_brief/reference_scan_stage0.json
  - must have scanned_total == 340, all 16 categories with expected counts;
  - reference_hits >= 3 (only reference; adoption is NOT required);
  - per_scheme_refs non-empty, each with >=1 reference_id and a decision;
  - director_decision non-empty (adopt / optimize / self-create after reference).

Stage 4: 04_assets/selection/scan_coverage.json
  - scanned_total/expected_total == 340 and scanned_by_category exact counts;
  - coverage_note non-empty (full 340 scan, not top-star-only).

Usage:
    python scripts/check_reference_scan.py templates/reference_scan_stage0.example.json
    python scripts/check_reference_scan.py templates/selection/scan_coverage.example.json
"""
import argparse
import json
import sys
from pathlib import Path

EXPECTED = {
    "P00": 46, "P01": 13, "P02": 60, "P03": 14, "P04": 11, "P05": 13,
    "P06": 18, "P07": 7, "P08": 17, "P09": 8, "P10": 22, "P11": 34,
    "P12": 20, "P13": 13, "P14": 20, "P15": 24,
}


def nonempty(v, n=1):
    return isinstance(v, str) and len(v.strip()) >= n


def load_archive_ids():
    """Return {VK-id: project} from the bundled 340-repo archive, or {} if unavailable."""
    here = Path(__file__).resolve().parent.parent
    ap = here / "references" / "archive" / "projects.json"
    if not ap.exists():
        ap = here / "开源项目归档" / "projects.json"
    if not ap.exists():
        return {}
    try:
        arr = json.loads(ap.read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    if isinstance(arr, dict):
        arr = arr.get("projects", [])
    if not isinstance(arr, list):
        return {}
    return {x.get("id"): x for x in arr if isinstance(x, dict) and x.get("id")}


def check_hits(hits, errs, archive, minimum=3, tag="reference_hits"):
    if not isinstance(hits, list) or len(hits) < minimum:
        errs.append("%s must list at least %d referenced open-source assets (reference only; adoption not required)" % (tag, minimum))
        return set()
    seen, out = set(), set()
    for i, h in enumerate(hits):
        if not isinstance(h, dict):
            errs.append("%s[%d] must be an object" % (tag, i)); continue
        hid = h.get("id")
        if not nonempty(hid) or hid in seen:
            errs.append("%s[%d].id required and unique" % (tag, i))
        seen.add(hid); out.add(hid)
        for k in ("name", "reference_type", "used_for"):
            if not nonempty(h.get(k)):
                errs.append("%s[%d].%s required" % (tag, i, k))
        if archive and hid not in archive:
            errs.append("%s[%d].id %r does not exist in the 340-repo archive" % (tag, i, hid))
        if archive and hid in archive:
            expected_names = {archive[hid].get("full_name"), archive[hid].get("label"), archive[hid].get("source_full_name")}
            if h.get("name") not in expected_names:
                errs.append("%s[%d].name %r does not match archive %r" % (tag, i, h.get("name"), archive[hid].get("full_name")))
    return out


def check_translations(trans, hit_ids, errs, tag="reference_translations"):
    if not isinstance(trans, list) or len(trans) < 3:
        errs.append("%s must list at least 3 reference→mechanism→shot translations (not just names)" % tag)
        return
    valid_decisions = {"reference_only", "borrow_mechanism", "adapt", "reject"}
    for i, x in enumerate(trans):
        if not isinstance(x, dict):
            errs.append("%s[%d] must be an object" % (tag, i)); continue
        for k, n in [("ref_id", 1), ("mechanism", 4), ("translation", 6), ("decision", 2)]:
            if not nonempty(x.get(k), n):
                errs.append("%s[%d].%s required" % (tag, i, k))
        if hit_ids and x.get("ref_id") not in hit_ids:
            errs.append("%s[%d].ref_id %r not in reference_hits" % (tag, i, x.get("ref_id")))
        if x.get("decision") not in valid_decisions:
            errs.append("%s[%d].decision must be one of %s" % (tag, i, sorted(valid_decisions)))
        shots = x.get("applied_to_shots")
        if not isinstance(shots, list) or not shots:
            errs.append("%s[%d].applied_to_shots must be a non-empty list (planned or actual shot ids)" % (tag, i))


def validate(data):
    errs = []
    if not isinstance(data, dict):
        return ["reference scan must be a JSON object"]
    stage = data.get("stage") or ("stage0" if "per_scheme_refs" in data else "stage4")
    if data.get("scanned_total") != 340:
        errs.append("scanned_total must be 340 (full reference catalog; got %r)" % data.get("scanned_total"))
    if stage == "stage4" and data.get("expected_total") != 340:
        errs.append("expected_total must be 340 for stage4 scan_coverage")
    counts = data.get("scanned_by_category")
    if not isinstance(counts, dict):
        errs.append("scanned_by_category must be an object with all 16 categories")
    else:
        for cat, n in EXPECTED.items():
            if counts.get(cat) != n:
                errs.append("scanned_by_category.%s must be %d (got %r)" % (cat, n, counts.get(cat)))
        extra = set(counts) - set(EXPECTED)
        if extra:
            errs.append("unexpected categories in scanned_by_category: %s" % sorted(extra))
    if not nonempty(data.get("source_data"), 4):
        errs.append("source_data must name the 340-repo archive used")
    archive = load_archive_ids()
    if stage == "stage0":
        hits = data.get("reference_hits")
        hit_ids = check_hits(hits, errs, archive, 3, "reference_hits")
        prs = data.get("per_scheme_refs")
        if not isinstance(prs, list) or not prs:
            errs.append("per_scheme_refs must be a non-empty array (each scheme must record its references and decision)")
        else:
            for i, p in enumerate(prs):
                if not isinstance(p, dict):
                    errs.append("per_scheme_refs[%d] must be an object" % i); continue
                if not nonempty(p.get("scheme")):
                    errs.append("per_scheme_refs[%d].scheme required" % i)
                ids = p.get("reference_ids")
                if not isinstance(ids, list) or not ids:
                    errs.append("per_scheme_refs[%d].reference_ids must be a non-empty array (reference after full scan)" % i)
                else:
                    for rid in ids:
                        if hit_ids and rid not in hit_ids:
                            errs.append("per_scheme_refs[%d].reference_ids has %r not present in reference_hits" % (i, rid))
                if not nonempty(p.get("decision")):
                    errs.append("per_scheme_refs[%d].decision required (e.g. adopt / optimize / self_create / reference_only)" % i)
        check_translations(data.get("reference_translations"), hit_ids, errs, "reference_translations")
        if not nonempty(data.get("director_decision"), 4):
            errs.append("director_decision required: final decision after full reference (adopt / optimize / self-create, etc.)")
        if not nonempty(data.get("scan_method"), 4):
            errs.append("scan_method required (must state full 340 scan, not top-star-only)")
    else:
        if not nonempty(data.get("coverage_note"), 4):
            errs.append("coverage_note required (full 340 scan; not top-star-only)")
        hits = data.get("reference_hits")
        hit_ids = check_hits(hits, errs, archive, 3, "reference_hits")
        check_translations(data.get("reference_translations"), hit_ids, errs, "reference_translations")
        if not nonempty(data.get("director_decision_file"), 4):
            errs.append("director_decision_file required (e.g. 04_assets/selection/director_decision.md)")
        if not nonempty(data.get("reference_basis"), 6):
            errs.append("reference_basis required (how the full reference informed adopt/optimize/self-create decisions)")
    return errs


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    args = ap.parse_args()
    try:
        data = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs = validate(data)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    stage = data.get("stage") or ("stage0" if "per_scheme_refs" in data else "stage4")
    print("OK: %s reference scan full 340; %s" % (stage, "reference_hits=%d" % len(data.get("reference_hits", [])) if stage == "stage0" else "coverage_note/reference_hits/director_decision_file present"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
