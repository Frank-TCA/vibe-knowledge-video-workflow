# 叙幕Vibe视频创作工作流

> **v1.6 · 叙事驱动 / 电影感 / 多引擎 / 镜头连续性 / 故事演出 / 反伪 PPT / 340 仓参考库版**：把一段文案，做成**有故事线、强立体感、强电影视觉感、强记忆点、去 PPT 感**的知识短片，并用 A/B 样片与发布后数据持续迭代。

[![version](https://img.shields.io/badge/version-v2.3.0-blue.svg)](#版本)
[![license](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

本项目是一套可被 **DeepSeek Harness（DSH）** 直接加载的 Skill，也是可独立阅读、可验证的视频创作生产规范。它不是“模板合集”，而是把**叙事弧线、故事母题、导演镜头语言、声音设计、导演主导的参考资产判断（开源仅参考）、确定性验收**串成一条可审计的生产线。

- **非官方项目**：与 Vibe知识大赏 主办方、抖音及任何被引用项目均无隶属关系。
- **默认零付费**：默认纯代码 + 本机已装技能/素材 + CC0/已授权资源；付费 API、外部下载、未声明/自定义许可项目必须另行获得明确同意。

---

## 为什么是 v1.1

v1.0.0 解决了“可执行、可复现、可审计”；v1.1 进一步把目标函数钉死为 **去 PPT 感、有明确故事线、强立体感、强电影视觉感、强记忆点、能成为爆款**：

1. **爆款改写方案的核心是叙事弧线**：每套方案必须给出故事母题、主角/处境/欲望/阻力/代价、完整七拍弧线、张力/情绪曲线、**冲突 / 画面证据 / 情绪转折 / 记忆符号**四要素；缺关键拍或纯信息罗列不得推荐。评分第一维为 **叙事弧线力 30/100**，另有 **传播力/留存 100 分**，按 `制作六维×70% + 传播力×30%` 排综合分。
2. **视频需求确认当前为 9 项（v1.4 恢复音效）**：`视频时长 → 视觉风格 → 画幅 → 画质 → 帧率 → 背景音乐 → 口播音色 → 音效 → 交付物`。剪辑节奏、动效、镜头语法、运镜、转场 5 项技术题由阶段3导演组自动决策。
3. **导演语法由阶段 3 故事导演组自动决策**：写入 `02_story/director_plan.json`（叙事时间轴、记忆符号出现计划、`visual_grammar`、`cinematic_depth`、`sound_design`、`mode_grammar`），仍受全部硬门槛与审片约束；用户通过样片/成片意见返修。
4. **强立体 / 强电影视觉成为硬门槛**：默认 `spatial_depth ≥2.5D`；每镜 `depth_layers ≥3`；≥60% 镜头含前景遮挡/分层视差/景深/体积光/尺度层次之一；每 30s ≥1 个 hero 镜头；连续平光/无景深/无运动层 ≤2 镜；所有镜头必须写 `lighting` 与 `lens`；`video_feel_score` 权重升级为 镜头语法与叙事目的 20 + 动效编排与持续运动 15 + 节奏与重拍 15 + **空间立体与电影视觉 25** + 声画协同 15 + **记忆符号与回扣 10**（≥80）。
5. **双模式纪律落地**：**有口播**（每句≤18–25 汉字、一意一句、每 10–15s 新悬念/证据/转折、关键句前后 0.3–0.8s 停顿、字幕只留关键词/关键数字/结论、画面不逐字配图）与 **无口播**（一镜一信息、改写句 100% 上屏且≥2.2s/句、主副字幕层级+图形化知识装置、音乐/音效/画面证据承担叙事、禁止图片轮播/文字堆砌/无动作静镜）。
6. **记忆符号 `memory_symbol`**：一个简单、可重复≥3 次、有变化（初始→形变→回报态）、可截图、可口播的核心符号；贯穿开头/中段/结尾，主视觉封面与至少 1 个标题/置顶评论复用。配 ≥2 类 `memory_points[]`（含反常识金句或可截图知识装置之一）。

> **外部方法论参考（取长补短）**：豆包文章《知识视频爆款制作方法》— https://www.doubao.com/thread/xjZ0Qesqfy2IH8Nxh 。本工作流借鉴其“冲突 / 画面证据 / 情绪转折 / 记忆符号”“故事母题公式”“镜头表六问”“有口播/无口播双模式纪律”等思路，并与本项目的可执行硬门槛融合；原文为外部资料，本仓库不复制其正文，也不代表其作者或平台背书。该链接为外部第三方页面，请注意核实内容并遵守其条款。

---

## v1.2 新增：多引擎工具链按场景选择

不在开工时锁死单一引擎。阶段 4 在资产选型的同时，根据**每镜的叙事任务 + 立体/电影/记忆点需求 + 本机真实工具 + 许可/成本 + 团队复用**选择主时间线和每镜路由，写入 `02_story/toolchain_plan.json`：

| 实际场景 | 首选工具/引擎 | 说明 |
|---|---|---|
| 2D/2.5D 动字、数据图表、流程图、转场、字幕、快速迭代 | **HyperFrames（默认主时间线，Apache-2.0）** | HTML/CSS/SVG/Canvas/GSAP，逐帧确定性，可嵌 Three.js canvas、引入 Blender 预渲素材 |
| 已有 React 工程/组件库、复杂 UI/状态复用 | **Remotion（备选主时间线）** | 个人/小团队 MIT；**>3 人公司商业使用需授权**；无复用收益不选，不维护两个主时间线 |
| 实时 3D/2.5D 空间、相机环绕/推近、景深、shader、粒子、3D 模型/数据、强立体 hero 镜头 | **Three.js（MIT）** | 嵌入 HyperFrames/Remotion 同一 HTML 时间线并显式时间驱动，或同参预渲；性能超限降级 2.5D / Blender 预渲 |
| 离线高保真 hero 镜头：光线追踪/全局光、体积光/雾、玻璃金属布料、复杂几何、物理/流体/烟雾仿真 | **Blender（预渲素材）** | 预渲 PNG 序列或带 alpha ProRes/WebM 引入主时间线；不直接做样片主时间线；显式估算渲染时间；GPL 工程/脚本义务自查 |
| 参考效果/资产（仅参考） | **340 参考池 + 本机/registry + Look Kit（阶段0/4全量检索参考）** | 开源资产仅参考，不强制评分/采用；**全量检索参考是硬要求**；导演在完整参考基础上最终决定采用/优化/自研/弃用；许可资格；关键选择可做 proof；`engine_compatibility` 明确列可用引擎 |

- **允许混合**：如 HyperFrames 主时间线 + Three.js 嵌入 S03/S04 + Blender 预渲 hero 镜头素材（如已安装且获批）。
- **必须记录**：`master_engine`、`master_engine_why`、`master_license_status`、`local_probe`、`shot_routes[]`（`engine, integration_mode, purpose, asset_ids, render_cost_estimate, local_ready, license_status, fallback_engine`）、`external_tools`、`proof_refs`、`decision_basis`、`fallback_plan`。
- **必须 proof**：每种拟用引擎/混合路线至少对目标镜头做一个 0.5–2s 低清 proof（Blender 可低采样/单帧短段、Three.js 嵌 HTML、Remotion 仅所需组件），验证立体/电影/记忆点且不破坏可读/安全框/重拍对齐；不达标换 fallback。
- **真实环境**：先探测已装工具/版本/路径；不得声称未安装引擎可用；缺失工具或付费/授权先取得同意，否则走已记录 fallback。
- **混合一致性**：一个主时间线最终合成；子渲素材标 `start_sec/duration_sec`，统一帧率/分辨率/色彩/透明通道/重拍对齐；引擎/工具版本进缓存依赖；路线变更重出受影响镜头/样片；实际路线/fallback 统计进 `production_report.md`。
- **原则**：工具为叙事/强立体/电影感/记忆点/爆款服务，不为用工具而用——简单 2D/图表不强行上 3D，重 3D/光影/仿真不硬用 2D 糊弄。

---

## 最新调整：v2.3.0 运行门禁闭包 / 关口账本 / 真实 animatic / 帧级实测 / 故事谱系

v2.3.0 按上一轮自检建议，把重点从“再加规则”转到“现有规则真实可验证的闭包”：

| 优化 | 新产物/校验 | 防什么问题 |
|---|---|---|
| **关口账本** | `00_brief/gates.json`（模板 `gates.example.json`）；bundle 强制 gate0–5 状态、`confirmed_by` 必须真实用户、stage4/6 要求 gate3 `artifact_hash`==实际 `storyboard.json` sha256、stage9 要求 gate4 confirmed | 跳过关口、用户没确认就往下跑、把 AI 自动确认写成用户确认 |
| **bundle 全闭包** | 阶段3强制：run_state/gates/budget_preflight/story_actions/reference_scan_stage0/facts/visual_style/director_plan/rhythm_plan/dramatization_plan/storyboard.json+md/continuity_matrix/hook_variants/look_kit/toolchain_preflight/animatic_manifest/beatgrid；阶段4强制 toolchain_plan；阶段6强制真实 sample MP4≥2 + check*.md；阶段9强制 measured_metrics、OCR可读性、production_report、review_receipt、全片 MP4 | 只靠核心子集过关、缺导演计划/节奏/Look Kit/animatic/beatgrid 也能 PASS |
| **真实 animatic** | `02_story/animatic/animatic_manifest.json`（≥4段：开场前5镜/首高潮/中段5–8s/收尾 + 6–10张关键 stills）；`check_animatic_manifest.py --project-root`；关口3回执必须给 MP4+关键帧路径/链接 | 用户只看文字分镜确认、实际镜头不动/不像电影 |
| **故事谱系** | `scripts/check_story_lineage.py`：stage1 `story_actions` → stage3 `dramatization_plan` → `storyboard` 的 beat 数/顺序/beat_id/beat_function 一致，visible_action/consequence/before→after 不被偷换，shot 映射一致 | 阶段1批准的故事到阶段3被换成另一套 |
| **参考转译** | 阶段0/4 `reference_translations[]` ≥3条：`ref_id/mechanism/applied_to_shots/translation/decision`；ref_id 必须在 reference_hits | 全量340仓检索变成列项目名打卡 |
| **帧级实测** | `scripts/measure_render.py` → `07_qa/measured_metrics.json`（motion_energy/moving_ratio、边界 pixel_diff/hist_similarity）；audit 需 `measured_metrics_hash`；`check_anti_ppt.py --measured`；stage9 bundle 强制 | 反伪PPT指标只手填/纯自述 |
| **预算预检** | `00_brief/budget_preflight.json`（模板 `budget_preflight.example.json`）阶段3强制 | 自动重渲/付费/安装超预算失控 |
| **学习闭环** | `09_growth/lessons.json`（模板 `lessons.example.json`）：真实指标 + lessons + writeback；阶段0读取历史 | 复盘只写散文，不回写 |
| **阈值单一源** | `config/thresholds.json`；`check_anti_ppt.py` 从此加载；`check_repo.py` 检查旧阈值字面残留 | 文档/脚本阈值互相矛盾 |

- **v2.2.1 关口规则不变**：关口3/4/5仍必须向用户发回执并请用户确认；用户确认后立即自动继续下一阶段，不再问“要不要继续”。本版不把任何关口改成内部自检自动放行。
- 阶段3 animatic 不是阶段6样片，不替代关口4；阶段4/6/9 的 bundle 失败自动修复最多3轮；真实阻断/用户明确指令才停。
- 新增模板：`gates.example.json`、`animatic_manifest.example.json`、`measured_metrics.example.json`、`budget_preflight.example.json`、`lessons.example.json`；`config/thresholds.json`。
- 示例与 smoke tests：`check_repo.py` 已接入新脚本/模板/旧阈值 lint；`check_antippt.py` 阈值为 v2.3.0 配置。

## 最新调整：阶段2 brief 确认后连续执行 + 保留人工关口（v2.2.1，纠正 v2.2.0）

> **v2.2.1 纠正：关口0/1/2/3/4/5 全部保留；关口3（分镜采用/修改）、关口4（样片 A/B 采用/修改）、关口5（成片预览确认）仍必须向用户发回执并请用户确认，不得改成内部自检节点或自动放行。**
>
> 用户要求的「工作流不要断/不要退出任务」= **不得在阶段中途半途而废、不得只写一半文件就结束、不得在未到关口/未发回执时退出；到达正式关口时停下来向用户提问并等待回复；用户确认后立即自动继续到下一个关口，不得再要用户额外说“继续”。**

- **阶段2 brief 确认后（阶段3→阶段10 自动推进，到正式关口停下等用户确认，阶段中途不得退出）**立即写 `00_brief/run_state.json`（`brief_confirmed=true, auto_continue=true, current_stage="3", target_stage=10, pending_gate="gate3", stop_only_on=["user_gate_confirmation","explicit_user_instruction","true_blocker"]`；模板 `templates/run_state.example.json`）。
- **阶段3**：自动连续完成全部阶段3产物（不得只写 `storyboard.json` 就停），通过 `check_project_bundle.py --stage 3`（FAIL 自动修复最多3轮）→ 发《分镜落盘回执》+ **【关口3】是否采用/修改**，等用户回复；用户确认后立即自动进入阶段4/5/6，不再问“继续”。
- **阶段4→6**：自动完成全量参考/导演决策/工具链 proof/音频轨/A-B 样片/样片级反伪 PPT 审计，通过 `--stage 4/6` → 发《样片落盘回执》+ **【关口4】采用 A（推荐）/B（对照）或修改**，等用户回复；确认后立即自动进阶段8全片渲染（不再逐项复核9项）。
- **阶段8→9**：自动完成全片渲染/真实切点/OCR/全片反伪 PPT 审计，通过 `--stage 9` → 发终审+ **【关口5】成片预览确认**，等用户回复；确认后自动出交付包/阶段10。
- **绝对禁止的退出任务**：阶段未完成就结束回复/停在半成品；缺 `storyboard.md` 等必填产物；未跑 bundle PASS 报完成；未发回执/未问正式关口就结束；用户确认关口后不自动继续而再问“要不要继续”；把关口3/4/5改成内部自检自动放行。
- **允许停下等待的只有**：(a) 正式关口已发回执并明确提问，等待用户确认；(b) 用户明确说暂停/停止/先做到X/修改X；(c) 真实阻断（需付费/购买/授权/外部下载/安装且无授权 fallback；缺用户独占源素材/录音/发布数据；事实/安全/法律/平台合规无法自行决定；用户改已确认 brief 关键项需新确认）。除此外不得中断。
- `gate3_mode=provisional`：阶段4 proof 不达标/fallback 降低画面表达 → 自动修/重做后**回关口3请用户重新确认**，不得静默改文字卡。
- `check_project_bundle.py` 仍强制校验 `00_brief/run_state.json`（brief_confirmed、auto_continue 等）；阶段3/4/6/9 关口前必须通过对应 bundle。
- 阶段0–2 仍为必要协作；阶段11发布后复盘用可用数据执行，不阻塞阶段10交付。

## 最新调整：音效确认新增候选项「不要音效」（v2.1.0）

- 阶段2 第 8 项 **音效** 的候选项现在必须包含 **`不要音效`**：
  - `不要音效（无任何 SFX；保留已选背景音乐；有口播则保留口播）`
  - 与电影冲击包 / 克制 UI 包 / 拟真环境包 / 本机 19 cue+Tone.js / CC0 库 / 开源生成并列。
- 选定「不要音效」后的规则：
  - `brief.md` 记 `音效 = 不要音效（SFX none）`
  - `director_plan.sound_design`: `enabled=false`、`sfx_events=[]`、`sfx_layer=[]`，不编排 whoosh/riser/hit/foley/air
  - `storyboard`: 每镜 `sfx_layer=[]`、`sfx=[]`；`sound_bridge` 可用 BGM 重拍/口播停顿/静默
  - 阶段5 不生成 `sfx.wav`，混音只用 `bgm.wav` +（有口播）`vo`，`mix_sample.wav` / `final_mix.wav` 同
  - 阶段6/8/9 豁免“带声效转场”、`SFX命中≥90%`、`主转场 whoosh/riser`、视觉峰 hit/foley；改查 BGM/口播重拍对齐、画面运动/剪辑强调与响度
  - 不得为了“过检”偷偷生成 SFX

## 最新调整：v2.0.0 实现一致性硬审计 + 故事演出前置

这一版直接修复上一轮自检列出的 P0/P1/P2 问题：**从“自填 JSON 合规”升级为“真实文件/哈希/插桩证据/交叉校验/运行时 bundle 强制”**。

### 新增硬门槛

| 阶段 | 新产物 | 强制校验 |
|---|---|---|
| 0–1 | `01_rewrite/story_actions.json`（七拍每拍 actor/desire/obstacle/visible_action/reaction/consequence/before→after/proof/visual_type/screen_text_role + director_decision） | `scripts/check_story_actions.py` |
| 0 | `reference_scan_stage0.json` 的 VK/name 必须真实存在于归档，per_scheme_refs 必须来自 reference_hits | `scripts/check_reference_scan.py` |
| 3 | `02_story/toolchain_preflight.json`（逐镜技术可行性预检；proof_needed/blocked/medium/high risk → `gate3_mode=provisional` + `return_to_gate3_if_downgraded=true`） | `scripts/check_toolchain_preflight.py --storyboard ...` |
| 4 | `scan_coverage.json` 必须含 `reference_hits≥3`（VK 校验）+ `director_decision_file` + `reference_basis` | `scripts/check_reference_scan.py` |
| 6（关口4前） | **样片级反伪 PPT 审计**：`07_qa/sample_render_trace.json` + `07_qa/sample_anti_ppt_audit.json`（scope=sample） | `scripts/check_anti_ppt.py` |
| 8–9 | `render_trace.json` v2 证据（真实 `storyboard_hash`、`instrumentation{mode,evidence_files}`、逐镜 `consumed_evidence`、真实 renderer/proof/frames）；`anti_ppt_audit.json` 必须有真实 hash、`scene_cuts`、`independent_review`、`muted_review` | `check_anti_ppt.py ... --dramatization ... --video-feel ... --project-root ...` |

### 运行时唯一入口

每个关口/回执前必须运行：

```bash
python scripts/check_project_bundle.py <project_dir> --stage 3   # 关口3前（分镜锁定）
python scripts/check_project_bundle.py <project_dir> --stage 4   # 阶段4全量参考/导演决策
python scripts/check_project_bundle.py <project_dir> --stage 6   # 关口4前（样片级审计）
python scripts/check_project_bundle.py <project_dir> --stage 9   # 关口5前（全片审计）
```

未通过不得发对应回执、不得提问采用/确认、不得解锁下一阶段。

### v2.0.0 阈值收紧

- `distinct_layout_count ≥ min(8, max(4, ceil(shot_count×0.25)))`
- `max_template_share ≤25%`
- `max_same_layout_run ≤2`
- `pure_text_card_ratio_measured ≤15%`
- `headline_card_ratio_measured ≤12%`
- `background_only_motion_ratio ≤20%`
- `hero_motion_shot_ratio ≥60%`
- `boundary_visual_match_ratio ≥85%`
- `depth_layers_measured_avg ≥3.0`（每镜 `depth_layers_real≥3`）
- `dramatized_shot_ratio ≥75%`
- `max_visible_story_event_gap_s ≤10s`
- `video_feel_score ≥85`（唯一终审分数来源 = `anti_ppt_audit.video_feel_score`；`video_feel_report` 必须一致）

### 其他

- `dramatization_plan.scenes`：每场 3–5 镜（收尾小场可 2 镜），校验器现在强制；`visible_action` 禁用词扩展，禁止“字幕/口播”充当 proof。
- `storyboard.md` 仍强制表格连续无空行；`check_project_bundle.py` 还会核对 md 是否覆盖 storyboard.json 的全部 shot_id（防过期/漏镜）。
- 独立审片：`independent_review` 必须真实独立审片者/独立子会话并落盘证据；不得同一 AI 自评冒充 `self_assessed=false`；无法独立审片须如实标注，不得伪造。
- 示例：`templates/story_actions.example.json`、`templates/toolchain_preflight.example.json`、`templates/sample_anti_ppt_audit.example.json`、`templates/sample_render_trace.example.json`、`templates/scene_cuts.example.json`。

## 最新调整：storyboard.md 格式硬校验（v1.9.1）

- 阶段3生成 `02_story/storyboard.md` 后必须运行并通过：

```bash
python scripts/check_storyboard_md.py project/02_story/storyboard.md
```

- 校验器检查所有 Markdown 表格：
  - 表头 + 分隔行 + 数据行连续；
  - **行与行之间不得有空行**（空行会终止 GFM 表格）；
  - 每行列数与表头一致；
  - 不允许被空行切断的 stray `|` 数据行；
  - 至少存在总表。
- 自定义导出脚本（如项目自己的 `_tools/export_storyboard_md.py`）也必须通过；**推荐直接使用仓库 `scripts/export_storyboard_md.py`**。
- `export_storyboard_md.py` 写出后会自动调用格式校验；校验失败不得进入关口3、不得生成样片。
- 本次已修复 `视频项目/project-huawei-xu-xumu-v2/_tools/export_storyboard_md.py` 的“每行多一个换行导致表格被空行切断”问题；修复后 `storyboard.md` 总表 10 列、40 行连续无空行，校验通过。

## 最新调整：全量检索与参考是硬要求，最终判断权归导演（v1.9）

- **阶段0 与阶段4 都必须进行全量开源资产检索与参考（340 全部条目；不是只看 star/常用库）**。这是硬流程，不可跳过。
- 阶段0：写 `00_brief/reference_scan_stage0.json`（`scanned_total=340`、`scanned_by_category` 与归档一致、`reference_hits≥3`、`per_scheme_refs`、`director_decision`；`scripts/check_reference_scan.py` 校验）；每套方案至少列出 3 项参考资产（覆盖大远景/贴身细节/光时间；**仅参考，不要求采用/评分**）。
- 阶段4：写 `04_assets/selection/scan_coverage.json`（`scanned_total=340`、`scanned_by_category` 与归档一致、`coverage_note`；`scripts/check_reference_scan.py` 校验）。
- **检索与参考是强制的，采用不是强制的**：在完整参考基础上，导演拥有最终综合判断权与决策权，选择 **采用 / 优化 / 改造 / 弃用 / 自研 / 本机 / 经批准商业方案**；不强制逐项评分/3–5候选/安装/采用/`primary=eligible最高分`/固定 backup 数量。
- 最终决策写 `04_assets/selection/director_decision.md`（或 `chosen_assets.json.director_decision`）：参考了哪些资产（scan_coverage/reference_hits）、最终决定、理由、取舍、风险、许可/成本。
- 评分/六维评估/candidates/scoring 是可选参考工具；**用户确认关口、事实、许可/付费、安全与交付约定不可越过**。

## 最新调整：导演中心制（v1.8）

> **执行工作流的 AI 导演对“如何创作”拥有最终判断权和决策权。** 所有开源项目、开源资产、参考清单、模板、评分维度、历史案例、工具/引擎推荐、star 与许可标注，**仅作为参考、素材与可行性证据**——不是必须采用、不是自动裁决、不是打分投票。

- 导演围绕 **反 PPT 感、故事感、画面感、电影感、记忆点、爆款潜力** 自主判断：可选择、改造、组合、弃用任何开源资产，也可自研/本机/经批准商业方案；必要时可偏离评分、模板或默认建议，但须写明创作理由与取舍。
- **不强制**：逐项六维评分、3–5 候选、安装/采用开源、`primary=eligible最高分`、固定 backup 数量、`scoring.json` 必填；但**全量 340 仓检索与参考（阶段0/4）是强制的**（见上）。
- 340 仓 + 本机 + registry + Look Kit 是参考池；**阶段0/4 必须全量检索参考 340 仓**（写 `reference_scan_stage0.json` / `scan_coverage.json`）；`candidates/scoring` 可选。
- 最终选型记录写 `04_assets/selection/director_decision.md`（或 `chosen_assets.json.director_decision`）：最终方案/资产、采用或弃用理由、取舍、风险、许可/成本；关键/高风险选择可做 proof，非逐候选强制。
- **不可越过**：用户确认关口、事实、许可/付费、安全与交付约定。未声明/未授权不入 `04_assets/`/成片；外部安装/下载/付费先获批。
- 评分/推荐是决策辅助：阶段 0 导演综合判断后可推荐非最高分并说明理由；硬否决项是默认否决，导演若坚持须说明破格理由/取舍/风险并经用户确认（事实/许可/安全不可破格）。

## 最新调整：爆款改写方案强化故事感 / 画面感 / 电影感

阶段0的每套爆款改写方案，除叙事弧线/六维评分外，必须包含：

| 必填项 | 要求 |
|---|---|
| **大远景 / 建立镜头** | ≥1 个**大远景/远景/全景**（优先开场前 3–5 镜或每幕/小场开头）：交代世界、空间尺度、环境/天气/机房/产线；不是标题大字+背景 |
| **贴身特写 / 微距细节** | ≥1 个**贴着主体拍的特写/微距/insert**：材质纹理、裂纹、水珠、金属/沙粒/焊点、手部动作、光影颗粒等；与大远景形成尺度反差 |
| **光线时间线** | 用**光线的变化讲时间**：`time_range`（黎明→正午→黄昏→夜）、光源、色温、阴影方向/长度、体积光/炉火/日光/机房灯等；至少每个幕/小场一次可见光变，不能全片同一套静态光晕 |
| **细节密度** | 关键/hero 镜头至少 **3 类细节**：主体材质/结构、环境/背景、微细节/时间痕迹/光影尘埃；越丰富越好但服务叙事与可读性 |
| **参考开源资产（全量检索后必填参考）** | 全量 340 检索与参考后，每套方案至少列出 **3 项**参考资产（覆盖大远景/贴身细节/光时间；写项目/VK/用途/许可/参考方式；**仅参考，不要求采用/评分**；可用本机/自研实现）。示例：`reelmimic`、`mg-styles-15`、`Cinema DNA`（VK-320，仅参考）、`awesome-opus-5-5-video-prompts`（VK-322）、Blender（VK-311）、`pmndrs/postprocessing`（VK-325）等 |

- 阶段0默认否决：无大远景 / 无贴身特写或微距 / 无光线时间线 / 关键镜头细节<3项 → 默认不推荐；导演若坚持须说明破格理由/取舍/风险并经用户确认；**未完成全量 340 检索/未交 `reference_scan_stage0.json`/参考资产<3项 → 方案不合格**（事实/许可/安全不可破格）。
- 阶段3 `storyboard` 必填 **`light_time`** 与 **`detail_notes[]`**（每镜≥3条）；全片至少 1 个大远景/远景/全景 + 1 个特写/微距/近景；`check_storyboard.py` 校验；`render_trace.json` 的 `consumed_fields` 必须消费 `light_time/detail_notes`。
- 视觉峰值/画面证据评分细分调整为：母题可动性 6 + 景别跨度/大远景与贴身特写/微距细节密度 7 + 视觉峰值/光时间线/电影感 7。

## 最新调整：Canvas 2.5D 引擎 + 故事演出层（让故事被“演”在画面里）

### Canvas 2.5D 加入多引擎路由

- 新增引擎 **`canvas25d`（Canvas 2.5D）**：用 ≥3 个 Canvas 2D 独立视差层 + 前景遮挡 + 景深/尺度/体积光 + 相机 2D 推拉/横移/环绕式变换，制造真实 2.5D 空间；可作 `master_engine` 或 `shot_routes.engine`，嵌入 HyperFrames 用 `embedded_canvas25d`。
- 与 `canvas2d` 的区别：Canvas 2D 是平面/程序化 2D；Canvas 2.5D 必须测到**层间视差、遮挡关系、主体运动**，不得只是平面大字+光晕。强 3D hero 仍优先 `webgl`/`threejs`/`blender`。
- `schemas/toolchain_plan.schema.json`、`scripts/check_toolchain_plan.py` 已允许 `canvas25d` 及 `embedded_canvas25d`；`visual_role` 可选 `hero/space/data/typography/overlay/environment/other`。

### 故事演出层：`02_story/dramatization_plan.json`（v1.6，阶段3硬规则）

先决定“故事怎么被演出来”，再写 storyboard：

- 顶层：`story_premise`、`protagonist`、`stakes`、`rule="show_dont_tell"`、`beats[]`、`scenes[]`。
- 每个 beat 必填：`beat_id, beat_function, story_question, actor, desire, obstacle, visible_action, reaction, consequence, before_state, after_state, proof, on_screen_text_role, shots[], motif_transition, dramatization_type`。
- `visible_action` 必须是可见动作/变形/碰撞/生长/拆解/聚合/移动，不能写“展示/说明/介绍/放大/滑入/淡入”；`proof` 不能只是字幕/旁白；`before_state ≠ after_state`。
- 硬门槛：**dramatized beat ratio（非 typography_only）≥70%**；连续 2 个 `typography_only` 失败；前 3 个 beat 不得全为 `typography_only`；`scenes[]` 为 **3–5 镜小场**（setup→struggle→turn/payoff），写 `micro_arc` + `question_answered`，覆盖全部 beats/shots；一镜只属一个 beat。
- **storyboard 每镜必须 `dramatization_ref = beat_id`** 且与 beat.shots 一致；`shot_function/state_change/subject_action/motion_plan/shot_link` 必须实现该 beat 的动作/后果/衔接。
- **定义**：关掉声音、不看字幕也能看出“谁想要什么→遇到什么阻力→做了什么→发生什么后果”；屏幕文字只做关键词/数字/引语/字幕/标注/CTA，论证由动作、物体、空间事件承担。
- 新增：`schemas/dramatization_plan.schema.json`、`templates/dramatization_plan.example.json`、`scripts/check_dramatization.py`。

### 反伪 PPT 审计新增“故事演出”口径

- `render_trace.json` 逐镜新增 `dramatization_ref`、`visible_story_event`，`consumed_fields` 必须实际消费 `dramatization_ref`；
- `anti_ppt_audit.json` 新增：`dramatized_shot_ratio ≥ 70%`、`headline_card_ratio_measured ≤ 20%`、`max_visible_story_event_gap_s ≤ 12s`、`muted_story_pass = true`；
- 与既有阈值一起校验（模板/布局多样性、纯文字卡、仅背景运动、hero 运动、边界连续性、独立切点、self_assessed=false、score≥80）。

```bash
python scripts/check_dramatization.py templates/dramatization_plan.example.json --storyboard templates/storyboard.example.json
python scripts/check_anti_ppt.py templates/anti_ppt_audit.example.json --trace templates/render_trace.example.json --storyboard templates/storyboard.example.json
```

## 最新调整：多引擎加入 Canvas 2D / WebGL / WebGPU + 反伪 PPT 审计

### 多引擎路由

- `master_engine` 与 `shot_routes.engine` 新增支持 **`canvas2d`（Canvas 2D）、`webgl`（原生/轻量 WebGL）、`webgpu`（仅本机实测支持时）**；与 HyperFrames 混合时用 `embedded_canvas` / `embedded_webgl` / `embedded_webgpu`。原有 `threejs`、`blender`、`fframes`、`kinetograph`、`videoflow`、`remotion`、`hyperframes` 继续保留。
- **Canvas 2D**：程序化 2D、数据可视化、粒子、生成式纹理、2.5D 视差；**必须画出主体状态变化/空间运动，不得只做背景光晕**。
- **WebGL**：真实透视/景深/遮挡/着色器/实例化/强立体 hero；与 Three.js 区分：Three.js 是 WebGL 上层框架，`webgl` 为原生/轻量路线；**不得只用于发光背景**。
- **WebGPU**：仅无头浏览器/渲染器实测支持且确有收益时，否则 fallback WebGL/Canvas 2D/预渲。
- `toolchain_plan` 可选 `visual_role`：`hero / space / data / typography / overlay / environment / other`，用于说明引擎路线在镜头中的视觉角色。

### 反伪 PPT / 实现一致性审计（workflow 7.2，硬规则）

- 阶段8输出 **`07_qa/render_trace.json`**：逐镜模板/布局/引擎路线、`consumed_fields`（是否实际消费 `shot_function / state_change / shot_link / motion_plan / subject_action`）、真实深度层、主体 vs 背景运动、边界帧证据。**渲染器只读 `copy_lines/duration/start`、不消费分镜关键字段 → FAIL。**
- 阶段9输出独立 **`07_qa/anti_ppt_audit.json`**：`self_assessed` 必须 false；`downbeat_method` 不得只写 `by construction`；必须独立切点检测/边界帧/抽帧审片。
- 阈值（v2.3.0，统一来自 `config/thresholds.json`）：`distinct_layout_count ≥ min(8, max(4, ceil(shot_count×0.25)))`；`max_template_share ≤ 25%`；`max_same_layout_run ≤ 2`；`pure_text_card_ratio_measured ≤ 15%`；`background_only_motion_ratio ≤ 20%`；`hero_motion_shot_ratio ≥ 60%`；`boundary_visual_match_ratio ≥ 85%`；`depth_layers_measured_avg ≥ 3.0`；`dramatized_shot_ratio ≥ 75%`；`headline_card_ratio_measured ≤ 12%`；`max_visible_story_event_gap_s ≤ 10s`；`scene_cut_checked=true`；`video_feel_score ≥ 85`。
- 口径：**CSS 光晕/渐变/粒子底噪/文字投影不算 `depth_layers`**；文字淡入/缩放/位移/弹入不算主体状态变化；背景循环/扫描线不算 hero 运动；`link_strength` 自评分不是渲染连续性证据；`pure_text_card` 按实际画面判定，不能因为加了标签/背景就记 0。
- 强立体/强电影感目标下，hero/峰值镜头必须使用 **WebGL / Three.js / Blender 或真实 Canvas 2D 2.5D 视差/遮挡**；全片只用 HyperFrames native CSS/SVG 文字模板 + 光晕不算满足电影感目标。
- 新校验命令：

```bash
python scripts/check_anti_ppt.py project/07_qa/anti_ppt_audit.json --trace project/07_qa/render_trace.json --storyboard project/02_story/storyboard.json
python scripts/check_anti_ppt.py templates/anti_ppt_audit.example.json --trace templates/render_trace.example.json --storyboard templates/storyboard.example.json
```

## 最新调整：样片确认后直接进入阶段 8（取消 9 项逐项复核）

- **样片确认（关口 4）后直接进入阶段 8 全片渲染**，不再按固定顺序复核 9 项；原“样片确认循环/关口 5”取消，**关口总数 7 → 6**：0 方案、1 改写、2 九项需求、3 分镜、4 样片确认（含锁定，直接出全片）、5 成片预览。
- 已确认的 9 项、`brief.md`、`storyboard.json/storyboard.md`、音效/音频方案以样片确认版本为准；用户回“采用 A / 采用 B / 确认样片”即锁定并解锁阶段 8–11。
- **只有用户主动提出修改意见时**才进入“阶段 7（仅按需）修订”：按变更影响映射只重做受影响部分 → 重出受影响样片 → 先发《样片落盘回执》→ 再问【关口 4】；不再顺带把 9 项重新逐项问一遍。若只改 9 项中的某一项，只重选该项；分镜重写则先重走分镜回执+关口 3。
- 每次新样片仍遵守“先报落盘回执（绝对路径+可点击链接+存在性+ffprobe），后提问”；未确认仍不得进入全片。

## v1.4.1 补丁：人类可读分镜 `storyboard.md`

- 阶段3除 `storyboard.json` 外，必须生成 **`02_story/storyboard.md`**，供用户/导演/剪辑直接阅读。
- 由 `scripts/export_storyboard_md.py` 从 `storyboard.json` 派生；包含：头部摘要、**镜头总表**、**逐镜可读卡片**（叙事目的、文案、`state_change`、景别/构图、动作、镜头/焦段/光影、空间层、动效动词/编排、声音、转场、**shot_link 衔接下一镜**、记忆符号、资产/安全/rewrite_ref、变化事件）、**连续性矩阵**、读片自检点。
- **`storyboard.json` 仍是唯一事实来源**；改 JSON 后必须重新导出 md，两者版本一致。
- **关口3《分镜落盘回执》与提问必须同时给 `storyboard.json` 与 `storyboard.md` 的绝对路径+可点击链接，先让用户读 md 再确认采用/修改**；未交 md 不得进入关口3/不得生成样片。
- 重新生成命令：

```bash
python scripts/export_storyboard_md.py project/02_story/storyboard.json -o project/02_story/storyboard.md
# 示例
python scripts/export_storyboard_md.py templates/storyboard.example.json -o templates/storyboard.example.md
```

## v1.4 新增：音效确认 / 分镜设计强度与连续性 / 两道落盘回执关口 / 重点开源项目接入

1. **视频需求确认恢复 9 项**：在「口播音色」后新增第 8 项 **音效**，第 9 项为交付物。音效包（电影冲击/克制 UI/拟真环境、本机 19 cue+Tone.js、CC0 库、开源生成）由用户选择；阶段3 `sound_design` 只在已选方案内编排具体 SFX 事件与混音。
2. **分镜设计强度（6.2.0）**：每镜新增 `shot_function`、`state_change`（必须写 `X→Y` 可见状态变化）、`visual_intensity`(1–5) 并强化 `subject_action`；任意连续3镜 `shot_function`/`visual_intensity` 不得全同、不得全为 setup/evidence；每3镜小段有升级/转折/峰值/留白；禁止“标题+静态配图+字幕淡入”的常态镜头。
3. **镜头缝合 / 连续性（6.2.1）**：每镜新增 `shot_link`（`to_shot, primary_link, secondary_links, carried_anchor, screen_anchor, motion_direction, cut_on_action, sound_bridge, beat_index, link_strength`）；每对相邻镜至少1视觉/动作锚点(action/shape/object/motion/gaze/camera/color_match)+1声音/叙事锚点，`carried_anchor`/`sound_bridge`非空，每对 `link_strength≥3`、全片平均≥4.0，连续3切点不同 primary_link、全片≥4种，峰值/转折/记忆符号变形入点用视觉动作主链且≥4；写 `02_story/continuity_matrix.json`（pair_pass_ratio=100%）。参考 VK-307 dsh-video-storyboard、VK-338 FireRed Style Skills 与 P06 转场资产。
4. **关口调整（6 个关口；v1.4 曾设 7 个，后把关口5样片锁定并入关口4）**：
   - 新增 **关口 3 · 分镜确认**：阶段3分镜产物完成后先发《分镜落盘回执》（故事板/连续性矩阵/导演计划/节奏计划/钩子A/B/animatic 的绝对路径+可点击链接+存在性/大小+摘要），**之后才问**采用还是修改；用户明确确认采用前不得进入阶段4/5/6、不得生成样片。要改则改分镜→重发回执→重问。
   - 原样片确认→**关口 4**：样片生成后先发《样片落盘回执》（A/B两版样片与自查表绝对路径+可点击链接+存在性/大小+ffprobe+摘要），**之后才问**采用 A/B 哪版还是修改；要改→重出→重新发回执→重问；未确认不得继续。**用户确认采用即锁定并直接进入阶段8全片渲染，不再逐项复核9项；成片预览→关口5。**
5. **重点开源项目接入工作流**：Cinema DNA（风格/分镜灵感，未声明许可仅参考）；VoxCPM/LuxTTS/sopro/ZONOS3-Mini/yovoice（口播音色候选池，Frank-V1仍默认）；dsh-video-storyboard（参考片/样片分镜图拆解）；FireRed-OpenStoryline（Style Skills/导演架构参考）；claude-video-kit（review receipt → 阶段8渲染前签收 `07_qa/review_receipt.md`）；fframes/kinetograph/VideoFlow（toolchain_plan 备选引擎）；pmndrs/postprocessing（Three.js 后期默认候选）；PySceneDetect/TransNetV2/OmniShotCut（真实切点检测→`07_qa/scene_cuts.json`）；PaddleOCR/Tesseract（OCR可读性→`07_qa/ocr_readability.json`）；Wan2.2/LTX-2（仅获批的可选AI补充镜头）。未安装/未获批走 fallback，不强制安装。完整表见 [references/workflow.md](references/workflow.md) 第十五节。

## v1.3 新增：参考清单 v2.0（结构重编 + 34 个新项目）

- **参考清单从 20 个历史检索批次改为 16 个能力域 P00–P15**，按「工作流阶段 → 能力域」导航；原条目全部保留，新增 `VK-307–VK-340` 共 34 个经 GitHub API 核实的项目。
- 当前 **340 个规范仓库**；2026-12-18 许可风险桶（未标注/未声明 + 未声明/需核对 + 自定义/非OSI）为 **91/340（26.8%）**；GPL/AGPL/LGPL 等另按 copyleft 处理。
- 新补充覆盖：Blender 官方/离线预渲、fframes/kinetograph/VideoFlow 多引擎、Three.js 后处理/音频响应视觉、故事导演与分镜 Skill（dsh-video-storyboard、claude-video-kit、Cinema DNA 等）、PySceneDetect/TransNetV2/OmniShotCut 镜头检测、PaddleOCR/Tesseract 字幕/文本可读性 QA、VoxCPM/LuxTTS/sopro/ZONOS3/yovoice TTS 与声音克隆、Wan2.2/LTX-2 开源视频模型、FireRed-OpenStoryline/mulmocast-cli/storyboard-ai Agent 流水线。
- 高价值入口：
  - [reference-projects.md](references/reference-projects.md) — **v2.0 重编后的主清单（340 仓）**
  - [reference-archive.md](references/reference-archive.md) — 数据审计版归档（含许可风险明细）
  - [archive/README.md](references/archive/README.md) — 数据口径/维护说明
- 同域按「采用优先级 → 星标」排序；列出 `采用提示` 与 `能力 → 工作流用法`，用于阶段 4 **全量扫描候选池**，不等于全部安装或全部采用。

---

## 工作流总览（12 个阶段，6 个关口）

```mermaid
flowchart TD
  A["收到文案"] --> B["⓪ 爆款改写方案<br/>叙事弧线为核心 · 六维制作分+传播力留存分 · 推荐/换一批"]
  B --> G0["关口 0：选定方案"]
  G0 --> C["① 故事化爆款改写成稿<br/>narrative_arc.md · retention_curve.md · rewrite.md"]
  C --> G1["关口 1：改写稿确认（报绝对路径）"]
  G1 --> D["② 视频需求确认 9 项<br/>视频时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效/交付物"]
  D --> G2["关口 2：9 项全部确认 → brief.md"]
  G2 --> E["③ 事实核查 + 故事导演设计 + 分镜<br/>beatgrid/downbeats · director_plan/rhythm_plan · shot-first storyboard · continuity_matrix<br/>shot_function/state_change/visual_intensity · 必做 animatic · hook A/B · Look Kit"]
  E --> G3["关口 3：分镜落盘回执 → 确认采用/修改（确认后才进阶段4/5/6）"]
  G3 --> F["④ 全量参考基础上的导演主导资产与工具链路由<br/>全量 340 参考（scan_coverage）→ 采用/优化/自研由导演最终判断 → 必要 proof"]
  F --> H["⑤ 音频轨<br/>背景音乐/音效全量 · 口播按前 5 镜试配"]
  H --> I["⑥ 前 5 镜冷开场样片 A/B<br/>sample_first5.mp4 / sample_first5_B.mp4"]
  I --> G4["关口 4：样片落盘回执 → 选 A/B / 确认采用（直接进阶段8）"]
  G4 -- "仅在用户提出修改时" --> J["⑦ 按需修订<br/>只重做受影响部分 → 重出样片 → 回执后再问关口4"]
  J --> K["⑧ 全片渲染<br/>review_receipt · 缓存复用 · scene_cuts · video_feel_report/production_report"]
  G4 -- "用户确认采用" --> K
  K --> L["⑨ 多轮审片<br/>设计强度/连续性/立体电影感/双模式/记忆符号/重拍对齐/OCR"]
  L --> G5["关口 5：成片预览确认"]
  G5 --> M["⑩ 交付包<br/>MP4 · A/B 封面/标题 · publish.md · experiments.json"]
  M --> N["⑪ 发布后复盘（24–72h）<br/>数据 → post_publish_review.md → 回写记忆符号/Look Kit"]
```

> 详细规范见 [references/workflow.md](references/workflow.md)；DSH Skill 入口见 [SKILL.md](SKILL.md)。

### 9 项视频需求（固定顺序）

1. **视频时长** — 先算最短可行时长（无口播=句数×2.2s+余量；有口播=试配/语速估算+屏幕停留）；低于下限须授权删减/合并并回阶段1改稿重确认。
2. **视觉风格** — 候选必须标运动人格、空间深度（默认推荐2.5D分层视差）、光影/镜头质感；风格不只等于配色。
3. **画幅** — 16:9 主片+9:16衍生；主片/竖屏分别给构图策略与安全区。
4. **画质** — 1080p高码率默认；运动镜头防色带/运动糊；4K先说明成本。
5. **帧率** — 大量运镜/粒子/3D/快速推拉→60fps；文字极简→30fps；24fps仅刻意电影感；插帧仅用于实拍/AI素材。
6. **背景音乐** — 候选标 BPM+能量曲线/段落；选定后立即分析 BPM/拍号/全部重拍 `downbeats[]` → `beatgrid.json` + `downbeats.md`；**画面每变一次都落重拍（≤1帧、对齐率100%）**；用户自带音乐剪裁/补足到确认时长并在剪裁处1.0–2.0s淡出。
7. **口播音色（含是否口播）** — 不要口播（纯字幕）/Frank-V1/开源音色/仅关键段；首选推荐须匹配已确认改写稿口播模式；相反模式回阶段1重写确认。
8. **音效（v1.4恢复）** — 声音设计包候选：电影冲击包/克制UI包/拟真环境包、本机19 cue+Tone.js、CC0库、开源生成；标注来源/理由/就绪成本/许可付费/五维评分；选定后写入 `brief.md`；阶段3 `sound_design` 只在已选方案内编排具体 SFX 事件/重拍/混音；每拍≤1–2主SFX。
9. **交付物** — 主片+竖屏+封面+标题发布文案+QA+源码；封面必含，每版2–3张候选含 A/B双主推各1张+至少1张备选。

### 不再由用户确认、由故事导演组自动决策的 5 项

**剪辑节奏、动效、镜头语法、运镜、转场** 移出确认项，由阶段3写入 `02_story/director_plan.json`；**音效方案已恢复为第8项用户确认，`sound_design` 只在该选包内编排具体事件**。它们仍必须通过全部硬门槛，用户通过样片与成片意见调整：

- `narrative`：七拍时间轴、张力曲线、伏笔→回收、记忆句、代价；
- `memory_symbol`：初始→形变→回报态、开头/中段/结尾≥3次出现镜头、截图帧、可口播金句；
- `visual_grammar`：景别/构图序列、运镜动机、动效编排、转场、hero镜头位置、**continuity link策略（shot_link）**（优先Look Kit）；
- `cinematic_depth`：2.5D+分层、每镜 `depth_layers≥3`、光照/镜头焦段、前景遮挡/视差/景深/体积光、hero镜头；
- `sound_design`：按用户已选音效方案编排主转场whoosh/riser、视觉峰值hit/impact、动作foley、环境air，按重拍，每拍≤1–2主SFX；
- `mode_grammar`：有口播/无口播的文案、字幕、停顿、镜头与声音分工。


---

## 阶段 0–1 要点

### 阶段 0：爆款改写方案（关口 0）

每套方案必须包含：

- **故事母题公式**：大家普遍以为 A，但真实情况是 B；因为 C，所以 D；如果你正在做 E，必须记住 F。
- **主角/处境/欲望/阻力/代价**（抽象知识也要有可代入的“谁”与 stakes）
- **七拍叙事弧线**：① 钩子 0–3s → ② 常态/代入 3–8s → ③ 冲突/打破 8.6s → ④ 升级/代价 → ⑤ 机制与画面证据 → ⑥ 顿悟/记忆句 → ⑦ 回扣/行动；每拍标时间、内容、情绪强度 1–5
- **冲突 / 画面证据 / 情绪转折 / 记忆符号** 四要素
- **`memory_symbol`**：简单/可重复≥3次/有变化/可截图/可口播（初始→形变→回报态）
- 电影感与立体感规划、视觉母题链、每 8–12s 视觉峰值、开场钩子 A/B、口播适配、来源/许可/成本

**评分**：六维制作分 100（叙事弧线力 30 / 钩子与传播力 20 / 画面证据与可视化动效潜力 20 / 记忆符号与回扣 10 / 口播·无口播适配 10 / 本机落地与成本 10）+ 传播力/留存评分 100；**爆款综合分 = 制作六维×70% + 传播力×30%**。  
**否决**：缺关键叙事拍、无主角/欲望/阻力/代价、叙事弧线力<18/30、制作<60、传播<60、纯信息罗列/纯文字堆叠 → 不得推荐。  
方案选项只写纯名称，末尾先 `换一批` 后 `自定义`；`换一批` 排除已出现方案；自定义同样评分、只有综合分最高者标推荐。

### 阶段 1：故事化改写成稿（关口 1）

产出三件套且必须一致：

- `01_rewrite/narrative_arc.md`：故事母题、七拍、张力曲线、四要素、记忆符号、伏笔→回收、证据链、记忆句+行动、模式纪律
- `01_rewrite/retention_curve.md`：0–3s/3–8s/8.6s/**每 10–15s 新悬念/证据/转折或奖励**/结尾回扣或 CTA，不能有 >20s 疲软段
- `01_rewrite/rewrite.md`：原意保留表、钩子 A/B、按七拍重排、句子重写、改写说明、收尾落点/标题候选、待核查清单、口播模式锁定、节奏提示、`memory_points[]≥2 类`（含金句或可截图知识装置之一）、记忆符号引用

**双模式纪律**：

| | 有口播 | 无口播（纯字幕·音乐驱动） |
|---|---|---|
| 文案 | 每句≤18–25 汉字、一意一句、术语通俗解释 | 一镜一信息；改写句 100% 上屏且≥2.2s/句 |
| 节奏 | 每 10–15s 新悬念/证据/转折；关键句前后 0.3–0.8s 停顿 | 紧跟 BGM 重拍与视觉/镜头变化 |
| 字幕 | 只留关键词/关键数字/结论，≤2 行，不逐字复制 | 承担主要叙事：主副字幕/关键词高亮/图形化知识装置，不堆满屏 |
| 画面 | 证明观点+情绪，不逐句配图，不机械念稿 | 画面证据+主体动作+空间纵深+声音设计推动，禁止轮播/文字墙 |

**交稿必须给出 `rewrite.md` 的绝对落盘路径并做成可点击 Markdown 链接**，同时附 `narrative_arc.md`、`retention_curve.md` 的绝对可点击链接与摘要；未报视为未交稿。

---

## 阶段 3–4 要点

### 阶段 3：事实核查 + 故事导演设计 + 分镜

- `facts.md` 字段化：断言原文 → 来源 URL/资料名 → 检索日期 → 原文摘录 → 核定状态
- `beatgrid.json` + `downbeats.md`：BPM、拍号、`beats[]`、**全部重拍** `downbeats[]`（逐条 `bar_index/time_sec/timecode`）；画面每次离散变化落重拍，误差 ≤1 帧，`downbeat_hit_ratio=100%`
- `director_plan.json`（导演组自动决策，见上）
- `rhythm_plan.json`：acts / shot_length_targets / energy_curve / visual_peaks / transition_plan / `change_budget[]` / `quiet_downbeats[]`（**每 20–30s 至少 1 个留白重拍**；前 5 镜尽量合计 ≥8.6s）
- shot-first `storyboard.json`：每镜回答 **六问**（叙事目的 / 观众先看哪里 / 主体动作 / 镜头如何运动+焦段 / 声音如何强化 / 如何接下一镜）；必填 `narrative_purpose, gaze_target, subject_action, depth_layers, lighting, lens, camera_move, narrative_link_to_next, retention_task, memory_point_refs, memory_symbol_ref, change_events ...`
- **硬校验**：连续 3 镜同景别/同构图失败；全片≥3 种景别/构图；连续固定机位/静态≤1 镜；纯文字卡≤15%（需更多文字须改图形化知识装置并获用户确认）、连续≤2 镜；每镜运动层≥2、`depth_layers≥3`；`memory_symbol` 至少 3 镜（开头/中段/结尾）；每 30s≥1 hero 镜头；连续平光/无景深/无运动层≤2 镜；每个变化事件=某个 `downbeats[k].time_sec`（±1 帧，100%）
- `hook_variants.json`：钩子 A/B 各前 5 镜完整覆盖字段，均过校验
- `look_kit.md` + **必做四段 animatic**（开场前 5 镜 / 首高潮 / 中段 5–8s / 收尾；不新增人工关口）

### 阶段 4：导演主导的参考资产与工具链准备（开源仅参考）

- **工具链路由**：写 `toolchain_plan.json`；真实探测本机，按场景选 HyperFrames/Remotion/Three.js/Blender/Canvas 2D/Canvas 2.5D/WebGL/WebGPU/fframes/kinetograph/VideoFlow 或混合；关键路线做 proof；缺工具/付费/公司授权先获批，否则 fallback。
- **全量检索与参考（阶段4必做）**：必须对 340 参考池全部条目做全量检索与参考（写 `scan_coverage.json`：scanned_total=340、按 16 域计数一致、coverage_note；`check_reference_scan.py`）；不是只看常用库/star。**仅参考，不要求逐项评分/3–5候选/安装/采用**；可自研/本机/原创。
- **导演最终决策（基于全量参考）**：开源资产、评分、star、本机就绪度、清单推荐都只是参考；在完整参考基础上最终选择**采用/优化/改造/弃用/自研/本机/经批准商业**；不强制 `primary=eligible最高分`、不强制 backup 数量；写 `04_assets/selection/director_decision.md` 记录参考依据、最终决定、采用/优化/自研/弃用理由与取舍。
- **可选参考评估**：如需要，可用六维（电影感与立体感增益 30 / 叙事与镜头节奏适配 20 / 风格母题统一 15 / 可控性与可组合 15 / 记忆点与回扣 10 / 落地成本与性能 10）做顾问性比较；不要求每候选打分。
- **许可/付费是资格门槛不计分**；未声明/自定义只作候选；付费或外部下载/安装先获批；未声明不入 `04_assets/`/成片。
- 关键/高风险选择做 0.5–2s proof（空间层次/镜头运动/光影质感/记忆符号/视觉峰值）；非关键选择可由导演直接判断并记录理由；选中资产才落 `04_assets/` 并回写 `components`。

---

## 阶段 5–11 概览

- **⑤ 音频轨**：bgm/sfx 全量；有口播时按前 5 镜总时长试配 `vo_sample.wav`/`mix_sample.wav`（B 版差异用 `_B`）；锁定后阶段 8 补全 `vo.wav`/`final_mix.wav`。用户音乐样本级剪裁/补足 + 剪裁处 1–2s 淡出；-14 LUFS / -1 dBTP。
- **⑥ 前 5 镜冷开场样片 A/B（关口 4）**：`sample_first5.mp4`（A，推荐钩子）/`sample_first5_B.mp4`（B，备选钩子），时长=该版前 5 镜 duration 之和，**不固定 10 秒**；**前 5 镜须走完七拍前三拍（钩子→常态代入→冲突打破+open loop）**；每镜 `depth_layers≥3`、至少 2 镜有深度线索且 ≥1 镜主动运镜；≥1 次记忆符号；无页眉/页脚常驻栏；**先发《样片落盘回执》（绝对路径+可点击链接+存在性+ffprobe），再问关口4采用A/B或修改**。
- **⑦ 样片修订（仅按需，不设新关口）**：**确认样片后直接进阶段8，不再逐项复核9项**。只有用户提出修改时才按影响映射重做并重出受影响样片，先回执后关口4再确认；若改某一确认项，只重选该项；分镜重写先重走回执+关口3。
- **⑧ 全片渲染**：镜头级缓存依赖哈希（只重渲失效镜头、样片与全片共享）；输出 `video_feel_report.json` + `production_report.md`（含 `depth_layers_avg/depth_cue_shot_ratio/hero_shot_count/flat_light_run_max/memory_symbol_appearances/narrative_beats_covered/voice_mode_rule_pass` 与实际引擎/路线/fallback 统计）。
- **⑨ 审片（关口 5）**：帧/动效/画面变化-重拍对齐 100% / **叙事弧线审片** / **立体与电影视觉审片** / **口播双模式审片** / 留存记忆点 / 响度/覆盖率/事实/对比/安全框/无眉脚/反幻灯片；`video_feel_score ≥80`。
- **⑩ 交付**：横竖 MP4；封面每版 2–3 张候选含 **A/B 双主推各 1 张 + 备选**（封面主视觉复用成片记忆符号/母题）；`publish.md` 含 3 标题候选（A/B 双主推 + 备选；以「Vibe知识大赏」开头 + #vibe知识大赏 @抖音科技；附实验假设/ID）、置顶评论 CTA、出处、QA 报告、源码；写 `09_growth/experiments.json`。
- **⑪ 发布后复盘（24–72h）**：2s 跳出/5s 完播/完播率/平均播放/互动率/封面点击 → `post_publish_review.md`；有效结论回写 `look_kit.md`、叙事母题/记忆符号库、钩子库与模板；下一支从阶段 0 重走。

---

## 核心硬门槛

| 维度 | 门槛 |
|---|---|
| 叙事弧线 | 七拍完整 + 主角/欲望/阻力/代价 + 冲突/画面证据/情绪转折/记忆符号 + 伏笔回收 + 回扣行动；缺关键拍/纯信息罗列不交付 |
| 分镜设计强度 | 每镜 `shot_function`/`state_change`(X→Y)/`visual_intensity`1–5、具体动作；连续3镜 shot_function/visual_intensity 不全同、不全为setup/evidence；禁止“标题+静态配图+字幕淡入”常态 |
| 镜头缝合/连续性 | 每对相邻镜 `shot_link` 链完整；每对≥1视觉/动作锚点+≥1声音/叙事锚点、carried_anchor/sound_bridge非空、每对 strength≥3、avg≥4.0、连续3切点不同primary_link、全片≥4种、峰值入点视觉动作主链≥4；`continuity_matrix` pass ratio=100% |
| 重拍 | 每次离散画面变化落 `downbeats[]`（≤1 帧、`downbeat_hit_ratio=100%`，样片与全片同标准）；每 1.5–3s 可见变化；每 8–12s 视觉峰值（间隔≤14s）；每 20–30s 至少 1 个留白重拍 |
| 反幻灯片 | 平均镜长 2.2–3.5s、镜长标准差≥0.6s、最长≤5s（慢推≤6s）；连续同景别/构图≤2；连续静态机位≤1；连续无可感知运动≤1.5s；纯文字卡≤25%（高密≤35%注明）；每镜运动层≥2；主动运动覆盖≥60%；转场规则同前 |
| 立体 / 电影视觉 | 默认 2.5D+；每镜 `depth_layers≥3`；≥60% 镜头有前景遮挡/分层视差/景深/体积光/尺度层次；每 30s≥1 hero 镜头；连续平光/无景深/无运动层≤2 镜；所有镜头填 `lighting` + `lens` |
| 记忆符号 | `memory_symbol` ≥3 次出现（开头/中段/结尾），初始→形变→回报态；简单/可重复/有变化/可截图/可口播；封面与至少 1 个标题/置顶评论复用；`memory_points≥2 类` 且含金句或可截图知识装置之一 |
| 口播模式 | 有口播：≤18–25 汉字/句、一意一句、每 10–15s 新悬念/证据/转折、关键句前后 0.3–0.8s 停顿、字幕只关键词/数字/结论且≤2 行、画面不逐字配图；无口播：一镜一信息、100% 上屏且≥2.2s/句、主副字幕/知识装置、禁止轮播/文字堆砌/无动作静镜 |
| `video_feel_score` | 镜头语法与叙事目的 20 + 动效编排与持续运动 15 + 节奏与重拍 15 + 空间立体与电影视觉 25 + 声画协同 15 + 记忆符号与回扣 10，**≥80** |
| 可读 / 画面 | 横屏正文≥40px、竖屏字幕≥60px；每屏≤2 行；对比度≥4.5:1；90% 动作安全框；**无页眉、无页脚常驻栏** |
| 音频 | -14 LUFS / -1 dBTP；用户音乐 48kHz、样本数=确认时长×48000、剪裁处 1.0–2.0s 淡出、无爆音/超尾；SFX 与画面动作误差≤1 帧 |
| 事实 / 许可 | 每个数字/断言有来源 URL/资料名+检索日期+原文摘录或降级定性；付费 API/外部下载/安装/未声明或自定义许可须事先同意；未声明许可不入 `04_assets/`/成片 |
| 资产选型（导演决策） | 开源资产仅参考，不强制全量/评分/采用；导演按故事感/画面感/电影感/爆款目标做最终判断并记录 `director_decision`；许可/付费/安全/事实红线不可越过；关键选择有 proof/证据（非逐候选） |
| 复现 | 同帧两次渲染像素差 0；缓存复用镜头依赖哈希一致且 `changed_nodes.json` 可追溯 |

**封面规则**：每版成片 2–3 张同风格候选，含 A/B 双主推各 1 张 + 至少 1 张备选；由改写文案+成片生成，主视觉复用成片记忆符号/母题；标题/封面风格/画幅/画质匹配对应成片；手机小图可读无裁切。
**参考项目许可提醒**：归档 340 个仓库中 91 个（26.8%）为未标注/未声明/自定义许可；详见 [references/archive/README.md](references/archive/README.md)。外部项目不随仓库分发。

---

## 仓库结构

```text
xumu-vibe-video-creation-workflow/
├─ README.md                          # 本文件
├─ SKILL.md                           # DSH 可加载 Skill（v1.1）
├─ LICENSE / CHANGELOG.md / CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md / CITATION.cff
├─ THIRD_PARTY_NOTICES.md
├─ references/
│  ├─ workflow.md                     # 完整工作流规范
│  ├─ reference-projects.md              # ASCII 文件名别名（= 下面的中文清单）
│  ├─ Vibe知识大赏视频创作开源项目参考清单.md
│  ├─ reference-archive.md            # 340 仓库分类归档（VK-001–VK-340）
│  ├─ project-analysis.md             # 清单分析与视频感优化报告
│  └─ archive/ (projects.json / projects.csv / README.md)
├─ schemas/ (beatgrid / director_plan / toolchain_plan / storyboard / continuity_matrix / selection .schema.json)
├─ templates/
│  ├─ narrative_arc.example.md  rewrite.example.md  retention_curve.example.md
│  ├─ brief.example.md  look_kit.example.md  publish.example.md
│  ├─ experiments.example.json  beatgrid.example.json  director_plan.example.json  toolchain_plan.example.json  dramatization_plan.example.json  storyboard.example.json  storyboard.example.md  continuity_matrix.example.json  render_trace.example.json  anti_ppt_audit.example.json
│  └─ selection/ (needs.example.md candidates/scoring/chosen_assets/scan_coverage .example.json — 均为可选参考示例)
├─ scripts/ (check_beatgrid.py check_director_plan.py check_toolchain_plan.py check_storyboard.py check_storyboard_md.py check_dramatization.py check_selection.py check_repo.py check_anti_ppt.py export_storyboard_md.py)
└─ .github/ (ISSUE_TEMPLATE/ + PULL_REQUEST_TEMPLATE.md)
```

---

## 快速开始

### 前置条件

- DeepSeek Harness（DSH）并启用该 Skill；建议已安装 `hyperframes`、`hyperframes-registry`、`hyperframes-cli`、`media-use`、`openmontage-video-knowledge`（按需 `remotion-*`）。
- Python 3.10+（校验脚本仅用标准库）；ffmpeg/ffprobe。

### 安装 Skill

```bash
git clone https://github.com/Frank-TCA/xumu-vibe-video-creation-workflow ~/.dsh/skills/xumu-vibe-video-creation-workflow
# 或把本仓库目录放到 ~/.dsh/skills/xumu-vibe-video-creation-workflow
```

Windows：`%USERPROFILE%\.dsh\skills\xumu-vibe-video-creation-workflow\`。

### 触发

> 用 叙幕Vibe视频创作工作流，把这段文案做成一条知识短片：`<文案>`。先给我以叙事弧线为核心的爆款改写方案，不要先问视频需求。

### 模板与校验

```bash
python scripts/check_repo.py
python scripts/check_beatgrid.py templates/beatgrid.example.json
python scripts/check_director_plan.py templates/director_plan.example.json --beatgrid templates/beatgrid.example.json
python scripts/check_toolchain_plan.py templates/toolchain_plan.example.json --storyboard templates/storyboard.example.json
python scripts/check_dramatization.py templates/dramatization_plan.example.json --storyboard templates/storyboard.example.json
python scripts/check_storyboard.py templates/storyboard.example.json --beatgrid templates/beatgrid.example.json
python scripts/export_storyboard_md.py templates/storyboard.example.json -o templates/storyboard.example.md
python scripts/check_storyboard_md.py templates/storyboard.example.md
python scripts/check_anti_ppt.py templates/anti_ppt_audit.example.json --trace templates/render_trace.example.json --storyboard templates/storyboard.example.json
python scripts/check_selection.py templates/selection/scoring.example.json
```

> 校验器只做结构与关键约束检查，不替代真实渲染后的抽帧/音频测量与人工审片。

### 运行期工程目录（不应提交到本仓库）

```text
project-<slug>/
├─ 00_input/ copy.md 授权与来源.md
├─ 00_brief/ brief.md options_seen.json
├─ 01_rewrite/ schemes.json narrative_arc.md retention_curve.md rewrite.md facts.md coverage.json
├─ 02_story/ visual_style.md director_plan.json toolchain_plan.json rhythm_plan.json storyboard.json hook_variants.json look_kit.md animatic/
├─ 03_preview/ round-01/…round-NN/（sample_first5.mp4、sample_first5_B.mp4、check.md、check_B.md、changed_nodes.json）
├─ 04_assets/ selection/（needs（按需）/ director_decision.md / proof（按需）/ reference_notes（可选））+ assets 子目录
├─ 05_audio/ doc/beatgrid.json doc/downbeats.md bgm_source.* bgm.wav sfx.wav vo_sample.wav vo_sample_B.wav mix_sample.wav mix_sample_B.wav vo.wav final_mix.wav
├─ 06_video/ index.html compositions/ cache/manifest.json
├─ 07_qa/ frames/ review.md metrics.json video_feel_report.json production_report.md
├─ 08_export/ master_16x9.mp4 vertical_9x16.mp4 cover_*.png publish.md
└─ 09_growth/ experiments.json post_publish_review.md
```

---

## 文档索引

- [SKILL.md](SKILL.md) — DSH Skill 入口
- [references/workflow.md](references/workflow.md) — 完整规范（阶段、字段、评分、提示词模板、硬门槛）
- [references/reference-projects.md](references/reference-projects.md) — 原始参考清单（ASCII 文件名别名；同目录 `Vibe知识大赏视频创作开源项目参考清单.md` 内容相同，供 Skill 使用）
- [references/Vibe知识大赏视频创作开源项目参考清单.md](references/Vibe知识大赏视频创作开源项目参考清单.md) — 原始参考清单（中文文件名，Skill 兼容）
- [references/reference-archive.md](references/reference-archive.md)
- [references/project-analysis.md](references/project-analysis.md)
- [references/archive/README.md](references/archive/README.md)
- [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)

### 第三方、商标与方法论来源

- 340 个第三方 GitHub 仓库仅作索引、链接与分析，**源码/模型/字体/音频/素材不随本仓库分发**；其版权与许可归各自权利人，许可为快照，安装/下载/商用前请自行核验。
- “Vibe知识大赏”、抖音、DSH、HyperFrames、Remotion、OpenMontage 等名称/商标归其权利人；本项目非官方，无隶属或背书关系。
- 方法论参考：[豆包《知识视频爆款制作方法》](https://www.doubao.com/thread/xjZ0Qesqfy2IH8Nxh)（仅借鉴思路并转写为本项目规则，不复制原文，不构成背书）。

---

## 版本

- 当前版本：**v2.3.0**（2026-12-19）
- 上一版本：v2.2.1（纠正关口为人工确认、连续执行不中途退出；2026-12-19）；v2.2.0（已纠正）；v2.1.0（音效新增「不要音效」；2026-12-19）；v2.0.0（实现一致性硬审计 + 故事演出前置；2026-12-19）；v1.9.1（storyboard.md 格式硬校验；2026-12-19）；v1.9.0（全量检索参考硬要求 + 导演最终决定；2026-12-19）；v1.8.0（导演中心制；2026-12-19）；v1.7.0（电影感画面升级 / 品牌统一改名；2026-12-19）；v1.6.0（Canvas 2.5D / 故事演出层 / 反伪 PPT 审计；2026-12-19）；v1.4.0（分镜设计强度/连续性 + 音效确认 + 落盘回执；2026-12-18）；v1.3.0（参考清单 v2.0 / 340 仓）；v1.2.0（多引擎工具链）；v1.1.0（叙事驱动 / 电影感）；v1.0.0（首个公开版）
- 详细变更：[CHANGELOG.md](CHANGELOG.md)

## 贡献与许可

- 本项目采用 **MIT License**（见 [LICENSE](LICENSE)）；第三方项目不适用本项目许可。
- 参与前请读 [CONTRIBUTING.md](CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)；安全报告用 GitHub Security Advisories（见 [SECURITY.md](SECURITY.md)）。
