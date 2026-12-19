#!/usr/bin/env python3
"""Runtime gate for actual video projects (v2.0.0) — one command per milestone.

Why: docs/validators exist but video sessions can forget them or use custom scripts.
Run this before each gate/receipt:

    python scripts/check_project_bundle.py <project_dir> --stage 3   # before gate 3 (storyboard lock)
    python scripts/check_project_bundle.py <project_dir> --stage 4   # after stage-4 full reference + director decision
    python scripts/check_project_bundle.py <project_dir> --stage 6   # before gate 4 (sample A/B + sample anti-PPT audit)
    python scripts/check_project_bundle.py <project_dir> --stage 9   # before gate 5 (full film anti-PPT audit)

It runs the relevant validators on the ACTUAL project files, checks hashes/evidence,
storyboard.md ↔ storyboard.json shot coverage, and reference/director-decision artifacts.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def run(args, errs, label):
    r = subprocess.run([sys.executable] + [str(a) for a in args], capture_output=True, text=True)
    if r.returncode != 0:
        msg = (r.stderr or r.stdout or "").strip().splitlines()
        errs.append("%s FAILED (rc=%d): %s" % (label, r.returncode, " | ".join(msg[-4:])))
        return False
    return True


def need(project, rel, errs, nonempty=False):
    p = Path(project) / rel
    if not p.is_file():
        errs.append("missing required artifact: %s" % rel)
        return p
    if nonempty and p.stat().st_size < 30:
        errs.append("artifact is empty/too small: %s" % rel)
    return p


def check_md_matches_json(project, errs):
    sb_p = Path(project) / "02_story" / "storyboard.json"
    md_p = Path(project) / "02_story" / "storyboard.md"
    if not sb_p.is_file() or not md_p.is_file():
        return
    try:
        sb = json.loads(sb_p.read_text(encoding="utf-8-sig"))
        md = md_p.read_text(encoding="utf-8-sig")
    except Exception as exc:
        errs.append("cannot read storyboard json/md for consistency: %s" % exc); return
    shots = sb.get("shots") if isinstance(sb, dict) else None
    if not isinstance(shots, list) or not shots:
        errs.append("storyboard.json has no shots"); return
    missing = [str(s.get("shot_id")) for s in shots if isinstance(s, dict) and str(s.get("shot_id")) not in md]
    if missing:
        errs.append("storyboard.md is missing shots present in storyboard.json: %s (stale md?)" % ", ".join(missing[:12]))
    for sec in ("镜头", "连续性"):
        if sec not in md:
            errs.append("storyboard.md missing readable section keyword: %s" % sec)


def check_run_state(project, errs):
    p = Path(project) / "00_brief" / "run_state.json"
    if not p.is_file():
        errs.append("missing 00_brief/run_state.json (v2.2.0: after brief confirmation must set auto_continue=true)")
        return
    try:
        d = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        errs.append("cannot read 00_brief/run_state.json: %s" % exc); return
    if d.get("brief_confirmed") is not True:
        errs.append("run_state.brief_confirmed must be true before stage 3+")
    if d.get("auto_continue") is not True:
        errs.append("run_state.auto_continue must be true (stage 2 brief confirmed -> stage 3..10 must run continuously without user confirmation)")
    if not isinstance(d.get("target_stage"), (str, int)) or str(d.get("target_stage")) not in ("10", "11"):
        errs.append("run_state.target_stage must be 10 (or 11 when post-publish data is available)")
    if d.get("stop_only_on") is not None and not isinstance(d.get("stop_only_on"), list):
        errs.append("run_state.stop_only_on must be a list")


def stage3(project, errs):
    check_run_state(project, errs)
    sb = Path(project) / "02_story" / "storyboard.json"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    need(project, "01_rewrite/story_actions.json", errs)
    need(project, "00_brief/reference_scan_stage0.json", errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/storyboard.md", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "02_story/continuity_matrix.json", errs)
    need(project, "02_story/toolchain_preflight.json", errs)
    sa = Path(project) / "01_rewrite" / "story_actions.json"
    rs = Path(project) / "00_brief" / "reference_scan_stage0.json"
    pf = Path(project) / "02_story" / "toolchain_preflight.json"
    if sa.is_file(): run([SCRIPTS / "check_story_actions.py", sa], errs, "check_story_actions")
    if rs.is_file(): run([SCRIPTS / "check_reference_scan.py", rs], errs, "check_reference_scan(stage0)")
    if sb.is_file(): run([SCRIPTS / "check_storyboard.py", sb, "--beatgrid", Path(project) / "02_story" / "beatgrid.json"] if (Path(project) / "02_story" / "beatgrid.json").is_file() else [SCRIPTS / "check_storyboard.py", sb], errs, "check_storyboard")
    if sb.is_file() and dram.is_file(): run([SCRIPTS / "check_dramatization.py", dram, "--storyboard", sb], errs, "check_dramatization")
    md = Path(project) / "02_story" / "storyboard.md"
    if md.is_file(): run([SCRIPTS / "check_storyboard_md.py", md], errs, "check_storyboard_md")
    if pf.is_file() and sb.is_file(): run([SCRIPTS / "check_toolchain_preflight.py", pf, "--storyboard", sb], errs, "check_toolchain_preflight")
    check_md_matches_json(project, errs)
    if not errs:
        # gate3 mode warning: provisional means stage4 proof is mandatory before gate4
        try:
            d = json.loads(pf.read_text(encoding="utf-8-sig"))
            if d.get("gate3_mode") == "provisional":
                print("NOTE: gate3_mode=provisional — stage 4 proof must pass before gate 4; any route downgrade must return to gate 3.")
        except Exception:
            pass


def stage4(project, errs):
    check_run_state(project, errs)
    need(project, "04_assets/selection/scan_coverage.json", errs)
    dd = need(project, "04_assets/selection/director_decision.md", errs, nonempty=True)
    sc = Path(project) / "04_assets" / "selection" / "scan_coverage.json"
    if sc.is_file(): run([SCRIPTS / "check_reference_scan.py", sc], errs, "check_reference_scan(stage4)")
    if dd.is_file():
        txt = dd.read_text(encoding="utf-8-sig")
        if "scan_coverage" not in txt and "reference" not in txt.lower() and "参考" not in txt:
            errs.append("director_decision.md must state its reference basis (scan_coverage/reference_hits) and final adopt/optimize/self-create decision")
        for key in ("采用", "优化", "自研", "adopt", "optimize", "self"):
            if key in txt.lower() if key.isascii() else key in txt:
                break
        else:
            errs.append("director_decision.md must record a final decision (adopt / optimize / self-create / reference-only etc.)")


def stage6(project, errs):
    check_run_state(project, errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "07_qa/sample_anti_ppt_audit.json", errs)
    need(project, "07_qa/sample_render_trace.json", errs)
    sb = Path(project) / "02_story" / "storyboard.json"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    audit = Path(project) / "07_qa" / "sample_anti_ppt_audit.json"
    trace = Path(project) / "07_qa" / "sample_render_trace.json"
    if audit.is_file() and trace.is_file() and sb.is_file() and dram.is_file():
        run([SCRIPTS / "check_anti_ppt.py", audit, "--trace", trace, "--storyboard", sb, "--dramatization", dram, "--project-root", project], errs, "check_anti_ppt(sample)")
    if not errs:
        try:
            a = json.loads(audit.read_text(encoding="utf-8-sig"))
            if a.get("scope") != "sample":
                errs.append("sample audit must have scope='sample'")
        except Exception:
            pass


def stage9(project, errs):
    check_run_state(project, errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/storyboard.md", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "07_qa/render_trace.json", errs)
    need(project, "07_qa/anti_ppt_audit.json", errs)
    need(project, "07_qa/scene_cuts.json", errs)
    need(project, "07_qa/video_feel_report.json", errs)
    sb = Path(project) / "02_story" / "storyboard.json"
    md = Path(project) / "02_story" / "storyboard.md"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    audit = Path(project) / "07_qa" / "anti_ppt_audit.json"
    trace = Path(project) / "07_qa" / "render_trace.json"
    vf = Path(project) / "07_qa" / "video_feel_report.json"
    if audit.is_file() and trace.is_file() and sb.is_file() and dram.is_file():
        args = [SCRIPTS / "check_anti_ppt.py", audit, "--trace", trace, "--storyboard", sb, "--dramatization", dram, "--project-root", project]
        if vf.is_file(): args += ["--video-feel", vf]
        run(args, errs, "check_anti_ppt(full)")
    if md.is_file(): run([SCRIPTS / "check_storyboard_md.py", md], errs, "check_storyboard_md")
    check_md_matches_json(project, errs)
    if audit.is_file():
        try:
            a = json.loads(audit.read_text(encoding="utf-8-sig"))
            if a.get("scope") != "full":
                errs.append("final audit must have scope='full'")
        except Exception:
            pass


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project", help="video project directory")
    ap.add_argument("--stage", required=True, choices=["3", "4", "6", "9"])
    args = ap.parse_args()
    project = Path(args.project).resolve()
    if not project.is_dir():
        print("ERROR: project directory not found: %s" % project, file=sys.stderr)
        return 2
    errs = []
    if args.stage == "3": stage3(project, errs)
    elif args.stage == "4": stage4(project, errs)
    elif args.stage == "6": stage6(project, errs)
    else: stage9(project, errs)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED stage %s bundle check: %d error(s)" % (args.stage, len(errs)), file=sys.stderr)
        return 1
    print("OK: stage %s project bundle check passed: %s" % (args.stage, project))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
