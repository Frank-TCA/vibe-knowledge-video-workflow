---
name: xumu-vibe-video-creation-workflow
description: 叙幕Vibe视频创作工作流（v2.3.0 导演中心制 / 全量参考 / 实现一致性硬审计 / 连续执行保留人工关口 / 门禁闭包 / 帧级实测 / 叙事驱动 / 多引擎 / 镜头连续性 / 故事演出 / 反伪 PPT 版；9项需求含音效；分镜设计强度+shot_link+continuity_matrix+分镜落盘回执+关口3；样片落盘回执+关口4；阶段4按场景选 HyperFrames/Remotion/Three.js/Blender/Canvas 2D/Canvas 2.5D/WebGL/WebGPU/fframes/kinetograph/VideoFlow 并写 toolchain_plan.json；接入 dsh-video-storyboard/claude-video-kit/FireRed-OpenStoryline/pmndrs/postprocessing/PySceneDetect/PaddleOCR 等）。用户给文案要做知识短片、知识动画、科普视频、叙幕Vibe 风格成片，或说“按 叙幕Vibe视频创作工作流做视频”时先加载本技能。覆盖：以**叙事弧线**为核心的爆款改写方案（故事母题、七拍弧线、主角/欲望/阻力/代价、冲突/画面证据/情绪转折/记忆符号、六维制作分+传播力留存评分，爆款综合分=制作×70%+传播力×30%；方案末尾先换一批后自定义）→ 改写稿确认（narrative_arc.md/retention_curve.md/rewrite.md，报绝对落盘路径）→ 视频需求确认 **8 项**（视频时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/交付物；候选带来源/理由/就绪成本/许可付费状态+五维评分并明确最推荐，末尾先换一批后自定义并排除已出现候选）→ 阶段3 故事导演组自动决策（director_plan.json：剪辑节奏/动效/镜头语法/运镜/转场/音效/立体电影感；beatgrid BPM/拍号/全部重拍时间；画面每变一次都落重拍100%；必做四段 animatic、Look Kit、钩子A/B）→ 阶段4 全量 340 仓+本机/registry 深度选型（六维：电影感与立体感增益30/叙事与镜头节奏适配20/风格母题统一15/可控性与可组合15/记忆点与回扣10/落地成本10；许可/付费资格门槛；primary/backups+proof）→ 阶段5 音频轨（前5镜口播试配）→ 阶段6 前5镜冷开场样片 A/B（时长=该版前5镜duration之和，不固定10秒；报两版绝对路径）→ 阶段7 重走8项确认循环→ 阶段8 全片渲染（video_feel_report/production_report）→ 阶段9 叙事/立体/电影感/双模式审片 → 阶段10 交付（封面2–3候选含A/B双主推+备选；3标题候选；publish.md/experiments.json）→ 阶段11 发布后24–72h复盘回写记忆符号/Look Kit。围绕去PPT感、明确故事线、强立体感、强电影视觉感、强记忆点、能成为爆款。触发词：Vibe知识大赏、知识视频、知识短片、知识动画、科普视频、爆款改写、改写方案、前5镜样片、逐项确认、叙事弧线。
---

# 叙幕Vibe视频创作工作流（v1.1 叙事驱动版）

## 何时用

用户要制作 叙幕Vibe 风格知识短片（或说“做一条知识视频/知识动画/科普短片”），或给出一段文案要求按 叙幕Vibe视频创作工作流创作时，加载本技能。

配套资料（`references/`，另有工作区原件）：
- `references/workflow.md` —— 完整工作流规范（逐维度细则、提示词模板、硬验收门槛、导演自动决策字段）
- `references/Vibe知识大赏视频创作开源项目参考清单.md` —— 340 个规范仓库的开源参考清单（v2.0 分类重编）
- `references/reference-archive.md`、`references/archive/projects.json|csv` —— 340 仓库分类归档与数据（P00–P15，91/340 许可风险）
- `references/project-analysis.md` —— 清单分析与视频感优化报告

> 任何视频任务仍须先加载 `openmontage-video-knowledge` 并按其路由读知识包；实际渲染用 `hyperframes` / `remotion-*` / `media-use` 等 DSH 技能。

## 铁律

1. **故事第一（叙事弧线为核心）**：爆款不是信息更多，而是**冲突清楚、情绪有转折、结论可复述、符号可记住**。没有完整叙事弧线（钩子→常态代入→冲突打破→升级/代价→机制与画面证据→顿悟/记忆句→回扣/行动）或只有资料罗列的方案不得推荐。**故事感来自冲突，电影感来自镜头和声音，记忆点来自重复出现的符号，爆款来自可复述的观点和可参与的情绪。**
2. **改写前置**：收到文案第一件事是先出爆款改写方案，不是先问视频需求。**你确认 `narrative_arc.md`、`retention_curve.md`、`rewrite.md` 后才进入视频需求确认。**
3. **先样片，后全片**：先出前 5 镜冷开场 A/B 样片；**样片经关口4确认采用后直接进入阶段8全片渲染，不再按固定顺序复核 9 项**。只有用户提出修改时才按影响范围重做并重出受影响样片（先回执后关口4再确认）；用户确认采用/满意即锁定并解锁全片。
4. **视频需求确认只有 9 项**（固定顺序）：**视频时长、视觉风格、画幅、画质、帧率、背景音乐、口播音色、音效、交付物**。**音效（第8项）由用户选择音效包/方案，不得省略**；**剪辑节奏、动效、镜头语法、运镜、转场**（5项）不再问用户，由阶段3故事导演组基于叙事弧线/9项选择/音乐/音效方案/口播模式自动决策写入 `director_plan.json`（其中 `sound_design` 只在用户已选音效包内编排具体 SFX 事件/触发/混音）；组件/素材/是否允许 AI 生视频也不在9项（阶段4自动匹配；默认不调用付费AI生视频）。逐题弹选不跳题、推荐置顶可用单步「采用推荐并下一题」、候选带来源/理由/就绪成本/许可付费状态+五维评分并明确最推荐；末尾先「换一批」后「自定义」；换一批排除本题已出现候选、给未出现过的2–3个+评分+推荐，池尽如实说明；时长下限/相反口播模式回退/付费许可见下。9项完成汇总 brief.md，用户确认后进入阶段3。
5. **一份分镜表是唯一事实来源**：`storyboard.json` 驱动画面、字幕、音效、动效、运镜、转场、审片与发布包；改哪镜只重渲哪镜。
6. **付费与许可红线（不占 9 项确认）**：默认纯代码 + 本机已装技能/素材 + CC0/已授权；任何方案或候选用到**付费 API**、**需下载外部素材/模型**或**「未声明/自定义许可」项目**时，必须在方案/选项的「依赖与成本」「许可与付费状态」里标明费用、下载量、许可风险，并在执行/下载前取得用户明确同意；未声明许可只作候选与灵感，未经同意不得进入 `04_assets/` 或成片；进入成片的素材/模型记录在 `00_input/授权与来源.md` 或 `brief.md`。
7. **无页眉、无页脚**：视频画面不设页眉/页脚或常驻顶部/底部信息栏——不放大标题顶栏、栏目名/系列名、期号、页码、日期、账号/Logo 水印、版权条、口号条、固定装饰边框/底栏；画面只呈现当屏内容。字幕按安全区显示，是内容字幕不是页脚装饰；标题/关键词作为当屏叙事元素入场/退场/变形，不常驻。
8. **去 PPT / 强立体 / 强电影 / 强记忆点硬门槛**：见「硬门槛」；`video_feel_score ≥80` 才出全片/交付；`downbeat_hit_ratio = 100%`（误差≤1帧，样片与全片同标准）；`memory_symbol` 至少 3 次出现（开头/中段/结尾）并有初始→形变→回报态。
9. **口播 / 无口播双模式纪律**：有口播——句子简短（≤18–25 汉字）、一意一句、术语通俗解释，每 10–15s 新悬念/证据/转折，关键句前后 0.3–0.8s 停顿，字幕只关键词/关键数字/结论（≤2 行），画面不逐字配图、不机械念稿；无口播——一镜一信息、改写句 100% 上屏且每句≥2.2s、主副字幕/关键词/图形化知识装置，音乐/音效/画面证据承担叙事，禁止图片轮播/文字堆砌/无动作静镜。两者都**不让画面承担文章全部文字、不让配音机械朗读文章**。
10. **交付路径**：`rewrite.md`、每轮 A/B 样片与各自自查表必须给出可点击绝对落盘路径；未报视为未交稿/未交样片，不得要求确认或解锁全片。
11. **多引擎工具链按场景选择（v1.2）**：不在开工时锁死单一引擎。阶段4探测本机环境/许可/成本，按每镜实际场景选主时间线（HyperFrames 或 Remotion 二选一）+ 每镜路由（Three.js 实时 3D 嵌入、Blender 离线预渲 hero 镜头素材、HyperFrames 2D/2.5D）+ fallback；写 `02_story/toolchain_plan.json` 并对关键路线做 proof。外部安装/下载/付费/Remotion 公司授权/未声明许可必须先获明确同意，未获批不得用，走 fallback；混合路线保持帧率/分辨率/色彩/时间码/重拍一致；引擎/工具版本纳入缓存依赖。

12. **分镜落盘回执 + 关口 3（确认采用后才进样片生产）**：阶段3全部分镜产物（`storyboard.json`、`continuity_matrix.json`、`director_plan.json`、`rhythm_plan.json`、`hook_variants.json`、`animatic/animatic_report.md` 等）完成后，**先在会话发《分镜落盘回执》**（不提问）：逐项给绝对落盘路径+可点击 Markdown 链接、存在性/大小、镜头数/总时长、连续性 pair_pass/avg_link_strength、七拍覆盖、memory_symbol 出场、钩子A/B差异、animatic结论；**回执发出后**再问【关口3】是否采用当前分镜还是修改；**确认采用后才允许进入阶段4/5/6并生成样片；未确认或未报路径不得提问/不得生产**；要改则修改分镜后重新发回执、重新问关口3。阶段7导致分镜重写时同样重走此步。
13. **样片落盘回执 + 关口 4（确认后直接进阶段8）**：样片生成后**先发《样片落盘回执》**（不提问）：A/B两版样片与 `check.md`/`check_B.md` 的绝对路径+可点击链接、存在性/大小、ffprobe时长/分辨率/帧率、round-NN、重拍/连续性/反幻灯片/引擎路线摘要。**回执之后**才问【关口4】确认采用哪版（A推荐/B对照）还是要改；未确认不得继续；要改→按影响重出受影响样片→重新发回执→重问关口4。**用户确认采用某版后直接进入阶段8全片渲染，不再按固定顺序复核9项（原关口5并入关口4，不再另设）**；未先发回执/未报路径视为未交样片，不得提问关口4、不得解锁全片。
14. **分镜设计强度 + 镜头缝合连续性（v1.4 硬规则）**：每镜必填 `shot_function`（hook/setup/escalate/evidence/turn/payoff/breathe/callback）、`state_change`（必须 X→Y 可见状态变化）、`visual_intensity`1–5、`shot_link`；任意连续3镜 `shot_function`/`visual_intensity` 不得全同、不得全为 setup/evidence；每镜具体 `subject_action` 非文字主视觉+空间层；**每对相邻镜 `shot_link` 必须有 at least 1 视觉/动作锚点(action/shape/object/motion/gaze/camera/color_match)+至少1声音/叙事锚点，`carried_anchor`/`sound_bridge`非空、`link_strength≥3`、全片avg≥4.0，连续3切点不得同 primary_link、全片≥4种 primary_link，`continuity_matrix.json` pair_pass_ratio=100%**；峰值/转折入点必须视觉/动作主链且强度≥4。所有镜头缝合规则见 workflow 6.2.0/6.2.1；未过不得出样片/交付。

15. **可读版分镜 `02_story/storyboard.md`（v1.4.1 必需）**：阶段3必须由 `storyboard.json` 通过 `scripts/export_storyboard_md.py`（或等价实现）生成 `02_story/storyboard.md`，供用户/导演直接阅读（镜头总表、逐镜可读卡片、连续性矩阵、自检摘要）；`storyboard.json` 是唯一事实来源，任何修改先改 JSON 再重新生成 md，两者版本一致；**关口3回执与提问必须同时给 storyboard.json 与 storyboard.md 的绝对路径+可点击链接，用户先读 md 再确认采用/修改**；未供 md 不得过关口3/不得生成样片。 **格式硬校验（v1.9.1）**：生成后必须运行 `python scripts/check_storyboard_md.py 02_story/storyboard.md` 并通过；所有 Markdown 表格必须表头+分隔行+数据行连续、**行间不得有空行**、每行列数一致；自定义导出脚本也必须通过；失败不得过关口3/不得生成样片。

16. **多引擎扩展 + 反伪 PPT / 实现一致性审计（v1.5）**：多引擎路由除 HyperFrames/Remotion/Three.js/Blender/fframes/kinetograph/VideoFlow 外，还支持 **Canvas 2D（`canvas2d`）、Canvas 2.5D（`canvas25d`）、WebGL（`webgl`）、WebGPU（`webgpu`，仅实测支持时）**；可作 `master_engine` 或 `shot_routes`（嵌入用 `embedded_canvas`/`embedded_canvas25d`/`embedded_webgl`/`embedded_webgpu`）；**Canvas 2.5D** = ≥3 个 Canvas 2D 独立视差层 + 前景遮挡/景深/尺度/体积光 + 相机 2D 变换，必须测到层间视差与主体运动，不得只是平面大字+光晕；Canvas 2D 必须画出主体变化/真实 2.5D 视差，WebGL 用于真实透视/着色器/实例化/强立体 hero，不得只当光晕背景。**反伪 PPT（workflow 7.2，硬规则）**：阶段8输出 `07_qa/render_trace.json`（逐镜模板/布局/引擎路线、`consumed_fields` 是否实际消费 `shot_function/state_change/shot_link/motion_plan/subject_action/dramatization_ref/light_time/detail_notes` 与 `visible_story_event`、真实深度层、主体 vs 背景运动、边界帧证据）；阶段9输出独立 `07_qa/anti_ppt_audit.json`（`self_assessed=false`，`downbeat_method` 不得只写 by construction）。阈值：`distinct_layout_count≥min(8,max(4,ceil(shot_count×0.25)))`、`max_template_share≤25%`、`max_same_layout_run≤2`、`pure_text_card_ratio_measured≤15%`、`background_only_motion_ratio≤20%`、`hero_motion_shot_ratio≥60%`、`boundary_visual_match_ratio≥85%`、`dramatized_shot_ratio≥75%`、`headline_card_ratio_measured≤12%`、`max_visible_story_event_gap_s≤10s`、`muted_story_pass=true`、`scene_cut_checked=true`、`video_feel_score≥85`。CSS 光晕/渐变/粒子/文字投影不算 depth_layers；文字淡入/缩放/背景循环不算主体状态变化；自评分/纸面 `link_strength` 不算通过；审计失败→回阶段3/4/8改分镜/引擎/实现，不能只改报告数字。校验脚本 `scripts/check_anti_ppt.py`（示例：`python scripts/check_anti_ppt.py templates/anti_ppt_audit.example.json --trace templates/render_trace.example.json --storyboard templates/storyboard.example.json`）。

