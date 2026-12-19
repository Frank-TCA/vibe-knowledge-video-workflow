#!/usr/bin/env python3
"""Runtime gate for actual video projects (v2.3.0) — one command per milestone.

Run before each gate/receipt or stage transition:

    python scripts/check_project_bundle.py <project_dir> --stage 3   # before gate 3 (storyboard lock)
    python scripts/check_project_bundle.py <project_dir> --stage 4   # after gate-3 confirmation + full reference/toolchain
    python scripts/check_project_bundle.py <project_dir> --stage 6   # before gate 4 (sample A/B + sample anti-PPT audit)
    python scripts/check_project_bundle.py <project_dir> --stage 9   # before gate 5 (full film anti-PPT audit)

v2.3.0 closure:
  * ALL required stage artifacts must exist (not just a core subset);
  * gate ledger 00_brief/gates.json: stage3 needs gates 0-2 confirmed & gate3 pending;
    stage4/6 need gate3 confirmed & gate4 pending; stage9 needs gate4 confirmed & gate5 pending;
    confirmed_by must be the user (never ai/auto); gate3 artifact_hash must match storyboard.json;
  * runs ALL relevant validators, including director_plan/rhythm beatgrid, story lineage,
    animatic manifest (real files), toolchain_plan, Markdown table check, anti-PPT sample/full;
  * stage9 requires measured_metrics.json (frame-based objective proxies) + prints + measured hash;
  * storyboard.md ↔ storyboard.json shot coverage check.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(args, errs, label, required=True):
    r = subprocess.run([sys.executable] + [str(a) for a in args], capture_output=True, text=True)
    if r.returncode != 0:
        msg = (r.stderr or r.stdout or "").strip().splitlines()
        errs.append("%s FAILED (rc=%d): %s" % (label, r.returncode, " | ".join(msg[-5:])))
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


def need_any(project, candidates, errs, label=None):
    for rel in candidates:
        p = Path(project) / rel
        if p.is_file():
            return p
    errs.append("missing required artifact (%s): one of %s" % (label or "any", ", ".join(candidates)))
    return None


def check_run_state(project, errs):
    p = Path(project) / "00_brief" / "run_state.json"
    if not p.is_file():
        errs.append("missing 00_brief/run_state.json (after brief confirmation must set auto_continue=true)"); return
    try:
        d = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        errs.append("cannot read 00_brief/run_state.json: %s" % exc); return
    if d.get("brief_confirmed") is not True:
        errs.append("run_state.brief_confirmed must be true before stage 3+")
    if d.get("auto_continue") is not True:
        errs.append("run_state.auto_continue must be true (continue within/between gates until next user gate/true blocker)")
    if str(d.get("target_stage")) not in ("10", "11"):
        errs.append("run_state.target_stage must be 10 (or 11 when post-publish data is available)")
    if d.get("stop_only_on") is not None and not isinstance(d.get("stop_only_on"), list):
        errs.append("run_state.stop_only_on must be a list")


def load_gates(project, errs):
    p = Path(project) / "00_brief" / "gates.json"
    if not p.is_file():
        errs.append("missing 00_brief/gates.json (v2.3.0 gate ledger: gate0..gate5 confirmation records)")
        return {}
    try:
        d = json.loads(p.read_text(encoding="utf-8-sig"))
        arr = d.get("gates") if isinstance(d, dict) else None
        if not isinstance(arr, list):
            errs.append("gates.json.gates must be an array"); return {}
        return {g.get("gate_id"): g for g in arr if isinstance(g, dict)}
    except Exception as exc:
        errs.append("cannot read 00_brief/gates.json: %s" % exc); return {}


def check_gates(project, errs, need_confirmed, expected_pending):
    gates = load_gates(project, errs)
    if not gates:
        return
    for gid in need_confirmed:
        g = gates.get(gid)
        if not isinstance(g, dict):
            errs.append("gates.json missing %s" % gid); continue
        if g.get("status") != "confirmed":
            errs.append("gate %s status=%r but must be 'confirmed' by user before this stage" % (gid, g.get("status")))
        cb = str(g.get("confirmed_by") or "").strip().lower()
        if not cb or cb in ("ai", "assistant", "agent", "auto", "system", "director") or any(x in cb for x in ("assistant", "auto", "agent")):
            errs.append("gate %s confirmed_by must be the human user (got %r); never mark confirmed without the user's actual reply" % (gid, g.get("confirmed_by")))
        if not g.get("confirmed_at"):
            errs.append("gate %s confirmed_at required" % gid)
    pending = gates.get(expected_pending)
    if isinstance(pending, dict) and pending.get("status") == "confirmed":
        errs.append("gate %s is already confirmed but stage expects it pending; check gate ledger/order" % expected_pending)
    # gate3 confirmation must lock the exact storyboard hash when gate3 is confirmed
    if "gate3" in need_confirmed and isinstance(gates.get("gate3"), dict):
        g3 = gates["gate3"]
        sb = Path(project) / "02_story" / "storyboard.json"
        if sb.is_file():
            ah = str(g3.get("artifact_hash") or "")
            if ah not in (sha256_file(sb), "sha256:" + sha256_file(sb)):
                errs.append("gate3.artifact_hash must match sha256(storyboard.json) of the user-confirmed storyboard (actual sha256=%s)" % sha256_file(sb))
    # run_state.pending_gate (if present) must agree with expected pending gate
    rp = Path(project) / "00_brief" / "run_state.json"
    if rp.is_file():
        try:
            rs = json.loads(rp.read_text(encoding="utf-8-sig"))
            if rs.get("pending_gate") and rs.get("pending_gate") != expected_pending:
                errs.append("run_state.pending_gate=%r does not match expected %r" % (rs.get("pending_gate"), expected_pending))
        except Exception:
            pass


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


def beatgrid_any(project):
    for rel in ("05_audio/doc/beatgrid.json", "02_story/beatgrid.json"):
        p = Path(project) / rel
        if p.is_file():
            return p
    return None


def stage3(project, errs):
    check_run_state(project, errs)
    check_gates(project, errs, ["gate0", "gate1", "gate2"], "gate3")
    need(project, "00_brief/budget_preflight.json", errs)
    need(project, "01_rewrite/story_actions.json", errs)
    need(project, "00_brief/reference_scan_stage0.json", errs)
    need(project, "02_story/facts.md", errs, nonempty=True)
    need(project, "02_story/visual_style.md", errs, nonempty=True)
    need(project, "02_story/director_plan.json", errs)
    need(project, "02_story/rhythm_plan.json", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/storyboard.md", errs, nonempty=True)
    need(project, "02_story/continuity_matrix.json", errs)
    need(project, "02_story/hook_variants.json", errs)
    need(project, "02_story/look_kit.md", errs, nonempty=True)
    need(project, "02_story/toolchain_preflight.json", errs)
    need(project, "02_story/animatic/animatic_manifest.json", errs)
    bg = beatgrid_any(project)
    if bg is None:
        errs.append("missing beatgrid: 05_audio/doc/beatgrid.json or 02_story/beatgrid.json required before gate 3")
    sb = Path(project) / "02_story" / "storyboard.json"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    sa = Path(project) / "01_rewrite" / "story_actions.json"
    rs = Path(project) / "00_brief" / "reference_scan_stage0.json"
    dp = Path(project) / "02_story" / "director_plan.json"
    pf = Path(project) / "02_story" / "toolchain_preflight.json"
    md = Path(project) / "02_story" / "storyboard.md"
    anim = Path(project) / "02_story" / "animatic" / "animatic_manifest.json"
    if sa.is_file(): run([SCRIPTS / "check_story_actions.py", sa], errs, "check_story_actions")
    if rs.is_file(): run([SCRIPTS / "check_reference_scan.py", rs], errs, "check_reference_scan(stage0)")
    if bg is not None:
        run([SCRIPTS / "check_beatgrid.py", bg], errs, "check_beatgrid")
        if sb.is_file(): run([SCRIPTS / "check_storyboard.py", sb, "--beatgrid", bg], errs, "check_storyboard")
        if dp.is_file(): run([SCRIPTS / "check_director_plan.py", dp, "--beatgrid", bg], errs, "check_director_plan")
    elif sb.is_file():
        run([SCRIPTS / "check_storyboard.py", sb], errs, "check_storyboard")
    if sb.is_file() and dram.is_file(): run([SCRIPTS / "check_dramatization.py", dram, "--storyboard", sb], errs, "check_dramatization")
    if sa.is_file() and dram.is_file() and sb.is_file(): run([SCRIPTS / "check_story_lineage.py", sa, "--dramatization", dram, "--storyboard", sb], errs, "check_story_lineage")
    if md.is_file(): run([SCRIPTS / "check_storyboard_md.py", md], errs, "check_storyboard_md")
    if pf.is_file() and sb.is_file(): run([SCRIPTS / "check_toolchain_preflight.py", pf, "--storyboard", sb], errs, "check_toolchain_preflight")
    if anim.is_file(): run([SCRIPTS / "check_animatic_manifest.py", anim, "--project-root", project], errs, "check_animatic_manifest")
    check_md_matches_json(project, errs)
    if not errs and pf.is_file():
        try:
            d = json.loads(pf.read_text(encoding="utf-8-sig"))
            if d.get("gate3_mode") == "provisional":
                print("NOTE: gate3_mode=provisional — stage 4 proof must pass before gate 4; any visible downgrade must return to gate 3 for user re-confirmation.")
        except Exception:
            pass


def stage4(project, errs):
    check_run_state(project, errs)
    check_gates(project, errs, ["gate0", "gate1", "gate2", "gate3"], "gate4")
    need(project, "04_assets/selection/scan_coverage.json", errs)
    dd = need(project, "04_assets/selection/director_decision.md", errs, nonempty=True)
    tp = need(project, "02_story/toolchain_plan.json", errs)
    sc = Path(project) / "04_assets" / "selection" / "scan_coverage.json"
    sb = Path(project) / "02_story" / "storyboard.json"
    if sc.is_file(): run([SCRIPTS / "check_reference_scan.py", sc], errs, "check_reference_scan(stage4)")
    if tp.is_file() and sb.is_file(): run([SCRIPTS / "check_toolchain_plan.py", tp, "--storyboard", sb], errs, "check_toolchain_plan")
    if dd.is_file():
        txt = dd.read_text(encoding="utf-8-sig")
        if "scan_coverage" not in txt and "reference" not in txt.lower() and "参考" not in txt:
            errs.append("director_decision.md must state its reference basis (scan_coverage/reference_hits) and final decision")
        # decision words (Chinese or English)
        zh = ("采用", "优化", "改造", "自研", "弃用")
        en = ("adopt", "optimize", "self", "reference_only", "reject", "borrow")
        if not any(x in txt for x in zh) and not any(x in txt.lower() for x in en):
            errs.append("director_decision.md must record a final decision (adopt / optimize / self-create / reference_only / reject)")


def stage6(project, errs):
    check_run_state(project, errs)
    check_gates(project, errs, ["gate0", "gate1", "gate2", "gate3"], "gate4")
    need(project, "01_rewrite/story_actions.json", errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/storyboard.md", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "02_story/toolchain_plan.json", errs)
    need(project, "07_qa/sample_anti_ppt_audit.json", errs)
    need(project, "07_qa/sample_render_trace.json", errs)
    # real A/B sample videos and checks must exist somewhere under project preview/video folders
    mp4s = [p for p in Path(project).rglob("sample_first5*.mp4") if p.is_file() and p.stat().st_size > 1000]
    if len(mp4s) < 2:
        errs.append("stage6 requires real A/B sample videos (sample_first5.mp4 + sample_first5_B.mp4 or round variants); found %d" % len(mp4s))
    checks = [p for p in Path(project).rglob("check*.md") if p.is_file()]
    if not checks:
        errs.append("stage6 requires sample check.md/check_B.md artifacts")
    sb = Path(project) / "02_story" / "storyboard.json"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    sa = Path(project) / "01_rewrite" / "story_actions.json"
    audit = Path(project) / "07_qa" / "sample_anti_ppt_audit.json"
    trace = Path(project) / "07_qa" / "sample_render_trace.json"
    if sa.is_file() and dram.is_file() and sb.is_file(): run([SCRIPTS / "check_story_lineage.py", sa, "--dramatization", dram, "--storyboard", sb], errs, "check_story_lineage")
    if audit.is_file() and trace.is_file() and sb.is_file() and dram.is_file():
        run([SCRIPTS / "check_anti_ppt.py", audit, "--trace", trace, "--storyboard", sb, "--dramatization", dram, "--project-root", project], errs, "check_anti_ppt(sample)")
    if audit.is_file():
        try:
            a = json.loads(audit.read_text(encoding="utf-8-sig"))
            if a.get("scope") != "sample":
                errs.append("sample audit must have scope='sample'")
        except Exception:
            pass


def stage9(project, errs):
    check_run_state(project, errs)
    check_gates(project, errs, ["gate0", "gate1", "gate2", "gate3", "gate4"], "gate5")
    need(project, "00_brief/budget_preflight.json", errs)
    need(project, "01_rewrite/story_actions.json", errs)
    need(project, "02_story/storyboard.json", errs)
    need(project, "02_story/storyboard.md", errs)
    need(project, "02_story/dramatization_plan.json", errs)
    need(project, "07_qa/render_trace.json", errs)
    need(project, "07_qa/anti_ppt_audit.json", errs)
    need(project, "07_qa/scene_cuts.json", errs)
    need(project, "07_qa/video_feel_report.json", errs)
    need(project, "07_qa/measured_metrics.json", errs)
    ocr = need_any(project, ["07_qa/ocr_readability.json", "07_qa/ocr_readability.md", "07_qa/ocr_readability_fallback.md"], errs, "OCR readability")
    need(project, "07_qa/production_report.md", errs, nonempty=True)
    need(project, "07_qa/review_receipt.md", errs, nonempty=True)
    mp4s = [p for p in Path(project).rglob("*.mp4") if p.is_file() and p.stat().st_size > 10000 and "node_modules" not in str(p)]
    if not mp4s:
        errs.append("stage9 requires at least one rendered full-video MP4 artifact (excluding sample threshold)")
    sb = Path(project) / "02_story" / "storyboard.json"
    md = Path(project) / "02_story" / "storyboard.md"
    dram = Path(project) / "02_story" / "dramatization_plan.json"
    sa = Path(project) / "01_rewrite" / "story_actions.json"
    audit = Path(project) / "07_qa" / "anti_ppt_audit.json"
    trace = Path(project) / "07_qa" / "render_trace.json"
    vf = Path(project) / "07_qa" / "video_feel_report.json"
    measured = Path(project) / "07_qa" / "measured_metrics.json"
    if sa.is_file() and dram.is_file() and sb.is_file(): run([SCRIPTS / "check_story_lineage.py", sa, "--dramatization", dram, "--storyboard", sb], errs, "check_story_lineage")
    if audit.is_file() and trace.is_file() and sb.is_file() and dram.is_file():
        args = [SCRIPTS / "check_anti_ppt.py", audit, "--trace", trace, "--storyboard", sb, "--dramatization", dram, "--project-root", project]
        if vf.is_file(): args += ["--video-feel", vf]
        if measured.is_file(): args += ["--measured", measured]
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
        print("ERROR: project directory not found: %s" % project, file=sys.stderr); return 2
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
