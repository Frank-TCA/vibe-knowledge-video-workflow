#!/usr/bin/env python3
"""Repository sanity checks for xumu-vibe-video-creation-workflow.

Stdlib only. Verifies expected file set, project archive counts, key topics in
the docs, and JSON syntax for schemas/templates. It does not replace
check_beatgrid.py / check_storyboard.py / check_selection.py or real rendering QA.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_CATEGORIES = {
    "P00": 46, "P01": 13, "P02": 60, "P03": 14, "P04": 11, "P05": 13,
    "P06": 18, "P07": 7, "P08": 17, "P09": 8, "P10": 22, "P11": 34,
    "P12": 20, "P13": 13, "P14": 20, "P15": 24,
}
RISK_BUCKETS = {"未标注/未声明", "未声明/需核对", "自定义/非OSI"}
REQUIRED = [
    "README.md", "SKILL.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "SECURITY.md", "CITATION.cff", ".gitignore",
    "references/workflow.md", "references/reference-projects.md", "references/Vibe知识大赏视频创作开源项目参考清单.md",
    "references/reference-archive.md", "references/project-analysis.md",
    "references/archive/README.md", "references/archive/projects.json", "references/archive/projects.csv", "config/thresholds.json",
    "schemas/beatgrid.schema.json", "schemas/director_plan.schema.json",
    "schemas/toolchain_plan.schema.json", "schemas/storyboard.schema.json",
    "schemas/continuity_matrix.schema.json", "schemas/dramatization_plan.schema.json", "schemas/selection.schema.json",
    "templates/brief.example.md", "templates/narrative_arc.example.md", "templates/rewrite.example.md",
    "templates/retention_curve.example.md", "templates/look_kit.example.md", "templates/publish.example.md",
    "templates/beatgrid.example.json", "templates/director_plan.example.json",
    "templates/toolchain_plan.example.json", "templates/storyboard.example.json",
    "templates/storyboard.example.md", "templates/continuity_matrix.example.json", "templates/dramatization_plan.example.json", "templates/reference_scan_stage0.example.json", "templates/experiments.example.json",
    "templates/story_actions.example.json", "templates/toolchain_preflight.example.json", "templates/sample_anti_ppt_audit.example.json", "templates/sample_render_trace.example.json", "templates/scene_cuts.example.json", "templates/run_state.example.json",
    "templates/gates.example.json", "templates/animatic_manifest.example.json", "templates/measured_metrics.example.json", "templates/budget_preflight.example.json", "templates/lessons.example.json",
    "templates/render_trace.example.json", "templates/anti_ppt_audit.example.json",
    "templates/selection/needs.example.md", "templates/selection/candidates.example.json",
    "templates/selection/scoring.example.json", "templates/selection/chosen_assets.example.json",
    "templates/selection/scan_coverage.example.json",
    "scripts/check_beatgrid.py", "scripts/check_director_plan.py", "scripts/check_toolchain_plan.py",
    "scripts/check_storyboard.py", "scripts/check_storyboard_md.py", "scripts/check_dramatization.py", "scripts/check_reference_scan.py", "scripts/check_story_actions.py", "scripts/check_toolchain_preflight.py", "scripts/check_project_bundle.py", "scripts/check_story_lineage.py", "scripts/check_animatic_manifest.py", "scripts/measure_render.py", "scripts/check_selection.py", "scripts/export_storyboard_md.py", "scripts/check_anti_ppt.py",
]


def main():
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append("missing required file: " + rel)

    # 0. reference-projects ASCII alias must equal the Chinese-named canonical reference list
    zh = ROOT / "references" / "Vibe知识大赏视频创作开源项目参考清单.md"
    en = ROOT / "references" / "reference-projects.md"
    if zh.exists() and en.exists() and zh.read_bytes() != en.read_bytes():
        errors.append("references/reference-projects.md is out of sync with the Chinese-named reference list")

    # 1. project archive
    proj = ROOT / "references" / "archive" / "projects.json"
    if proj.exists():
        data = json.loads(proj.read_text(encoding="utf-8-sig"))
        if len(data) != 340:
            errors.append("projects.json: expected 340 entries, got %d" % len(data))
        if len({p.get("id") for p in data}) != len(data):
            errors.append("projects.json: duplicate archive ids")
        c = Counter(p.get("category") for p in data)
        if dict(sorted(c.items())) != EXPECTED_CATEGORIES:
            errors.append("projects.json: category counts mismatch: %s" % dict(sorted(c.items())))
        risk = sum(1 for p in data if p.get("license_bucket") in RISK_BUCKETS)
        if risk != 91:
            errors.append("projects.json: expected 91 license-risk repos, got %d" % risk)

    # 2. key topics in docs
    checks = {
        "references/workflow.md": ["叙事弧线", "七拍", "director_plan.json", "toolchain_plan.json",
                                    "HyperFrames", "Remotion", "Three.js", "Blender", "downbeat_hit_ratio",
                                    "sample_first5_B", "depth_layers", "memory_symbol", "9 项", "阶段 11",
                                    "音效", "shot_link", "continuity_matrix.json", "shot_function", "state_change",
                                    "分镜落盘回执", "样片落盘回执", "dsh-video-storyboard", "review_receipt.md", "scene_cuts.json", "storyboard.md",
                                    "Canvas 2D", "Canvas 2.5D", "canvas25d", "WebGL", "WebGPU", "render_trace.json", "anti_ppt_audit.json", "反伪 PPT", "check_anti_ppt.py",
                                    "dramatization_plan.json", "dramatization_ref", "dramatized_shot_ratio", "muted_story_pass", "check_dramatization.py",
                                    "大远景", "贴身特写", "光线时间线", "light_time", "detail_notes", "导演中心制", "director_decision",
                                    "reference_scan_stage0.json", "check_reference_scan.py", "全量检索", "check_storyboard_md.py",
                                    "story_actions.json", "toolchain_preflight.json", "check_project_bundle.py", "sample_anti_ppt_audit.json", "consumed_evidence", "independent_review", "muted_review", "v2.0.0", "不要音效", "run_state.json", "auto_continue", "阶段3→阶段10",
                                    "gates.json", "animatic_manifest.json", "check_story_lineage.py", "measured_metrics.json", "reference_translations", "budget_preflight.json", "lessons.json", "v2.3.0"],
        "SKILL.md": ["叙事弧线", "七拍", "director_plan.json", "toolchain_plan.json",
                     "HyperFrames", "Remotion", "Three.js", "Blender", "downbeat_hit_ratio",
                     "sample_first5_B", "depth_layers", "memory_symbol", "9 项", "阶段 11",
                     "音效", "shot_link", "continuity_matrix.json", "shot_function", "state_change",
                     "分镜落盘回执", "样片落盘回执", "dsh-video-storyboard", "review_receipt.md", "scene_cuts.json", "storyboard.md",
                                    "Canvas 2D", "Canvas 2.5D", "canvas25d", "WebGL", "WebGPU", "render_trace.json", "anti_ppt_audit.json", "反伪 PPT", "check_anti_ppt.py",
                                    "dramatization_plan.json", "dramatization_ref", "dramatized_shot_ratio", "muted_story_pass", "check_dramatization.py",
                                    "大远景", "贴身特写", "光线时间线", "light_time", "detail_notes", "导演中心制", "director_decision",
                                    "reference_scan_stage0.json", "check_reference_scan.py", "全量检索", "check_storyboard_md.py",
                                    "story_actions.json", "toolchain_preflight.json", "check_project_bundle.py", "sample_anti_ppt_audit.json", "consumed_evidence", "independent_review", "muted_review", "v2.0.0", "不要音效", "run_state.json", "auto_continue", "阶段3→阶段10",
                                    "gates.json", "animatic_manifest.json", "check_story_lineage.py", "measured_metrics.json", "reference_translations", "budget_preflight.json", "lessons.json", "v2.3.0"],
        "README.md": ["叙事弧线", "七拍", "director_plan", "toolchain_plan", "HyperFrames", "Remotion",
                      "Three.js", "Blender", "downbeat_hit_ratio", "sample_first5", "depth_layers",
                      "memory_symbol", "9 项", "音效", "shot_link", "continuity_matrix", "分镜落盘回执",
                      "样片落盘回执", "review_receipt.md", "scene_cuts.json", "Canvas 2D", "WebGL", "WebGPU",
                      "render_trace.json", "anti_ppt_audit.json", "check_anti_ppt.py", "Canvas 2.5D", "canvas25d",
                      "dramatization_plan.json", "dramatization_ref", "dramatized_shot_ratio", "muted_story_pass", "check_dramatization.py",
                      "大远景", "贴身特写", "光线时间线", "light_time", "detail_notes", "导演中心制", "director_decision",
                      "reference_scan_stage0.json", "check_reference_scan.py", "全量检索", "check_storyboard_md.py", "story_actions.json",
                      "toolchain_preflight.json", "check_project_bundle.py", "sample_anti_ppt_audit.json", "consumed_evidence", "independent_review", "muted_review", "v2.0.0", "不要音效", "run_state.json", "auto_continue", "阶段3→阶段10",
                      "gates.json", "animatic_manifest.json", "check_story_lineage.py", "measured_metrics.json", "reference_translations", "budget_preflight.json", "lessons.json", "v2.3.0", "MIT License"],
    }
    for rel, words in checks.items():
        p = ROOT / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8-sig")
        for w in words:
            if w not in text:
                errors.append("%s: missing key topic %r" % (rel, w))

    # 3. JSON syntax for all templates/schemas
    for sub in ("schemas", "templates"):
        d = ROOT / sub
        for p in sorted(d.rglob("*.json")):
            try:
                json.loads(p.read_text(encoding="utf-8-sig"))
            except Exception as exc:
                errors.append("invalid JSON %s: %s" % (p.relative_to(ROOT), exc))

    # 3b. readable storyboard example must be generated from JSON and contain the readable sections
    md = ROOT / "templates" / "storyboard.example.md"
    if md.exists():
        mdt = md.read_text(encoding="utf-8")
        for needle in ("## 1. 镜头总览", "## 2. 逐镜可读卡片", "## 3. 镜头缝合 / 连续性矩阵", "shot_link", "## 4. 读片 / 审片自检"):
            if needle not in mdt:
                errors.append("templates/storyboard.example.md missing readable section: " + needle)
    else:
        errors.append("missing templates/storyboard.example.md")

    # 3c. Validator smoke tests on bundled examples (v2.0.0)
    try:
        import subprocess
        T = str(ROOT / "templates")
        tests = [
            ("check_storyboard_md", ["scripts/check_storyboard_md.py", T + "/storyboard.example.md"]),
            ("check_story_actions", ["scripts/check_story_actions.py", T + "/story_actions.example.json"]),
            ("check_reference_scan(stage0)", ["scripts/check_reference_scan.py", T + "/reference_scan_stage0.example.json"]),
            ("check_reference_scan(stage4)", ["scripts/check_reference_scan.py", T + "/selection/scan_coverage.example.json"]),
            ("check_toolchain_preflight", ["scripts/check_toolchain_preflight.py", T + "/toolchain_preflight.example.json", "--storyboard", T + "/storyboard.example.json"]),
            ("check_dramatization", ["scripts/check_dramatization.py", T + "/dramatization_plan.example.json", "--storyboard", T + "/storyboard.example.json"]),
            ("check_anti_ppt(full)", ["scripts/check_anti_ppt.py", T + "/anti_ppt_audit.example.json", "--trace", T + "/render_trace.example.json", "--storyboard", T + "/storyboard.example.json", "--dramatization", T + "/dramatization_plan.example.json"]),
            ("check_anti_ppt(sample)", ["scripts/check_anti_ppt.py", T + "/sample_anti_ppt_audit.example.json", "--trace", T + "/sample_render_trace.example.json", "--storyboard", T + "/storyboard.example.json", "--dramatization", T + "/dramatization_plan.example.json"]),
            ("check_animatic_manifest", ["scripts/check_animatic_manifest.py", T + "/animatic_manifest.example.json"]),
        ]
        for label, args in tests:
            r = subprocess.run([sys.executable, str(ROOT / args[0])] + args[1:], capture_output=True, text=True)
            if r.returncode != 0:
                errors.append("validator smoke test %s failed: %s" % (label, (r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout).strip() else "rc=%d" % r.returncode))
    except Exception as exc:
        errors.append("cannot run validator smoke tests: %s" % exc)

    # 3d. v2.3.0 stale-threshold documentation lint (single source = config/thresholds.json + v2.3.0)
    stale_literals = ["max_template_share≤35%", "max_template_share ≤ 35%", "pure_text_card_ratio_measured≤25%", "hero_motion_shot_ratio≥40%", "boundary_visual_match_ratio≥70%", "video_feel_score≥80"]
    for rel in ("README.md", "SKILL.md", "references/workflow.md"):
        pth = ROOT / rel
        if pth.exists():
            tx = pth.read_text(encoding="utf-8-sig")
            for lit in stale_literals:
                if lit in tx:
                    errors.append("%s: stale pre-v2 threshold literal remains: %s" % (rel, lit))

    # 4. README sanity
    readme = ROOT / "README.md"
    if readme.exists():
        r = readme.read_text(encoding="utf-8-sig")
        if "Vibe知识大赏" not in r:
            errors.append("README.md: missing project title")

    if errors:
        for e in errors:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errors), file=sys.stderr)
        return 1
    print("OK: repository structure, 340-repo archive (16 categories, 91 license-risk), key docs & JSON templates validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