17. **故事被演在画面里 / `dramatization_plan.json`（v1.6，硬规则）**：阶段3必须先写 `02_story/dramatization_plan.json` 再写 storyboard；`rule="show_dont_tell"`；每 beat 必填 actor/desire/obstacle/visible_action/reaction/consequence/before_state/after_state/proof/on_screen_text_role/shots[]/motif_transition/dramatization_type；抽象概念拟人化/物化为有目标阻力的系统；`visible_action` 不能写展示/说明/介绍/放大/滑入/淡入，`proof` 不能只是字幕旁白；**dramatized beat ratio（非 typography_only）≥70%**、连续 typography_only 失败、前3 beat 不得全为 typography_only；`scenes[]` 为 3–5 镜小场（setup→struggle→turn/payoff，micro_arc+question_answered，覆盖全部 beats/shots）；storyboard 每镜 `dramatization_ref=beat_id` 且与 beat.shots 一致，一镜只属一个 beat。**定义：关掉声音不看字幕也能看出“谁想要什么→遇到阻力→做了什么→发生什么后果”；屏幕文字只做关键词/数字/引语/字幕/标注/CTA，论证由动作/物体/空间事件承担；只换标题/数字/背景色、主体没有可见状态变化不算演出。** 校验 `scripts/check_dramatization.py`；阶段9 `muted_story_pass=true`、`dramatized_shot_ratio≥75%`、`headline_card_ratio_measured≤12%`、`max_visible_story_event_gap_s≤10s`。

18. **电影感画面 / 大远景 + 贴身细节 + 光时间（v1.7）**：阶段0 每套爆款改写方案必须写明 **大远景/建立镜头≥1、贴身特写/微距细节≥1、光线时间线（time_range、光源、色温、阴影方向/长度变化，至少每个幕/小场一次可见光变）、关键镜头细节≥3类；**全量 340 检索与参考后，每套方案至少列出 3 项参考资产（覆盖大远景/贴身细节/光时间；可借鉴/优化/弃用；不要求采用/评分；可参考 reelmimic/mg-styles-15/Cinema DNA/awesome-opus-5-5-video-prompts/Blender VK-311/pmndrs/postprocessing VK-325 等，也可自研/本机）**；缺大远景/贴身特写/微距/光时间/细节密度→默认不推荐，导演可说明破格理由/取舍/风险并经用户确认（事实/许可/安全不可破格）；未完成全量检索/未交 `reference_scan_stage0.json`/参考<3项 → 方案不合格。阶段3 storyboard 必填 `light_time`（至少2种随时间变化）与 `detail_notes[]`（每镜≥3条具体细节），全片至少1个大远景/远景/全景 + 1个特写/微距/近景；`check_storyboard.py` 校验；渲染 trace 必须消费 `light_time/detail_notes`。屏幕文字只做关键词/数字/引语，画面负责演故事与时间。**禁止全片静态光晕/大字中景卡片。**

20. **导演中心制 + 全量参考（v1.9，最高创作原则）**：**执行工作流的 AI 导演对“如何创作”拥有最终判断权和决策权**；所有开源项目/开源资产/参考清单/模板/评分/工具推荐/star/许可标注**仅作参考、素材与可行性证据**，不是必须采用、不是自动裁决、不是打分投票。**但阶段0与阶段4都必须先做全量开源资产检索与参考（340 全部条目；不得只看 star/常用库）**：阶段0写 `00_brief/reference_scan_stage0.json`（`scanned_total=340`、`scanned_by_category` 与归档一致、`reference_hits≥3`、`per_scheme_refs`、`director_decision`；`check_reference_scan.py`），阶段4写 `04_assets/selection/scan_coverage.json`（全量340；`check_reference_scan.py`）。**检索与参考是强制的，采用不是强制的**：在完整参考基础上，导演最终决定 **采用/优化/改造/弃用/自研/本机/经批准商业**；不强制逐项评分/3–5候选/安装/采用，不强制 `primary=eligible最高分`/固定 backup 数量；评分/六维评估/candidates/scoring 只是可选参考工具。导演围绕 **反 PPT 感、故事感、画面感、电影感、记忆点、爆款潜力** 自主判断，可偏离评分/模板/默认建议但必须写清创作理由/取舍；**用户确认关口、事实、许可/付费、安全与交付约定不可越过**。用 `04_assets/selection/director_decision.md`（或 chosen_assets.json.director_decision）记录最终决策/参考依据/理由/取舍。

22. **v2.0.0 实现一致性硬审计 + 故事演出前置（最高运行门槛，覆盖前文冲突）**：
- 阶段0–1：必须写 `01_rewrite/story_actions.json`（七拍每拍 actor/desire/obstacle/visible_action/reaction/consequence/before_state→after_state/proof/visual_type/screen_text_role + director_decision），通过 `scripts/check_story_actions.py` 后才可关口1；参考扫描 `reference_scan_stage0.json` 的 VK/name 必须真实存在于归档、per_scheme_refs 必须来自 reference_hits（`check_reference_scan.py`）。
- 阶段3：必须先写 `02_story/toolchain_preflight.json`（逐镜 planned_engine/integration_mode/feasibility/risk/fallback_engine；proof_needed/blocked→gate3_mode=provisional + return_to_gate3_if_downgraded=true），通过 `check_toolchain_preflight.py`；`dramatization_plan.scenes` 每场 3–5 镜（收尾小场可 2 镜）、不再只查字段存在；`storyboard.md` 需通过 `check_storyboard_md.py`；**关口3前必须运行 `python scripts/check_project_bundle.py <project> --stage 3` 并通过**，否则不得发分镜回执/问关口3。
- 阶段4：`scan_coverage.json` 必须含全量340 + `reference_hits≥3`（VK 校验）+ `director_decision_file` + `reference_basis`；`director_decision.md` 写明参考依据与采用/优化/自研/弃用决定；关口前跑 `check_project_bundle.py <project> --stage 4`。
- 阶段6：**样片级反伪 PPT 审计前置到关口4之前**：`07_qa/sample_render_trace.json` + `07_qa/sample_anti_ppt_audit.json`（scope=sample），用 v2.0.0 阈值 + 证据文件/哈希/独立审片字段运行 `check_anti_ppt.py`，并跑 `check_project_bundle.py <project> --stage 6`；未过不得问关口4。
- 阶段8–9：全片 `render_trace.json` 必须含 `storyboard_hash`（真实 sha256）+ `instrumentation{mode,evidence_files}` + 每镜 `consumed_evidence`（每个关键字段的真实消费证据）+ `renderer_files/proof_refs/boundary_link.frames` 真实存在；`anti_ppt_audit.json` 必须含 `scope/storyboard_hash/render_trace_hash/scene_cuts_file/scene_cuts_hash/independent_review{reviewer_id,reviewer_role,blind_to_author=true,method,artifact_path}/muted_review{mode=muted,retell,understanding_passed,artifact_path}`；`--project-root` 校验时所有引用证据文件必须存在、hash 必须匹配；trace 与 storyboard/dramatization 交叉校验 `dramatization_ref/shot_id/visible_story_event`；**最终分数只认 audit.video_feel_score，video_feel_report 必须一致**；关口5前必须跑 `check_project_bundle.py <project> --stage 9`。
- v2.0.0 阈值：distinct_layout_count≥min(8,max(4,ceil(shot_count×0.25)))、max_template_share≤25%、max_same_layout_run≤2、pure_text_card_ratio_measured≤15%、headline_card_ratio_measured≤12%、background_only_motion_ratio≤20%、hero_motion_shot_ratio≥60%、boundary_visual_match_ratio≥85%、depth_layers_measured_avg≥3.0（每镜 depth_layers_real≥3）、dramatized_shot_ratio≥75%、max_visible_story_event_gap_s≤10s、video_feel_score≥85。
- `gate3_mode=provisional` 时阶段4 proof 不达标或引擎/资产 fallback 降低画面表达 → 必须回阶段3重确认分镜，不得静默改文字卡；独立审片必须真实独立（不可同一 AI 自评冒充 `self_assessed=false`）；未完成须如实标注；不许伪造 hash/证据/独立审片；事实/许可/付费/安全/用户关口不可越过。

23. **音效候选「不要音效」（v2.1.0）**：第 8 项音效确认的候选项必须包含 **`不要音效`（无任何 SFX；保留已选背景音乐；有口播则保留口播）**，与电影冲击包/克制UI包/拟真环境包/本机19cue+Tone.js/CC0库/开源生成并列。
- 用户选定「不要音效」后：`brief.md` 记 `音效=不要音效（SFX none）`；`director_plan.sound_design` 写 `enabled=false / sfx_events=[] / sfx_layer=[]`，不编排 whoosh/riser/hit/foley/air；`storyboard` 每镜 `sfx_layer=[]`、`sfx=[]`、`sound_bridge` 可用 BGM 重拍/口播停顿/静默张力；Look Kit 签名音效本片跳过。
- 阶段5 不生成 `sfx.wav`，混音只用 `bgm.wav`（有口播再加 `vo`），`mix_sample.wav`/`final_mix.wav` 同；阶段6/8/9 不要求“带声效转场”、`SFX命中≥90%`、`主转场whoosh/riser`、视觉峰 hit/foley，改查 BGM/口播重拍对齐、画面运动/剪辑强调与响度（-14 LUFS/-1 dBTP）；不要音效时不得为了“过检”偷偷生成 SFX。

24. **阶段2 `brief.md` 确认后连续执行 + 保留人工关口（v2.2.1，纠正 v2.2.0；覆盖前文冲突）**：
- **关口0/1/2/3/4/5 全部保留**：关口3（分镜采用/修改）、关口4（A/B样片采用/修改）、关口5（成片预览确认）**仍必须向用户发回执并提问、等待用户确认；不得改成内部自检节点，不得自动放行**。
- **「不要断/不要退出任务」含义（阶段3→阶段10 自动推进，到正式关口停下等用户确认，阶段中途不得退出）**：阶段2 brief 确认后立即写 `00_brief/run_state.json`（`brief_confirmed=true, auto_continue=true, current_stage="3", target_stage=10, pending_gate="gate3", stop_only_on=["user_gate_confirmation","explicit_user_instruction","true_blocker"]`）；**自动连续完成当前阶段全部产物，不得只写一半/缺少 storyboard.md 等文件就结束，不得在阶段中途退出任务**。阶段3完整并通过 `check_project_bundle.py --stage 3` 后发《分镜落盘回执》+【关口3】是否采用/修改，等用户回复；用户确认后立即自动做阶段4→6完整样片+样片级审计→发回执+【关口4】A/B采用或修改；用户确认后立即自动做阶段8→9全片+全片审计→发终审+【关口5】成片预览确认；用户确认后自动交付/阶段10。用户确认后**不得再问“要不要继续”**，直接进下一阶段。
- 禁止：阶段未完成就退出；未跑 bundle PASS 就报完成；未发回执/未问正式关口就停；用户确认关口后停住再问“继续”；把关口改内部自检；把 brief 确认后停在“待确认”旧状态。
- 允许停：仅 (a) 正式关口已发回执并明确提问，等待用户确认；(b) 用户明确说暂停/停止/先做到X/修改X；(c) 真实阻断（需付费/购买/授权/外部下载/安装且无授权fallback；缺用户独占素材/录音/发布数据；事实/安全/法律/平台合规无法自行决定；用户改已确认brief关键项须新确认）。其余不得中断。
- `gate3_mode=provisional`：阶段4 proof 失败/fallback 降低画面表达 → 自动修/重做后**回关口3重新请用户确认**，不得静默改文字卡或跳过确认。
- 阶段7仅按用户主动修改/关口意见重做受影响部分→重出受影响样片→重发回执→重问对应关口；阶段11用可用发布数据复盘，不阻塞阶段10交付。

25. **v2.3.0 运行门禁闭包 + 关口账本 + 真实 animatic + 帧级实测 + 故事谱系（与前文冲突以此条为准）**：
- **关口账本 `00_brief/gates.json` 强制**：记录 gate0..gate5 `status/confirmed_by/confirmed_at/confirmed_artifact/artifact_hash`；`confirmed_by` 必须是真实用户，禁止 ai/auto/agent 标 confirmed。bundle stage3 要求 gate0-2 confirmed & gate3 pending；stage4/6 要求 gate0-3 confirmed & gate4 pending，且 **gate3.artifact_hash == 实际 storyboard.json sha256**；stage9 要求 gate0-4 confirmed & gate5 pending；`run_state.pending_gate` 必须与阶段相符。关口3/4/5 仍必须向用户发回执并提问、等用户确认；用户确认后立即自动继续，不得再问“要不要继续”。
- **`check_project_bundle.py` 全闭包**：stage3 必须存在并校验 run_state/gates/budget_preflight/story_actions/reference_scan_stage0/facts.md/visual_style.md/director_plan/rhythm_plan/dramatization_plan/storyboard.json+md/continuity_matrix/hook_variants/look_kit/toolchain_preflight/animatic manifest/beatgrid，并跑 check_story_actions、check_reference_scan、check_beatgrid、check_storyboard --beatgrid、check_director_plan --beatgrid、check_dramatization、check_story_lineage、check_storyboard_md、check_toolchain_preflight、check_animatic_manifest；stage4 必须含 scan_coverage/director_decision.md/toolchain_plan.json 并跑 check_reference_scan/check_toolchain_plan；stage6 必须含 sample audit+trace+真实 sample_first5*.mp4≥2+check*.md，跑 check_story_lineage/check_anti_ppt(sample,--project-root)；stage9 必须含 render_trace/anti_ppt_audit/scene_cuts/video_feel_report/measured_metrics/OCR可读性/production_report/review_receipt/全片MP4，跑 check_story_lineage/check_anti_ppt(full,--video-feel,--measured,--project-root)/check_storyboard_md。bundle FAIL→自动修复≤3轮；仍失败按 fallback/如实记录，不得谎报 PASS。
- **阶段3真实 animatic**：`02_story/animatic/animatic_manifest.json`（≥4 段：开场前5镜/首高潮/中段5–8s/收尾 + 6–10 张关键 stills；`check_animatic_manifest.py --project-root` PASS）；关口3回执必须给 animatic MP4/关键帧绝对路径+可点击链接，让用户看运动，不能只给 storyboard.md 表格；animatic 不替代阶段6样片/关口4。
- **故事谱系 `check_story_lineage.py`**：stage1 story_actions → stage3 dramatization_plan → storyboard 的 beat 数/顺序/beat_id/beat_function 一致，visible_action/consequence/before/after 不得偷换成无关文本，storyboard shot 的 dramatization_ref 一致；stage3/6/9 bundle 强制。
- **参考转译 `reference_translations[]`**：阶段0与阶段4的 reference_scan/scan_coverage 必须≥3条 `{ref_id, mechanism, applied_to_shots[], translation, decision∈reference_only|borrow_mechanism|adapt|reject}`；ref_id 必须来自 reference_hits；check_reference_scan.py 强制；防止全量扫描只列项目名。
- **帧级实测**：`scripts/measure_render.py` 对真实 MP4 用 ffmpeg 抽帧输出 `07_qa/measured_metrics.json`（motion_energy/moving_ratio/边界 pixel_diff/hist_similarity）；audit 需 `measured_metrics_hash`=sha256；`check_anti_ppt.py --measured` 校验；stage9 bundle 强制 measured_metrics.json。客观代理不替代独立审片；不得伪造 hash/指标；独立审片须真实独立或由用户关口确认。
- **预算与学习**：阶段3必须有 `00_brief/budget_preflight.json`（模板 budget_preflight.example.json；超预算不自行付费/下载，走真实阻断或授权 fallback）；阶段11复盘必须有 `09_growth/lessons.json`（模板 lessons.example.json：真实指标/lessons/writeback），阶段0读取历史 lessons。
- **阈值单一源**：`config/thresholds.json` 是反伪 PPT 阈值唯一来源，check_anti_ppt.py 从此加载；check_repo.py 检查旧阈值字面残留。模板：gates.example.json / animatic_manifest.example.json / measured_metrics.example.json / budget_preflight.example.json / lessons.example.json。

