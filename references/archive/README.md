# 归档数据说明（`references/archive/`）

本目录是参考项目清单的结构化版本，方便按能力域、许可、星标或关键词检索。数据与 `references/reference-archive.md`、`references/Vibe知识大赏视频创作开源项目参考清单.md` 配套。

## 数据口径

- **源清单**：`references/Vibe知识大赏视频创作开源项目参考清单.md`（2026-12-18 更新版，507 行；原 18 节 + 第 19 节 10 个需求维度 95 条增补 + 第 20 节选型速查）。
- **解析结果**：308 个 GitHub 链接条目（含表格与列表）；按规范仓库名合并 2 组别名并修正 1 个迁移链接后，得到 **306 个规范仓库**。
  - `AIDC-AI/Pixelle-Video` → `ATH-MaaS/Pixelle-Video`
  - `comfyanonymous/ComfyUI` → `Comfy-Org/ComfyUI`
  - `hakanensari/openmoji`（GitHub API 404）→ 按现行仓 `hfg-gmuend/openmoji` 归档
- **字段**：每个仓库包含 `id`（VK-001–VK-306）、`full_name`、`url`、`category`（P00–P15）、`source_major`/`orig_ref`（原清单出处）、`stars`、`license`、`license_bucket`、`note`（原清单要点/用途）、`adopt_tip`（采用提示）、`layer`、`supplemented`（星标/许可是否由 GitHub API 补充）等。完整字段见 `projects.json` 首条记录。
- **更新时间**：2026-12-18。原清单未给出星标/许可的 27 个条目通过 GitHub API 补充；其余数据直接来自原清单。GitHub API 的 `NOASSERTION` 归入「未标注/未声明」，不是授权声明。
- **许可是快照，不是法律意见**：其中 88/306 个仓库为未标注/未声明/自定义/非 OSI 许可；另有 copyleft/AGPL/GPL 等项目。安装、下载、二次分发或商用前必须自行核对当前 LICENSE 与义务，详见 `reference-archive.md` 的许可提示。

## 分类总览（306 个规范仓库）

| 分类 | 能力域 | 数量 |
|---|---|---:|
| P00 | 整片 Skill 与生产方法 | 42 |
| P01 | 渲染引擎与工程底座 | 9 |
| P02 | 动效/组件/模板/图形库 | 55 |
| P03 | 风格/视觉参考/设计原则 | 11 |
| P04 | AI 提示词与生图/生视频 | 9 |
| P05 | 运镜与镜头语言 | 13 |
| P06 | 转场/着色器/后期 | 17 |
| P07 | 画幅/版式/竖屏/封面 | 7 |
| P08 | 画质/编码/超分/QA | 12 |
| P09 | 帧率/插帧 | 8 |
| P10 | 配乐/音乐/节拍 | 22 |
| P11 | 配音/TTS/声音克隆 | 29 |
| P12 | 音效/Foley/混音素材 | 20 |
| P13 | 字幕/对齐/口型 | 13 |
| P14 | 素材/字体/图标/3D/配色 | 18 |
| P15 | 剪辑/自动化/卡点剪辑/流水线 | 21 |

## 在工作流里怎么用

阶段 4（影院级资产深挖与选型）不是“只查 P02 常用库”，而是按当前故事（`narrative_arc.md`）+ **8 项需求** + `director_plan.json` + 分镜：

1. 从本目录全量 306 条中做能力标签检索；
2. 把命中候选与本机素材、HyperFrames registry、Look Kit 同池；
3. 深读并拆出可复用的 `subcomponent`（不要求整仓采用）；
4. 按**电影感/立体感/记忆点六维评分**排序（电影感与立体感增益 30 / 叙事与镜头节奏适配 20 / 风格母题统一 15 / 可控性与可组合 15 / 记忆点与回扣 10 / 落地成本与性能 10）；许可/付费先过资格门槛；proof 必须验证空间层次/镜头运动/光影质感/记忆符号表现。
5. 产出 `needs.md → candidates.json → scoring.json → chosen_assets.json → scan_coverage.json → proof/`。

## 如何更新

1. 在 `references/Vibe知识大赏视频创作开源项目参考清单.md` 增补项目条目（注明原清单章节、星标/许可、用途与来源）；
2. 更新 `projects.json` 与 `projects.csv`（或由维护者用归档 build 脚本重生成，并同步本文件与 `reference-archive.md`）；
3. 对许可不明的新项目：只标候选/核验中，不得默认列为可用或已授权；
4. 在 `CHANGELOG.md` 记录数据变更。

> 本仓库只索引外部项目，不随仓库分发任何第三方源码、模型或素材；各项目版权与许可归其作者。
