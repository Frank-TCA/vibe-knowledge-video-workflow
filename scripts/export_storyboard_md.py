#!/usr/bin/env python3
"""Export a clean, human-readable Markdown storyboard from storyboard.json.

storyboard.json remains the single source of truth; the Markdown is a derived,
review-friendly copy for the creator/director/editor. Run this after every
storyboard.json change so the two stay in sync.

Usage:
    python scripts/export_storyboard_md.py templates/storyboard.example.json -o templates/storyboard.example.md
    python scripts/export_storyboard_md.py project/02_story/storyboard.json -o project/02_story/storyboard.md
"""
import argparse
import json
import sys
from pathlib import Path


def fmt(v, default="—"):
    if v is None or v == "" or v == []:
        return default
    if isinstance(v, bool):
        return "是" if v else "否"
    if isinstance(v, (list, tuple)):
        return "、".join(str(x) for x in v)
    return str(v)


def cell(v, default="—"):
    return fmt(v, default).replace("|", "／").replace("\n", " ").strip()


def timecode(sec):
    if not isinstance(sec, (int, float)):
        return "—"
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d.%03d" % (h, m, s, ms)


def link_summary(link):
    if not isinstance(link, dict) or link.get("to_shot") is None:
        return "片尾"
    return "→ %s · `%s` · %s/5" % (
        fmt(link.get("to_shot")), fmt(link.get("primary_link")), fmt(link.get("link_strength")))


def link_block(link):
    if not isinstance(link, dict):
        return ["- （未填写 shot_link）"]
    if link.get("to_shot") is None:
        lines = ["  - **片尾收束**（`to_shot = null`）"]
        if link.get("notes"):
            lines.append("    - 备注：%s" % link["notes"])
        return lines
    lines = [
        "  - 下一镜：**%s**" % fmt(link.get("to_shot")),
        "  - 主链：`%s` ｜ 次链：`%s`" % (fmt(link.get("primary_link")), fmt(link.get("secondary_links"), "—")),
        "  - 衔接强度：**%s/5** ｜ 落重拍：**#%s** ｜ 动作中切：%s" % (
            fmt(link.get("link_strength")), fmt(link.get("beat_index")), fmt(link.get("cut_on_action"))),
        "  - 接住的东西：%s" % fmt(link.get("carried_anchor")),
        "  - 画面位置：%s ｜ 运动方向：%s" % (fmt(link.get("screen_anchor")), fmt(link.get("motion_direction"))),
        "  - 声音桥：%s" % fmt(link.get("sound_bridge")),
    ]
    if link.get("notes"):
        lines.append("    - 备注：%s" % link["notes"])
    return lines


def sfx_text(s):
    ev = []
    for e in (s.get("sfx") or []):
        if isinstance(e, dict):
            ev.append("`%s` @ %.2fs（downbeat #%s）" % (
                fmt(e.get("type")), e.get("time_offset", 0), fmt(e.get("downbeat_index"))))
    return "；".join(ev) if ev else "—"


def changes_text(s):
    ev = []
    for e in (s.get("change_events") or []):
        if isinstance(e, dict):
            ev.append("`%s` @ %.3fs（downbeat #%s）" % (
                fmt(e.get("type")), e.get("time_sec", 0), fmt(e.get("downbeat_index"))))
    return "；".join(ev) if ev else "—"