## 阶段 0 · 爆款改写方案（以叙事弧线为核心；先于一切确认；关口 0）

收到文案**先不进入视频需求确认、不写分镜、不写提示词、不建工程、不渲染**。先读文案，遍历**本机素材与能力 + Vibe知识大赏视频创作开源项目参考清单**，给**2–3 套改写方案**。目标不是总结文章，而是找到**值得被拍成视频、观众愿意看完并记住的故事**。

### 遍历来源
- **本机素材与能力**：HyperFrames `frame-presets` 13 套、OpenMontage visual-style gallery 5 套、`palettes` 9 套、本地字体（NotoSansSC / NotoSerifSC / 楷体 / 文楷等）、图标（Lucide/Tabler 等）、3D 资产、`local_tts` registry（Frank-V1）、`hyperframes-media` 内置 BGM/SFX、OpenMontage `hyperframes-animation` 规则与 blueprints、`transitions` 目录、本地工具链（Node/ffmpeg/Python/Edge/HyperFrames/Remotion 技能）；可复用改写来源：xiazhuo123456789/vibe-knowledge-video（structure-bible/copywriting-rules/visualization-design）、gnipbao/vibe-zhishi（10 秒开头）、wchhywizd/vibe-knowledge-interactive（互动式反常识开场）、HeyChengC/vibe-knowledge-film（导演分镜表）、LuZhong-Li/vibe-knowledge-video-skill（带旁白规范）、OpenMontage narration/motion-graphics 等。
- **Vibe知识大赏视频创作开源项目参考清单**：`references/Vibe知识大赏视频创作开源项目参考清单.md` 全部条目（结构/叙事/钩子/动效/转场/配音/音乐音效/素材/整条流水线）。

### 每套方案必须写清（缺一不可）
`方案名`（纯名称）、`核心思路`、**`故事母题 story_premise`**（“大家普遍以为 A，但真实情况是 B；因为 C，所以 D；如果你正在做 E，必须记住 F。”）、**主角/处境/欲望/阻力/代价**、**七拍叙事弧线**（①钩子 0–3s 冲突/损失/反常识/身份代入 → ②常态/代入 3–8s“大家以为 A”+观众处境 → ③冲突/打破 8.6s“但真相是 B”+核心悬念 → ④升级/代价（为什么必须现在搞懂/风险/阻力/open loop）→ ⑤机制与画面证据（案例/对比/数据/实验/流程）→ ⑥顿悟/记忆句（可复述结论+情感峰值）→ ⑦回扣/行动（回扣开头+可执行动作/CTA）；每拍标时间、内容、情绪强度 1–5）、**张力/情绪曲线**（有上升/转折/峰值/释放，不全程同一强度）、**冲突 / 画面证据 / 情绪转折 / 记忆符号四要素**、**`memory_symbol` 记忆符号**（1 个核心视觉+语言符号；简单、可重复≥3 次、会变化、可截图、可口播；写初始态→形变→回报态、出现镜头、金句、截图帧）、**视觉母题链**（`motif_before→motif_after`）、**电影感与立体感规划**（景别变化+主动运镜+2.5D/3D空间+光影/镜头质感+前景遮挡/景深；标 1–2 个 hero 镜头）、**视觉峰值规划**（每 8–12s 一个，服务叙事拍/情绪曲线）、**开场钩子 A/B**（反常识/悬念/损失/身份中两类；A 推荐、B 对照）、**口播适配（适合有口播 / 适合无口播 / 两可 + 理由）**、`依赖与来源`（本机哪套/开源哪个；标注许可与付费/下载状态）、`优点/风险`、`制作成本`、`六维制作评分+总分`、`传播力/留存评分`、`爆款综合分`。评分理由必须引用文案原文与受众假设，不能只写“故事感强/容易火”。

### 评分（100 分制，统一口径）

**六维制作分（叙事优先，100 分）**

| 维度 | 满分 | 看什么 |
|---|---:|---|
| **叙事弧线力** | 30 | 主角/处境/欲望/阻力/代价是否成立；七拍完整；冲突→升级→证据→顿悟→回扣有因果；张力/情绪曲线有起伏；缺关键拍/无主角欲望阻力代价→本项不及格且不得推荐 |
| 钩子与传播力 | 20 | 0–3s 反常识/悬念/损失/身份代入能否停住；一句话可复述？情绪唤起/互动动机有证据 |
| 画面证据与可视化/动效潜力 | 20 | 母题可动性 8 + 镜头/空间变化潜力 6 + 视觉峰值与电影感设计 6；证据能被看见/演示/对比，而非口头断言 |
| **记忆符号与回扣** | 10 | `memory_symbol` 简单/可重复≥3次/有变化/可截图/可口播；可截图知识装置或金句+首尾回扣 |
| 口播/无口播适配度 | 10 | 有口播：短句≤18–25字、一意一句、术语解释；无口播：一镜一信息、字幕强视觉化、音乐/音效/画面证据承担叙事；不逐字配图 |
| 本机落地与成本 | 10 | 本机素材/技能复用、渲染耗时、付费调用、版权风险 |

**传播力/留存评分（独立 100 分制，必做）**：受众清晰与场景匹配 20 / 钩子与留存曲线 30（0–3s 停住、3–8s 承诺/悬念、8.6s 点题、**每 10–15s 新钩子/证据/转折/奖励**、结尾回扣/CTA）/ 情绪唤起与可转述性 25 / 互动收藏动机 25。所有评分理由引用文案/受众证据。

**排序**：**爆款综合分 = 制作六维总分 × 70% + 传播力留存评分 × 30%**；展示制作分/传播分/综合分与各维分。第 1 名标「推荐」，明确说最推荐哪套及理由。**硬否决（不得推荐）**：叙事弧线缺关键拍、无主角/欲望/阻力/代价、叙事弧线力<18/30、制作<60、传播<60、纯文字堆叠/纯信息罗列（除非用户明确要求极简字幕流且说明风险）。**同批差异度**：在「叙事弧线类型（如悬念反转/英雄旅程/推理剥笋/损失警世/日常实验）/ 冲突类型 / 开场钩子类型 / 口播适配」中至少两项明显不同；每批至少 1 套“强叙事弧线+强记忆符号+强画面证据”方案；`换一批` 亦满足且与已出现方案不同。

### 选项与「换一批」（强制）
- 用交互选项弹用户选（一次一题）；候选项只写**纯方案名**（可带「推荐」标记+简短理由）；末尾并列 **`换一批`** 与 **`自定义`** 两个独立选项；候选前不加「换一批」前缀。
- `换一批`：按文案重新遍历本机+清单，同要求（2–3套、字段齐全、六维制作分+传播力留存评分、口播适配、推荐），**排除此前出现过的方案**（记 `00_brief/options_seen.json` 的 `rewrite_scheme`）；可反复换直到选定满意方案；池尽如实说明给 `自定义`/扩充方向选项。
- `自定义`：同样补齐六维制作分+传播力留存评分、叙事弧线/故事母题、口播适配与评分理由；**仍按同一综合分排序，只有综合分最高者标「推荐/最推荐」**；低于已有方案或叙事弧线不完整时如实说明分数、风险与差距，不得自动称推荐。选定写入 `01_rewrite/schemes.json`。

## 阶段 1 · 故事化爆款改写成稿与确认（关口 1）

按选定方案把原文案改写成能被拍成视频、能被记住的故事，产出三件套：`01_rewrite/narrative_arc.md` + `01_rewrite/retention_curve.md` + `01_rewrite/rewrite.md`（必须一致）。

### `narrative_arc.md`（故事骨架）
- `story_premise`（故事母题公式）；主角/对象与处境、欲望、阻力、代价；**七拍弧线**（每拍时间/叙事任务/内容/情绪1–5）；张力曲线；**冲突/画面证据/情绪转折/记忆符号**四要素；`memory_symbol`（名称、初始→形变→回报态、开头/中段/结尾≥3次出现、可口播金句、截图定格帧、5条验收：简单/可重复/有变化/可截图/能口播）；`open_loops[]` 与 `payoffs[]`（每个伏笔有回收）；证据链（断言→证据类型/演示→镜头→facts 来源）；`memorable_line`（可复述金句）+ `action`（具体可执行动作/CTA）；模式纪律。

### `retention_curve.md`（留存曲线）
逐段：时间/句段 → 观众此刻问题/情绪 → 答案/奖励 → 新钩子/下一段期待 → 对应改写句/镜头。覆盖 0–3s 停住、3–8s 承诺/悬念、8.6s 点题、**每 10–15s 至少 1 个新悬念/证据/转折或奖励**（不能有 >20s 无新问题/无奖励疲软段）、结尾回扣/CTA；写清目标受众与观看场景。

### 口播 / 无口播双模式纪律（改写与分镜共同遵守）

| 维度 | 有口播 | 无口播（纯字幕·音乐驱动） |
|---|---|---|
| 叙事主载体 | 人声语气/重音/停顿/节奏 | 画面、字幕、背景音乐、音效、剪辑 |
| 文案要求 | 口语短句，**每句≤18–25汉字，一句一个意思**；术语后立刻解释；关键数字/结论有铺垫 | 标题化/关键词化/强视觉化；信息密度更低；**一镜一个信息点**；改写后每句仍 100% 上屏且每句≥2.2s |
| 节奏 | 随口播断句；每 10–15s 新悬念/证据/转折；关键句前后 **0.3–0.8s 呼吸停顿** | 跟音乐重拍与视觉/镜头变化；靠画面证据、空间、声音推情绪 |
| 字幕 | 只辅助关键词/关键数字/结论，**不逐字复制全部台词**；≤2行、安全区、对比≥4.5:1 | 承担主要叙事功能：主/副字幕层级、关键词高亮、数字/图形化知识装置；改写句全量上屏但不把整段长文堆满屏 |
| 音乐/音效 | 托情绪不压人声；SFX 在关键动作/转折/留白；人声约 -16 LUFS，BGM 自动闪避 -24 LUFS 以下 | 音乐承担节奏/情绪/转场；SFX 承担拟声/卡点/空间/呼吸；留白/静默是节奏 |
| 易翻车 | 念稿、PPT 字幕、画面与内容脱节、每句逐字配图 | 纯图片轮播、文字堆砌、无动作、无空间纵深、无声音设计 |

**共同底线**：画面不承担文章全部文字、配音不机械朗读文章；**画面负责证明+情绪，字幕只负责关键语义**；口播与画面不逐字一一对应。

### `rewrite.md` 必含
1. 原意保留表（原句→保留/改写为/位置；`coverage.json` 登记；无口播每句改写稿必须上屏；有口播分「口播稿/屏幕文案」两列）；2. 开场钩子 A/B（不同类型，都能拍出前 5 镜，关联记忆符号）；3. 结构重排（按七拍写逐段文案；标估算时长、情绪强度、视觉证据、记忆符号状态；正式时长阶段2定，分镜按确认时长重排时间码）；4. 句子重写（拆短、口语化、术语即译、数字精确+口径/出处、避免无冲突开头、按模式控句长/密度）；5. 口播/无口播适配落实（按上表；画面演证据/情绪不逐句直译）；6. 逐条改写说明；7. 收尾落点（回扣+memorable_line+action/CTA+封面/标题候选，标题以「Vibe知识大赏」开头）；8. 待核查清单（阶段3写 facts.md）；9. 口播模式锁定（`有口播/无口播`；相反模式回退规则见阶段2）；10. 节奏提示（每段/句 `[起势/推进/加速/爆点/留白/收束]` + 对应叙事拍）；11. `retention_curve.md` 引用；12. `memory_points[]` ≥2 类（①反常识金句；②可截图知识装置清单/模型/公式/流程图；③贯穿视觉母题/记忆符号；④首尾回扣；**必须含①或②至少一种**）；13. 记忆符号引用（`memory_symbol` 名称/形变/出现位置，供分镜和封面使用）。

### 交付与确认
交稿必须在同一条消息给出 `rewrite.md` **绝对落盘路径+可点击 Markdown 链接**，并附 `narrative_arc.md`、`retention_curve.md` 绝对链接与要点摘要（故事母题/七拍/记忆符号/钩子A/B/估算时长/口播模式/待核查清单）；**未报路径视为尚未交稿**。用户确认→阶段2；不满意→改稿再确认，或回阶段0换方案。

**口播模式切换回退**：阶段2「口播音色」若选与已确认改写稿相反的模式（无口播稿→要口播 / 有口播稿→不要口播），不得直接继续：先回阶段1按新模式重写 `rewrite.md`（有口播：口播稿/屏幕文案两列；无口播：全部改写句子可上屏并重算最短可行时长），重新确认后，再回阶段2重确认受影响项（视频时长/口播音色/背景音乐等）。

## 阶段 2 · 视频需求确认（9 项，逐项弹选；关口 2）

**前提**：`narrative_arc.md`、`retention_curve.md`、`rewrite.md` 已确认。

### 交互方式（强制）
- 一题一题弹交互选项，不贴整张确认单；纯文字环境逐题发问、列出候选项等回复再问下一题。
- 每题给 2–3 个按「爆款改写文案 + 已确认故事/改写稿 + 前序已选结果」遍历本机素材与能力 + 开源参考清单匹配的候选；标注来源、匹配理由、是否本机就绪、成本耗时、**许可与付费状态（本机就绪/CC0/需安装/需付费/未声明许可）**；逐项打分（五维分+总分+理由）按总分排序，第1名「推荐」，**弹题时明确最推荐哪个选项及理由**并给选项评分表。付费/未声明许可须显式标注、执行/下载前另行同意。
- 候选项只写**纯候选名**；末尾固定 **`换一批`** 与 **`自定义`** 两个独立选项。9 项全部如此，无一例外。
- `换一批` 语义：按文案 + 已确认故事/改写稿 + 前序已选重新遍历本机+清单打分；**排除本题此前出现过所有候选**（`options_seen.json`），从未出现过里给最匹配 2–3 个+其中推荐项+理由；不随机、不重复；不足/池尽如实说明并给 `自定义`/扩充方向。不消耗确认、不改已确认项。
- 每题选定后复述一句再弹下一题；未拿到当前题明确选择不得跳题、不得开始创作。
- **低摩擦但逐项**：推荐项置顶高亮，提供单步操作「采用推荐并下一题」；仍逐题展示、不跳题；其他候选注明与推荐不同的影响；`brief.md` 自动列与推荐不同的项及影响。

