# 归档数据说明（`references/archive/`）

本目录是参考项目清单的结构化版本，方便按能力域、许可、星标或关键词检索。数据与 `references/reference-archive.md`、`references/reference-projects.md`（= 中文名 `Vibe知识大赏视频创作开源项目参考清单.md`）配套。

## 数据口径

- **当前版本**：清单 **v2.0**（2026-12-18 分类重编 + 深度补充），**340 个规范仓库**（`VK-001`–`VK-340`），16 个能力域 `P00–P15`。
- **来源与沿革**：
  - v1.0（2026-12-18 首版）：由参考清单的 308 个 GitHub 链接条目去重合并为 306 个规范仓库；合并 `AIDC-AI/Pixelle-Video → ATH-MaaS/Pixelle-Video`、`comfyanonymous/ComfyUI → Comfy-Org/ComfyUI`，修正 `hakanensari/openmoji → hfg-gmuend/openmoji`。
  - **v2.0（当前）**：把原「一～二十节」条目按工作流落点重编为 P00–P15；新增 **34 个** 2026-12-18 GitHub 深度检索项目（`VK-307`–`VK-340`，`orig_ref = DEEP-2026-12-18`），覆盖 Blender/多引擎、3D 后处理、故事导演/分镜 Skill、镜头边界检测与 OCR QA、TTS/声音克隆、开源视频模型等。
- **字段**：每个仓库包含 `id`、`full_name`、`url`、`category`（P00–P15）、`source_major`/`orig_ref`（来源）、`stars`、`license`、`license_bucket`、`note`（能力/用法摘要）、`adopt_tip`（采用提示）、`layer`、`pushed_at`、`supplemented` 等。完整字段见 `projects.json` 首条记录。
- **星标/许可取数**：新增 34 项与 306 基线的补充项来自 2026-12-18 GitHub API / Search；星标与许可为快照，会随时间变化。GitHub API 的 `NOASSERTION` 不可当作授权；本数据中「未声明」项只作候选/灵感。
- **许可是快照，不是法律意见**：`未标注/未声明` + `未声明/需核对` + `自定义/非OSI` 合计 **91/340（26.8%）**；另有 GPL/AGPL/LGPL、CC-BY、OFL 等义务。安装、下载、二次分发或商用前必须自行核对当前 LICENSE 与义务，详见 `reference-archive.md` 的许可提示。

## 分类总览（340 个规范仓库）

| 分类 | 能力域 | 数量 |
|---|---|---:|
| P00 | 整片 Skill 与生产方法 | 46 |
| P01 | 渲染引擎与工程底座 | 13 |
| P02 | 动效 / 组件 / 模板 / 图形库 | 60 |
| P03 | 风格 / 视觉参考 / 设计原则 | 14 |
| P04 | AI 提示词与生图 / 生视频 | 11 |
| P05 | 运镜与镜头语言 | 13 |
| P06 | 转场 / 着色器 / 后期 | 18 |
| P07 | 画幅 / 版式 / 竖屏 / 封面 | 7 |
| P08 | 画质 / 编码 / 超分 / QA | 17 |
| P09 | 帧率 / 插帧 | 8 |
| P10 | 配乐 / 音乐 / 节拍 | 22 |
| P11 | 配音 / TTS / 声音克隆 | 34 |
| P12 | 音效 / Foley / 混音素材 | 20 |
| P13 | 字幕 / 对齐 / 口型 | 13 |
| P14 | 素材 / 字体 / 图标 / 3D / 配色 | 20 |
| P15 | 剪辑 / 自动化 / 卡点剪辑 / 流水线 | 24 |
| **合计** | **全部规范仓库** | **340** |

## 在工作流里怎么用

阶段 4（影院级资产深挖与选型）不是“只查 P02 常用库”，而是按当前故事（`narrative_arc.md`）+ **8 项需求** + `director_plan.json` + 分镜 + `toolchain_plan.json`：

1. 从本目录全量 340 条中做能力标签检索（按阶段/能力域，不默认全装）；
2. 把命中候选与本机素材、HyperFrames registry、Look Kit 同池；
3. 深读并拆出可复用的 `subcomponent`（不要求整仓采用）；
4. 按**电影感/立体感/记忆点六维评分**排序（电影感与立体感增益 30 / 叙事与镜头节奏适配 20 / 风格母题统一 15 / 可控性与可组合 15 / 记忆点与回扣 10 / 落地成本与性能 10）；许可/付费先过资格门槛；proof 必须验证空间层次/镜头运动/光影质感/记忆符号表现；
5. 产出 `needs.md → candidates.json → scoring.json → chosen_assets.json → scan_coverage.json → proof/`。

## 如何更新

1. 只改**唯一数据源** `projects.json`：给新仓库分配下一个 `VK-xxx`、`category`、`stars`、`license`、`license_bucket`、`note`、`adopt_tip`、`orig_ref` 等；同步更新 `projects.csv`（或由维护者用 `开源项目归档/export_reference.py` 重新导出清单/归档/CSV/仓库副本）。
2. 不要手改 `reference-projects.md` / `reference-archive.md` 或中文名清单副本而不改 JSON；`scripts/check_repo.py` 会校验副本与仓库目录一致以及计数（340 / 16 类 / 91 风险）。
3. 对许可不明的新项目：只标候选/灵感，不得默认列为可用或已授权；外部项目不随本仓库分发。
4. 在 `CHANGELOG.md` 记录数据变更。

> 本仓库只索引外部项目，不随仓库分发任何第三方源码、模型或素材；各项目版权与许可归其作者。
