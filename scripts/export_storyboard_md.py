#!/usr/bin/env python3
"""Export a human-readable Markdown storyboard from storyboard.json.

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
        return " / ".join(str(x) for x in v)
    return str(v)


def timecode(sec):
    if not isinstance(sec, (int, float)):
        return "—"
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d.%03d" % (h, m, s, ms)


def shot_link_line(link, next_id=None):
    if not isinstance(link, dict):
        return "（未填写 shot_link）"
    if link.get("to_shot") is None:
        return "片尾收束（to_shot = null）" + ("；" + fmt(link.get("notes")) if link.get("notes") else "")
    parts = [
        "→ **%s**" % fmt(link.get("to_shot"), "?"),
        "主链 `%s`" % fmt(link.get("primary_link")),
        "次链 `%s`" % fmt(link.get("secondary_links")),
        "强度 **%s/5**" % fmt(link.get("link_strength")),
        "落重拍 `#%s`" % fmt(link.get("beat_index")),
    ]
    s = "；".join(parts)
    s += "\n  - 接住的东西（carried_anchor）：%s" % fmt(link.get("carried_anchor"))
    s += "\n  - 画面位置：%s ｜ 运动方向：%s ｜ 动作中切（cut_on_action）：%s" % (
        fmt(link.get("screen_anchor")), fmt(link.get("motion_direction")), fmt(link.get("cut_on_action")))
    s += "\n  - 声音桥：%s" % fmt(link.get("sound_bridge"))
    if link.get("notes"):
        s += "\n  - 备注：%s" % link["notes"]
    return s


def export_md(storyboard, source_name="storyboard.json"):
    if not isinstance(storyboard, dict):
        raise ValueError("storyboard must be a JSON object")
    shots = storyboard.get("shots") or []
    project = storyboard.get("project") or "未命名项目"
    total = storyboard.get("total_duration_sec")
    if not isinstance(total, (int, float)):
        total = sum(s.get("duration", 0) for s in shots if isinstance(s, dict) and isinstance(s.get("duration"), (int, float)))
    out = []
    out.append("# 分镜脚本（可读版）· %s\n" % project)
    out.append("> **来源与同步**：本文件由 `%s` 派生，供你/导演/剪辑直接阅读；**修改请改 `%s` 后运行 `scripts/export_storyboard_md.py` 重新生成本文件**，不要只手改 Markdown。\n>\n> 版本：`schema %s` ｜ 总时长：**%.2fs** ｜ 帧率：%s ｜ 镜头数：**%d** ｜ 当前钩子版本：%s\n" % (
        source_name, source_name, fmt(storyboard.get("schema_version")), total,
        fmt(storyboard.get("fps")), len(shots), fmt(storyboard.get("hook_variant"))))
    out.append("\n## 1. 一眼看懂：镜头总表\n\n")
    out.append("| 镜号 | 时间 / 时长 | 重拍 | 功能 | 叙事目的 | 留存 / 记忆 | 景别 / 构图 | 主动作 → 状态变化 | 镜头 / 光影 | 动效编排 | 衔接下一镜 |\n")
    out.append("|---|---|---:|---|---|---|---|---|---|---|---|---|\n")
    for s in shots:
        st, du = s.get("start"), s.get("duration")
        time_txt = "%s · %.2fs" % (timecode(st), du) if isinstance(st, (int, float)) and isinstance(du, (int, float)) else "—"
        link = s.get("shot_link") or {}
        link_txt = "→ %s · %s · %s/5" % (fmt(link.get("to_shot"), "—"), fmt(link.get("primary_link"), "—"), fmt(link.get("link_strength"), "—")) if link.get("to_shot") else "片尾"
        out.append("| %s | %s | #%s | %s | %s | %s / %s | %s / %s | %s → %s | %s / %s | %s ｜ %s | %s |\n" % (
            fmt(s.get("shot_id")), time_txt, fmt(s.get("downbeat_index")), fmt(s.get("shot_function")),
            fmt(s.get("narrative_purpose")), fmt(s.get("retention_task")), fmt(s.get("memory_point_refs")),
            fmt(s.get("shot_size")), fmt(s.get("composition")), fmt(s.get("subject_action")), fmt(s.get("state_change")),
            fmt(s.get("camera_move")), fmt(s.get("lens")), fmt(s.get("motion_verbs")), fmt(s.get("motion_plan")),
            link_txt))
    out.append("\n## 2. 逐镜可读卡片\n")
    for idx, s in enumerate(shots, 1):
        sid = s.get("shot_id", "S%02d" % idx)
        st, du = s.get("start"), s.get("duration")
        time_txt = "%s–%s（%.2fs）" % (timecode(st), timecode((st or 0) + (du or 0)), du or 0) if isinstance(st, (int, float)) and isinstance(du, (int, float)) else "—"
        out.append("\n### %d. %s ｜ %s ｜ %s ｜ 视觉强度 %s/5%s\n" % (
            idx, sid, fmt(s.get("shot_function")), time_txt, fmt(s.get("visual_intensity")),
            " ｜ 视觉峰值" if s.get("visual_peak") is True else ""))
        out.append("- **叙事目的**：%s\n" % fmt(s.get("narrative_purpose")))
        out.append("- **状态变化（X→Y）**：%s\n" % fmt(s.get("state_change")))
        out.append("- **观众先看哪里**：%s ｜ 焦点：%s ｜ 文字角色：%s\n" % (fmt(s.get("gaze_target")), fmt(s.get("focus")), fmt(s.get("text_role"))))
        out.append("- **文案 / 口播对应句**：%s\n" % fmt(s.get("copy_lines")))
        out.append("- **画面**：%s / %s ｜ 主体动作：%s ｜ 背景运动：%s\n" % (fmt(s.get("shot_size")), fmt(s.get("composition")), fmt(s.get("subject_action")), fmt(s.get("bg_motion"))))
        out.append("- **镜头运动 / 焦段 / 光影**：%s ｜ %s ｜ %s\n" % (fmt(s.get("camera_move")), fmt(s.get("lens")), fmt(s.get("lighting"))))
        out.append("- **空间层次（depth_layers）**：%s\n" % fmt(s.get("depth_layers")))
        out.append("- **动效**：动词 %s ｜ 编排 %s ｜ 运动层 %s\n" % (fmt(s.get("motion_verbs")), fmt(s.get("motion_plan")), fmt(s.get("motion_layers"))))
        out.append("- **记忆 / 隐喻**：记忆符号 `%s` ｜ 记忆点 %s ｜ 母题：%s → %s ｜ 视觉隐喻：%s\n" % (
            fmt(s.get("memory_symbol_ref")), fmt(s.get("memory_point_refs")), fmt(s.get("motif_before")), fmt(s.get("motif_after")), fmt(s.get("visual_metaphor"))))
        sfx_txt = "；".join("%s @ %.2fs (downbeat #%s)" % (fmt(e.get("type")), e.get("time_offset", 0), fmt(e.get("downbeat_index"))) for e in (s.get("sfx") or []) if isinstance(e, dict)) or "—"
        out.append("- **声音**：SFX 层 %s ｜ 事件 %s\n" % (fmt(s.get("sfx_layer")), sfx_txt))
        out.append("- **转场**：入场 %s ｜ 出场 %s\n" % (fmt(s.get("transition_in")), fmt(s.get("exit_transition"))))
        out.append("- **衔接下一镜（shot_link）**：%s\n" % shot_link_line(s.get("shot_link")))
        out.append("- **节拍**：beat #%s ｜ downbeat #%s ｜ 留存任务：%s ｜ 记忆点引用：%s\n" % (
            fmt(s.get("beat_index")), fmt(s.get("downbeat_index")), fmt(s.get("retention_task")), fmt(s.get("memory_point_refs"))))
        out.append("- **资产 / 安全 / 改写引用**：资产 %s ｜ 安全：%s ｜ `rewrite_ref` %s\n" % (
            fmt(s.get("assets")), fmt(s.get("safe_note")), fmt(s.get("rewrite_ref"))))
        if s.get("change_events"):
            out.append("- **离散变化事件（必须落重拍）**：%s\n" % "；".join(
                "%s @ %.3fs (downbeat #%s)" % (fmt(e.get("type")), e.get("time_sec", 0), fmt(e.get("downbeat_index")))
                for e in s.get("change_events") if isinstance(e, dict)))
    out.append("\n## 3. 镜头缝合 / 连续性矩阵（从 shot_link 派生）\n\n")
    out.append("| 对 | 连接 | 主链 | 次链 | 接住的东西 | 画面位置 | 运动方向 | 动作中切 | 声音桥 | 重拍 | 强度 | 结果 |\n")
    out.append("|---|---|---|---|---|---|---|---|---|---|---:|---|\n")
    pairs = 0
    for i, s in enumerate(shots[:-1]):
        lk = s.get("shot_link")
        nxt = shots[i + 1].get("shot_id") if i + 1 < len(shots) else "?"
        if not isinstance(lk, dict):
            continue
        pairs += 1
        strength = lk.get("link_strength")
        ok = "pass" if isinstance(strength, int) and strength >= 3 else "FAIL(<3)"
        out.append("| P%02d | %s → %s | %s | %s | %s | %s | %s | %s | %s | #%s | %s | %s |\n" % (
            pairs, fmt(s.get("shot_id")), fmt(lk.get("to_shot"), "?"), fmt(lk.get("primary_link")),
            fmt(lk.get("secondary_links")), fmt(lk.get("carried_anchor")), fmt(lk.get("screen_anchor")),
            fmt(lk.get("motion_direction")), fmt(lk.get("cut_on_action")), fmt(lk.get("sound_bridge")),
            fmt(lk.get("beat_index")), fmt(strength), ok))
    strengths = [s.get("shot_link", {}).get("link_strength") for s in shots[:-1] if isinstance(s.get("shot_link"), dict) and isinstance(s.get("shot_link", {}).get("link_strength"), int)]
    if strengths:
        out.append("\n**连续性摘要**：pair_count=%d ｜ 平均强度=%.2f ｜ 主链类型=%s ｜ 每对通过率=%.0f%%\n" % (
            len(strengths), sum(strengths) / len(strengths),
            "、".join(sorted({str(s.get("shot_link", {}).get("primary_link")) for s in shots[:-1] if isinstance(s.get("shot_link"), dict)})),
            100.0 * sum(1 for x in strengths if x >= 3) / len(strengths)))
    out.append("\n## 4. 读片/审片时重点核对\n\n")
    out.append("- 每镜是否都有明确的“主体在做什么 + 从 X 变成 Y”（不是标题字卡/静态配图）；\n- 每对相邻镜能否说出主链 + carried_anchor + sound_bridge（6.2.1）；\n- 每镜 `depth_layers`、动效层、镜头运动是否支撑强立体/电影感；\n- 所有 `change_events` 是否落 `downbeats[]`（±1帧）、`continuity_matrix` 前4对是否全部 pass；\n- 审片通过后，按 `workflow` 的关口3发《分镜落盘回执》并等待确认采用（确认前不得进阶段4/5/6/生样片）。\n")
    out.append("\n> 由 `scripts/export_storyboard_md.py` 从 `%s` 生成；如字段变更，先改 JSON 再重新导出。\n" % source_name)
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
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