### 视频需求选项评分标准（100分制，所有9项）
| 维度 | 满分 | 看什么 |
|---|---:|---|
| 爆款改写文案内容契合度 | 30 | 与已确认改写稿主题/信息点/语气/观众对象/**叙事弧线/故事母题/关键证据/记忆符号**是否对得上；能否承载改写稿句子与叙事拍 |
| 与改写稿口播/无口播模式一致度 | 20 | 有口播：句子口语短、音色/配乐不抢叙事；无口播：字幕可读、音乐/音效/画面证据承担节奏与情绪 |
| 与前序已选项协同度 | 20 | 与已选的时长、视觉风格、画幅、画质、帧率、背景音乐、口播音色等搭配统一、服务故事线与电影感 |
| 本机素材与能力就绪度 | 15 | 本机已有预设/文件/模型/技能可直接复用程度 |
| 成片效果 / 成本耗时 | 15 | 对爆款效果（抓取力、叙事张力、电影视觉感、记忆点、传播/留存）的贡献相对渲染/算力/授权成本 |

每候选逐维度打分+总分+评分理由；第1名标推荐，说最推荐哪个及理由；用户仍可任选/换一批/自定义；`换一批` 同样必须五维评分+总分+理由+重新标推荐。

### 9 项（固定顺序）
1. **视频时长** — 弹题前按已确认改写稿算最短可行时长（无口播 = 句数×2.2s+开场/收尾安全余量；有口播 = 口播试配/语速估算+屏幕停留）；默认 60–180s；只在≥下限候选给 2–3 个+推荐（并给建议镜头数/平均镜长/视觉峰值间隔）；低于下限标「冲突，不可直接选」，用户坚持更短须先明确授权删减/合并句子并回阶段1改 `rewrite.md` 确认。可自定义；区间外说明影响。
2. **视觉风格** — 本机13套 Frame 预设 + OpenMontage gallery 5套 + 色板9套 + Vibe skill44/47套；每候选标 **电影视觉风格**：运动人格（锐利几何/机械HUD/胶片颗粒/手绘有机/3D电影感/社论杂志）+ **空间深度**（默认推荐 2.5D 分层视差；3D/混合；扁平仅刻意平面设计且须加遮挡/阴影/尺度层次）+ **光影/镜头质感**（宽银幕、长焦、浅景深、体积光、侧逆光、胶片颗粒、低调高反差）；给2–3个+推荐。可自定义风格/参考片/色板/字体；写入 `visual_style.md`：`motion_personality/spatial_depth/lighting/lens_language/texture/color_grade`；**视觉风格≠配色**。
3. **画幅** — 16:9/9:16/1:1/4:3/3:4；候选带构图策略（16:9横向/分屏/左右调度；9:16纵向堆叠/竖向推进/安全区）；推荐16:9主片+9:16衍生；主片/竖屏分别给安全区与重排，不粗暴裁剪。
4. **画质** — 1080p标准/1080p高码率（推荐）/4K；运动镜头默认高码率防色带/运动糊；高光暗部层次/颗粒按风格；可自定义；4K先说明成本。
5. **帧率** — 按运动强度推荐：大量运镜/粒子/3D/快速推拉→60fps；文字为主/极简/静态→30fps；24fps仅刻意电影感；可自定义；60fps渲染成本先说明；插帧只用于实拍/AI素材。
6. **背景音乐** — 本机 HeyGen 曲库检索→CC0/用户指定；本地 Lyria/MusicGen；ACE-Step 1.5、YuE2；CC0 曲库；用户曲目；候选标注 BPM+能量曲线/段落（intro/build/drop/break/outro）与节奏起伏，优先有明确起伏/drop 的曲；给2–3个+推荐。**选定后立即分析 BPM、time_signature、beats[]、每个重拍 downbeats[]（逐条 bar_index/time_sec/timecode）、onset、energy_peaks/sections → 写 `05_audio/doc/beatgrid.json` + 可读 `downbeats.md`；作为分镜、样片、全片唯一节拍基准；画面每变一次都必须落重拍（误差≤1帧，`downbeat_hit_ratio=100%`，见阶段3/硬门槛）；换音乐重算重排。用户音乐与确认时长不一致：剪裁/补足到确认时长并在剪裁处淡出（48kHz 样本数=确认时长×48000、1.0–2.0s 淡出、|视频−音频时长|≤1帧、无爆音/超尾；原曲 `bgm_source.*` 备查；QA记录字段与来源授权）；纯 loop 只适合明确选择的沉浸/极简路线。**
7. **口播音色（含是否口播）** — 选项：**不要口播（纯字幕；无口播稿时推荐）**／要口播·Frank-V1（本机 IndexTTS2.5 已就绪）／要口播·开源音色（Kokoro-82M、CosyVoice、F5-TTS、Fish-Speech、GPT-SoVITS、ChatTTS、VibeVoice、WhisperSpeech 等，需安装）／仅关键段落口播；**首选推荐必须与已确认 `rewrite.md`/`narrative_arc.md` 的口播模式一致**；要口播时再选表演风格（冷静讲解/高能/故事叙述）+语速/情绪/停顿感；可自定义参考音/音色ID。**若选与已确认改写稿相反的模式，先回阶段1重写确认，再回阶段2重确认受影响项**。
8. **音效** — 声音设计包候选：**电影冲击包**（riser/whoosh/hit/低频 sub-drop）／**克制 UI 包**（click/pop/tick/轻 whoosh/数字跳）／**拟真环境包**（foley/ambient/air/机械/玻璃）；本机 `hyperframes-media` 19 cue + Tone.js 代码合成；CC0 库（wyzowl/sfx-kit、soundza/soundkit 等）；开源生成（earshot/stable-audio-tools/AudioLDM/Tango，需安装评估）；每候选标 SFX 层/用途、时长/响度/循环点、来源/许可/付费；按文案风格/叙事弧线给2–3个+推荐；选定后写入 brief.md；`sound_design` 只按此方案编排具体 SFX 事件（主转场 whoosh/riser、峰值 hit、动作 foley、留白 ambient；每拍≤1–2主SFX）；外部下载/安装/付费/未声明许可先获批。
9. **交付物** — 全套交付（推荐：主片+竖屏衍生+封面+标题与发布文案+QA报告+工程源码）／投稿最小包（主片+竖屏衍生+封面+标题与发布文案）／主片+源码等；可选追加：15秒高能切片、动态封面/预告 GIF、animatic预览、`video_feel_report`；给2–3带评分候选+推荐；可自定义增删；**封面必含：每版成片2–3张同风格候选，含 A/B 双主推各1张 + 至少1张备选**，风格/画幅/画质匹配对应成片（详见阶段10/13）。

**不再列入 9 项确认的内容**：原 14 项里的**剪辑节奏、动效、镜头语法、运镜、转场**（5项）→ 由阶段3故事导演组自动决策写 `02_story/director_plan.json`；**音效已恢复为第8项用户确认（音效包/方案），阶段3 sound_design 仅在已选方案内编排具体 SFX 事件**；原16项里的「组件」「素材」「是否允许 AI 生视频」→ 阶段4自动匹配/许可确认，默认不调用付费 AI 生视频。它们仍受硬门槛约束，用户通过样片/成片意见调整。

### 9 项确认完成后
- 把 9 项选择结果汇总成一行 `brief.md` 摘要回用户；用户回「确认」后进入阶段3。后续以此 `brief.md` + 已确认 `narrative_arc.md`/`rewrite.md`/`retention_curve.md` 为准。
- 时长低于改写稿承载下限且未授权删改（或未回阶段1改稿确认）不能进入阶段3。
- `brief.md` 自动列「与推荐不同的项+影响」；阶段3生成 `director_plan.json` 后把自动决策摘要写入 brief 附录（不需逐项选）。

## 阶段 3 · 事实核查 + 故事导演设计 + 分镜

- 规格以阶段2 **9项** + 已确认 `narrative_arc.md`/`rewrite.md`/`retention_curve.md` 为准；推荐1920×1080、H.264 yuv420p、AAC48kHz；帧率按已选策略；时长默认60–180s；竖屏1080×1920独立排版。
- **卡点前置（根据背景音乐）**：阶段2背景音乐确认后立即分析（librosa/madmom/aubio/beat_this初测+波形/听感复核）：BPM、time_signature、beats[]、**每个重拍 downbeats[]（逐条 bar_index/time_sec/timecode）**、onset、energy_peaks → `05_audio/doc/beatgrid.json` + `downbeats.md`；重拍=每小节第一拍。**画面每变一次都落在重拍上：每一个离散画面变化事件（切镜第1帧/转场主变化中点/主视觉对象或版式的入退场/变形/切换起点/关键数据/标题/图形揭示起点）必须等于某个 `downbeats[k].time_sec`，误差≤1帧，`downbeat_hit_ratio=100%`（样片与全片同标准）**；禁止落普通拍/弱拍/空拍；连续补间/缓动/持续运动层不算新的离散变化，但不得在非重拍启动新的可见变化；同一重拍可承载多个变化。配乐为用户自带→先按确认时长剪裁+剪裁处淡出，再对实际音频分析；换背景音乐→重算 beatgrid→重排所有变化点/剪点/转场/SFX→重出样片。
- **事实核查字段化**：`facts.md` 每条 断言原文→来源URL/资料名→检索日期→原文摘录→核定状态（已核实/流行说法/待核实）；无法核实改定性或删，不编造；来源不可访问标「仅二手/未验证」。
- **视觉圣经 `visual_style.md`**：色板3–5主色+1强调色、显示/正文字体（中文本地）、1贯穿母题+2辅助形状、材质/颗粒/网格/构图；新增 `motion_personality`、`spatial_depth`（默认2.5D分层视差，可3D/混合）、`lighting`（主光/轮廓光/体积光/光比/光温变化）、`lens_language`（广角/标准/长焦/微距/景深）、`texture`（颗粒/暗角/运动模糊/散射）、`color_grade`。**默认必须营造空间层次、光影质感、电影视觉感**。

### 6.1 故事导演组自动决策（原14项中拿掉的6项不再问用户）
阶段3生成 **`02_story/director_plan.json`**，把 `narrative_arc.md` + `brief.md`（9项，含音效）+ `visual_style.md` + `beatgrid` 自动翻译为视听语法。用户通过样片/成片意见调整，不逐项选择：

| 分组 | 自动决策内容 |
|---|---|
| `narrative` | 七拍时间轴落点 `beats[]`（hook/conflict/escalation/evidence/insight/action…时间+情绪1–5+叙事目的）、伏笔→回收表、张力曲线、记忆句、主角/欲望/阻力/代价 |
| `memory_symbol` | 名称、初始→形变→回报态、**开头/中段/结尾≥3次出现镜头**、形变触发、截图帧、可口播金句；贯穿全片 |
| `visual_grammar` | **自动选择剪辑节奏、动效编排、镜头语法、运镜、转场**：景别/构图序列、镜头运动动机、持续运动层、主转场/匹配转场、hero 镜头位置、visual peaks 对齐 energy_peaks；优先复用 `look_kit.md`，新增变化20–30% |
| `cinematic_depth` | **立体/电影方案**：每镜 `depth_layers[]≥3`（前景/主体/背景/氛围等，至少含视差或前景遮挡）、前景遮挡/景深/体积光/光比与镜头质感；**每30s至少1个 hero 镜头**（推近揭示/拉远建场/环绕/低机位仰拍/分层视差/空间变化+明显光影或景深）；**连续平光/无景深/固定机位≤2镜**（收尾定格≤1.5s例外） |
| `sound_design` | **按用户已选第8项音效方案自动编排 SFX 事件**：主转场 whoosh/riser、视觉峰值 hit/impact、动作 foley、环境底噪/air；SFX 与重拍对齐；每拍≤1–2主SFX；有口播/无口播混音策略与闪避；换音效包→重做本表与阶段5 |
| `mode_grammar` | 有口播/无口播纪律（见1.3）：口播稿/字幕分工、停顿/呼吸点、字幕层级、无口播时音乐/音效/镜头驱动安排 |
| `refs` | `rhythm_plan.json`、`storyboard.json` 版本/哈希；`look_kit.md` 版本；阶段4变更记录 |

- **节奏计划 `02_story/rhythm_plan.json`**：`acts[]`、`shot_length_targets`、`energy_curve[]`、`visual_peaks[]`（目标每8–12s一个，间隔≤14s；优先对齐 BGM `energy_peaks` 重拍）、`transition_plan[]`（主转场时刻）、**`change_budget[]`（每个重拍分配 cut/transition/hero/quiet/ambient-only）与 `quiet_downbeats[]`（每20–30s至少1个 quiet 留白重拍：不新增离散变化、仅持续层运动）**；前5镜尽量合计≥8.6s让样片覆盖完整钩子链。**不再由用户选剪辑节奏**。
- **镜头语法/动效/运镜/转场（自动）**：按 `director_plan.visual_grammar`；每镜≥2运动层；默认多相推拉+微漂移+2.5D视差；转场采用硬切卡拍+匹配转场+主转场，主转场每20–30s≥1、同类型连续≤2、每个主转场 whoosh/riser；禁止全片固定机位/同景别/同构图。
- **故事演出层（必需，先于 storyboard）**：写 `02_story/dramatization_plan.json`（`rule=show_dont_tell`；每 beat 有 actor/desire/obstacle/visible_action/reaction/consequence/before→after/proof；dramatized beat ratio≥70%；3–5镜小场；`check_dramatization.py`）；每镜 `dramatization_ref=beat_id` 且与 beat.shots 一致；关掉声音也要能从画面看出“谁想要什么→阻力→动作→后果”。
- **分镜表 `storyboard.json`（shot-first）字段**：`shot_id, scene_id, act, start, duration, copy_lines, beat_index, downbeat_index, change_events, shot_size, composition, subject_action, bg_motion, depth_layers, lighting, light_time, detail_notes, lens, camera_move, focus, gaze_target, text_role, narrative_purpose, narrative_link_to_next, retention_task, dramatization_ref, memory_point_refs, memory_symbol_ref, visual_peak, motif_before, motif_after, visual_metaphor, motion_verbs, motion_plan, motion_layers, transition_in, exit_transition, sfx_layer, sfx, assets, safe_note, rewrite_ref`。**每镜回答镜头表六问**：①叙事目的 `narrative_purpose`（这一镜在七拍中承担什么/删掉会损失什么）②观众先看哪里 `focus/gaze_target` ③主体正在做什么 `subject_action`（可见动作/变化，不是“画面显示…”）④镜头怎么动 `camera_move+lens`（推/拉/横移/跟随/环绕/升降/俯冲/视差+焦段，有动机、加减速）⑤声音怎么推 `sfx_layer+sfx`（谁发声/何时/哪个重拍/情绪）⑥如何接下一镜 `exit_transition+narrative_link_to_next`（形状/方向/运动/因果/情绪延续，禁止无意义碎片切）。
- **镜头/叙事校验（硬）**：每镜 `shot_size`（大远景/全景/中景/近景/特写/微距/图形抽象）、`composition`、`subject_action`、`bg_motion`、`depth_layers`、`lighting`、`lens`、`focus`、`gaze_target`、`narrative_purpose`、`narrative_link_to_next`、`text_role`、`visual_peak`、`motion_layers` 必填；**连续3镜同景别或同构图→失败**；全片≥3种景别/构图；**连续固定机位/静态≤1镜**；**纯文字卡（无非文字主视觉）≤25%**（高密≤35%须注明），连续纯文字卡≤2镜；**每镜 `depth_layers`≥3、至少1项深度线索（前景遮挡/视差/景深/体积光/分层雾/尺度对比）；每30s≥1 hero 镜头；连续平光/无景深/无运动层≤2镜**；**`memory_symbol_ref` 至少出现在3镜（开头/中段/结尾）**，`memory_point_refs` 覆盖≥2类；每个 `visual_peak` 配爆点镜头；**每个离散画面变化点必须落 `downbeats[]`（±1帧）且 `downbeat_hit_ratio=100%`**；**七拍全部落到镜头/段落，每 10–15s至少1个新悬念/证据/转折或奖励，每个伏笔有回收，结尾回扣/行动**。
#### 6.2.0 / 6.2.1 分镜设计强度 + 镜头缝合连续性（v1.4 硬规则）
- **设计强度**：每镜必填 `shot_function`（hook/setup/escalate/evidence/turn/payoff/breathe/callback）、`state_change`（必须写 `X→Y` 的可见状态变化，不能只是“展示…”）、`visual_intensity`1–5；`subject_action` 必须是具体可见动作/变形/生长/拆解/聚合/点亮/撞击，不能只是“放大/滑入字幕/展示图片”；任意连续3镜 `shot_function` 不得全同、`visual_intensity` 不得全同、不得连续3镜全为 setup/evidence；每3镜小段至少有一次升级/转折/峰值/留白；每镜非文字主视觉+主动作+空间层次(depth_layers≥3)三者成立；禁止“标题+静态配图+字幕淡入”的常态镜头/连续2镜只换字幕图片；切镜≠切句、每句可读≥2.2s。
- **镜头缝合（shot_link）**：每镜必填 `shot_link`（outgoing 接下一镜; 最后一镜 `to_shot:null, primary_link:"none", link_strength:0`），字段 `to_shot, primary_link, secondary_links[], carried_anchor, screen_anchor, motion_direction, cut_on_action, sound_bridge, beat_index, link_strength(1–5), notes`。`primary_link` 为 `action_match/shape_match/object_match/motion_match/gaze_match/camera_match/color_match/sound_bridge/narrative_callback/none`。
- **硬规则**：每对相邻镜 `to_shot` 必须等于下一镜 id；至少1个视觉/动作锚点（action/shape/object/motion/gaze/camera/color_match）+至少1个声音或叙事锚点（`sound_bridge` 或 narrative_callback）；`carried_anchor`、`sound_bridge` 不得为空；每对 `link_strength≥3`、全片平均≥4.0；连续3个切点不得同 `primary_link`；全片≥4种 primary_link；每个 `visual_peak`/情绪峰/记忆符号变形入点用视觉/动作主链且 `link_strength≥4`；禁止“字幕句结束就硬切、上一镜讲完下一镜另起一张图、只有 sound_bridge 掩盖画面无联系”。
- **`02_story/continuity_matrix.json`（必需）**：逐对汇总 `pair_id, from_shot, to_shot, primary_link, secondary_links, carried_anchor, screen_anchor, motion_direction, cut_on_action, sound_bridge, beat_index, link_strength, pass(≥3), review_note`，`pair_pass_ratio=100%`, `avg_link_strength≥4.0`, `primary_link_types≥4`, `same_primary_link_run_max≤2`。
- **样片/审片**：阶段6前5镜A/B覆盖前4对全部 pass；阶段9静音看片每对能说出 `primary_link + carried_anchor`、每对边界帧接得住；不达标回阶段3改分镜/衔接（必要时阶段4换资产），再重出样片。
- **可借力开源资产**：`SAOS-3624/dsh-video-storyboard`(VK-307) 做参考片/样片分镜图审片（已装才用）；`FireRedTeam/FireRed-OpenStoryline`(VK-338) Style Skills 参考；`gre/diaporama`、`jdnichollsc/seam`、`yaojie-shen/AutoTransition`、`gl-transitions` 辅助匹配转场；`PySceneDetect`(VK-326)/`TransNetV2`(VK-327)/`OmniShotCut`(VK-328) 做真实切点复核。未装/未获批走 fallback，不强制安装。

- **文案→镜头不一比一**：一句可跨多镜（字幕延续/关键词保留），每句可读停留仍≥2.2s；**切镜≠切句**；每镜至少一个非文字视觉主角；画面演证据/情绪，不是逐句画插图。
- **口播/无口播落地**：有口播——每镜 `copy_lines` 对应口播稿、字幕只关键词/关键数字/结论（≤2行安全区）、关键句前后0.3–0.8s停顿进配音/时间线、画面不逐字配图、不机械念稿；无口播——每镜一个信息点、`copy_lines` 为改写后短句（100%上屏且每句≥2.2s）、主副字幕/关键词高亮/图形化知识装置、音乐/音效/画面证据承担叙事，禁止图片轮播/文字堆砌/无动作静镜。共同：字幕与画面服务叙事/证据/情绪，不承担原文全部文字。
- **可读版分镜 `02_story/storyboard.md`（必需；生成后必须通过 `scripts/check_storyboard_md.py`，表格行间不得有空行）**：由 `storyboard.json` 用 `scripts/export_storyboard_md.py` 生成，含镜头总表/逐镜可读卡片（叙事目的、文案、state_change、动作/镜头/光镜、depth_layers、动效动词与编排、声音、转场、shot_link、记忆符号）/连续性矩阵；改 JSON 后重生成；关口3先给 json+md 绝对链接让用户先读 md。
- **钩子 A/B 变体 `02_story/hook_variants.json`**：基于 A/B，各保存前5镜覆盖字段（copy_lines/duration/shot_size/composition/subject_action/bg_motion/depth_layers/lighting/lens/focus/gaze_target/text_role/narrative_purpose/narrative_link_to_next/retention_task/shot_function/state_change/visual_intensity/memory_point_refs/memory_symbol_ref/visual_peak/motion_layers/camera_move/transition_in/exit_transition/sfx_layer/change_events），均通过重拍/镜头语法/反幻灯片校验；默认A写主 storyboard，B用于阶段6对照。
- **系列 Look Kit `02_story/look_kit.md`**：首次做片建立，后续复用：2–3套标题/字体系统、1个记忆符号/母题变形语法、5–7个签名动效/转场、1个签名音效、2–3个电影感镜头模板（景别/镜头/光影/空间层次）；每集复用70–80% + 20–30%新变化；阶段4优先复用 Look Kit。
- **必做内部动态预演（Animatic，不新增人工关口）**：正式资产精修前，低保真色块/大字/占位图按真实 `beatgrid/downbeats` 生成四段低清预演：①开场前5镜（A/B各一段更佳，至少A）②第一次视觉高潮 ③中段5–8s ④收尾；落盘 `02_story/animatic/` + `animatic_report.md`（检查七拍因果/镜长/景别/空间层次/运动覆盖/重拍对齐/留白重拍/记忆符号出现）；不达标先改分镜；不替代阶段6 A/B 前5镜真实样片。
- **留存曲线**：`retention_curve.md` 覆盖 0–3s/3–8s/8.6s/**每10–15s新悬念/证据/转折/奖励**/结尾回扣或CTA；不能有>20s无新问题/无奖励疲软段。

