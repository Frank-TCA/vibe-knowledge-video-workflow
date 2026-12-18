# Vibe知识大赏 · 爆款视频创作工作流

> 把一段文案，做成**有视频感、可复现、可迭代**的知识短片：从爆款改写、全量开源资产选型、重拍驱动分镜、A/B 样片到发布后复盘。

[![version](https://img.shields.io/badge/version-v1.0.0-blue.svg)](#版本)
[![license](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![status](https://img.shields.io/badge/status-active-success.svg)](#)

这个仓库是一套可直接被 **DeepSeek Harness（DSH）** 加载的 Skill，同时也是一份可独立阅读的视频创作制作规范。它不是“视频模板合集”，而是把**爆款逻辑、镜头语法、声音设计、全量开源选型、确定性验收**串成一条可审计的生产线。

- **非官方项目**：与 Vibe知识大赏 主办方、抖音及任何被引用项目均无隶属关系。
- **默认零付费**：默认只用纯代码 + 本机已装技能/素材 + CC0/已授权资源；付费 API、外部下载、未声明/自定义许可项目必须另行获得明确同意。

---

## 目录

- [为什么需要它](#为什么需要它)
- [工作流总览](#工作流总览)
- [12 个阶段](#12-个阶段)
- [核心硬规则](#核心硬规则)
- [仓库结构](#仓库结构)
- [快速开始](#快速开始)
- [模板、Schema 与校验](#模板schema-与校验)
- [开源项目归档数据](#开源项目归档数据)
- [文档索引](#文档索引)
- [版本](#版本)
- [贡献与许可](#贡献与许可)

---

## 为什么需要它

普通的 AI/代码视频容易变成“会动的 PPT”：一句一屏、同一版式、固定机位、字幕淡入、每镜一样长。这个工作流针对这些失效模式，给出了可执行的硬约束：

- **先改写，再谈视频**：爆款方案先于 14 项视频需求；评分必须引用原文，不允许“感觉很强”。
- **视频感可执行**：每镜景别/构图/主体动作/背景运动、持续运动层、视觉峰值、转场与声音设计都有量化门槛。
- **重拍驱动**：配乐先测出 **BPM、拍号、每条重拍时间**；**画面每变一次都落在重拍上（误差 ≤1 帧，对齐率 100%）**，样片与全片同标准。
- **全量资产深挖**：阶段 4 对本仓库整理的 **306 个规范开源仓库 + 本机/registry** 同池检索、拆解、六维评分，取 eligible 最高分，并留完整选择记录。
- **A/B 与传播力**：传播力/留存评分、钩子/标题/封面 A/B、发布后 24–72h 数据回写，构成可迭代闭环。
- **确定性交付**：分镜是唯一事实来源；yaml/json 校验、重拍对齐、缓存依赖哈希、同帧重渲像素差 0；封面/标题/出处/源码完整交付。

---

## 工作流总览

```mermaid
flowchart TD
  A["收到文案"] --> B["⓪ 爆款改写方案<br/>五维制作分 + 传播力评分 · 推荐 · 换一批"]
  B --> G0["关口 0：选定方案"]
  G0 --> C["① 爆款改写成稿 rewrite.md<br/>留存曲线 · 记忆点 · 钩子 A/B"]
  C --> G1["关口 1：改写稿确认（报绝对路径）"]
  G1 --> D["② 视频需求确认 14 项<br/>逐题弹选 · 五维评分 · 最推荐"]
  D --> G2["关口 2：14 项全部确认 → brief.md"]
  G2 --> E["③ 事实核查 + 导演 + 分镜<br/>beatgrid/全部重拍 · rhythm_plan · shot-first storyboard<br/>必须 animatic · Look Kit"]
  E --> F["④ 全量资产深挖与选型<br/>306 仓+本机候选 → 六维评分 → primary/backups → proof"]
  F --> H["⑤ 音频轨<br/>bgm/sfx 全量 · 配音按前 5 镜试配"]
  H --> I["⑥ 前 5 镜冷开场样片 A/B<br/>sample_first5.mp4 / sample_first5_B.mp4"]
  I --> G3["关口 3：选 A/B 钩子 + 样片确认"]
  G3 --> J["⑦ 样片确认循环<br/>重走 14 项 · 任何变更重出受影响样片"]
  J -- "14 项全部锁定" --> G4["关口 4：锁定"]
  G4 --> K["⑧ 全片渲染<br/>补全 vo/final_mix · 缓存复用 · video_feel/production report"]
  K --> L["⑨ 多轮审片"]
  L --> G5["关口 5：成片预览确认"]
  G5 --> M["⑩ 交付包<br/>MP4 · A/B 封面/标题 · publish.md · experiments.json"]
  M --> N["⑪ 发布后复盘（24–72h）<br/>数据 → post_publish_review.md → 回写 Look Kit"]
```

> 详细文字流程见 [references/workflow.md](references/workflow.md)；可加载的 Skill 见 [SKILL.md](SKILL.md)。

---

## 12 个阶段

### ⓪ 爆款改写方案（关口 0）

- 收到文案第一件事是给 **2–3 套改写方案**，不先问视频规格。
- 每套含：结构编排、**视觉母题链**、**每 8–12s 视觉峰值规划**、开场钩子、口播/无口播适配、来源/许可/成本、五维制作分 + **传播力/留存评分**。
- 排序：**爆款综合分 = 五维制作总分 × 70% + 传播力留存评分 × 30%**；制作或传播 <60 不得推荐。
- 选项纯名称，末尾先 `换一批` 后 `自定义`；自定义同样评分，只有最高分可标推荐。

### ① 爆款改写成稿（关口 1）

产出 `rewrite.md`：原意保留表、钩子 A/B、结构重排、口播模式锁定、节奏提示、**留存曲线**、`memory_points[]`（≥2 类，含反常识金句或可截图知识装置之一）、待核查清单。

**交稿必须报绝对落盘路径 + 可点击 Markdown 链接**；未报视为未交稿。

### ② 视频需求确认 14 项（关口 2）

固定顺序：

**时长 → 风格 → 画幅 → 画质 → 帧率 → 配乐 → 配音 → 音效 → 剪辑节奏 → 动效 → 镜头语法 → 运镜 → 转场 → 交付物**

- 逐题弹选、不贴整张确认单、不跳题；每题推荐项置顶，可单步「采用推荐并下一题」，其他候选须标明与推荐不同的影响。
- 候选带来源、匹配理由、就绪/成本、许可付费状态、五维评分（内容契合 30 / 口播一致 20 / 前后协同 20 / 本机就绪 15 / 效果与成本 15）并明确最推荐。
- `换一批` 排除本题此前已出现的所有候选；池尽如实说明。
- 时长下限预检、配音↔口播模式联动、付费与许可红线见完整规则。

### ③ 事实核查 + 导演设计 + 分镜

- `facts.md` 逐条字段化：断言原文 → 来源 URL/资料名 → 检索日期 → 原文摘录 → 核定状态。
- 配乐确认后立即分析并写入 `beatgrid.json` + `downbeats.md`：BPM、拍号、`beats[]`、**全部 `downbeats[]` 时间**（`bar_index/time_sec/timecode`）。
- `rhythm_plan.json`：每 8–12s 视觉峰值 + **`change_budget[]`/`quiet_downbeats[]`**（每 20–30s 至少 1 个留白重拍）。
- `storyboard.json`（shot-first）：景别/构图/主体动作/背景运动/焦点/文字角色/retention_task/memory_point_refs/视觉峰值/母题前后状态/运动层/运镜/转场/SFX/重拍索引等。
- `hook_variants.json`（A/B 前 5 镜覆盖）、`look_kit.md`、`animatic/` 四段内部预演（开场前 5 镜/首高潮/中段 5–8s/收尾）。

### ④ 全量资产深挖与选型

- `needs.md` 从当前文案+14 项需求+分镜抽组件角色；**先盘点 Look Kit 可复用组件**。
- 扫描**全量 306 个规范开源仓库**（本仓库 `references/archive/projects.json` 中 16 个能力域）+ 本机素材 + HyperFrames registry，同池候选。
- 深读并拆出具体 `subcomponent`；按 **视频感六维评分**（视频感增益 30 / 镜头节奏适配 20 / 风格母题统一 15 / 可控性与可组合 15 / 记忆点峰值 10 / 落地成本 10）评分。
- 许可/付费是资格门槛；未获批不得作为 primary。合格候选中最高分为 `primary`，另留 1–2 个 backup + 代码 fallback；做 0.5–2s 小样 **proof**。
- 产出 `candidates.json`、`scoring.json`、`chosen_assets.json`、`scan_coverage.json`，仅把选中资产落 `04_assets/`。

### ⑤ 音频轨

- `bgm.wav`、`sfx.wav` 全量；用户自带音乐必须剪裁/补足到确认时长并在剪裁处 1.0–2.0s 淡出。
- 有配音时只先按 **前 5 镜总时长** 试配 `vo_sample.wav`（B 版有配音差异时 `vo_sample_B.wav`），取同长 BGM/SFX 片段混成 `mix_sample.wav`/`mix_sample_B.wav`。
- 样片锁定后补全 `vo.wav`、`final_mix.wav`（逐句哈希缓存）。

### ⑥ 前 5 镜冷开场样片 A/B（关口 3）

- **A = 推荐钩子，B = 备选钩子**；两版各取成片第 1–5 镜连续渲染。
- **样片时长 = 该版前 5 镜 `duration` 之和，不固定 10 秒。**
- 两版均须通过：重拍对齐 100%、镜头语法、反幻灯片必过项。
- 文件：`sample_first5.mp4` / `sample_first5_B.mp4` + `check.md` / `check_B.md`，交确认时必须报绝对路径可点击链接。

### ⑦ 样片确认循环（关口 4）

1. 先选 A/B 钩子；选 B 时合并 B 的前 5 镜覆盖字段并重验。
2. 逐项重走 14 项确认；有变更按影响映射重做（含阶段 4 重跑、重拍重排）。
3. **任何变更重出受影响的前 5 镜样片**（钩子/前 5 镜受影响则 A/B 都重出），新 `round-NN` 不覆盖旧样片。
4. 全部确认项锁定后才解锁阶段 8–11。

### ⑧ 全片编码与渲染

- 补全 `vo.wav`、`final_mix.wav`；HyperFrames 默认，Remotion 备选（注意许可）。
- 镜头级缓存 `manifest.json`（依赖哈希、`chosen_assets` 版本），只重渲失效镜头；样片与全片共享缓存。
- 输出 `video_feel_report.json` 与一页式 **`production_report.md`**（BPM/拍号/重拍摘要、downbeat_hit_ratio、镜长/静止/运动/文字卡、峰值间隔、选型 Top3、留存/记忆点检查、许可状态）。

### ⑨ 多轮审片（关口 5）

帧审/动效审/**画面变化-重拍对齐 100%**/留存与记忆点/响度/覆盖率/事实/对比度/安全框/无眉脚/反幻灯片审片；`video_feel_score ≥80`；成片预览确认后才出发布版。

### ⑩ 交付包

- 横屏主片 + 竖屏衍生；
- 每版 **2–3 张同风格封面候选，含 A/B 双主推各 1 张 + 至少 1 张备选**；
- `publish.md`：3 个标题候选（A/B 双主推 + 1 备选，以「Vibe知识大赏」开头 + #vibe知识大赏 @抖音科技，每条附实验假设/实验 ID）+ 置顶评论 CTA；
- 出处清单、QA 报告（`video_feel_report.json` + `production_report.md`）、工程源码；
- `09_growth/experiments.json`。

### 阶段 11 · 发布后复盘与数据迭代（发布 24–72h 后）

采集 2s 跳出、5s 完播、完播率、平均播放时长、互动率、封面点击等，按 A/B 实验对照写入 `09_growth/post_publish_review.md`；有效结论回写 `02_story/look_kit.md`、钩子库与模板。下一支片从阶段 0 重走流程。

---

## 核心硬规则

| 维度 | 规则 |
|---|---|
| 重拍驱动 | `downbeats[]` 逐条列出全部重拍；**每一次离散画面变化**（切镜第 1 帧/转场主变化中点/主视觉对象或版式入退场、变形、切换起点/关键数据或标题揭示起点）必须等于某个 `downbeats[k].time_sec`，误差 ≤1 帧；**样片与全片 `downbeat_hit_ratio = 100%`**（原 90% 卡点已废止）。连续缓动/持续层不算离散变化，但不得在非重拍启动新可见变化。重拍间隔目标 1.5–3s。 |
| 反幻灯片 | 平均镜长 2.2–3.5s、镜长标准差 ≥0.6s、最长镜 ≤5s（慢推 ≤6s）；连续同景别/构图 ≤2 镜、连续静态机位 ≤1 镜、任意连续无可感知运动 ≤1.5s；每镜运动层 ≥2、主动运动覆盖 ≥60%、纯文字卡 ≤25%（高密 ≤35% 须注明）；每 8–12s 一个视觉峰值（间隔 ≤14s）；转场规则见 workflow。 |
| 综合分 | `video_feel_score = 镜头语法25 + 动效编排20 + 节奏重拍20 + 空间质感15 + 声画协同20`，**≥80** 才交付。 |
| 留存 / 记忆点 | 阶段 0 传播力/留存评分 <60 不得推荐；`retention_curve.md` 覆盖 0–3s/3–8s/8.6s/每 15–20s 新钩子或奖励/结尾回扣或 CTA；`memory_points[]` ≥2 类且含反常识金句或可截图知识装置之一；阶段 9 复核。 |
| 音频 | -14 LUFS / 真峰 ≤ -1 dBTP；SFX 与动作误差 ≤1 帧；用户自带音乐 48kHz、样本数=确认时长×48000、裁剪处 1.0–2.0s 淡出、`|视频−音频时长| ≤1帧`、无爆音/超尾。 |
| 付费 / 许可 | 默认纯代码 + 本机已装 + CC0/已授权；付费 API、外部下载或安装、未声明/自定义许可项目须标注并事先取得明确同意；未声明许可不得进入 `04_assets/` 或成片；每个进入成片的素材/模型记录在 `00_input/授权与来源.md` 或 `brief.md`。 |
| 无页眉、无页脚 | 不设常驻顶/底信息栏、栏目名、Logo 水印、页码、日期、版权条、口号条、固定装饰边框或底栏；字幕按安全区显示，不属于页脚装饰。 |
| 资产选型 | 每个视觉组件角色有 needs → 全量 306 仓 + 本机候选 → 六维评分 → primary/backup + proof 的 selection 记录；主选为 eligible 最高分（不按 star 或本机就绪自动胜出）。 |
| 复现 | 同帧两次渲染像素差 0；缓存复用镜头的依赖哈希一致且 `changed_nodes.json` 可追溯。 |
| 交付路径 | `rewrite.md`、每轮样片 + 自查表必须报绝对路径 + 可点击链接；未报视为未交稿/未交样片。 |

---

## 仓库结构

```text
vibe-knowledge-video-workflow/
├─ README.md                          # 项目说明（本文件）
├─ SKILL.md                           # DSH 可直接加载的 Skill 入口
├─ LICENSE                            # MIT
├─ CHANGELOG.md / CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md / CITATION.cff
├─ THIRD_PARTY_NOTICES.md            # 第三方项目/商标与许可边界
├─ references/
│  ├─ workflow.md                     # 完整工作流规范（与主文档同步）
│  ├─ Vibe知识大赏视频创作开源项目参考清单.md
│  ├─ reference-archive.md            # 306 个规范仓库的分类归档（VK-001–VK-306）
│  ├─ project-analysis.md             # 清单深度分析与视频感优化报告
│  └─ archive/
│     ├─ projects.json                # 机器可读总表（推荐查询入口）
│     ├─ projects.csv                 # 电子表格版本
│     └─ README.md                    # 数据字段与统计口径
├─ schemas/
│  ├─ beatgrid.schema.json
│  ├─ storyboard.schema.json
│  └─ selection.schema.json
├─ templates/
│  ├─ brief.example.md  rewrite.example.md  retention_curve.example.md
│  ├─ look_kit.example.md  publish.example.md  experiments.example.json
│  ├─ beatgrid.example.json  storyboard.example.json
│  └─ selection/  needs.example.md  candidates.example.json  scoring.example.json
│                 chosen_assets.example.json  scan_coverage.example.json
├─ scripts/
│  ├─ check_beatgrid.py  check_storyboard.py  check_selection.py  check_repo.py
└─ .github/ISSUE_TEMPLATE/
```

> 使用 Skill 时，把整个仓库放到 DSH 的技能目录（如 `~/.dsh/skills/vibe-knowledge-video-workflow/`）即可；`SKILL.md` 位于根目录。

---

## 快速开始

### 前置条件

- **DeepSeek Harness（DSH）**：需要安装并启用该 Skill。
- 建议安装（按本机实际技能名）：`hyperframes`、`hyperframes-registry`、`hyperframes-cli`、`media-use`、`openmontage-video-knowledge`；按需 `remotion-*`。
- Python 3.10+（仅校验脚本需要，无第三方依赖）。
- ffmpeg/ffprobe（制作与校验音频/视频时需要）。

> 本仓库不捆绑任何模型、音频或字体二进制，也**不包含**第三方项目源码；唯一的外部项目信息是 `references/` 中的链接、许可与要点摘要。默认参考路线只需本机已有工具与 CC0/已授权素材。

### 安装 Skill

```bash
# 示例：把本仓库放入 DSH 技能目录（路径按你的 DSH 环境调整）
git clone <your-fork-url> ~/.dsh/skills/vibe-knowledge-video-workflow
# 或直接复制本仓库目录到 ~/.dsh/skills/vibe-knowledge-video-workflow
```

Windows：`%USERPROFILE%\.dsh\skills\vibe-knowledge-video-workflow\`。

### 触发使用

打开 DSH，把文案贴进来即可，例如：

> 用 Vibe知识大赏 工作流，把这段文案做成一条知识短片：`<文案>`。先给我爆款改写方案，不要先问视频需求。

Skill 会从阶段 0 开始：2–3 套改写方案 → 由你选定 → `rewrite.md` → 14 项需求确认 → 分镜/选型/音频 → 前 5 镜 A/B 样片 → 确认循环 → 全片渲染 → 审片 → 交付 → 发布后复盘。

### 项目目录约定

工作流运行期生成的工程目录（**不应提交到本仓库**；`.gitignore` 已忽略 `project-*/`）：

```text
project-<slug>/
├─ 00_input/ copy.md 授权与来源.md
├─ 00_brief/ brief.md options_seen.json
├─ 01_rewrite/ schemes.json rewrite.md retention_curve.md facts.md coverage.json
├─ 02_story/ visual_style.md rhythm_plan.json storyboard.json hook_variants.json look_kit.md animatic/
├─ 03_preview/ round-01/…round-NN/（sample_first5.mp4、sample_first5_B.mp4、check.md、check_B.md、changed_nodes.json）
├─ 04_assets/ selection/（needs/candidates/scoring/chosen_assets/scan_coverage/proof）+ icons/ fonts/ textures/ images/ bgm/ sfx/ vo/
├─ 05_audio/ doc/beatgrid.json doc/downbeats.md bgm.wav sfx.wav vo_sample.wav vo_sample_B.wav mix_sample.wav mix_sample_B.wav vo.wav final_mix.wav
├─ 06_video/ index.html compositions/… cache/manifest.json
├─ 07_qa/ frames/ review.md metrics.json video_feel_report.json production_report.md
├─ 08_export/ master_16x9.mp4 vertical_9x16.mp4 cover_*.png publish.md
└─ 09_growth/ experiments.json post_publish_review.md
```

---

## 模板、Schema 与校验

| 文件 | 用途 |
|---|---|
| `templates/brief.example.md` | 14 项确认结果、约束、目标受众/平台与 A/B 设置 |
| `templates/rewrite.example.md` | 改写稿结构：原意保留表、钩子 A/B、留存曲线、记忆点 |
| `templates/look_kit.example.md` | 系列 Look Kit 模板 |
| `templates/publish.example.md` | 标题 A/B/C、封面 A/B 主推+备选、置顶评论、实验 ID |
| `templates/retention_curve.example.md` | 留存曲线、伏笔、记忆点映射 |
| `templates/experiments.example.json` | A/B 发布实验登记 |
| `templates/beatgrid.example.json` | 节拍网格示例（BPM/拍号/beats/全部重拍/能量峰/sections） |
| `templates/storyboard.example.json` | shot-first 分镜示例（含 `retention_task`、`memory_point_refs`、重拍/变化字段） |
| `templates/selection/*` | 阶段 4 全量选型：`needs` → `candidates` → `scoring` → `chosen_assets` → `scan_coverage` |
| `schemas/*` | JSON Schema 2020-12：beatgrid / storyboard / selection |
| `scripts/check_beatgrid.py` | 校验 beatgrid：BPM、拍号、beats、重拍逐条存在且递增、timecode 格式 |
| `scripts/check_storyboard.py` | 校验分镜字段、景别/构图连续性、运动层、变化事件/重拍索引、memory points |
| `scripts/check_selection.py` | 校验选择记录：eligibility、六维分数、primary 是否 eligible 最高分、许可门禁 |

运行示例：

```bash
python scripts/check_beatgrid.py templates/beatgrid.example.json
python scripts/check_storyboard.py templates/storyboard.example.json
python scripts/check_selection.py templates/selection/scoring.example.json
```

> 校验脚本只依赖 Python 标准库（无 pip 依赖）；它们是工作流 QA 的**起点**，不替代渲染后对成片的抽帧与音频测量。

---

## 开源项目归档数据

`references/archive/projects.json` 从原清单中的 **308 个 GitHub 链接条目**去重合并后得到 **306 个规范仓库**（合并 `AIDC-AI/Pixelle-Video → ATH-MaaS/Pixelle-Video`、`comfyanonymous/ComfyUI → Comfy-Org/ComfyUI`，修正 `hakanensari/openmoji → hfg-gmuend/openmoji`）。每个仓库带归档编号 `VK-001`–`VK-306`、主分类 P00–P15、星标/许可、原清单出处、用途要点与初筛提示。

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

> **许可提醒**：其中 88/306 个仓库（28.8%）为未标注、未声明或自定义/非 OSI 许可；清单中的星标与许可来自原清单或 2026-12-18 GitHub API 补充，只是归档快照，不构成法律意见。任何外部仓库在安装/下载/商用前都必须由你核对当前 LICENSE 并遵守其条款；本仓库不重新分发这些项目的源码。详见 [references/archive/README.md](references/archive/README.md)。

---

## 文档索引

- [SKILL.md](SKILL.md) — DSH Skill 入口（加载后按阶段执行）
- [references/workflow.md](references/workflow.md) — 完整工作流规范
- [references/Vibe知识大赏视频创作开源项目参考清单.md](references/Vibe知识大赏视频创作开源项目参考清单.md) — 原始参考清单（附每节分类）
- [references/reference-archive.md](references/reference-archive.md) — 306 个仓库的分类归档全表
- [references/project-analysis.md](references/project-analysis.md) — 清单深度分析、视频感优化与确认项建议
- [references/archive/README.md](references/archive/README.md) — 归档数据字段、口径与更新方法
- [CHANGELOG.md](CHANGELOG.md) — 版本记录
- [CONTRIBUTING.md](CONTRIBUTING.md) — 如何提交参考项目、模板或规则改进

### 第三方与商标声明

- 仓库中列出的 GitHub 项目仅作为外部参考与选型数据，**不随本仓库分发**；各项目版权与许可归其作者所有。
- “Vibe知识大赏”、抖音及其他名称/商标归其各自权利人所有；本项目非官方、无隶属或背书关系。
- 如某个项目的许可或信息有变更，以该项目当前仓库为准。

---

## 版本

- 当前版本：**v1.0.0**（2026-12-18）
- 发布范围：完整工作流规范 + DSH Skill + 306 项目分类归档 + 模板/示例/Schema/校验脚本
- 详细变更见 [CHANGELOG.md](CHANGELOG.md)

---

## 贡献与许可

欢迎通过 Issue / Pull Request 贡献：

- 新的开源项目参考（必须附：项目链接、许可、可直接验证的能力/示例、与现有 306 条不重复的理由）；
- 工作流、模板、Schema 或校验脚本的改进；
- 真实制作案例中的踩坑与复盘。

提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)；参与即表示同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

本项目采用 **MIT License**，详见 [LICENSE](LICENSE)。被引用的第三方项目不适用本项目的 MIT 许可，请各自核对。