def export_md(storyboard, source_name="storyboard.json"):
    if not isinstance(storyboard, dict):
        raise ValueError("storyboard must be a JSON object")
    shots = [s for s in (storyboard.get("shots") or []) if isinstance(s, dict)]
    project = storyboard.get("project") or "未命名项目"
    total = storyboard.get("total_duration_sec")
    if not isinstance(total, (int, float)):
        total = sum(s.get("duration", 0) for s in shots if isinstance(s.get("duration"), (int, float)))
    fps = storyboard.get("fps")
    out = []
    out.append("# 分镜脚本（可读版）· %s\n\n" % project)
    out.append("> **数据源**：`%s`（唯一事实来源）。本文件由 `scripts/export_storyboard_md.py` 生成；修改请改 JSON 后重新导出，不要只手改本文件。\n>\n" % source_name)
    out.append("> **项目摘要**：schema %s ｜ 总时长 %.2fs ｜ 帧率 %s ｜ 镜头数 %d ｜ 当前钩子版本 %s\n\n" % (
        fmt(storyboard.get("schema_version")), total, fmt(fps), len(shots), fmt(storyboard.get("hook_variant"))))
    out.append("---\n\n")

    out.append("## 1. 镜头总览\n\n")
    out.append("| 镜号 | 时间 · 时长 | 功能 · 视觉强度 | 叙事目的 | 景别 · 构图 | 主体变化（X→Y） | 衔接下一镜 |\n")
    out.append("|---|---|---|---|---|---|---|\n")
    for s in shots:
        st, du = s.get("start"), s.get("duration")
        time_txt = "%s–%s · %.2fs" % (timecode(st), timecode((st or 0) + (du or 0)), du or 0) if isinstance(st, (int, float)) and isinstance(du, (int, float)) else "—"
        out.append("| **%s** | %s | %s · %s/5 | %s | %s · %s | %s | %s |\n" % (
            cell(s.get("shot_id")), cell(time_txt), cell(s.get("shot_function")), cell(s.get("visual_intensity")),
            cell(s.get("narrative_purpose")), cell(s.get("shot_size")), cell(s.get("composition")),
            cell(s.get("state_change")), cell(link_summary(s.get("shot_link")))))
    out.append("\n---\n\n")

    out.append("## 2. 逐镜可读卡片\n")
    for idx, s in enumerate(shots, 1):
        sid = fmt(s.get("shot_id"), "S%02d" % idx)
        st, du = s.get("start"), s.get("duration")
        time_txt = "%.2f–%.2fs（%.2fs）" % (st, (st or 0) + (du or 0), du or 0) if isinstance(st, (int, float)) and isinstance(du, (int, float)) else "—"
        title_meta = [time_txt, fmt(s.get("shot_function")), "视觉强度 %s/5" % fmt(s.get("visual_intensity"))]
        if s.get("visual_peak") is True:
            title_meta.append("视觉峰值")
        if "scene_id" in s or "act" in s:
            title_meta.insert(0, "场次 %s / 幕 %s" % (fmt(s.get("scene_id")), fmt(s.get("act"))))
        out.append("\n### %d. %s ｜ %s\n\n" % (idx, sid, " ｜ ".join(title_meta)))
        out.append("**一句话镜头**：%s\n\n" % fmt(s.get("narrative_purpose")))
        out.append("- **叙事与文案**\n")
        out.append("  - 文案/口播对应句：%s\n" % fmt(s.get("copy_lines")))
        out.append("  - 状态变化（X→Y）：`%s`\n" % fmt(s.get("state_change")))
        out.append("  - 留存任务：`%s` ｜ 节拍：beat #%s ｜ 重拍：downbeat #%s ｜ 视觉峰值：%s\n" % (
            fmt(s.get("retention_task")), fmt(s.get("beat_index")), fmt(s.get("downbeat_index")), fmt(s.get("visual_peak"))))
        out.append("- **画面与电影感**\n")
        out.append("  - 景别 / 构图：%s / %s\n" % (fmt(s.get("shot_size")), fmt(s.get("composition"))))
        out.append("  - 主体动作：%s ｜ 背景运动：%s\n" % (fmt(s.get("subject_action")), fmt(s.get("bg_motion"))))
        out.append("  - 观众先看哪里：%s ｜ 焦点：%s ｜ 文字角色：%s\n" % (fmt(s.get("gaze_target")), fmt(s.get("focus")), fmt(s.get("text_role"))))
        out.append("  - 镜头运动：%s ｜ 焦段：%s ｜ 光影：%s\n" % (fmt(s.get("camera_move")), fmt(s.get("lens")), fmt(s.get("lighting"))))
        out.append("  - 光线时间：%s\n" % fmt(s.get("light_time")))
        out.append("  - 细节清单：%s\n" % fmt(s.get("detail_notes")))
        out.append("  - 空间层次（depth_layers）：%s\n" % fmt(s.get("depth_layers")))
        out.append("- **动效编排**\n")
        out.append("  - 动词：%s\n" % fmt(s.get("motion_verbs")))
        out.append("  - 编排：%s\n" % fmt(s.get("motion_plan")))
        out.append("  - 运动层：%s\n" % fmt(s.get("motion_layers")))
        out.append("- **记忆与符号**\n")
        out.append("  - 记忆符号：`%s` ｜ 记忆点：%s\n" % (fmt(s.get("memory_symbol_ref")), fmt(s.get("memory_point_refs"))))
        out.append("  - 母题变化：%s → %s ｜ 视觉隐喻：%s\n" % (fmt(s.get("motif_before")), fmt(s.get("motif_after")), fmt(s.get("visual_metaphor"))))
        out.append("- **声音与转场**\n")
        out.append("  - 入场转场：%s ｜ 出场转场：%s\n" % (fmt(s.get("transition_in")), fmt(s.get("exit_transition"))))
        out.append("  - 音效层：%s\n" % fmt(s.get("sfx_layer")))
        out.append("  - 音效事件：%s\n" % sfx_text(s))
        out.append("- **衔接下一镜（shot_link）**\n")
        out.append("\n".join(link_block(s.get("shot_link"))) + "\n")
        out.append("- **资产 / 安全 / 改写引用**\n")
        out.append("  - 资产：%s ｜ 改写引用：%s\n" % (fmt(s.get("assets")), fmt(s.get("rewrite_ref"))))
        out.append("  - 安全说明：%s\n" % fmt(s.get("safe_note")))
        out.append("  - 离散变化事件（必须落重拍）：%s\n" % changes_text(s))
        out.append("\n---\n")

    out.append("\n## 3. 镜头缝合 / 连续性矩阵\n\n")
    out.append("| 对 | 连接 | 主链（强度） | 次链 | 接住的东西（carried_anchor） | 画面位置 → 运动方向 | 声音桥 |\n")
    out.append("|---|---|---|---|---|---|---|\n")
    pairs = 0
    strengths = []
    primary_types = []
    for i, s in enumerate(shots[:-1]):
        lk = s.get("shot_link")
        if not isinstance(lk, dict):
            continue
        pairs += 1
        st = lk.get("link_strength")
        if isinstance(st, int):
            strengths.append(st)
        if lk.get("primary_link") and lk.get("primary_link") != "none":
            primary_types.append(lk.get("primary_link"))
        out.append("| P%02d | **%s → %s** | `%s`（%s/5） | %s | %s | %s → %s | %s |\n" % (
            pairs, cell(s.get("shot_id")), cell(lk.get("to_shot")), cell(lk.get("primary_link")), cell(st),
            cell(lk.get("secondary_links")), cell(lk.get("carried_anchor")),
            cell(lk.get("screen_anchor")), cell(lk.get("motion_direction")), cell(lk.get("sound_bridge"))))
    if strengths:
        passed = sum(1 for x in strengths if x >= 3)
        out.append("\n**连续性摘要**：%d 对 ｜ 通过 %d/%d（%.0f%%）｜ 平均强度 %.2f/5 ｜ 主链类型 %d 种（%s）\n" % (
            len(strengths), passed, len(strengths), 100.0 * passed / len(strengths),
            sum(strengths) / len(strengths), len(set(primary_types)), "、".join(sorted(set(primary_types)))))
    else:
        out.append("\n**连续性摘要**：未填写 shot_link。\n")

    out.append("\n---\n\n")
    out.append("## 4. 读片 / 审片自检\n\n")
    out.append("- [ ] 每镜都有明确的“主体在做什么 + 从 X 变成 Y”，不是标题字卡/静态配图；\n")
    out.append("- [ ] 任意连续 3 镜的 `shot_function` / `visual_intensity` 有变化，且不全是 setup/evidence；\n")
    out.append("- [ ] 每对相邻镜都能说出主链 + `carried_anchor` + 声音桥；每对 `link_strength ≥ 3`、全片平均 ≥ 4.0；\n")
    out.append("- [ ] 每镜 `depth_layers ≥ 3`、运动层 ≥ 2，镜头/光影支撑强立体与电影感；\n")
    out.append("- [ ] 所有 `change_events` 落 `downbeats[]`（±1 帧）；\n")
    out.append("- [ ] 审片通过后按工作流发《分镜落盘回执》（同时附 `storyboard.json` 与本文件绝对路径），再进入【关口 3】确认采用/修改。\n\n")
    out.append("> 由 `scripts/export_storyboard_md.py` 从 `%s` 生成；字段修改后重新导出。\n" % source_name)
    return "".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("storyboard", help="path to storyboard.json")
    ap.add_argument("-o", "--output", help="path to write storyboard.md (default: stdout)")
    args = ap.parse_args()
    try:
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig"))
        md = export_md(sb, Path(args.storyboard).name)
    except Exception as exc:
        print("ERROR: cannot export Markdown: %s" % exc, file=sys.stderr)
        return 2
    if args.output:
        Path(args.output).write_text(md, encoding="utf-8")
        print("OK: wrote %s (%d chars, %d shots)" % (args.output, len(md), len(sb.get("shots", []))))
        # v1.9.1: self-check Markdown tables so generated md can never silently contain broken GFM tables.
        try:
            from check_storyboard_md import validate as validate_md
            errs, warns, tables = validate_md(md)
            for w in warns:
                print("WARN: " + w)
            if errs:
                for e in errs:
                    print("ERROR: " + e, file=sys.stderr)
                print("FAILED: generated storyboard.md has Markdown table format errors", file=sys.stderr)
                return 1
            print("OK: Markdown format check passed (%d tables)" % tables)
        except ImportError:
            print("WARN: check_storyboard_md.py not found; run it separately", file=sys.stderr)
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