### 6.5 分镜落盘回执 + 分镜确认（关口 3；确认采用后才进阶段4/5/6与样片生成）
- 阶段3全部产物（`facts.md`,`visual_style.md`,**`dramatization_plan.json`**,`director_plan.json`,`rhythm_plan.json`,`storyboard.json`,**`storyboard.md` 可读版**,`continuity_matrix.json`,`hook_variants.json`,`look_kit.md`,`animatic/animatic_report.md`）完成后：
  1. **先发《分镜落盘回执》**（不提问）：以上关键文件（至少 **storyboard.json、storyboard.md、dramatization_plan.json**、continuity_matrix、director_plan、rhythm_plan、hook_variants、animatic_report）的**绝对落盘路径+可点击Markdown链接**、存在性/大小、镜头数/总时长、连续性 `pair_pass_ratio=100%/avg_link_strength≥4.0/primary_link_types≥4`、`shot_function/visual_intensity` 曲线、七拍覆盖、memory_symbol出场、钩子A/B差异、animatic结论。
  2. **回执之后才问【关口3】**：请用户先读 `storyboard.md`（需要时可对照 `storyboard.json`），确认是否采用当前分镜还是修改？可改镜号/时长/衔接/构图/动作/运镜/动效/转场/镜头语法/记忆符号/钩子A/B；影响9项时说明需回阶段2。
  3. **用户明确确认采用**→锁定分镜基线（记版本哈希/轮次），才可进入阶段4资产选型+工具链→阶段5音频→阶段6样片。**未确认前不得进入阶段4/5生产，不得生成样片/落04_assets。**
  4. 用户要改→按反馈改分镜三件套与continuity_matrix/animatic（影响9项先回阶段2，必要时阶段1改稿），改完**重发分镜落盘回执→重新问关口3**直到确认采用。
  5. 阶段7修改导致分镜重写时同样更新→发新回执→问关口3→确认采用后才重出样片。未先发回执/未报绝对路径视为未交分镜，不得提问或生成样片。

## 阶段 4 · 全量参考基础上的导演主导资产、组件与工具链准备（开源仅参考；导演最终判断；样片之前）

### 7.1 工具链 / 引擎路由（必须，与资产选型同步做）
不在开工时锁死单一引擎；根据**实际场景/每镜叙事任务 + 本机环境 + 许可/成本**选主时间线 + 每镜路由 + 预渲资产（工具服务故事/立体/电影感/记忆点，不为用工具而用；简单2D不强上3D，重3D/光影/模拟不硬用2D糊弄）：
- **HyperFrames（默认主时间线，Apache-2.0）**：HTML/CSS/SVG/Canvas/GSAP 的 2D/2.5D 动字、图表、流程图、转场、粒子/渐变、快速可迭代；逐帧确定性，可嵌入 Three.js canvas、引入 Blender 预渲素材。
- **Remotion（备选主时间线/子 composition；公司>3人商业使用需授权）**：已有 React 工程/组件库、复杂 UI/状态复用收益大于学习/授权成本时用；个人/小团队 MIT；不要为多引擎维护两个主时间线，不必要不选。
- **Three.js（MIT）**：实时 WebGL 3D/2.5D 空间、可旋转相机/景深/透视、shader/后处理、粒子、3D 模型/数据、强立体 hero 镜头；嵌入 HyperFrames/Remotion 同一 HTML 时间线并显式时间驱动，或同参预渲成素材；控制性能/逐帧确定（显式时间、固定种子、无运行时随机/网络）；降级：2.5D SVG/GSAP 分层或 Blender 预渲。
- **Blender（离线预渲素材，不直接做样片主时间线）**：复杂几何/雕刻、光线追踪/全局光、体积光/雾、玻璃金属布料、物理/流体/烟雾、复杂材质的 hero 镜头；预渲成 PNG 序列/带 alpha ProRes/WebM/MP4 引入主时间线；显式估算 CPU/GPU/重渲成本；GPL 工程/脚本义务与输出用法自查；缺 Blender/需安装/插件付费先取得同意；不划算/不达标降级 Three.js 或 2.5D。
- **混合允许**：如 HyperFrames 主时间线 + Three.js 嵌入 3D 镜头 + Blender 预渲 hero 素材；一个主时间线最终合成，子渲素材标明 `start_sec/duration_sec`，帧率/分辨率/色彩/透明通道/重拍对齐一致。
- **选型/开源资产（全量检索参考；采用不强制）**：`engine_compatibility` 明确列可运行引擎；**必须对 340 参考池全量检索与参考（scan_coverage；不是只看常用库）**；但开源资产/引擎/look kit 仅作参考，不要求逐项评分/采用/安装；导演在完整参考基础上围绕故事感/画面感/电影感/爆款目标最终决定采用/优化/自研/弃用；外部安装/下载/付费/未声明许可先获批。
- **真实环境探测**：检查本机已装工具/版本/路径/许可；不得声称未安装引擎可用；缺失工具先取得用户同意再装/购买，否则走可用 fallback。
- **输出 `02_story/toolchain_plan.json`（必需）**：`master_engine, master_engine_why, master_license_status, local_probe, shot_routes[]（shot_id, engine, integration_mode native/embedded_three/pre_render_asset, purpose, asset_ids, render_cost_estimate, local_ready, license_status, fallback_engine）, external_tools[], proof_refs[], decision_basis, fallback_plan`；并同步 `brief.md` 的付费/外装授权状态。
- **proof**：每种拟用引擎/混合路线至少对目标镜头做 0.5–2s 低清 proof（Blender 可低采样/单帧短段；Three.js 嵌 HTML；Remotion 仅所需组件），验证立体层次/电影质感/记忆点/动作清晰且不破可读/安全框/重拍；不达标/成本超预期 → 换 fallback 更新评分/计划；通过后才大规模使用。
- **变更**：proof不达标/本机不可用/成本/许可变化/找到更合适开源组件 → 重做路由+选型+proof；更新 toolchain_plan、缓存依赖（引擎/工具版本），重渲受影响镜头并重出受影响样片。

- **输入**：已确认文案/改写稿 + `narrative_arc.md`/`retention_curve.md` + `brief.md` **9项**（视频时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/交付物）+ `visual_style.md` + `director_plan.json` + `rhythm_plan.json` + 每镜 `narrative_purpose/shot_size/composition/subject_action/depth_layers/lighting/lens/motion_layers/visual_peak/memory_symbol_ref/transition_in/exit_transition` + `beatgrid.json/downbeats.md`。
- **先列 `needs.md`**：从当前故事/文案与分镜抽组件角色 `need_id`（hero visual 主视觉、持续 ambient/粒子层、记忆符号变形、数据生长/图表、kinetic typography、2.5D视差/相机、主转场 shader、纹理/签名字体、前景遮挡/景深/体积光层等），逐条写：用于哪些 `shot_id`、要服务的**叙事拍+立体/电影/记忆点机制**（空间层次/镜头运动/视觉峰值/镜头衔接/符号形变）、硬约束（无眉脚/可读/安全框/落重拍/确定性逐帧渲染/时长）。**优先盘点 `02_story/look_kit.md` 可复用组件**（占候选，可直接评为 primary），缺的再做新挖掘 → `04_assets/selection/needs.md`。
- **全量开源资产检索与参考（阶段4必做）**：必须对 340 清单全部条目做全量检索/参考（按 16 域/关键词/逐条；不得只看常用库/星标 top），写 `04_assets/selection/scan_coverage.json`（`scanned_total=340`、`scanned_by_category` 与归档一致、`initial_hits/deep_reviewed/shortlisted/excluded_reasons/coverage_note`；`check_reference_scan.py`）；**开源仅作参考，不要求逐项打分/采用/安装**；可自研/本机/原创；全量检索参考是强制的，采用/优化/自研由导演决定。
- **深读拆解**：逐候选看 README/示例Demo/API源码入口/最近维护/依赖/LICENSE；从仓库拆出可复用具体资产/组件（效果逻辑、参数、着色器、模板、3D/字体/图标/纹理、动效语法、镜头方案），不整仓打包；普通UI卡片/静态模板/纯文字SKU 不因 star 高入选；AI 生成视频/提示词只作参考或经同意的补充镜头；付费/外部下载/未声明许可事先取得同意。
- **导演参考评估（可选、顾问性；不是投票或自动裁决）**：若有助于比较，可用以下六维做参考；不要求每候选打分/填满表；导演可基于故事感/画面感/电影感/爆款目标选非最高分、弃用或自研，记录理由与取舍。

| 维度 | 满分 | 看什么（必须附机制/示例证据） |
|---|---:|---|
| **电影感与立体感增益**（键 `video_feel_gain`） | 30 | 能否直接制造镜头运动、空间纵深（2.5D/3D/遮挡/景深/体积光）、动态图形/粒子、有动机转场、视觉峰值、持续运动层或光影质感；对去PPT/强立体/电影视觉感贡献（引用demo/示例/机制） |
| **叙事与镜头节奏适配** | 20 | 与叙事拍/情绪曲线、`shot_size/composition/depth_layers/lighting/lens/rhythm_plan/visual_peak`、镜头时长/主体、落重拍（误差≤1帧）匹配；能否强化主角欲望/阻力/代价或证据画面 |
| 风格母题统一 | 15 | 与 `visual_style` 色板/字体/母题/运动人格/空间深度/材质/光影一致；能否成为系列签名或贯穿母题变形 |
| 可控性与可组合 | 15 | 代码驱动/可调参/可局部复用/确定性逐帧渲染可重渲；兼容 HyperFrames/GSAP/Three/Canvas；无运行时联网/定时器/无种子随机 |
| 记忆点与回扣（原记忆点峰值） | 10 | 能否承载 memory_symbol 初始→变形→回报、形成值得记住的酷炫瞬间/回扣而非通用淡入；与题材匹配、避免噱头堆砌 |
| 落地成本与性能 | 10 | 本机就绪/安装体积/依赖/渲染耗时/显存/改造量；越省分越高 |

总分=各维合计；每维/总分/理由必附证据（示例/参数/demo）。**许可/付费为资格门槛不计分**：开放/明确/已授权可参评；未声明/自定义只作候选不入成片；付费/外部下载/安装先获批，未获批不得当 primary（标⏳待授权，选合格 backup）→ `04_assets/selection/scoring.json`（逐候选维度分+总分+理由+eligible+资格/风险）。
- **导演决策规则（基于全量检索参考）**：先过不可越过的硬条件（许可/付费资格、事实、安全、引擎可运行性、确定性、可读性/安全框、时长/算力）；满足后由**导演在完成全量 340 检索与参考的基础上，综合故事感/画面感/电影感/记忆点/爆款潜力做最终判断**：采用/优化/改造/自研/本机/经批准商业/弃用均可；评分/star/本机就绪/清单推荐只是参考——可选最高分/非最高分/自研/本机/不用开源；不强制 `primary=最高分`、不强制 backup 数量；写 `04_assets/selection/director_decision.md`（或 chosen_assets.json.director_decision）记录最终决定/参考依据（scan_coverage/reference_hits）/采用-优化-自研-弃用理由/许可/成本/风险/替代方案。*不因本机就绪或 star 高自动胜出**；开源候选明显提升电影感/立体感/记忆点且许可成本可接受就选它并记录许可批准 → `04_assets/selection/chosen_assets.json`：need_id→primary/backup/fallback、适用 shot_id、采纳 subcomponent、来源/版本(commit/tag)、许可授权状态、使用次数上限、替代方案；回写 `storyboard.json.components`。
- **小样验证（内部，不新增人工关口）**：主选针对目标镜头做0.5–2s低清动态 proof 或2–3关键帧（`04_assets/selection/proof/`），核实确实增加**空间层次/镜头运动/光影质感/记忆符号表现或视觉峰值**且不破坏可读性/安全框/重拍对齐；重点看是否更立体、更有电影感、更少PPT感；不足换 backup 更新记录；通过后才落盘 `04_assets/` 并在 `components` 引用。**每条评分/选型可追溯到 archive_id + subcomponent + demo/示例证据，不黑盒“我觉得酷”**。
- **落盘与红线**：只把选中组件/素材（字体/图标/纹理/图片/3D等）落 `04_assets/`，本地依赖就绪；**优先持续运动/可变形/可分层视差/有空间纵深与光影质感组件**；排除页眉页脚常驻栏/固定顶底信息条模板；下载外部素材/安装模型/付费/未声明或自定义许可前先取得明确同意；来源/许可记录 `00_input/授权与来源.md`、`brief.md`、`selection/chosen_assets.json`；未选中仓库不得安装/下载进工程。样片与全片同一套。
- **变更重跑**：后续9项（尤其视觉风格/画幅/背景音乐/口播音色/音效）、导演组/样片意见调整（节奏/动效/镜头语法/运镜/转场/音效/记忆符号）或改稿导致视觉需求变化 → **由导演重新判断参考资产与工具链**（按需检索参考池，不强制全量/逐项评分/采用）；必要时做小样验证；更新 `director_decision`、`components` 与缓存依赖。

## 阶段 5 · 音频轨（背景音乐/音效全量 + 口播音色试配样片段；样片之前）

- 以阶段3 `beatgrid.json` 为唯一节拍基准（阶段2背景音乐确认后即分析 BPM、time_signature、beats[]、全部 downbeats[]、onset、能量曲线）；本阶段备好样片段基础音轨：`bgm.wav` + SFX 事件表/`sfx.wav` + 有口播时**按前5镜样片段真实试配 `vo_sample.wav`**（样片段时长=前5镜duration之和）→ 取同长 bgm/sfx 片段混成 `mix_sample.wav`（A版）；B版前5镜口播有差异时做同长 `vo_sample_B.wav`/`mix_sample_B.wav`（无口播差异共用 mix_sample.wav）。**音效按阶段2第8项用户已选方案，由 `director_plan.sound_design` 编排具体 SFX 事件并在此合成**。所有离散画面变化只能从 `downbeats[]` 取时间、误差≤1帧。
- **声音驱动剪辑**：`beatgrid.energy_peaks[]`/`sections[]` 与 `rhythm_plan.visual_peaks` 对齐；主转场 whoosh/riser、视觉峰值 hit/低频 impact、关键动作 foley、留白环境底噪/air；每拍≤1–2个主SFX 不堆砌；SFX 事件 `(t,type,gain,bus,sync_to)` 写入分镜/事件表；音效为叙事证据/情绪转折/空间与记忆符号服务，不为炫而炫。
- **用户自带音乐时长适配（硬规则）**：时长与确认视频时长不一致时，最终 BGM 必须剪裁/补足到确认时长并在剪裁处淡出——原曲更长：保留开头、裁剪尾部，确认时长前1.0–2.0s起线性/等功率淡出至0，不硬切不爆音尾巴不超时；原曲更短：按节拍/乐句循环或交叉淡化补足到确认时长、结尾同样淡出，不得截短视频迁就音乐；剪裁后存 `05_audio/bgm.wav`（原曲 `bgm_source.*` 备查），按实际保留段重算 `beatgrid.json`（只覆盖确认时长内），只使用剪裁版进入混音；时长/背景音乐变更 → 重新剪裁+淡出+重算+重排卡点+重出前5镜样片。
- **可执行校验（帧/采样级）**：`bgm.wav` 48kHz立体声，样本数=确认时长×48000；`atrim=0:DUR` + `afade=t=out:st=(DUR−fade):d=fade`（1.0–2.0s 线性/等功率）；成片封装以视频时长封顶；ffprobe 核对 |视频−音频时长|≤1帧，检查最后100ms无爆音/硬切。QA字段：`bgm_source_duration, confirmed_duration, bgm_trimmed_duration, trim_point, fade_out_start, fade_out_duration, fade_curve, looped_or_crossfaded, source_authorization`（用户提供音乐：用户于brief确认有权使用并记录来源/授权；AI/CC0记录来源许可）。
- **完整音轨 & A/B**：`bgm.wav` 全量 + `sfx.wav` 全量 + 口播样片前试配 `vo_sample.wav`（B差异 `vo_sample_B.wav`）→样片混音 `mix_sample.wav` / `mix_sample_B.wav`；**样片锁定后**阶段8开头用同一音色与已定口播稿补全剩余 `vo.wav`（Frank-V1 = `local_tts/local_voiceover.py --voice Frank-V1`，IndexTTS2.5，逐句哈希缓存，改哪句只重配哪句；短/成本可忽略可阶段5全量）→ `final_mix.wav`（-14 LUFS/-1 dBTP；SFX峰值约-6dBFS；有口播人声约-16LUFS、BGM闪避到-24LUFS以下；无口播BGM/BGM+SFX承担情绪与节奏，可另加旁白式字幕节奏）。
- 后续背景音乐/口播音色/音效/用户音乐变更（9项）或导演组/样片意见调整音效 → 重做本阶段相关音频与 beatgrid（口播只重配受影响句/样片段），重出样片。

## 阶段 6 · 前 5 镜冷开场样片 A/B（关口 4）

- **只做前5个分镜**：取成片顺序第1–5镜连续渲染；**样片段时长=该版前5镜duration之和，不固定10秒**。首句0.5s可读；3s内抛反常识钩子（样片覆盖到3s时验证）；8.6s内点题（样片覆盖到8.6s时验证，否则阶段8全片前8.6s自检与阶段9审片验证）。
- **A/B双版样片**：A=推荐钩子（主 storyboard 前5镜）、B=备选钩子（`hook_variants.json` B版前5镜覆盖，过同样重拍/镜头语法/立体电影感/反幻灯片校验）；文件 `03_preview/round-NN/sample_first5.mp4`（A）/`sample_first5_B.mp4`（B）+ `check.md`/`check_B.md`；B与A无需改文案/镜头时可不单出并说明。两版共享阶段4资产与阶段5 bgm/sfx；A用 `mix_sample.wav`（有口播 `vo_sample.wav`），B有口播差异用 `vo_sample_B.wav`/`mix_sample_B.wav`，无口播共用 `mix_sample.wav`。
- **按背景音乐重拍出样片**：按 `beatgrid.json` 的 `downbeats[]` 排所有离散画面变化（切镜第1帧/转场中点/主视觉或标题/数据入场与变形起点），都落重拍、误差≤1帧、`downbeat_hit_ratio=100%`；换背景音乐重算beatgrid、重做阶段5音轨，重出样片。
- **分镜设计/连续性自检**：`storyboard.shot_link` 与 `continuity_matrix.json` 前4对（S01→S02→S03→S04→S05）全部 pass、每对 `link_strength≥3`、至少有1个视觉/动作锚点+1个声音/叙事锚点；`shot_function`/`visual_intensity` 过连续3镜变化校验、每镜 `state_change` 有可见 X→Y；前5镜至少出现1次记忆符号、每镜 `depth_layers≥3`；不达标先改分镜/衔接再出样片。
- **每版必过**：文字可读、视觉母题/记忆符号成立、背景音乐/口播拍点对得上、开头不无聊、**无页眉/页脚常驻栏**；**叙事必过**：前5镜走完七拍中的钩子→常态代入→冲突/打破+留open loop/问题，8.6s（若覆盖）观众知道“这片要回答什么”，不是信息摘要；**立体/电影感必过**：至少1次景别/构图变化、1个视觉峰值、1次带声效转场、≥2个持续运动层；**每镜 `depth_layers`≥3，至少2镜有前景遮挡/分层视差/景深/体积光之一且至少1镜有主动运镜（推拉/横移/环绕/俯冲等）**；**前5镜至少出现1次记忆符号（首次/第一次变化）**；不得连续2镜同构图纯文字卡，不得有无明显动作的图片字幕页；不得连续2镜平光/无景深/无运动层。
- **交样片会话顺序（硬，v1.4；确认后才进后续流程）**：
  1. **先发《样片落盘回执》（不提问）**：在会话中给出 A/B 样片（`sample_first5.mp4`/`sample_first5_B.mp4`）与 `check.md`/`check_B.md` 的**绝对落盘路径+可点击Markdown链接**、存在性/大小、ffprobe 时长/分辨率/帧率、round-NN、重拍对齐、`continuity_matrix` 前4对通过、反幻灯片、引擎路线摘要。示例：`[sample_first5.mp4](<D:\...\03_preview\round-01\sample_first5.mp4>)`。
  2. **回执发出之后**才提出【关口4】问题：请用户确认采用 A（推荐）/B（对照）哪一版，还是要修改；未确认不得继续。
  3. 用户确认采用某版（A 推荐 / B 对照）→ 样片确认通过并锁定已确认的9项/分镜/音效方案 → **直接进入阶段8全片渲染，不再逐项复核9项**；只有用户要改时才按阶段7映射重出受影响样片→重新发回执→重新问关口4。
  - **未报绝对路径/未先发回执视为尚未交样片**：不得要求确认、不得提问关口4、不得解锁全片。未确认不得进入后面的流程。

## 阶段 7 · 样片修订（仅按需）→ 确认后直接进入阶段 8（不设新关口，不再逐项复核 9 项）

- **默认路径（无修改意见）**：用户在关口4明确回复“采用 A / 采用 B / 确认样片”后，**直接锁定并进入阶段8全片渲染**；不再按固定顺序复核9项，也不逐项弹窗。已确认的9项、`brief.md`、`storyboard.json/storyboard.md`、音效/音频方案以样片确认版本为准。
- **仅当用户提出修改意见时才进入本阶段**：
  1. 按下方变更映射只重做受影响部分；**不重新逐项复核未变更的9项**。
  2. 如用户明确要改某一项已确认的9项内容：只针对该项按阶段2候选/自定义规则重选并更新 `brief.md`；涉及相反口播模式/删减改写→先回阶段1改稿确认；不得顺带把其他项再问一遍。
  3. 修改涉及分镜/资产/音频时重做后**重出受影响前5镜样片**→先发新的《样片落盘回执》→再问【关口4】；**用户确认采用/满意后直接进入阶段8**。
  4. 用户选B版钩子：把 `hook_variants.json` 的B前5镜覆盖字段合并入主 `rewrite.md` 与 `storyboard.json`，重新生成 `storyboard.md`、重验镜头语法/连续性/重拍/立体电影感，写入 `brief.md`。
  5. 修改导致分镜重写：更新 `storyboard.json`→重新生成 `storyboard.md`、同步 `continuity_matrix.json`→发新的《分镜落盘回执》→问【关口3】确认采用后才重出样片。

**变更影响映射**：

| 变更项 | 需要重做的部分 |
|---|---|
| 钩子版本 A/B | 选A保持主分镜/主改写稿；选B合并B前5镜覆盖字段到 `rewrite.md`/`storyboard.json` 重验后使用B样片；再改钩子/前5镜重出A/B样片 |
| 视频时长 | 低于改写稿承载下限：先取得删减/合并授权并回阶段1改 `rewrite.md` 确认；否则重排时间码→用户自带音乐重新剪裁并剪裁处淡出（重算beatgrid）→director_plan/rhythm_plan/分镜→阶段5音频轨→重出样片 |
| 视觉风格 | `visual_style.md`→更新 `director_plan.cinematic_depth/visual_grammar`→阶段4 **导演重新判断参考资产/工具链；必要时 proof**→分镜/资产更新→全部画面样片重出 |
| 画幅 | 重新排版样片与分镜（含阶段4组件/素材重排、竖屏安全区/构图重算） |
| 画质/帧率 | 只影响渲染参数（样片按新参数重渲；60fps说明成本；高动态镜头重渲） |
| 背景音乐 | 重选BGM（用户自带按确认时长剪裁+剪裁处淡出）→重新分析 `beatgrid.json/downbeats.md`→重做阶段5音频→重排全部变化点/转场/SFX→重出A/B样片（不得沿用旧拍点） |
| 口播音色 | **若切换与已确认 `narrative_arc.md`/`rewrite.md` 相反的口播模式：先回阶段1按新模式重写 `rewrite.md`（口播稿/屏幕文案分工、停顿、句子长度）并重新确认；再到阶段2/此处重确认视频时长/口播音色/背景音乐**；仅换音色/语速/表演：重录 `vo_sample.wav`（B差异 `vo_sample_B.wav`）→重做阶段5音频→重出样片 |
| 音效 | 重选音效包/方案：重新确认 `brief.md` 音效方案→更新 `director_plan.sound_design`（SFX事件/重拍触发）→重做阶段5 `sfx.wav`/样片混音→重出样片；新增CC0/开源生成/付费包先获批；仅换包内 cue 也须重验证主转场/峰值/动作/留白覆盖 |
| 交付物 | 只影响最终交付包，不影响样片；仅改交付物时更新交付约定即可，确认样片后直接进入阶段8–11 |
| **样片意见/导演调整**（剪辑节奏、动效、镜头语法、运镜、转场、音效、立体/电影感、记忆符号表现） | 阶段3重写受影响 `director_plan` 字段/`rhythm_plan.json`/`storyboard.json` 对应镜头（重新过镜头/立体/重拍/记忆符号校验）→选型受影响按阶段4导演重新判断参考资产/工具链并做必要验证→更新音频/缓存→**重出受影响前5镜样片**；若涉及故事/弧线见下一行 |
| **叙事弧线/故事母题/记忆符号/钩子**（看不懂、没冲突、记不住） | **回阶段1（必要时阶段0）重写 `narrative_arc.md`/`retention_curve.md`/`rewrite.md` 并重新确认改写稿**→重做 `director_plan`/分镜；如时长/口播模式/背景音乐受影响再重确认相应项→重出A/B样片 |
| 交付物/文案句式微调不影响故事 | 对应句/镜改起→重做该镜与样片（若改文案回阶段1改 rewrite 并重新确认） |

- **涉及视觉资产的变更**：视觉风格/画幅，或导演调整使画面资产（3D/着色器/纹理/镜头运动/记忆符号装置）需替换 → 按阶段4**导演重新判断参考资产与工具链**（按需检索/验证，不强制全量/评分），更新 `selection/chosen_assets.json` 与 `components`。
- **修订/确认规则**：只有用户提出修改时才按影响重做并**重出受影响前5镜样片**（钩子受影响A/B两版都重出，否则重出受影响版本）→先发《样片落盘回执》→再问【关口4】；**用户确认采用/满意后直接解锁阶段8–11，不再逐项复核9项**。逐轮存 `03_preview/round-01/…round-NN/`（新目录、不覆盖旧样片），每轮交确认时给当轮样片/自查表绝对落盘路径。
- 未经【关口4】样片确认不得解锁全片渲染；“部分确认”不算通过；但**确认通过后不再设9项复核循环，直接进入阶段8**。

## 阶段 8 · 全片编码与渲染

- **样片锁定后先补全音频**：若阶段5只做了前5镜口播试配 `vo_sample.wav`（B差异 `vo_sample_B.wav`），本阶段开头用同一音色与已定口播稿补全剩余 `vo.wav`（逐句哈希缓存，改哪句只重配哪句；已配样片段复用），与完整 `bgm.wav`、`sfx.wav` 混出 `final_mix.wav`（-14 LUFS/-1 dBTP），然后进入全片渲染。
- **镜头级缓存与失效清单**：`06_video/cache/manifest.json` 为每镜登记依赖哈希（`rewrite_ref` 句文本、`visual_style` 版本、所选组件/素材版本、`chosen_assets` 版本、音频片段与 `beatgrid.json` 版本）；依赖变才失效该镜。每轮输出 `03_preview/round-NN/changed_nodes.json`：`{变更项, 失效镜头, 重渲镜头, 复用缓存镜头, 原因哈希}`；只重渲失效镜头，未变镜头复用缓存，**样片与全片共享缓存**；复用镜头依赖哈希必须一致，交付前抽查。
- **电影感/立体感/记忆点自动统计 `07_qa/video_feel_report.json`ône**：用 `storyboard.json` + `director_plan.json` + `rhythm_plan.json` + `beatgrid.json` + `sfx` 事件表 + 成片帧差/场景检测（ffmpeg帧间差/OpenCV）+抽帧计算：`shot_count/avg_shot_len/shot_len_std/longest_shot`、`shot_size_dist`、`max_consecutive_same_size/_composition`、`motion_covered_shot_ratio`、`motion_layers_avg`、`static_run_max`、`pure_text_ratio`、`visual_peak_intervals`、`peak_energy_alignment`、`transition_type_count`、`transition_sfx_coverage`、`sfx_action_sync_ratio`、`bpm`、`downbeat_count`、`change_events_total`、`downbeat_hit_count`、`downbeat_hit_ratio`（目标100%）、`depth_layers_avg`、`depth_cue_shot_ratio`、`hero_shot_count`、`flat_light_run_max`、`memory_symbol_appearances`、`narrative_beats_covered`、`voice_mode_rule_pass`、`video_feel_score`（口径见硬门槛）；未达门槛不得进入交付。
- **一页式制作报告 `07_qa/production_report.md`**：确定性 QA 脚本/模板生成：BPM/拍号、全部重拍摘要、`downbeat_hit_ratio`、镜长分布/最长镜、静止段/运动覆盖/纯文字卡占比/视觉峰值间隔、`depth_layers_avg/depth_cue_shot_ratio/hero_shot_count/flat_light_run_max`、`memory_symbol` 出场次数、七拍覆盖、口播/无口播模式检查、`video_feel_score`、阶段4选型Top3（总分/许可/是否primary）、留存曲线与 `memory_points` 检查；必须与 `video_feel_report.json` 一致。
- **引擎/工具链（按 `toolchain_plan.json` 实际执行，不再无条件 HyperFrames）**：
  - `master_engine`：通常 HyperFrames（Apache-2.0）或 Remotion（React 模板复用；>3人公司商业使用需授权），二选一主时间线；
  - `Three.js`：按镜嵌入主时间线 canvas 或同参预渲；显式时间驱动、固定种子、无运行时随机/联网；性能超限降级 2.5D/预渲；
  - `Blender`：离线预渲 hero 镜头（PNG序列/带alpha ProRes/WebM），作为主时间线素材引入；记录版本/采样/渲染耗时；缺工具/需安装先获同意；
  - 混合路线：统一帧率/分辨率/色彩空间/时长/透明通道/`downbeats` 对齐；子渲 `start_sec/duration_sec` 写入 orchestration；引擎/工具版本变更使受影响镜头缓存失效；实际路线/fallback统计写 `production_report.md`。
- 每镜按主引擎一个子 composition（或预渲素材时间线片段），元素带 `class="clip" data-start data-duration`；只动画 transform/opacity/color；禁止 `Date.now()`、无种子随机、定时器、无限循环，保证同帧重渲一致；**画面不渲染页眉/页脚常驻栏**。
- **使用已备好的输入**：阶段4组件/素材、阶段5 bgm/sfx + 本阶段补全 vo/final_mix 与 `beatgrid.json/downbeats.md`、阶段3的 `director_plan.json`/`storyboard.json`；按 `downbeats[]` 重拍表排所有离散画面变化：切镜第1帧、文字入场、数字跳、转场中点、主视觉事件起点、SFX起点，全落重拍、误差≤1帧；非重拍只延续已有运动。
- **渲染**：先 `check` 零错误 → Studio 预览 → 无头逐帧渲染 → ffmpeg 合成音轨并响度归一。

- **渲染前审查回执 `07_qa/review_receipt.md`（参考 VK-308 claude-video-kit）**：列出已锁定的9项、`brief/narrative_arc/rewrite`版本、`storyboard/continuity_matrix`版本与哈希、前5镜样片锁定版本、`director_plan`/`toolchain_plan`路线/fallback、口播模式/音效/音乐方案、未解决项（必须为空才可渲染）；渲染前签收、改动重签。
- **反伪 PPT / 实现一致性审计（7.2，v1.5）**：渲染脚本必须输出 `07_qa/render_trace.json`（逐镜模板/布局/引擎路线/`consumed_fields`/真实深度层/主体运动/边界帧）；阶段9独立输出 `07_qa/anti_ppt_audit.json` 并过阈值。渲染器只读 `copy_lines/duration/start`、未消费 `shot_function/state_change/shot_link/motion_plan/subject_action` → FAIL；不得把 CSS 光晕/渐变/粒子/文字投影计作 depth_layers，不得把文字淡入/背景循环计作主体状态变化；`self_assessed=true`/`downbeat_method=by construction` 不能 pass。
- **真实切点检测（可选，推荐已装时用）**：PySceneDetect（VK-326）输出 `07_qa/scene_cuts.json`（detected_cut_times/mapped_shot_ids/beat_mismatch），可选 TransNetV2（VK-327）/OmniShotCut（VK-328）复核；未装用 ffmpeg scene detect/抽帧替代，不得伪造或强制安装；与 `change_events/downbeats/continuity` 对照。
- **样片/竞品分镜拆解**：已安装 `dsh-video-storyboard`（VK-307）时可输出带时间码分镜图/transcript/音频包络到 `07_qa/ref_storyboards/`；未安装用 PySceneDetect+ffmpeg 抽帧+WhisperX+人工表替代。

## 阶段 9 · 多轮审片（关口 5）

- 帧审 / 动效审 / **画面变化-重拍对齐率100%** / **叙事弧线审片** / **立体感与电影视觉感审片** / **口播/无口播模式审片** / 留存曲线与记忆点检查 / 响度 / 覆盖率 / 事实出处 / 对比度 / 安全框 / **页眉页脚检查** / **反幻灯片审片**；多轮修复。
- **反幻灯片审片清单**：① 读 `video_feel_report.json`，`video_feel_score≥85`；② 看连续镜头：景别/构图/平光/固定机位连续是否超限、纯文字卡占比、最长静态段≤1.5s、视觉峰值间隔≤14s、`depth_layers`/hero 镜头/深度线索覆盖、记忆符号出现次数；③ 抽12帧（每5–10s一帧）看版式复用/空间层次；④ 静音看镜头/动效是否成立 + 1.25×速览 + 0.5×抽帧；⑤ 声音/转场覆盖按硬门槛。未过→回阶段3改分镜/节奏，或对应阶段重做。
- **叙事弧线审片**：对照 `narrative_arc.md` 七拍是否在成片可感知（钩子/常态代入/冲突打破/升级代价/机制证据/顿悟记忆句/回扣行动）；主角/欲望/阻力/代价明确；冲突/画面证据/情绪转折/记忆符号四要素成立；每个伏笔有回收；2位不熟悉题材观众能否一句话复述故事与金句。缺失/仅信息罗列 → 回阶段1（必要时阶段0）改故事并重新确认，不靠配音/字幕补。
- **立体感/电影视觉感审片**：核对 `spatial_depth` 默认2.5D+、每镜 `depth_layers≥3`、≥60%镜头有前景遮挡/视差/景深/体积光等深度线索、每30s≥1 hero 镜头、连续平光/无景深/固定机位≤2镜；抽帧看空间层次、光影质感、镜头运动是否有动机；静音看仍成立；不足回阶段3改 `director_plan`/分镜（必要时阶段4重选资产）。
- **口播/无口播模式审片**：有口播——每句≤18–25汉字/一意一句/术语解释/每10–15s新悬念证据转折/关键句前后0.3–0.8s停顿/字幕只关键词/关键数字/结论且≤2行/画面不逐字配图/不机械念稿；无口播——一镜一信息/改写句100%上屏且≥2.2s每句/主副字幕层级/关键词高亮/图形化知识装置/音乐音效画面证据承担叙事/无图片轮播无文字堆砌无静止无动作镜头。
- **留存/记忆点审片**：核对0–3s/3–8s/8.6s/**每10–15s新钩子/证据/转折/奖励**/结尾回扣或CTA；`memory_points[]`≥2类含反常识金句或可截图知识装置之一；`memory_symbol` 在画面/声音/标题/封面可感知且≥3次出现；不成立回阶段1或3改，不靠标题封面补救。
- **反伪 PPT / 实现一致性审计（7.2）**：独立核对 `render_trace.json` + `anti_ppt_audit.json`（模板/布局多样性、pure_text_card_ratio_measured、background_only_motion_ratio、hero_motion_shot_ratio、boundary_visual_match_ratio、scene_cut_checked、downbeat_method、self_assessed=false、score≥80）；任一不达标回阶段3/4/8修实现，不得进入成片预览/交付。
- 成片预览确认后才出发布版。

- **镜头缝合 / 连续性审片**：对照 `continuity_matrix.json` 与 `storyboard.shot_link`，**静音看一遍**；每个相邻切点必须能说出 `primary_link` 与 `carried_anchor`；抽帧看边界帧是否接得住；任一对 `link_strength<3`、缺视觉锚点、连续3切点同主链或 `visual_intensity/shot_function` 连续3镜全同 → 回阶段3改分镜/衔接（必要时阶段4换资产），再重出样片。
- **真实切点复核**：用 `scene_cuts.json` 核对每个真实切点/转场都落重拍（≤1帧）且与 storyboard 一致；发现漏切/多切/跳切→回阶段3/8修，不靠肉眼放行。
- **OCR 可读性复核（可选）**：已安装/获同意时用 PaddleOCR（VK-330）或 Tesseract（VK-329）识别成片抽帧文字，输出 `07_qa/ocr_readability.json`（漏字、裁切/溢出、安全区、与 `copy_lines`/关键数字不一致）；未装/识别不稳→人工抽帧复核，OCR 不替代人工审片。
- **样本/竞品拆解（可选）**：已装 `dsh-video-storyboard`（VK-307）时输出到 `07_qa/ref_storyboards/`；未装用 PySceneDetect+ffmpeg+WhisperX+人工替代，参考片素材未经许可不得直接拼入成片。

## 阶段 10 · 交付包

- **交付**：横屏主片+竖屏衍生 MP4、**封面（每版成片2–3张同风格候选，含A/B双主推各1张+至少1张备选；由已确认改写文案+视频成片生成；主视觉复用成片记忆符号/母题；风格/画幅/画质与对应成片版本匹配）**、**`08_export/publish.md`**（3个标题候选：A/B双主推各1条+1条备选，均以「Vibe知识大赏」开头+#vibe知识大赏 @抖音科技，每条附实验假设/ID并回扣故事母题/金句；置顶评论/首评互动引导CTA；A/B封面配对）、出处清单（含事实来源字段）、QA报告（`video_feel_report.json`+`production_report.md`）、工程源码；可选追加15s高能切片/动态封面/预告GIF/animatic预览/video_feel_report独立文件。
- **A/B 实验登记 `09_growth/experiments.json`**：`experiment_id, hook_variant(A/B), title_A, title_B, cover_A, cover_B, publish_at, hypotheses, metrics_to_collect`。

## 阶段 11 · 发布后复盘与数据迭代（不新增关口；发布 24–72h 后）

- 采集并写 `09_growth/post_publish_review.md`：2s跳出、5s完播、完整播放率/完播率、平均播放时长、互动率（赞/评/转/收藏）、封面点击率（如可得）、主页访问/涨粉；按A/B实验（钩子/标题/封面）对照，标样本量与时间窗。
- 复盘：哪个钩子/标题/封面/叙事弧线类型/记忆符号/节奏/选题最好，哪些假设被证实/推翻；区分选题、钩子、留存、画面、发布时间因素，不能只看单条播放量。
- **回写资产**：有效结论写回 `02_story/look_kit.md`、故事母题/叙事弧线模板、记忆符号库、钩子库、模板/评分权重与 `experiments.json`；失败项记录原因。下一支片从阶段0正常重走流程，不复用未经验证的“成功学”。

## 硬门槛

| 维度 | 门槛 |
|---|---|
| 叙事弧线/故事线 | 七拍完整（钩子→常态代入→冲突打破→升级代价→机制与画面证据→顿悟记忆句→回扣行动）；主角/欲望/阻力/代价明确；冲突/画面证据/情绪转折/记忆符号四要素；伏笔回收；结尾回扣+行动/CTA；阶段9两位陌生观众可复述故事/金句；缺关键拍或纯信息罗列不得交付 |
| 钩子 | 0.5s内首句可读；3s内反常识/冲突/悬念/身份代入；8.6s内点题（样片覆盖则样片验证，未覆盖则全片前8.6s自检+阶段9）；前5镜走完前三拍并留 open loop |
| 文案覆盖 | 用户原句100%上屏（无口播；经授权删减/合并以最终确认 `rewrite.md` 原意保留表为100%基准）；每句停留≥2.2s |
| 时长 | 默认60–180s；竖屏衍生默认同样遵循60–180s（可压到30–60s须确认） |
| 节奏/重拍 | 每1.5–3s一次可见变化；平均镜长2.2–3.5s、镜长标准差≥0.6s、最长镜≤5s（慢推≤6s）；**画面每变一次都落 downbeat：`downbeat_hit_ratio=100%`（误差≤1帧，样片与全片同标准）**；每8–12s一个视觉峰值（间隔≤14s）；每20–30s至少1个 quiet 留白重拍 |
| 可读 | 横屏正文≥40px、竖屏字幕≥60px；每屏≤2行；对比度≥4.5:1；90%动作安全框内 |
| 画面 | 每屏1主角；**无页眉、无页脚常驻栏**；无文字溢出/遮挡/错位；无字体回退；无未授权素材 |
| 封面 | 每版成片2–3张对应封面候选（含A/B双主推各1张+至少1张备选）；由改写文案+成片生成，主视觉复用记忆符号/母题；风格/画幅/画质匹配；标题可读无裁切 |
| 音频 | 无削波；-14 LUFS/-1 dBTP；SFX 与动作误差≤1帧；用户音乐剪裁到确认时长（样本数=确认时长×48000）、剪裁处1.0–2.0s淡出、|视频−音频时长|≤1帧且无爆音/超尾 |
| 事实 | 每个数字/断言有来源URL/资料名+检索日期+原文摘录，或降级定性；无编造 |
| 资产选型（导演决策，基于全量检索） | **阶段0交 `reference_scan_stage0.json`（全量340+参考≥3）；阶段4交 `scan_coverage.json`（全量340）**；开源资产仅作参考，不要求逐项评分/采用/安装；导演在完整参考基础上最终决定采用/优化/自研/弃用并记录 `director_decision`（含参考依据/理由/取舍）；许可/付费/安全/事实红线不可越过；未声明/未授权不入04_assets；关键选择有 proof/证据（非逐候选强制） |
| 分镜设计强度 | 每镜 `shot_function`、`state_change`（X→Y可见变化）、`visual_intensity` 1–5、具体 `subject_action`；连续3镜 shot_function/visual_intensity 不得全同、不得全为setup/evidence；每3镜小段有升级/转折/峰值/留白；非文字主视觉+主动作+空间层次三者成立；禁止“标题+静态配图+字幕淡入”常态 | `storyboard` + 抽帧/审片 |
| 镜头缝合/连续性 | 每对相邻镜 `shot_link` 链完整；每对至少1视觉/动作锚点+1声音/叙事锚点；`carried_anchor`/`sound_bridge`非空；每对 `link_strength≥3`、全片均≥4.0；连续3切点不同 primary_link、全片≥4种；峰值入点主链强度≥4；`continuity_matrix` pair_pass_ratio=100%；见6.2.1 | `continuity_matrix.json` + `storyboard.shot_link` + 抽帧/静音审 |
| 电影感画面（大远景/贴身细节/光时间） | 阶段0方案有大远景建立 + 贴身特写/微距细节 + 光线时间线 + 关键镜头≥3类细节；开源参考资产可选（不要求≥3/采用）；阶段3至少1大远景/远景/全景 + 1特写/微距/近景，`light_time`≥2种随时间变化，每镜 `detail_notes≥3`；渲染消费 `light_time/detail_notes`；无光变/静态光晕/只有中景文字卡 → 不合格 | `rewrite`/`storyboard.light_time/detail_notes/shot_size` + `check_storyboard.py` + 抽帧审片 |
| 故事被演在画面里 | 阶段3先写 `dramatization_plan.json`（show_dont_tell；actor/desire/obstacle/visible_action/reaction/consequence/before→after/proof；dramatized beat ratio≥70%；连续 typography_only≤1；前3 beat 不全 typography_only；3–5镜小场覆盖；每镜 `dramatization_ref`）；阶段9 `muted_story_pass=true`、`dramatized_shot_ratio≥75%`、`headline_card_ratio_measured≤12%`、`max_visible_story_event_gap_s≤10s`；详见 6.2.-1/7.2 | `dramatization_plan.json` + `check_dramatization.py` + `dramatization_ref` + 静音复述/抽帧 |
| 反伪 PPT / 实现一致性 | 阶段8 `render_trace.json` + 阶段9独立 `anti_ppt_audit.json`；`shot_function/state_change/shot_link/motion_plan/subject_action` 被渲染实际消费；`distinct_layout_count≥min(8,max(4,ceil(shot_count×0.25)))`、`max_template_share≤25%`、`max_same_layout_run≤2`、`pure_text_card_ratio_measured≤15%`、`background_only_motion_ratio≤20%`、`hero_motion_shot_ratio≥60%`、`boundary_visual_match_ratio≥85%`、`scene_cut_checked=true`、`self_assessed=false`、`downbeat_method`非by construction、`video_feel_score≥85`；详见 workflow 7.2 | `render_trace.json`+`anti_ppt_audit.json`+独立审片/切点/抽帧 |
| 工具链/引擎路由 | 阶段4写 `toolchain_plan.json`：master_engine、shot_routes(engine/integration_mode/purpose/fallback)、local_probe、许可/授权、decision_basis；按场景选 HyperFrames/Remotion/Three.js/Blender 或混合（允许嵌入/预渲）；不为用工具而用；关键路线已 proof 且覆盖 hero/3D/仿真镜头；缺工具/付费/公司授权（Remotion >3人）先获批否则 fallback；混合路线帧率/分辨率/色彩/时长/重拍对齐；引擎/工具版本入缓存依赖，路线变更重出受影响样片；实际路线/fallback 入 `production_report.md` |
| 留存/记忆点 | `retention_curve.md`覆盖0–3s/3–8s/8.6s/**每10–15s新钩子/证据/转折或奖励**/结尾回扣或CTA；`memory_points[]`≥2类且含反常识金句或可截图知识装置之一；`memory_symbol`至少3次出现（开头/中段/结尾）且有初始→形变→回报态；A/B钩子/标题/封面入实验记录 |
| 口播/无口播模式 | 有口播：每句≤18–25汉字、一意一句、术语解释、每10–15s新悬念/证据/转折、关键句前后0.3–0.8s停顿、字幕只关键词/关键数字/结论且≤2行、画面不逐字配图、不机械念稿。无口播：一镜一信息、改写句100%上屏且≥2.2s/句、主副字幕/关键词/知识装置层级、音乐音效画面证据承担叙事、无图片轮播/文字堆砌/无动作静镜 |
| 复现 | 同帧两次渲染像素差0；源文件可重渲；缓存复用镜头依赖哈希一致且changed_nodes可追溯 |
| 发布 | 主片+竖屏+封面+标题（「Vibe知识大赏」开头）+话题 #vibe知识大赏 @抖音科技 |

### 反幻灯片 / 立体 / 电影感 / 记忆符号硬门槛

| 指标 | 门槛 | 核验 |
|---|---|---|
| 镜头长度分布 | 平均2.2–3.5s（60–180s片）；镜长标准差≥0.6s；最长≤5s（慢推≤6s）；禁止≥80%镜头等长 | rhythm_plan + video_feel_report |
| 景别/构图 | 60s内≥3种景别或构图；**连续相同≤2镜** | storyboard + 抽帧 |
| 运动覆盖 | **≥60%镜头有主动运镜/主体/背景运动**；连续静态机位≤1镜；**每镜 `motion_layers`≥2** | storyboard + 抽帧/帧差 |
| 连续静态时长 | 任意连续无可感知运动（除片尾定格）≤1.5s；刻意停顿全片≤2次且每次≤2.5s | ffmpeg/OpenCV + 抽帧 |
| **立体感/电影视觉** | 每镜 `depth_layers`≥3；默认 `spatial_depth`≥2.5D；**≥60%镜头有前景遮挡/分层视差/景深/体积光/尺度层次至少1项**；**每30s≥1 hero镜头**（推近/拉远/环绕/低机位/空间变化+明显光影或景深）；连续平光/无景深/无运动层≤2镜；所有镜头填 `lighting` 与 `lens` | storyboard `depth_layers/lighting/lens/camera_move` + 抽帧/静音审 |
| 叙事/情绪曲线 | 七拍完整；主角/欲望/阻力/代价可见；情绪强度1–5有变化；至少1峰值1回扣；每10–15s新问题/奖励；不全平 | narrative_arc + storyboard.narrative_purpose/retention_task + 审片复述 |
| 记忆符号 | `memory_symbol`≥3次出现（开头/中段/结尾各≥1）；有初始→形变→回报态；简单/可重复/有变化/可截图/可口播；封面与至少1个标题/置顶评论复用；`memory_points`≥2类含金句或知识装置之一 | storyboard.memory_symbol_ref/memory_point_refs + 抽帧 + production_report |
| 视觉峰值 | 每8–12s一个（间隔≤14s）；与BGM energy_peaks或叙事爆点对齐率≥80% | rhythm_plan + beatgrid |
| 纯文字卡占比 | 无非文字主视觉纯文字卡占成片≤25%（高密≤35%须注明）；连续纯文字卡≤2镜 | storyboard + 抽帧 |
| 转场 | 主转场≥1次/20–30s；60s内≥2类、120s+≥3类；同类型连续≤2；每个主转场配 whoosh/riser | transition_plan + sfx/director_plan |
| 声画协同 | 动作/转场/峰值SFX命中率≥90%；主转场100%有whoosh/riser；峰值/关键动作有hit/riser/foley；**变化点-重拍对齐率100%（误差≤1帧）** | video_feel_report |
| **video_feel_score** | **镜头语法与叙事目的20 + 动效编排与持续运动15 + 节奏与重拍15 + 空间立体与电影视觉25 + 声画协同15 + 记忆符号与回扣10**，**≥80** | video_feel_report；阶段9必过 |

> **切镜≠切句**：一句可跨多镜（字幕延续/关键词保留），每句可读停留仍≥2.2s；不可用“快切”牺牲可读性，不可用“字幕淡入”冒充镜头/动效变化。**去PPT感靠景别/构图变化+立体分层+有动机运镜+光影质感+镜头衔接+声音驱动+记忆符号，而不是多加粒子。**

## 工程目录

```
project-<slug>/
├─ 00_input/ copy.md  授权与来源.md
├─ 00_brief/ brief.md  options_seen.json   # options_seen：rewrite_scheme + 9 确认项
├─ 01_rewrite/ schemes.json  narrative_arc.md  retention_curve.md  rewrite.md  facts.md  coverage.json
├─ 02_story/ visual_style.md  dramatization_plan.json  director_plan.json  toolchain_plan.json  rhythm_plan.json  storyboard.json  storyboard.md  continuity_matrix.json  hook_variants.json  look_kit.md  animatic/（必做四段低清预演 + animatic_report.md）
├─ 03_preview/ round-01/…round-NN/（sample_first5.mp4、sample_first5_B.mp4、check.md、check_B.md、确认项快照、changed_nodes.json）
├─ 04_assets/ selection/（needs.md（按需） director_decision.md proof/（按需） reference_notes.md（可选）） + icons/ fonts/ textures/ images/ bgm/ sfx/ vo/
├─ 05_audio/ doc/beatgrid.json  doc/downbeats.md  bgm_source.*  bgm.wav  sfx.wav  vo_sample.wav  mix_sample.wav  vo_sample_B.wav  mix_sample_B.wav  vo.wav  final_mix.wav
├─ 06_video/ index.html  compositions/scene-*.html  cache/manifest.json
├─ 07_qa/ frames/ review.md  metrics.json  video_feel_report.json  production_report.md  review_receipt.md  scene_cuts.json  ocr_readability.json  render_trace.json  anti_ppt_audit.json
├─ 08_export/ master_16x9.mp4  vertical_9x16.mp4  cover_16x9_*.png  cover_9x16_*.png  publish.md
└─ 09_growth/ post_publish_review.md  experiments.json
```

## 重点开源项目接入工作流（v1.5）
- **Canvas 2D / WebGL / WebGPU 引擎路线**：阶段4 `toolchain_plan.json` 可用 `canvas2d`/`webgl`/`webgpu` 作 master_engine 或 shot_routes；Canvas 2D 做程序化 2D/数据/粒子/2.5D 视差，WebGL 做真实透视/着色器/实例化/强立体 hero，WebGPU 仅实测支持时；与 HyperFrames 混合用 `embedded_canvas`/`embedded_webgl`/`embedded_webgpu`。
- **Cinema DNA（VK-320，未声明许可）**：阶段0/2/3 风格与分镜灵感（机位/光线/色彩/胶片质感）；只参考不直接复制/安装，fallback mg-styles-15/reelmimic/本机 preset/OpenMontage gallery。
- **VoxCPM VK-331 / LuxTTS VK-332 / sopro VK-333 / ZONOS3-Mini VK-334 / yovoice VK-335**：阶段2「口播音色」开源候选池（Frank-V1 默认已就绪）；需安装/权重/许可评估+短句试配 proof；未获批/不达标题 fallback Frank-V1/现有音色。
- **dsh-video-storyboard VK-307**：阶段3/9 对参考片/样片生成带时间码分镜图/transcript/音频包络辅助连续性/竞品拆解，存 `07_qa/ref_storyboards/`；未装 fallback PySceneDetect/ffmpeg+WhisperX+人工。
- **FireRed-OpenStoryline VK-338**：参考 Style Skills/LLM planning/人机协同架构，把可复用风格/叙事规则落 `look_kit.md` 与 `director_plan.visual_grammar`；不要求直接运行整仓。
- **claude-video-kit VK-308**：借鉴 brief/script→review receipt→成片，阶段8渲染前必须产出并签收 `07_qa/review_receipt.md`；不强制装其 Remotion 依赖。
- **fframes VK-312 / kinetograph VK-313 / VideoFlow VK-314**：阶段4 `toolchain_plan` 的备选程序化引擎；真实探测+0.5–2s proof+写入缓存依赖；不达标/未获批 fallback HyperFrames/Remotion。
- **pmndrs/postprocessing VK-325**：Three.js 路线的电影后期候选（Bloom/DOF/SSAO/色差/调色）；proof 画面质感/性能；性能不足降级轻量 shader/2.5D。
- **PySceneDetect VK-326 / TransNetV2 VK-327 / OmniShotCut VK-328**：阶段8–9 真实切点检测，输出 `07_qa/scene_cuts.json` 比对 `downbeats/change_events/continuity`；未装 fallback ffmpeg scene detect+抽帧。
- **PaddleOCR VK-330 / Tesseract VK-329**：阶段9 OCR 可读性 QA，输出 `07_qa/ocr_readability.json`；未装/不稳 fallback 人工抽帧。
- **Wan2.2 VK-323 / LTX-2 VK-324**：仅经用户明确批准且算力/下载可接受时作为可选 AI 补充镜头，记录 `brief.md/toolchain_plan.external_tools`；未批准不用，走纯代码/Three.js/Blender（若可用）。
- **既有衔接资产（P06）**：gre/diaporama、jdnichollsc/seam、yaojie-shen/AutoTransition、gl-transitions 作为 shot_link 的匹配转场实现/参考；不允许无锚点硬切或把转场当连续性。

## 许可注意

- Remotion 源码可用非 OSI（>3人公司商用需授权）；HyperFrames Apache-2.0、Revideo/Motion Canvas/Manim MIT；OpenMontage AGPL-3.0；多个 Vibe skill 仓库为 NOASSERTION 或自定义许可，二次分发/商用前先读 LICENSE；CC0 音频（ACE-Step MIT、YuE Apache-2.0）最省心。
- 归档清单 340 个仓库中 91 个（26.8%）属于未标注/未声明/需核对/自定义非OSI 许可桶，GPL/AGPL/LGPL 等另按 copyleft 评估，先核 LICENSE，未确认不得进入成片。
- 外部方法论参考：豆包文章《知识视频爆款制作方法》（https://www.doubao.com/thread/xjZ0Qesqfy2IH8Nxh）为外部资料，本工作流仅借鉴其“冲突/画面证据/情绪转折/记忆符号、七拍、镜头六问、有口播/无口播双模式”等思路并与自身硬门槛融合，不构成官方背书；非官方项目，与 Vibe知识大赏/抖音无隶属关系。
