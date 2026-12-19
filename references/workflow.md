# 叙幕Vibe视频创作工作流（v2.3.0 · 导演中心制 / 全量参考 / 故事演出 / 实现一致性硬审计 / 保留人工关口 / 反伪 PPT 版）



> 目标：用户给一段文案 → 先出**以叙事弧线为核心的爆款改写方案**、选定方案并把文案改成**值得被记住的故事** → 视频需求确认 **9 项** → 故事导演设计 + 分镜 + 资产/音频 → **前 5 镜冷开场样片 A/B** → 样片确认（确认后直接进入全片渲染）→ 审片 → 交付 → 发布后复盘。

>

> **导演中心制（最高创作原则）**：**执行本工作流的 AI 导演对“应该如何创作”拥有最终判断权和决策权。** 所有开源项目、开源资产、参考清单、模板、评分维度、历史案例、工具/引擎推荐、star 与许可标注，**仅作为参考、素材与可行性证据**——不是必须采用，不是自动裁决，不是打分投票。导演围绕 **反 PPT 感、故事感、画面感、电影感、记忆点、爆款潜力** 自主判断：可以选择、改造、组合、弃用任何开源资产，也可以自研、用本机或经批准使用商业方案；必要时可偏离评分、模板或默认建议，但必须写明创作理由与取舍。**用户确认关口、事实、许可/付费、安全与交付约定是不可越过的红线。** **但导演必须先完成全量开源资产检索与参考（阶段0、阶段4均须遍历 340 参考清单全部条目），再在完整参考的基础上做最终综合判断：采用、优化、改造、弃用或自行创作等；检索与参考是强制的，采用不是强制的。** 任何人/任何清单都不能因为 star 高、评分高、在清单里，就替导演决定成片应该长什么样。

>

> **本版核心变化：**

> 1. **爆款改写方案的核心是叙事弧线**：先找值得被拍成视频的故事母题——有主角/处境/欲望/阻力/代价，有冲突、升级、证据、情绪转折、顿悟与回扣；不是“把文章总结后配画面”。批量方案差异度加入「叙事弧线类型」，缺关键叙事拍或只罗列信息的方案不得推荐。

> 2. **视频需求确认收敛为 9 项**：**视频时长 → 视觉风格 → 画幅 → 画质 → 帧率 → 背景音乐 → 口播音色 → 音效 → 交付物**。逐题弹选、不跳题；候选项仍附来源/理由/就绪成本/许可付费状态/五维评分与明确最推荐，末尾先 `换一批` 后 `自定义`。**第 8 项音效候选项必须包含「不要音效」**（无任何 SFX，保留已选背景音乐/口播）。

> 3. **从用户确认中拿掉导演语法选项**：剪辑节奏、动效、镜头语法、运镜、转场不再逐项问用户，由阶段 3 的**故事导演组自动决策**并写入 `02_story/director_plan.json`、`rhythm_plan.json`、`storyboard.json`（仍受全部硬门槛约束；样片/成片可提意见返修）。少问 5 个技术问题，把注意力还给故事与成片。

> 4. **明确的目标函数**：去 PPT 感、有明确故事线、强立体感、强电影视觉感、强记忆点、能成为爆款。所有阶段、资产选型、声音设计、样片与审片都服务这 6 个结果。

> 5. **外部方法论参考**：借鉴豆包文章《知识视频爆款制作方法》的“冲突 / 画面证据 / 情绪转折 / 记忆符号”“故事母题公式”“镜头表六问”“有口播/无口播双模式纪律”，与本工作流的可执行硬门槛合并（原文为外部资料，取其思路、非照搬；见 [豆包《知识视频爆款制作方法》](https://www.doubao.com/thread/xjZ0Qesqfy2IH8Nxh) 与 README 的参考说明）。

> 6. **A/B 与复盘保留**：阶段 6 出 A/B 双版前 5 镜样片；阶段 10 标题/封面 A/B 双主推 + `experiments.json`；阶段 11 发布后 24–72h 复盘回写叙事/记忆符号/Look Kit。 样片每次生成后**先在会话中发《样片落盘回执》（绝对路径/可点击链接/存在性与 ffprobe），回执之后才进入关口 4 提问**。

> 7. **多引擎工具链按场景选择（v1.2）**：不在开工时锁死单一引擎。阶段 4 根据每镜的叙事任务、立体/电影感需求、本机工具、许可与成本，在 **HyperFrames（HTML/SVG/GSAP 时间线、动字/图表/2D/2.5D）、Remotion（React 组件复用/复杂 UI）、Three.js（实时 WebGL 3D/2.5D 空间/着色器/相机）、Blender（离线光线追踪/体积光/物理模拟 hero 镜头）** 等之间选择或**混合**（如 HyperFrames 主时间线 + Three.js 嵌入 + Blender 预渲 hero 镜头），写入 `02_story/toolchain_plan.json` 并做对应 proof；工具为叙事/立体/电影感/记忆点服务，不为用工具而用。外部安装/下载/付费/公司许可先取得同意，未就绪走记录的 fallback。

>

> 资料清单：本工作流配套的 340 个开源仓库归档（清单 v2.0：VK-001–VK-340，含 34 个 2026-12-18 深度补充；`references/archive/projects.json`）是**导演的参考池**；**阶段0与阶段4必须全量检索与参考（340 全部条目）**；但只作参考，**不要求逐项打分/采用/安装，不作为自动选型或推荐依据**；外部项目许可见 `references/archive/README.md`。默认纯代码 + 本机已装 + CC0/已授权，付费/外部下载/未声明许可须事先取得明确同意。



---



## 〇、v2.0.0 强制升级（实现一致性 / 故事演出 / 反伪 PPT 的硬门槛；与前文冲突处以本节为准）



> 本版是对 v1.9.1 全流程自检后的修复：解决“校验器只证明字段齐全、不能证明成片无 PPT 感/故事真的被演出来”的自证漏洞。



### 0.A 新增/强制的命令与产物



| 阶段 | 必须产物/命令 | 校验器 |

|---|---|---|

| 0–1 | **`01_rewrite/story_actions.json`**：七拍每一拍在写文案阶段就结构化出 `actor/desire/obstacle/visible_action/reaction/consequence/before_state→after_state/proof/visual_type/screen_text_role` + `director_decision`（参考扫描依据/采用-优化-自研决定）；通过后才可交改写稿/关口1 | `scripts/check_story_actions.py` |

| 0 | `00_brief/reference_scan_stage0.json`：全量 340 检索；`reference_hits≥3` 的 VK/名称必须真实存在于归档；每套方案 `per_scheme_refs` 引用必须来自 hits；未完成→方案不合格 | `scripts/check_reference_scan.py` |

| 3 | **`02_story/toolchain_preflight.json`**：在关口3确认分镜之前做本机/引擎可行性预检，逐镜 `planned_engine/integration_mode/feasibility/risk/fallback_engine`；任何 `proof_needed/blocked/medium/high risk` → `gate3_mode=provisional` 且 `return_to_gate3_if_downgraded=true` | `scripts/check_toolchain_preflight.py --storyboard ...` |

| 3 | 分镜/演出/可读版：`storyboard.json`、`storyboard.md`（表格格式）、`dramatization_plan.json`（每小场3–5镜，收尾小场可2镜；每beat有可见动作/状态改变/因果）、`story_actions.json`、`toolchain_preflight.json` | `check_storyboard.py`、`check_dramatization.py`、`check_storyboard_md.py`、`check_story_actions.py`、`check_toolchain_preflight.py` |

| 3 | **关口3前运行**：`python scripts/check_project_bundle.py <project_dir> --stage 3`；未通过不得发《分镜落盘回执》、不得问关口3 | `scripts/check_project_bundle.py` |

| 4 | `04_assets/selection/scan_coverage.json`：全量 340 + `reference_hits≥3`（VK 校验）+ `director_decision_file` + `reference_basis`；`director_decision.md`（最终采用/优化/自研/弃用/参考依据） | `check_reference_scan.py`、`check_project_bundle.py --stage 4` |

| 6 | **样片级反伪 PPT 审计（关口4前必做）**：`07_qa/sample_render_trace.json` + `07_qa/sample_anti_ppt_audit.json`（`scope=sample`）；按 v2.0.0 阈值与证据/哈希/独立审片字段审计；未过不得问关口4 | `check_anti_ppt.py ...`、`check_project_bundle.py --stage 6` |

| 8–9 | 全片 `07_qa/render_trace.json` + `07_qa/anti_ppt_audit.json`（`scope=full`）+ `07_qa/scene_cuts.json` + `07_qa/video_feel_report.json`；全片证据文件必须真实存在、hash 必须匹配；**最终分数只认 `anti_ppt_audit.video_feel_score`**（`video_feel_report` 仅过程稿，且必须一致/可复核） | `check_anti_ppt.py --storyboard ... --dramatization ... --video-feel ... --project-root ...`、`check_project_bundle.py --stage 9` |



### 0.B `render_trace.json` / `anti_ppt_audit.json` v2.0.0 新增硬字段



- `render_trace.scope`：`sample` / `full`，必须与 audit scope 一致

- `render_trace.storyboard_hash`：**真实 sha256(storyboard.json)**（不是占位）

- `render_trace.instrumentation`：`{mode, evidence_files[]}`；`mode` 必须写渲染器实际插桩/日志方式；`evidence_files` 必须在 `--project-root` 下存在

- 逐镜 `renderer_files[]`、`proof_refs[]`、`boundary_link.frames[]` 非空；`--project-root` 下必须真实存在

- 逐镜 `consumed_fields`（原布尔）之外新增 **`consumed_evidence`** 对象：对 `shot_function / state_change / shot_link / motion_plan / subject_action / dramatization_ref / light_time / detail_notes` 每一项给出“哪个代码/日志消费了它”的非空真实证据

- 逐镜 `engine_route` 必须在已知引擎集合内；`depth_layers_real ≥3`；`visible_story_event` 不能是“字幕/文字/标题/旁白/口播/纯文字”开头或只复述字幕

- `anti_ppt_audit` 必须含：

  - `scope`（sample/full）、`storyboard_hash`（真实）、`render_trace_hash`（真实 sha256(trace)）

  - `scene_cuts_file` + `scene_cuts_hash`（真实 sha256(scene_cuts.json)）

  - `independent_review`：`reviewer_id / reviewer_role（不能是 author/self）/ blind_to_author=true / method / artifact_path`（真实证据文件）

  - `muted_review`：`mode=muted / retell（≥8字） / understanding_passed=true / artifact_path`（真实静音复述证据）

  - `downbeat_method` 不得是 by construction/自报；`self_assessed=false`；`verdict=pass`

- **交叉校验**：trace 每镜 `dramatization_ref` 必须在 `dramatization_plan.beats` 中存在，该 shot_id 必须列在对应 beat.shots；trace 与 storyboard 的 `dramatization_ref` 必须一致；不通过则 FAIL



### 0.C v2.0.0 反伪 PPT 阈值（全部比 v1.9 收紧）



| 指标 | v2.0.0 阈值 |

|---|---:|

| `distinct_layout_count` | ≥ `min(8, max(4, ceil(shot_count×0.25)))` |

| `max_template_share` | ≤ 25% |

| `max_same_layout_run` | ≤ 2 |

| `pure_text_card_ratio_measured` | ≤ 15% |

| `headline_card_ratio_measured` | ≤ 12% |

| `background_only_motion_ratio` | ≤ 20% |

| `hero_motion_shot_ratio` | ≥ 60% |

| `boundary_visual_match_ratio` | ≥ 85% |

| `depth_layers_measured_avg` | ≥ 3.0（且每镜 `depth_layers_real≥3`） |

| `dramatized_shot_ratio` | ≥ 75% |

| `max_visible_story_event_gap_s` | ≤ 10s |

| `video_feel_score` | ≥ 85（唯一终审分数来源=`anti_ppt_audit`；video_feel_report 必须一致） |



### 0.D 运行时强制与回退规则



- 任何关口/回执前必须运行 **`python scripts/check_project_bundle.py <项目目录> --stage 3|4|6|9`**；未通过不得发对应《回执》、不得向用户提问采用/确认、不得解锁下一阶段。

- 阶段6样片级审计在关口4之前完成；样片审计 FAIL → 回阶段3/4/6修改后重出样片，不得以“用户已确认/先做完全片再说”跳过。

- 阶段3 `gate3_mode=provisional` 时，用户关口3确认是“基于可行性预检的暂定采用”；阶段4 proof 不达标或引擎/资产 fallback 导致画面表达降级 → **必须回阶段3重新确认分镜**，不得静默换成文字卡。

- 不在同一会话/同一 AI 内伪造独立审片：`independent_review` 的 reviewer 必须是独立审片者/独立子会话，证据文件落盘；若本机没有独立审片者，必须如实标注未完成并请用户/人工审片，不得填 `self_assessed=false` 冒充独立。

- 所有评分/阈值是导演自检与硬审计的**质量下限**；导演可基于整体效果提出破格，但破格不得伪造证据/hash/独立审片，且必须获得用户确认；事实、许可/付费、安全、用户关口不可破。



---



## 〇之四、v2.2.1 连续执行 + 保留人工关口（纠正 v2.2.0：关口不是自检节点，仍必须由用户确认）

> **v2.2.1 明确：关口0/1/2/3/4/5 全部保留，其中关口3（分镜采用/修改）、关口4（样片采用 A/B/修改）、关口5（成片预览确认）仍必须向用户确认，不得改成内部自检节点、不得由 AI 自动放行。**
>
> 用户要求的「工作流不要断/不要退出任务」= **不得在阶段中途半途而废、不得只写一半文件就结束、不得在未到关口/未发回执时退出；到达正式关口时应停下来向用户提出确认问题并等待用户回复，用户确认后立即自动继续到下一个关口，不得再要用户额外说“继续”。**

### 2.1 阶段2 `brief.md` 确认后的连续执行节奏（阶段3→阶段10 自动推进，到正式关口停下等用户确认；阶段中途不得退出）

- 用户确认阶段2 `brief.md` 后立即写 `00_brief/run_state.json`：`brief_confirmed=true, auto_continue=true, current_stage="3", target_stage=10, pending_gate="gate3", stop_only_on=["user_gate_confirmation","explicit_user_instruction","true_blocker"]`（模板 `templates/run_state.example.json`），并随阶段/关口更新。
- **阶段3**：自动连续完成全部阶段3产物（facts/visual_style/director_plan/rhythm_plan/dramatization_plan/storyboard.json+md/continuity_matrix/hook_variants/look_kit/toolchain_preflight/animatic 等），运行 `check_project_bundle.py <project> --stage 3` 必须 PASS（FAIL 自动修复重试最多3轮）。**中途不得退出任务、不得只交部分文件。** 完整后发《分镜落盘回执》+ **【关口3】确认问题（是否采用当前分镜/还是修改）**，等待用户回复。用户确认采用 → 立即自动进入阶段4/5/6，不需要用户再说“继续”。
- **阶段4→阶段6**：自动做全量参考/导演决策/工具链 proof/音频轨/前5镜 A/B 样片/样片级反伪PPT审计，跑 `check_project_bundle.py --stage 4/6`；完整后发《样片落盘回执》+ **【关口4】采用 A（推荐）/B（对照）哪版或修改？** 等待用户回复。**中途不得退出任务。** 用户确认采用 → 立即自动进入阶段8全片渲染，不再逐项复核9项。
- **阶段8→阶段9**：自动补全音频/全片渲染/真实切点/OCR/反伪PPT全片审计，跑 `check_project_bundle.py --stage 9`；完整后发终审结果+ **【关口5】成片预览确认**（展示成片路径/关键帧/审计摘要，问是否确认出发布版或修改）。等待用户回复；确认后自动产交付包/阶段10，不需额外说“继续”。
- **阶段7修订**：只有用户主动提出修改，或关口确认时要求修改，才按影响映射重做受影响部分→重出受影响样片→重发回执→重新问对应关口（关口3/4）；不得在修改中途退出。
- **阶段11发布后复盘**：交付后若发布数据可用，按复盘规则执行并回写；缺发布数据时如实留在最终报告，不阻塞阶段10交付，也不得用提问卡住交付。
- **绝对禁止的“退出任务”**：阶段未完成就结束回复/停在半成品；只写 `storyboard.json` 不写 `storyboard.md` 等缺失产物；未运行 bundle PASS 就报告完成；未发回执/未问正式关口就结束；用户确认关口后不自动继续而再问“要不要继续”；将关口3/4/5改成内部自检自动放行。
- **允许停下等待的只有**：(a) 到达正式关口并已发回执+明确确认问题，等待用户回复；(b) 用户明确说暂停/停止/先做到X/修改X；(c) 真实阻断（需付费/购买/授权/外部下载/安装且无授权 fallback；缺用户独占源素材/录音/发布数据；事实/安全/法律/平台合规无法自行决定；用户改已确认brief关键项需新确认）。除 (a)(b)(c) 外不得中断。
- **`gate3_mode=provisional`**：若阶段4 proof 不达标/引擎资产 fallback 导致画面表达降级 → 必须自动修/重做并**回到关口3重新请用户确认**（或按用户指示处理），不得静默改为文字卡，也不得跳过确认。
- `run_state.json.auto_continue=true` 表示“在到达下一个正式关口/真实阻断前持续工作”；`pending_gate` 记录当前等待的关口（gate0..gate5），用户确认后清空并自动前进。

## 〇之五、v2.3.0 运行门禁闭包、关口账本、真实 animatic、帧级实测与故事谱系（与前文冲突以此节为准）

> v2.3.0 不增加创意桎梏，而是把已有要求变成**真实可验证的闭包**：该有的文件不能缺、该有的用户确认不能跳过、该有的 animatic/帧级证据不能只写文字、阶段1批准的故事不能到阶段3被偷换。**v2.2.1 的连续执行+保留人工关口规则仍然有效。**

### 3.1 关口账本 `00_brief/gates.json`（强制）

- 模板 `templates/gates.example.json`；记录 gate0..gate5 每关 `status / confirmed_by / confirmed_at / confirmed_artifact / artifact_hash`。
- `confirmed_by` 必须是真实用户（不能写 ai/assistant/agent/auto/system/director）；**不得在用户未明确回复时标记 confirmed**。
- `check_project_bundle.py` 强制：
  - `--stage 3`：gate0/1/2 已 confirmed、gate3 未 confirmed（`pending_gate="gate3"`）；
  - `--stage 4/6`：gate0/1/2/3 已 confirmed、gate4 未 confirmed；**gate3.artifact_hash 必须等于实际 `storyboard.json` 的 sha256**；
  - `--stage 9`：gate0..gate4 已 confirmed、gate5 未 confirmed（`pending_gate="gate5"`）；
  - `run_state.pending_gate` 必须与阶段相符；不允许 pending 关卡被标成 confirmed 或跳关。
- 关口3/4/5 仍必须发回执+向用户提问+等用户回复；用户确认后立即自动进入下一阶段，不得再问“要不要继续”。

### 3.2 `check_project_bundle.py` 阶段产物全闭包（强制）

- **阶段3** 必须全部存在并校验：`00_brief/run_state.json`、`00_brief/gates.json`、`00_brief/budget_preflight.json`、`01_rewrite/story_actions.json`、`00_brief/reference_scan_stage0.json`、`02_story/facts.md`、`02_story/visual_style.md`、`02_story/director_plan.json`、`02_story/rhythm_plan.json`、`02_story/dramatization_plan.json`、`02_story/storyboard.json`、`02_story/storyboard.md`、`02_story/continuity_matrix.json`、`02_story/hook_variants.json`、`02_story/look_kit.md`、`02_story/toolchain_preflight.json`、`02_story/animatic/animatic_manifest.json`、beatgrid（`05_audio/doc/beatgrid.json` 或 `02_story/beatgrid.json`）；并运行 `check_story_actions.py`、`check_reference_scan.py`、`check_beatgrid.py`、`check_storyboard.py --beatgrid`、`check_director_plan.py --beatgrid`、`check_dramatization.py`、`check_story_lineage.py`、`check_storyboard_md.py`、`check_toolchain_preflight.py`、`check_animatic_manifest.py --project-root`。
- **阶段4** 必须存在并校验：`04_assets/selection/scan_coverage.json`、`director_decision.md`、`02_story/toolchain_plan.json`；运行 `check_reference_scan.py`、`check_toolchain_plan.py --storyboard`；缺 `toolchain_plan.json` 不得 stage4 PASS。
- **阶段6** 必须存在并校验：`07_qa/sample_anti_ppt_audit.json`、`07_qa/sample_render_trace.json`、真实 `sample_first5*.mp4` 至少 2 个、`check*.md` 至少 1 个、story_actions/storyboard.md/dramatization/toolchain_plan；运行 `check_story_lineage.py`、`check_anti_ppt.py`（scope=sample, --project-root）。
- **阶段9** 必须存在并校验：`07_qa/render_trace.json`、`07_qa/anti_ppt_audit.json`、`07_qa/scene_cuts.json`、`07_qa/video_feel_report.json`、`07_qa/measured_metrics.json`、OCR 可读性文件（`07_qa/ocr_readability.json` 或 `ocr_readability.md`/`ocr_readability_fallback.md`）、`07_qa/production_report.md`、`07_qa/review_receipt.md`、至少 1 个全片 MP4；运行 `check_story_lineage.py`、`check_anti_ppt.py`（full, --video-feel, --measured, --project-root）、`check_storyboard_md.py`。
- bundle FAIL → 自动修复重试（每节点最多3轮）；仍失败且非真实阻断 → 按 fallback 继续/如实记录；不得谎报 PASS。

### 3.3 阶段3真实 animatic（关口3前必须给用户看运动）

- 新增 `02_story/animatic/animatic_manifest.json`（模板 `templates/animatic_manifest.example.json`）：至少 4 段真实可播放 animatic 文件 **开场前5镜 / 首高潮 / 中段5–8s / 收尾** + 6–10 张关键 storyboard stills（`key_stills`）。
- `check_animatic_manifest.py --project-root` 必须 PASS（文件真实存在且 >1KB）。
- **关口3回执必须给出 animatic MP4 绝对路径+可点击链接+关键帧/contact sheet 路径**，让用户看“镜头在动、节奏成立、故事被演出来”，不能只给 `storyboard.md` 文字表格；animatic 不替代阶段6样片/关口4。
- bundle `--stage 3` 会强制 animatic manifest 与文件存在；缺 animatic 不得进入关口3。

### 3.4 故事谱系 `check_story_lineage.py`（阶段3强制）

- 校验 `01_rewrite/story_actions.json` → `02_story/dramatization_plan.json` → `02_story/storyboard.json`：
  - beat 数与顺序、`beat_id`、`beat_function` 必须保持一致；
  - stage1 的 `visible_action / consequence / before_state / after_state` 到 stage3 不得被偷换成无关文本（token/相似度下限守卫）；
  - storyboard 每镜 `dramatization_ref` 必须与 dramatization beat.shots 一致；
  - 保证用户阶段1确认的故事就是阶段3实际演出的故事。

### 3.5 参考转译 `reference_translations`（阶段0与阶段4强制）

- `reference_scan_stage0.json` 与 `scan_coverage.json` 必须新增至少 **3 条** `reference_translations[]`：
  `{ref_id, mechanism, applied_to_shots[], translation, decision}`；
  - `ref_id` 必须来自 `reference_hits`；
  - `mechanism` 写具体镜头语言/光影/动效机制（不能只写风格名）；
  - `applied_to_shots` 必须列镜头 id（阶段0可为计划镜头）；
  - `decision` ∈ `reference_only / borrow_mechanism / adapt / reject`；
  - `check_reference_scan.py` 强制；防止全量扫描停留在“列项目名”。

### 3.6 帧级客观测量 `scripts/measure_render.py`（阶段9强制）

- 纯 ffmpeg/ffprobe + 标准库，对真实 MP4 抽帧计算：每镜 `motion_energy/moving_proxy`、相邻镜边界 `pixel_diff_mean/hist_similarity`、汇总 `moving_shot_ratio` 等，写 `07_qa/measured_metrics.json`（模板 `templates/measured_metrics.example.json`）。
- 这是**客观代理指标**（不是语义判官、不替代独立审片）；`anti_ppt_audit` 增加 `measured_metrics_hash` = 真实 sha256；`check_anti_ppt.py --measured` 校验；bundle `--stage 9` 强制 `07_qa/measured_metrics.json` 存在并传 `--measured`。
- 指标/审片必须引用实测值；关键指标不能只手填；独立审片仍需真实独立（或由用户关口确认，不可伪造）。

### 3.7 预算预检与学习闭环

- 新增 `00_brief/budget_preflight.json`（模板 `templates/budget_preflight.example.json`）：预估总时长/渲染次数/proof/重试/付费上限/磁盘/GPU-CPU/超预算策略；阶段3 bundle 强制存在；超预算不得自行付费/下载，走真实阻断或已授权 fallback。
- 阶段11复盘新增 **`09_growth/lessons.json`**（模板 `templates/lessons.example.json`）：真实指标 + lessons（`category/observation/action_for_next/confidence`）+ writeback（look_kit/memory_symbol_library/hook_library/scoring_weights）；阶段0须读取历史 lessons，不把复盘写成无结构散文。

### 3.8 阈值单一事实源 `config/thresholds.json`

- v2.0.0/v2.2 阈值集中到 `config/thresholds.json`；`check_anti_ppt.py` 从这里加载（文件缺失才用内置默认）。修改阈值只改此配置，文档新旧值冲突时以 config + v2.3.0 章节为准。
- 文档继续保留“唯一事实源/版本一致性”，禁止在多个文件手写互相矛盾的阈值；`check_repo.py` 检查旧阈值残留。

## 一、七条原则



1. **故事第一（叙事弧线优先）**：爆款不是信息更多，而是**记忆更强、情绪更强、冲突更清楚**。先找故事母题，再谈视觉；没有“变化/冲突/代价/顿悟/回扣”的文案，不进入制作。

2. **电影感来自镜头与声音**：镜头运动、空间纵深、景别/构图变化、光影与镜头质感、声画协同，不是给文字加装饰滤镜。每个镜头至少回答：**叙事目的 / 看哪里 / 主体正在做什么 / 镜头怎么动 / 声音怎么推情绪 / 如何接下一镜**。

3. **记忆点来自反复出现的符号**：每片至少 1 个可截图、可复述、可模仿的**记忆符号**（简单/可重复/有变化/可截图/能口播），开场、中段、结尾至少出现 3 次，并配 1 句可转述金句 + ≥1 个知识装置或金句的记忆点。

4. **代码成片、字幕即解说为主**：代码 + 本机素材 + CC0 默认；AI 生图/生视频只作明确同意的补充镜头，不靠 AI 视频碰运气。

5. **一份分镜表是唯一事实来源**：`storyboard.json` 驱动画面、字幕、音效、转场、审片与发布；改哪镜只重渲哪镜。

6. **爆款标准拆成硬门槛**：叙事弧线、重拍、去 PPT、立体/电影感、记忆符号、声画、可读性、事实、响度、附录和许可均可验收，不靠“感觉高级”。**这些是导演的自检与证据工具；导演对创作拥有最终判断，可基于整体效果调整做法并写明理由，但不得绕过用户关口、事实、许可/付费、安全与交付约定。**

7. **导演中心制**：开源资产/清单/评分/模板只作参考；导演对故事、镜头、风格、声音、节奏、资产与引擎选择拥有最终判断权与决策权，不为“用上开源项目/拿高分”牺牲目标；采用或不用开源、偏离评分或模板均需记录理由与取舍。



**画面版式硬约束：无页眉、无页脚。** 视频画面不设常驻顶/底信息栏：不放大标题顶栏、栏目名、系列名、期号、页码、日期、账号/Logo 水印、版权条、口号条、固定装饰边框/底栏；画面只呈现当屏内容。屏幕字幕是内容字幕、不是页脚装饰，仍按安全区显示；标题/关键词作为当屏叙事元素入场、退场、变形，不常驻置顶。



---



## 二、总体流程（12 个阶段：制作 0–10 + 发布后复盘 11；6 个关口）



```

收到文案

  │

  ├─⓪ 爆款改写方案（以叙事弧线为核心）──→ schemes.json + 叙事弧线/评分表

  │        ▲【关口 0：用户选定满意方案（换一批直到满意）】

  ├─① 爆款改写成稿 ──→ narrative_arc.md + retention_curve.md + rewrite.md（含记忆符号/记忆点、钩子 A/B）

  │        ▲【关口 1：改写稿确认后才进入视频需求确认】

  ├─② 视频需求确认 9 项（逐题弹选）──→ brief.md

  │        ▲【关口 2：9 项全部确认】

  ├─③ 事实核查 + 故事导演设计 + 分镜 ──→ director_plan.json / rhythm_plan.json / storyboard.json / hook_variants.json / look_kit.md / 必做 animatic

  │        ▲【关口 3：分镜落盘回执 → 提问采用/修改；确认采用后才进入阶段 4/5/6 样片生产】

  ├─④ 导演主导的参考资产、组件与工具链路由（开源仅参考） ──→ toolchain_plan.json（按镜选 HyperFrames/Remotion/Three.js/Blender/Canvas 2D/Canvas 2.5D/WebGL/WebGPU/fframes/kinetograph/VideoFlow/混合 + fallback）+ selection/（全量检索参考 scan_coverage 必做；needs/candidates/scoring/proof 按需；director_decision）+ 04_assets

  ├─⑤ 音频轨 ──→ beatgrid.json + downbeats.md + bgm.wav + sfx.wav + vo_sample.wav/mix_sample.wav（B 版对应 _B）

  ├─⑥ 前 5 镜冷开场样片 A/B ──→ sample_first5.mp4 / sample_first5_B.mp4 + check.md / check_B.md

  │        ▲【关口 4：A/B 钩子选择 + 样片确认；确认后直接进入阶段 8】

  ├─⑦ （仅按需）样片修订：仅按你提出的意见修改并重出受影响样片；不再逐项复核 9 项

  ├─⑧ 全片编码与渲染（按 toolchain_plan 组装主时间线/子渲染/引擎；缓存清单 / video_feel_report / production_report）

  ├─⑨ 多轮审片

  │        ▲【关口 5：成片预览确认后出发布版】

  ├─⑩ 交付包（A/B 标题/封面、publish.md、experiments.json）

  └─⑪ 发布后复盘（24–72h 数据 → 09_growth/，回写叙事母题/记忆符号/Look Kit）

```



**付费与许可红线（硬规则，不占 9 项确认）**：

- 默认只用**纯代码 + 本机已装技能/素材 + CC0/已授权项目**，零付费、零额外授权。

- 任何方案或候选用到**付费 API**（AI 生图/生视频/TTS/音乐/外部曲库）、**需下载外部素材/模型**，或使用**「未声明 / 自定义许可」项目**时，必须在方案/选项的「依赖与成本」「许可」栏写明具体费用、额度、安装/下载量与许可风险，并在执行或下载前取得用户明确同意。

- 「未声明/自定义许可」项目只可作候选与灵感来源，未经明确同意不得进入 `04_assets/` 或成片；每个进入成片的素材/模型都要在 `00_input/授权与来源.md` 或 `brief.md` 记录来源与许可。

- 触发付费或外部下载时才单独确认；不把「是否允许 AI 生视频」塞回 9 项确认，也不得默认用户已同意任何费用。



---



## 三、阶段 0 · 爆款改写方案（以叙事弧线为核心；先于一切确认与创作）



**触发**：收到用户文案后的**第一件事**。在改写方案选定并改写稿确认之前，**不进入视频需求确认、不写 storyboard、不写视频提示词、不建工程、不渲染**。这一段的任务不是“把文章总结一下”，而是**为文案找到值得被拍成视频、并且观众愿意看完/记住/转述的故事**。



**爆款改写的第一性问题（硬要求）**：本方案是否有一条完整、有张力、可被拍出来的**叙事弧线**？这条弧线是否能让文案本身和视频故事具备爆款潜质——有代入、有冲突、有代价、有证据、有情绪转折、有顿悟金句、有回扣行动？回答不了，方案不成立。



### 0.1 先读文案、遍历两个来源



- **读文案**：抽主题领域（数学/物理/历史/心理/商业/技术原理等）、叙事语气、信息密度、是否含数字/公式/年份/历史/人物/流程、篇幅、目标平台、原文的限制（如用户要求不删句）；同时识别**目标受众/观看场景、原有冲突点、可被拍成画面的证据/对比/实验、最容易变成“平铺直叙信息稿”的风险点**。

- **遍历本机素材与能力**：

  - 本机素材：HyperFrames `frame-presets` 13 套、OpenMontage visual-style gallery 5 套、`palettes` 9 套色板、本地字体（NotoSansSC / NotoSerifSC / 楷体等）、图标（Lucide / Tabler 等）、3D 资产、`local_tts` voice registry（Frank-V1）、`hyperframes-media` 内置 BGM/SFX、OpenMontage `hyperframes-animation` 规则与 blueprints、`transitions` 目录、本地工具链（Node / ffmpeg / Python / Edge / HyperFrames / Remotion 技能）。

  - Vibe知识大赏视频创作开源项目参考清单：`Vibe知识大赏视频创作开源项目参考清单.md` 全部条目（结构规则、钩子模板、叙事/故事结构、动效组件、转场、配音、音乐音效、素材、整条流水线等）。第 19–20 节按维度增补：风格（mg-styles-15、reelmimic、awesome-opus-5-5-video-styles、vox-explainer-skill、3b1b/videos 等）、画幅（lumreels、ShortDeck、heditor、RetargetVid、auto-vertical-reframe）、画质（FFmpeg/HandBrake、vmaf、ab-av1、Anime4K、SeedVR2）、帧率（video2x、RIFE、FILM、rife-ncnn-vulkan）、配乐（beat_this、BTrack、BEAST、ace-step-ui、riffusion、pedalboard、audiowaveform）、配音（VoiceStudio 等）、转场/运镜/音效/动效/素材。

  - 可复用的改写规则来源：xiazhuo123456789/vibe-knowledge-video 的 `structure-bible.md` / `copywriting-rules.md` / `visualization-design.md`；gnipbao/vibe-zhishi 的 10 秒开头；wchhywizd/vibe-knowledge-interactive 的互动式反常识开场模板；HeyChengC/vibe-knowledge-film 的导演分镜表；LuZhong-Li/vibe-knowledge-video-skill 的带旁白规范；OpenMontage `narration.md` / `motion-graphics` 等。



- **全量开源资产检索与参考（阶段0必做；340 全部条目，不是只看 star/常用库）**：必须遍历参考清单全部 340 仓（按 16 能力域/关键词/逐条均可），并落盘 `00_brief/reference_scan_stage0.json`（示例 `templates/reference_scan_stage0.example.json`；`scripts/check_reference_scan.py` 校验）：`scanned_total=340`、`scanned_by_category` 与归档一致、`reference_hits[]`（≥3 项，覆盖大远景/贴身细节/光时间）、`per_scheme_refs[]`（每套方案的参考项目与决定）、`director_decision`。**检索与参考是强制的，采用不是强制的**：在完整参考基础上，导演最终决定采用/优化/改造/弃用/自研；不得只查常用库/只看 star，也不得被清单/star/评分替代判断。

  - **大远景 / 建立镜头**：`reelmimic`、`mg-styles-15`、`awesome-opus-5-5-video-styles`、`Cinema DNA`（VK-320，仅参考/许可未声明）、`awesome-opus-5-5-video-prompts`（VK-322）、OpenMontage visual-style gallery、本机 `frame-presets`、Blender/Three.js 大空间场景；

  - **贴身特写 / 微距小细节**：Blender（VK-311，微距材质/光影）、`gaussian-splat-to-blender-nodes`（VK-336）、`blender-geometry-nodes-collection`（VK-337）、`pmndrs/postprocessing`（VK-325，景深/质感）、`threejs`/Canvas 2.5D 微距层、P14 纹理/材质/字体/图标与本地 Look Kit；

  - **光线变化讲时间**：`Cinema DNA`（VK-320，仅参考）、`awesome-opus-5-5-video-prompts`（VK-322）、`reelmimic`/`mg-styles-15` 的 time-of-day/lighting 参考、`pmndrs/postprocessing`（VK-325）后期、P06 着色器/光效与 OpenMontage gallery。

  - **每套方案至少列出 3 项参考资产**（覆盖大远景/贴身细节/光时间；写项目/VK、用于哪一拍/哪类镜头、许可/就绪、参考方式：借鉴/优化/弃用；**不要求采用**）；可参考本机/自研/原创方案；全量检索与参考记录必须提交，最终采用/优化/自研由导演综合判断。



### 0.2 每批给出 2–3 套爆款改写方案



每套方案必须包含以下全部内容，缺一不可：



| 字段 | 要求 |

|---|---|

| 方案名 | 纯方案名（如「反常识设问 + 三段剥笋」「时间线倒叙 + 代价反转」「日常场景代入 → 原理揭示」「小人物/Agent 历险记」） |

| 核心思路 | 一句话说清改写骨架与叙事引擎 |

| **故事母题（一句话故事）** | 用故事公式写清：**大家普遍以为 A，但真实情况是 B；因为 C，所以 D；如果你正在做 E，必须记住 F。** 不能是主题名词或信息罗列；要有认知反差和行动含义 |

| **主角 / 处境 / 欲望 / 阻力 / 代价** | 哪怕是抽象知识，也要有可代入的“故事主角”（观众、某个决策人、一个 Agent、一颗数据粒子、一个实验对象…）+ 它想要什么 + 什么阻止它 + 失败/不懂会付出什么代价 |

| **叙事弧线（七拍，必填）** | ① **钩子 0–3s**：冲突/损失/反常识/身份代入；② **常态/代入 3–8s**：“大家以为 A”+ 观众处境；③ **冲突/打破 8.6s**：“但真相是 B”+ 核心悬念；④ **升级/代价**：为什么必须现在搞懂、风险/阻力/代价/open loop；⑤ **机制与画面证据**：“因为 C → 所以 D”+ 案例/对比/数据/实验/流程等可被看见的证据；⑥ **顿悟/记忆句**：一句可复述结论 + 情绪峰值；⑦ **回扣/行动**：回扣开头 + 给观众一个可执行动作/评论收藏转发动机。每拍标时间范围、内容、情绪强度 1–5；**缺任一关键拍或情绪曲线全程平直 → 方案不合格** |

| **张力/情绪曲线** | 每拍情绪强度 1–5 + 峰值时刻；至少有 1 个明确上升段、1 个转折/反转、1 次释放；不能全程同一强度 |

| **爆款四要素** | **冲突**（反常识/风险/代价）、**画面证据**（观众能看见的证明，不是口头断言）、**情绪转折**（紧张→顿悟/惊讶→认同/损失→行动的明确变化）、**记忆符号**（重复出现的视觉/语言符号）逐项写清 |

| **记忆符号 `memory_symbol`** | 1 个核心视觉/语言符号，须同时满足：**简单一眼懂、可重复出现 ≥3 次（开头/中段/结尾）、会变化（被突破/点亮/闭合/重构/聚合）、可截图、能压成一句可口播金句**；写清 `初始态→形变→回报态`，例：透明围栏中的 Agent 被危险操作撞击→围栏收缩为盾牌。不能只是装饰 Icon |

| 视觉母题链 | 记忆符号与视觉母题的连续演变：`motif_before → motif_after` 如何随叙事拍变形/推进/收束（不是每段换一张配图） |

| 电影感与立体感规划 | 全片如何通过 **景别变化 + 主动运镜 + 2.5D 分层/3D 空间 + 光影/镜头质感 + 前景遮挡/景深** 让画面“像电影”而不是会动的 PPT；标 1–2 个 hero 镜头（如推近揭示、环绕、低机位仰拍、轴测变成空间） |

| **大远景 / 建立镜头（必填）** | 至少 1 个**大远景/远景/全景建立镜头**（优先开场前 3–5 镜或每一幕/小场开头）：把主体放回世界，交代空间尺度、环境、天气/地貌/机房/产线等上下文；不是“标题大字+背景”；写清 `shot_id/拍`、画面层次（前景/主体/远景/大气）、镜头运动与停留时长 |

| **贴身特写 / 微距细节（必填）** | 至少 1 个**贴着主体拍的特写/微距/insert 镜头**（优先与大远景形成尺度反差）：材质纹理、边缘/裂纹/水珠/金属/沙粒/芯片焊点/手部动作/光影颗粒/时间痕迹等小细节；写清 `shot_id/拍`、放大倍率/焦段、焦点、前景遮挡、能看见的具体细节（≥3 项） |

| **光线时间线（必填）** | 用**光线的变化讲时间**：写清全片/关键场景的 `time_range`（如黎明→正午→黄昏→夜）、`light_state_start → light_state_end`、主光/辅光/轮廓光/体积光、色温变化、阴影方向/长度变化、载体（炉火/日光/机房灯/月光/闪电/粒子）；至少每个幕/小场有一次可见光变，**不能全片同一套静态光晕**；阶段3 `storyboard.lighting`/`light_time` 必须落实 |

| **细节密度（必填）** | 关键镜头/hero 镜头至少写 **3 类细节**（主体材质/结构细节、环境/背景细节、微细节/时间痕迹/光影尘埃）；越丰富越好，但必须服务叙事与可读性；每镜分镜 `detail_notes[]` 至少 3 条，禁止只有“大字+纯色背景/光晕” |

| **参考开源资产（全量检索后必填参考；不要求采用/评分）** | 全量检索 340 仓后，每套方案至少列出 **3 项**参考资产（覆盖大远景/贴身细节/光时间；写项目/VK/用途/许可/参考方式：借鉴/优化/弃用）；**不要求采用、不要求打分**；可用本机 Look Kit/自研/原创实现；未完成全量检索/未交 `reference_scan_stage0.json` → 方案不合格 |

| 视觉峰值规划 | 每 8–12s 的视觉峰值内容（数据爆出/图形生长/镜头俯冲/空间环绕/大字冲击等）与承载方式；视觉峰值服务于叙事拍/情绪曲线，不抢戏 |

| 开场钩子 A/B | 给 2 个不同类型的 0–3s 钩子句（A 推荐 / B 对照），说明反常识/悬念/损失/身份代入类型；阶段 6 用真实前 5 镜样片对照 |

| **口播适配** | **必须明确标注：`适合有口播` / `适合无口播` / `两可`**，并说明理由（句子长度、字幕负担、节奏依赖、叙事主载体） |

| 依赖与来源 | 用到哪些本机素材/能力（具体到预设/字体/音色/规则）与开源项目条目；**标注许可与付费/下载需求**（本机就绪 / CC0 / 需安装 / 需付费 / 未声明许可） |

| 优点 / 风险 | 优点 + 主要风险（如理解门槛、素材依赖、事实核查负担） |

| 制作成本 | 预估时长、制作难度、算力；若有付费 API/外部素材，明确标识并预估费用，执行前另行确认 |

| **评分** | 按 0.3 的六维制作分（100 制）+ **传播力/留存评分（100 制）**；**爆款综合分 = 制作六维总分 × 70% + 传播力留存评分 × 30%**；评分理由必须引用文案具体原句/段落与目标受众/观看场景证据 |

| **传播力 / 留存设计** | 目标受众与观看场景；0–3s 停住理由、3–8s 建立的承诺/悬念、8.6s 点题、每 10–15s 新钩子/证据/转折/奖励、结尾回扣或 CTA；一句可转述点、情绪唤起类型、评论/收藏/转发动机 |



**方案差异度要求**：同一批 2–3 套方案必须在「**叙事弧线类型 / 冲突类型 / 开场钩子类型 / 口播适配（有口播·无口播·两可） / 电影视觉策略（大远景/贴身特写/光时间）**」五项中**至少两项明显不同**（不是换标题、换措辞的同一套方案）；`换一批` 的新批次同样满足，且整体与已出现过的方案保持差异。**每批至少 1 套“强叙事弧线 + 强记忆符号 + 强画面证据”的方案**；纯信息罗列/无冲突/无代价的稿子不得标推荐（除非用户明确要求纯资料流，并如实说明爆款风险）。



### 0.3 评分标准（100 分制，所有方案统一口径）



**六维制作分（100 分制，叙事优先）**



| 维度 | 满分 | 看什么 |

|---|---:|---|

| **叙事弧线力** | 30 | 关键：主角/处境/欲望/阻力/代价是否成立；七拍是否完整；冲突→升级→证据→顿悟→回扣是否形成因果；情绪/张力曲线是否有起伏与峰值； **缺任一关键拍或没有明确主角/欲望/阻力/代价 → 本项不及格且方案不得推荐** |

| 钩子与传播力 | 20 | 0–3s 反常识/悬念/损失/身份代入是否停住；能否用一句话复述并转述；情绪唤起与评论/收藏动机是否有证据 |

| 画面证据与可视化/动效潜力 | 20 | 细分：母题可动性 6 + **景别跨度（大远景建立 + 贴身特写/微距细节）+ 细节密度 7** + **视觉峰值/光时间线/电影感 7**；证据能否被看见/演示/对比，而非口头断言；无大远景或无贴身特写/微距细节 → 本项不得给高分 |

| **记忆符号与回扣** | 10 | `memory_symbol` 是否简单、可重复≥3次、会变化、可截图、能口播；是否有可截图知识装置/金句 + 首尾回扣；看完记得住什么 |

| 口播/无口播适配度 | 10 | 标注的模式与文本是否匹配：有口播句子口语短句≤18–25字、一意一句、术语有翻译；无口播一镜一信息、字幕强视觉化、音乐/音效承担节奏；不能画面逐字配图 |

| 本机落地与成本 | 10 | 本机素材/技能可复用度、渲染耗时、付费调用、版权风险 |



**传播力 / 留存评分（100 分制，独立于制作分，必做）**



| 维度 | 满分 | 看什么 |

|---|---:|---|

| 受众清晰与场景匹配 | 20 | 明确给谁看（身份/痛点/知识层级）、在什么场景刷到（通勤/睡前/学习/搜索）；开头是否一眼对位 |

| 钩子与留存曲线 | 30 | 0–3s 停住理由、3–8s 建立承诺/悬念、8.6s 点题、每 10–15s 新钩子/证据/转折或奖励、结尾回扣/CTA；有无明确疲软段 |

| 情绪唤起与可转述性 | 25 | 冲突/好奇/惊讶/共鸣/轻争议的强度；能否被一句话复述并转给朋友 |

| 互动 / 收藏动机 | 25 | 是否值得截图保存（清单/模型/公式/流程图/记忆符号），是否有评论/收藏/转发的具体理由 |



- **每个方案逐维度打分并给总分**：六维制作分（100）与传播力留存分（100）都展示；**爆款综合分 = 制作六维总分 × 70% + 传播力留存评分 × 30%**，按综合分排序**仅供导演参考，不是投票或自动裁决**；

- **导演综合判断后给「导演推荐」**：通常推荐最高分，但若导演基于故事感/画面感/电影感/爆款潜力判断另一套更优，可推荐非最高分，必须明确写出推荐理由、取舍与风险；若最高分未被推荐也要说明为什么；

- 所有方案列出评分表（方案 × 六维制作分/各维度分 + 总分 + 传播力留存分 + 爆款综合分 + 口播适配 + 推荐标记）；

- **默认否决项（不是自动裁决）**：叙事弧线缺关键拍 / 无主角欲望阻力代价 / 叙事弧线力 <18（满分30）/ 制作总分 <60 / 传播力留存 <60 / **无大远景建立镜头、无贴身特写/微距细节、无光线时间线、关键镜头细节<3项**；默认不列为导演推荐。**未完成全量 340 仓检索/未提交 `reference_scan_stage0.json`/参考资产不足 3 项 → 方案不合格（全量检索与参考是强制过程，不可跳过）**。若导演基于整体创作目标仍认为值得做，必须写明破格理由/取舍/风险并经用户确认；**事实、许可/付费、安全红线不可破格**。

- **评分理由必须引用文案证据**（具体到原句/段落、叙事拍、受众假设，例如“原文第 2 句的设问天然适合 3 秒钩子”；不能只写“故事感强/容易火”）。



### 0.4 方案选项与「换一批」



- 用交互选项弹给用户选（一次一题）。候选项只写**纯方案名**（可带「推荐」标记与简短理由）；**任何候选项前不加「换一批」前缀**。选项列表末尾并列两个独立选项：**`换一批`** 与 **`自定义`**。

- 用户选 **`换一批`**（对当前方案都不满意）时：**再次根据文案内容，遍历本机素材和能力 + Vibe知识大赏视频创作开源项目参考清单，按相同要求（2–3 套、字段齐全、同样六维制作分+传播力留存评分、标明口播适配、给出推荐）给出下一批方案选项**；**排除此前已出现过的方案**（记录在 `00_brief/options_seen.json` 的 `rewrite_scheme` 下）；`换一批` 可反复使用，**直到用户选定满意方案**。未出现过的候选不足时如实说明并给自定义/扩充方向选项。

- 用户选 **`自定义`**：按用户意见形成自定义方案（同样补齐六维制作分、传播力留存评分、叙事弧线/故事母题、**大远景/贴身特写/光时间/细节密度**、口播适配与评分理由；评分排序仅供参考；**导演综合判断后给「导演推荐」，可推荐非最高分，需说明理由/取舍/风险**；若自定义方案得分低于已有方案或叙事弧线不完整，要如实说明分数、风险与差距）。

- 选定结果写入 `01_rewrite/schemes.json`（含各批方案、故事母题、叙事弧线、评分、口播适配、用户选择）。



### 0.5 结束条件



用户选定一套方案（或自定义方案）→ 进入阶段 1。



---



## 四、阶段 1 · 故事化爆款改写成稿（用户确认后才进入视频需求确认）



按选定方案把原文案改写成**能被拍成视频、能被记住的故事**，产出三件套：**`01_rewrite/narrative_arc.md`**（故事骨架）+ **`01_rewrite/retention_curve.md`**（观众留存曲线）+ **`01_rewrite/rewrite.md`**（逐句定稿）。三者必须一致，不得各写各的。



### 1.1 先写 `narrative_arc.md`（把文章变成可传播的故事）



必须包含：



| 字段 | 要求 |

|---|---|

| `story_premise` | 故事公式：大家普遍以为 A，但真实情况是 B；因为 C，所以 D；如果你正在做 E，必须记住 F。 |

| 主角/对象与处境 | 观众能代入的“谁”：观众自己 / 一个 Agent / 一个决策者 / 一个实验对象 / 一颗数据粒子；写清它想要什么（欲望）、什么阻止它（阻力）、失败/不懂的代价（stakes） |

| **七拍叙事弧线** | ① 钩子 Hook（0–3s：冲突/损失/反常识/身份代入）→ ② 常态/代入（3–8s：“大家以为 A”+ 观众处境）→ ③ 冲突/打破（8.6s 点题：“但真相是 B”+ 核心悬念）→ ④ 升级/代价（为什么必须搞懂/风险/阻力/open loop）→ ⑤ 机制与画面证据（“因为 C，所以 D”+ 案例/对比/数据/实验/流程）→ ⑥ 顿悟/记忆句（一句可复述结论 + 情感峰值）→ ⑦ 回扣/行动（回扣开头 + 观众可执行动作/评论收藏转发动机） |

| 张力/情绪曲线 | 七拍各标情绪强度 1–5、张力类型（疑问/紧张/惊讶/共鸣/顿悟/释放）；必须有上升、转折、峰值与回扣；不能全程一个强度 |

| 冲突 / 画面证据 / 情绪转折 / 记忆符号 | 四项逐条填：冲突（旧认知 vs 新现实/风险/代价）、证据（能被看见的证明：对比、案例、数据、实验、流程）、情绪转折（由什么转成什么）、记忆符号（见下） |

| **`memory_symbol` 记忆符号** | 1 个核心视觉+语言符号；每项写清：名称、初始形态、形变过程、回报/终态、出现镜头（**开头/中段/结尾至少 3 次**）、对应可口播金句、截图定格帧/画面、5 条验收（简单/可重复/有变化/可截图/能口播）。例：透明围栏里的 Agent→危险文件撞击边界→围栏收缩成盾牌；结尾金句“安全不是不让它动，而是让它动不了不该动的东西。” |

| 伏笔与回收 | `open_loops[]`（在哪个叙事拍/镜头埋下）→ `payoffs[]`（在哪个拍/镜头回收）；每个伏笔有回收，不允许悬空 |

| 证据链 | 每条断言/数字对应画面证据：`claim → evidence_type（对比/数据/案例/实验/流程）→ 对应镜头/视觉装置 → 事实来源（见 facts.md）` |

| 记忆句与行动 | `memorable_line`（可复述金句）+ `action`（具体可做的检查/步骤/评论回复点）；结尾须回扣开头问题或符号 |

| 模式纪律 | 按口播模式写清叙事载体分工（见 1.3）；可选：一句可参与的情绪/评论问题 |



### 1.2 再写 `retention_curve.md`（把弧线落到时间和镜头）



- 逐段写：时间/句段 → 观众此刻问题/情绪 → 答案/奖励 → 新钩子/下一段期待 → 对应改写句/镜头。

- 覆盖：0–3s 停住理由、3–8s 承诺/悬念、8.6s 点题、**每 10–15s 至少 1 个新悬念/证据/转折或奖励**（不得有 >20s 的疲软无问题段）、结尾回扣或 CTA。

- 每个 hook/奖励都要在分镜有落点；写清目标受众与观看场景。



### 1.3 口播 / 无口播双模式纪律（改写与分镜共同遵守）



| 维度 | 有口播 | 无口播（纯字幕·音乐驱动） |

|---|---|---|

| 叙事主载体 | 人声的语气、重音、停顿、节奏 | 画面、字幕、背景音乐、音效、剪辑节奏 |

| 文案要求 | 口语化、短句；**每句尽量 18–25 个汉字以内，一句只讲一个意思**；术语后立刻通俗解释；关键数字/结论有铺垫 | 标题化/关键词化/强视觉化；信息密度更低；**一镜只讲一个信息点**；每句改写稿仍 100% 上屏、每句可读≥2.2s |

| 节奏 | 随口播断句，每 10–15s 有新悬念/证据/转折；关键句前后留 **0.3–0.8s 呼吸停顿**（写进配音/时间线） | 跟背景音乐重拍和视觉/镜头变化；不靠嘴说，靠画面证据与声音推情绪 |

| 字幕作用 | 只辅助关键词/关键数字/结论，不逐字复制全部台词；每屏≤2行、安全区、对比≥4.5:1 | 承担主要叙事功能；用主/副字幕层级、关键词高亮、数字/图形化知识装置呈现，不把整段长文堆满屏 |

| 音乐/音效 | 托住情绪、不能压过人声；SFX 在关键动作/静默/转折点；人声约 -16 LUFS，BGM 自动闪避到 -24 LUFS 以下 | 音乐承担节奏/情绪/转场；SFX 承担拟声/卡点/呼吸/空间；留白与静默是节奏 |

| 最容易翻车 | 念稿、PPT 字幕、画面与内容脱节、每句逐字配图 | 纯图片轮播、文字堆砌、没有动作、没有空间纵深、没有声音设计 |

| 共同底线 | **不让画面承担文章全部文字；不让配音机械朗读文章；画面负责“证明+情绪”，字幕只负责关键语义；口播与画面不逐字一一对应**（画面演证据/情绪，配音说逻辑） | 同左 |



**改写稿的口播模式锁定**：`rewrite.md` 记录本次落定的口播模式（`有口播` 或 `无口播`），与选定方案「口播适配」及 `narrative_arc` 模式一致。**回退规则**：若阶段 2「口播音色」选出的模式与已确认改写稿相反（无口播稿→要配音 / 有口播稿→不要配音），不得直接继续：先回阶段 1 按新模式重写 `rewrite.md`（有口播：分「口播稿/屏幕文案」两列；无口播：全部改写句子可上屏并重算最短可行时长）并重新确认，再回阶段 2 重确认受影响项（时长/口播音色/背景音乐等）。



### 1.4 输出 `rewrite.md`（逐句定稿）



1. **原意保留表**：原句 → 保留 / 改写为 / 位置（用户要求不删句时逐句可追溯；`coverage.json` 登记）。**无口播模式每句改写稿必须上屏**；有口播可分「口播稿 / 屏幕文案」两列。

2. **开场钩子 A/B**：2 个不同类型（反常识/悬念/损失/身份代入），标 A（推荐）/B（对照）；A/B 都能拍出前 5 镜，供阶段 6 对照；写清与 `memory_symbol` 的关系。

3. **结构重排**：按 `narrative_arc.md` 七拍写成逐段文案；标每段估算时长、情绪强度、视觉证据、记忆符号状态；正式时长在阶段 2 定，分镜阶段按确认时长重排时间码。

4. **句子重写**：长句拆短、书面改口语；数字保留精确值并补口径/出处；术语后立刻翻译；避免“今天讲一下 XX”的无冲突开头；按口播/无口播纪律控制句长与信息密度。

5. **口播/无口播适配落实**：按 1.3 执行；有口播的停顿/重音/短句；无口播的字幕层级、一镜一信息、画面证据、音乐/音效驱动；**画面不一字一句直译文案**，而是用证据/动作/空间/符号演进证明观点。

6. **改写说明**：逐条写“为什么这么改（依据哪条规则/如何服务叙事弧线/时段情绪/口播模式）”。

7. **收尾落点**：回扣开头 + 一句可复述 `memorable_line` + 一个具体行动/CTA + 封面/标题候选（标题以「Vibe知识大赏」开头）。

8. **待核查清单**：所有数字/年份/人名/结论 → 阶段 3 写入 `facts.md`。

9. **口播模式锁定**：与选定方案及 `narrative_arc` 一致。

10. **节奏提示**：每段/每句标 `[起势/推进/加速/爆点/留白/收束]` 与对应叙事拍（`hook/conflict/turn/evidence/payoff/action`）。

11. **目标受众与留存曲线**：`retention_curve.md`（见 1.2），开头写清目标受众与观看场景。

12. **记忆点 `memory_points[]`**：至少 2 类不同类型：① 反常识金句（`memorable_line`）；② 可截图保存的知识装置（清单/模型/公式/流程图）；③ 贯穿视觉母题/记忆符号；④ 首尾回扣。**必须包含 ① 或 ② 至少一个**，并引用 `memory_symbol` ID；供分镜 `memory_point_refs` 引用。

13. **记忆符号引用**：`rewrite.md` 注明 `memory_symbol` 名称/形变/出现位置，确保后续分镜与封面沿用同符号。



### 1.5 交付与确认（关口 1）



**改写稿必须交用户过目确认**（关口 1）：

- **交稿必须报落盘路径**：在同一条消息里给出 `rewrite.md` 的**绝对落盘路径 + 可点击 Markdown 链接**（如 `[rewrite.md](<D:\...\project-<slug>\01_rewrite\rewrite.md>)`），并附 `narrative_arc.md`、`retention_curve.md` 的绝对可点击链接与要点摘要（故事母题/七拍弧线/记忆符号/钩子 A/B/估算时长/口播模式/待核查清单）。**未提供路径视为尚未交稿，不得要求确认或进入下一步。**

- 用户确认 → 进入阶段 2 视频需求确认。

- 用户不满意 → 按反馈改 `narrative_arc.md` / `rewrite.md` / `retention_curve.md` 再确认，或回阶段 0 方案选项（可 `换一批`）重新选方案。



---



## 五、阶段 2 · 视频需求确认（9 项，逐项弹选）



**前提**：`narrative_arc.md`、`retention_curve.md` 与 `rewrite.md` 已由用户确认。**收到文案先做阶段 0–1；只有改写稿确认后，才开始这 9 项。**



> **为什么是 9 项**：用户决定**故事怎么被听到、看到、交付**的 9 个关键变量（其中音效包明确由用户选，声音质感/风格不被默认决定）；其余导演语法（剪辑节奏、动效、镜头语法、运镜、转场）由阶段 3 的故事导演组按叙事弧线/风格/音乐/音效方案自动决策并写入 `director_plan.json`，不再用技术选择题消耗用户。所有自动决策仍受硬门槛约束，可在样片/成片提意见返修。



### 5.1 交互方式（强制）



- 一题一题弹交互选项，**不是一次贴一张确认单**；有交互控件（选项卡片/`ask_user_question` 式单选）就用控件；纯文字环境逐题发问，列出候选项等回复再问下一题。

- 每题必须带：**2–3 个按爆款改写文案内容 + 已确认 story（narrative_arc/retention_curve）+ 已确认改写稿 + 前面确认项已选结果、遍历本机素材与能力 + Vibe知识大赏视频创作开源项目参考清单匹配的候选**；每候选标注：**来源（本机哪套预设/哪个文件，或开源清单哪个项目）、匹配理由、是否本机就绪、预估成本/耗时、许可与付费状态（本机就绪 / CC0 / 需安装 / 需付费 / 未声明许可）**，并**逐项打分**（维度分 + 总分 + 评分理由）。按总分排序，**第 1 名标「推荐」**；**弹题说明里明确告诉用户「最推荐的是哪个选项」及理由**，并给出选项评分表。付费或未声明许可候选必须显式标注，执行/下载前另行取得同意（见「付费与许可红线」）。

- **候选项只写纯候选名**，前不加任何「换一批」前缀；选项列表末尾固定并列两个独立选项：**`换一批`** 与 **`自定义`**。示例：`A（推荐） | B | C | 换一批 | 自定义`。**9 项全部如此，无一例外。**

- **`换一批` 语义**：对当前给出的选项都不满意时选它。我会**同样根据文案内容 + 已确认故事/改写稿 + 前面确认项已选结果，再次遍历本机素材与Vibe知识大赏视频创作开源项目参考清单重新打分**；**排除本题此前已出现过的所有候选**（首轮 + 历次换一批，记在 `00_brief/options_seen.json`），从**未出现过**的候选里给出最匹配的 2–3 个 + 其中推荐项（这批里匹配分最高者，附匹配理由）；不随机抽、不重复已展示候选。未出现过候选不足 3 个：有几个给几个并说明接近池尾；一个都没有：如实告知候选池已穷尽，并给 `自定义` 或扩充来源/放宽条件的选项。`换一批` 不消耗确认、不改已确认项。

- 每题用户选定后先复述一句再弹下一题；没拿到当前题明确选择不得跳下一题、不得开始创作。

- **低摩擦但逐项**：每题推荐项置顶高亮，提供单步操作「采用推荐并下一题」；仍逐题展示、不跳题；其他候选注明与推荐不同的影响；`brief.md` 末尾自动列「与推荐不同的项 + 影响」。



### 5.2 视频需求选项评分标准（100 分制，所有 9 项统一口径）



| 维度 | 满分 | 看什么 |

|---|---|---|

| 爆款改写文案内容契合度 | 30 | 与已确认改写稿的主题、信息点、语气、观众对象、**叙事弧线/故事母题/关键证据/记忆符号**是否对得上；能否承载改写稿的句子与叙事拍 |

| 与改写稿口播/无口播模式一致度 | 20 | 与已确认的「有口播 / 无口播」适配（有口播：句子口语短、音色/配乐不抢叙事；无口播：字幕可读、音乐/音效/AI 素材能承担节奏与情绪） |

| 与前序已选项协同度 | 20 | 与已选的时长、视觉风格、画幅、画质、帧率、背景音乐、口播音色等是否互相搭配、风格统一、服务故事线与电影感 |

| 本机素材与能力就绪度 | 15 | 本机已有预设/文件/模型/技能可直接复用程度（如 Frank-V1 已就绪、内置 19 cue、registry 块） |

| 成片效果 / 成本耗时 | 15 | 对爆款效果（抓取力、叙事张力、电影视觉感、记忆点、传播/留存）的贡献，相对渲染/算力/授权成本 |



- 每个候选逐维度打分（0–满分）+ **总分（100 制）** + 一句评分理由；按总分从高到低展示。

- **第 1 名标「推荐」；弹题时明确说「最推荐的是哪个选项」及推荐理由**。

- 评分仅用于候选排序与向用户说明理由；用户仍可任选、选 `换一批` 或 `自定义`，不替用户决定。

- `换一批` 给出的下一批选项**同样必须完成本评分（五维分 + 总分 + 理由），重新标出这批的第 1 名与「最推荐」结论**。



### 5.3 9 项确认项（固定顺序）



| # | 确认项 | 候选项与推荐（按文案匹配） | 说明 |

|---|---|---|---|

| 1 | **视频时长** | **弹题前先按已确认改写稿算最短可行时长**：无口播 = 句数 × 每句最低停留 2.2s + 开场/收尾安全余量；有口播 = 口播稿按试配/实测语速估算 + 屏幕停留。默认 **60–180s**；只在 ≥ 下限的候选里给 2–3 个（如 90s / 120s（推荐）/ 150s），同时给 **建议镜头数 / 平均镜长 / 视觉峰值间隔**；低于下限的时长须标「冲突，不可直接选」；末尾带 `换一批` / `自定义` | 可自定义任意秒数；**低于下限时**必须说明会违反的硬门槛（100% 上屏 / 每句停留 ≥2.2s），并要求用户明确授权删减/合并句子 → 回阶段 1 改 `rewrite.md` 重新确认后，才能锁定该时长；默认区间外先说明对节奏与工作量的影响；最终时长写入 `brief.md` 并回灌分镜时间码与导演节奏 |

| 2 | **视觉风格** | 本机 13 套 Frame 预设（Biennale Yellow、BlockFrame、Blue Professional、Bold Poster、Broadside、Capsule、Cartesian、Cobalt Grid、Code editorial、Coral、Creative Mode、Daisy Days、Editorial Forest）+ OpenMontage gallery 5 套（瑞士网格、Saul Bass、Neville Brody、Game Boy Color、HeyGen AI Video）+ 色板 9 套（dark-premium、neon-electric、jewel-rich、pastel-soft、warm-editorial、bold-energetic、clean-corporate、monochrome、nature-earth）+ Vibe skill 44/47 套；每套候选同时标 **电影视觉风格描述**：**运动人格**（锐利几何 / 机械 HUD / 胶片颗粒 / 手绘有机 / 3D 电影感 / 社论杂志）+ **空间深度**（默认推荐 **2.5D 分层视差**；可选 3D/混合；扁平仅作刻意平面设计并须加遮挡/阴影/尺度层次）+ **镜头/光影质感**（如电影宽银幕、长焦压缩、浅景深、体积光、侧逆光、胶片颗粒、低调高反差）；给 2–3 个 + 推荐 | 可自定义风格描述/参考片/色板/字体；锁定写入 `visual_style.md`：`motion_personality`、`spatial_depth`、`lighting`、`lens_language`、`texture`、`color_grade`；**视觉风格不等于配色**，要能支撑强立体感+电影视觉感 |

| 3 | **画幅** | 16:9 / 9:16 / 1:1 / 4:3 / 3:4；**每候选带构图策略**（16:9 横向镜头/分屏/左右调度；9:16 纵向堆叠/竖向推进/安全区）；推荐 16:9 主片 + 9:16 衍生 | 可自定义像素/比例；主片与竖屏分别给安全区和重排方案，不粗暴裁剪；竖屏单独排版 |

| 4 | **画质** | 1080p 标准 / 1080p 高码率（推荐）/ 4K；**运动镜头默认高码率、防色带/运动糊**；高光/暗部层次与颗粒质感按风格锁 | 可自定义分辨率/码率/编码（H.264/H.265/ProRes）；4K 先说明成本；QA 可加 VMAF/抽帧 |

| 5 | **帧率** | **按运动强度推荐**：大量运镜/粒子/3D/快速推拉 → **60fps**；文字为主/极简/静态 → 30fps；24fps 仅刻意电影感；给 2–3 个 + 推荐 | 可自定义任意帧率；60fps 渲染耗时翻倍先说明；插帧只用于实拍/AI 素材（RIFE/FILM），代码片优先原生 60fps 渲染 |

| 6 | **背景音乐** | 本机 HeyGen 曲库检索（mood 关键词）→ 无凭证回落 CC0/用户指定；本地 Lyria→MusicGen；ACE-Step 1.5、YuE2；CC0 曲库（duru-ai-cc0-bgm、SoundSafari/CC0-1.0-Music、soundza/soundkit 25 条垫乐）；用户曲目；**候选标注 BPM + 能量曲线/段落（intro/build/drop/break/outro）与节奏起伏**；优先有明确起伏/drop 的曲；给 2–3 个 + 推荐 | 可自定义曲目/链接、曲风/BPM/情绪/乐器、生成模型；须说明版权与平台限制。**选定后立即对该曲做节拍分析（BPM、`time_signature`、每拍时间 `beats[]`、每个重拍时间表 `downbeats[]`（逐条 `bar_index/time_sec/timecode`）、onset、能量峰/`sections[]`）→ 生成 `05_audio/doc/beatgrid.json` + `downbeats.md`；作为分镜、样片与全片唯一节拍基准；画面每变一次都落重拍（误差≤1帧，见「12) 卡点」）；换背景音乐必须重算重排。用户提供音乐：剪裁/补足到确认时长并在剪裁处淡出（详见「5) 配乐」）**；纯 loop 只适合明确选择的沉浸/极简路线 |

| 7 | **口播音色**（含是否口播） | 选项覆盖「不要口播 + 音色」：**不要口播（纯字幕；无口播稿时推荐）**／要口播·Frank-V1（本机 IndexTTS 2.5 已就绪，8s 参考音）／要口播·开源音色（Kokoro-82M、CosyVoice、F5-TTS、Fish-Speech、GPT-SoVITS、ChatTTS、VibeVoice、WhisperSpeech 等，需安装）／仅关键段落口播；**首选推荐必须与已确认 `rewrite.md` / `narrative_arc.md` 的口播模式一致**，按改写方案的「口播适配」给 2–3 个候选 + 推荐；若选要口播，再选 **表演风格（冷静讲解 / 高能 / 故事叙述）+ 语速 / 情绪 / 停顿感** | 可自定义音色：上传参考录音克隆、提供音色模型/ID、语速/情绪/旁白比例；要口播须与配音稿/音色一并确认。**若选与已确认改写稿相反的模式（无口播稿→要口播 / 有口播稿→不要口播），不得直接继续：先回阶段 1 重写对应模式 `rewrite.md` 并重新确认，再回阶段 2 重确认时长/口播音色/背景音乐等受影响项**；无口播路线用字幕层级+音乐/音效+画面证据承担叙事，不强迫加旁白 |

| 8 | **音效** | **候选必须包含「不要音效」**：**不要音效（无任何 SFX；保留已选背景音乐；有口播则保留口播）**／**电影冲击包**（riser/whoosh/hit/低频 sub-drop）／**克制 UI 包**（click/pop/tick/轻 whoosh/数字跳）／**拟真环境包**（foley/ambient/air/机械/玻璃）；本机 `hyperframes-media` 内置 19 cue + Tone.js 代码合成；CC0 音效库（wyzowl/sfx-kit、soundza/soundkit 等）；开源生成/处理（earshot、stable-audio-tools、AudioLDM、Tango 等，需安装评估）；每候选标注：**SFX 层/用途**（主转场 whoosh/riser、视觉峰值 hit/impact、关键动作 foley、留白 ambient/air）、时长/响度/循环点/来源/许可与付费状态；按文案风格/叙事弧线给 2–3 个 + 推荐（例：反常识快节奏→电影冲击+克制 UI 混搭；手绘/白板→拟真环境+轻 UI；沉浸极简→拟真环境+留白底噪） | 可自定义音效包/参考音/关键词/禁用音色、指定 CC0 文件或上传自制；**选定后写入 `brief.md` 音效方案**；阶段3 `director_plan.sound_design` 按此把 SFX 精确铺到转场/视觉峰值/关键动作/留白重拍/口播停顿，每拍≤1–2 个主 SFX，禁止默认堆音效；音频规格/许可记录同「5) 背景音乐」；下载/安装/付费/未声明许可前另行确认。**若用户选「不要音效」**：brief 记 `音效=不要音效（SFX none）`；阶段3 `sound_design.enabled=false / sfx_events=[] / sfx_layer=[]`，不编排 whoosh/riser/hit/foley/air；阶段5 不生成 `sfx.wav`，混音 `bgm.wav +（有口播则 vo.wav）`；阶段9 不检查 SFX 命中率/主转场 whoosh；由 BGM 重拍、口播停顿与画面运动/剪辑承担转场和视觉峰值 |

| 9 | **交付物** | 全套交付（推荐：主片 + 竖屏衍生 + 封面 + 标题与发布文案 + QA 报告 + 工程源码）／投稿最小包（主片+竖屏衍生+封面+标题与发布文案）／主片+源码 等；**可选追加**：15 秒高能切片版、动态封面/预告 GIF、animatic 动态预览、`video_feel_report`；给 2–3 个带评分的候选 + 推荐 | 可自定义增删（多平台封面、SRT 字幕、GIF、片段切片等）；可选交付物与主片共用样式锁、同画幅/画质匹配；**封面为必含项**：每版成片 2–3 张同风格候选，含 **A/B 双主推各 1 张 + 至少 1 张备选**；主片/竖屏分别匹配；详见「13) 封面」和「15) 发布」 |



**注意**：**音效已恢复为用户确认项（第 8 项），候选项必须包含「不要音效」**；原 14 项里的**剪辑节奏、动效、镜头语法、运镜、转场**（5 项）不再列为用户确认项，由阶段 3 **故事导演组**基于叙事弧线、时长、视觉风格、背景音乐/音效方案与口播模式自动决策并写入 `02_story/director_plan.json`（节奏参考 `rhythm_plan.json`；`sound_design` 在用户已选音效包内编排具体 SFX 层次与触发点）；用户通过样片/成片意见调整；它们仍受全部硬门槛约束。原 16 项里的「组件」「素材」「是否允许 AI 生视频」同样不列入 9 项确认——组件/素材由阶段 4 全量选型自动匹配；默认不调用付费 AI 生视频；若方案依赖 AI 补充镜头，已在阶段 0 方案「依赖与成本」写明并另行确认。



### 5.4 9 项确认完成后



- 把 9 项选择结果汇总成一行 `brief.md` 摘要回给用户；用户回「确认」后立即写入 `00_brief/run_state.json` 并**自动连续执行阶段3完整产物，到关口3发回执并请用户确认**；中途不得退出任务（v2.2.1）。

- 后续所有阶段以此 `brief.md`、已确认 `narrative_arc.md` / `rewrite.md` 与 `retention_curve.md` 为准。

- **时长冲突未解决不得锁定**：时长低于改写稿承载下限且用户未授权删减/合并（或未回阶段 1 改稿确认）时，不能进入阶段 3；先把授权与改写稿变更补齐。

- 后续若在阶段 7 改选与已确认改写稿相反的口播模式（口播音色：不要去配音↔要配音），同样必须先回阶段 1 重写并确认 `rewrite.md`，再继续。

- `brief.md` 自动列出「与推荐不同的项 + 影响」；样片前阶段 3 会生成 `director_plan.json` 并把自动决策结果摘要写入 brief 附录（不需要用户逐项选择）。



---



## 六、阶段 3 · 事实核查 + 故事导演设计 + 分镜



- **规格以阶段 2 的 9 项确认结果（视频时长、视觉风格、画幅、画质、帧率、背景音乐、口播音色、音效、交付物）+ 已确认 `narrative_arc.md`/`rewrite.md`/`retention_curve.md` 为准**；推荐规格 1920×1080、H.264 yuv420p、AAC 48kHz；帧率按已选策略；时长默认 60–180s，超出须明确指定；竖屏 1080×1920 独立排版衍生。

- **卡点前置（根据所选背景音乐）**：阶段 2 背景音乐确认后，立即对所选 BGM 做节拍分析（librosa / madmom / aubio / beat_this 初测 + 波形/听感复核）：**BPM（每分钟拍数）、`time_signature`、每拍时间 `beats[]`、每个重拍时间表 `downbeats[]`、onset、能量峰** → 写 `05_audio/doc/beatgrid.json` 与可读 `05_audio/doc/downbeats.md`；`downbeats[]` 必须逐条列出每个重拍的 `bar_index / time_sec / timecode`（从 00:00:00.000 起），**重拍 = 每小节第一拍（强拍）**。**画面每变一次都落在重拍上：切镜第一帧、转场主变化中点、主视觉对象/版式/构图的入场·出场·变形·切换起点、关键数据/标题/图形揭示起点，必须等于某个 `downbeats[k].time_sec`，误差 ≤1 帧；`downbeat_hit_ratio = 100%`（样片与全片同标准）**；禁止落普通拍/弱拍/空拍。连续补间/缓动/持续运动层不算新的离散变化，但不得在非重拍启动新的可见变化；同一重拍可承载多个同时变化。**之后前 5 镜样片与全片都只认这一份 beatgrid**；配乐为用户自带 → 先按确认时长剪裁+剪裁处淡出，再对实际音频分析；换配乐 → 重算 beatgrid → 重排所有变化点/剪点/转场/SFX → 重出样片。



- **事实核查（字段化）**：`facts.md` 每个数字/年份/人名/结论逐条记录：**断言原文 → 来源 URL/资料名 → 检索日期 → 原文摘录 → 核定状态（已核实 / 流行说法 / 待核实）**；无法核实的改定性或删去，不编造出处与链接；来源无法访问时标注「仅二手/未验证」。

- **一句话核心**：`narrative_arc.md` 的一句话故事/命题（thesis）与可复述金句（memorable_line）必须一致；故事不是“内容摘要”。

- **视觉圣经（`visual_style.md`）**：锁定阶段 2 选定的「视觉风格」：色板 3–5 主色 + 1 强调色、显示字体 + 正文字体（中文必须本地文件）、1 个贯穿母题 + 2 个辅助形状、材质/颗粒/网格/构图规则；**新增 `motion_personality`（运动人格）、`spatial_depth`（默认 2.5D 分层视差；可 3D/混合）、`lighting`（主光/轮廓光/体积光/光比/光温变化）、`lens_language`（广角/标准/长焦/微距/景深）、`texture`（颗粒/暗角/运动模糊/散射）、`color_grade`**。风格 ≠ 仅配色；**默认必须营造空间层次、光影质感与电影视觉感**。



### 6.1 故事导演组自动决策（原 14 项确认中被拿掉的 5 项不再问用户；音效包仍由用户确认）



阶段 3 生成 **`02_story/director_plan.json`**，由“故事导演组”（叙事/镜头/美术/声音）把 `narrative_arc.md` + `brief.md`（9 项，含音效方案）+ `visual_style.md` + `beatgrid` 自动翻译成可执行的视听语法。**不再要求用户逐项选择剪辑节奏/动效/镜头语法/运镜/转场**；**音效包已由用户选定，此处只自动编排具体 SFX 层次/触发/混音**；用户通过样片与成片意见调整。`director_plan.json` 至少含：



| 分组 | 自动决策内容 |

|---|---|

| `narrative` | 七拍弧线在时间轴上的落点：`beats[]`（hook/conflict/escalation/evidence/insight/action…时间+情绪 1–5+叙事目的）、伏笔→回收表、张力曲线、记忆句、主角/欲望/阻力/代价 |

| `memory_symbol` | 记忆符号名称、初始/变形/回报状态、**至少 3 次出现镜头**（开头/中段/结尾）、形变触发、截图帧、可口播金句；贯穿全片 |

| `visual_grammar` | **自动选择的剪辑节奏、动效编排、镜头语法、运镜、转场 + 镜头缝合/连续性设计**（见 6.2/6.2.1 与逐维度细则）：景别/构图序列、镜头运动动机、持续运动层、主转场/匹配转场、hero 镜头位置、visual peaks 对齐 energy_peaks、**相邻镜头 continuity link 策略（主链类型/衔接锚点/运动方向/声音桥）**；优先复用 `look_kit.md`，新增变化 20–30% |

| `cinematic_depth` | **立体感/电影感方案**：`spatial_depth`（默认 2.5D+）、每镜 `depth_layers[]≥3`（前景/主体/背景/氛围等，至少含视差或前景遮挡）、前景遮挡/视差/景深/体积光/光比与镜头质感安排；每 30s 至少 1 个 **hero 镜头**（推近揭示/拉远建场/环绕/低机位仰拍/分层视差/空间变化 + 明显光影或景深）；连续平光/无景深/固定机位 ≤2 镜（收尾定格例外≤1.5s） |

| `sound_design` | **按用户已选音效方案（阶段2第8项）自动编排 SFX 事件**：主转场 whoosh/riser、视觉峰值 hit/impact、动作 foley、环境底噪、留白 air；SFX 与重拍对齐；每拍≤1–2 个主 SFX；口播/无口播混音策略与闪避；换音效包 → 重做本表与阶段5。**若第8项选「不要音效」→ `enabled=false`、`sfx_events=[]`、`sfx_layer=[]`；不编排任何 whoosh/riser/hit/foley/air；转场/峰值由 BGM 重拍、口播停顿/语气与画面节奏承担** |

| `mode_grammar` | 有口播/无口播模式纪律（见 6.3）：口播稿/屏幕字幕分工、停顿/呼吸点、字幕层级规则、无口播时音乐/音效/镜头驱动安排 |

| `refs` | `rhythm_plan.json`、`storyboard.json`、`continuity_matrix.json` 版本/哈希；`look_kit.md` 版本；变更重跑阶段 4 的记录 |



- **节奏计划（`02_story/rhythm_plan.json`）**：导演组自动产出 `acts[]`、`shot_length_targets`（平均/范围/最长）、`energy_curve[]`、`visual_peaks[]`（目标每 8–12s 一个，间隔≤14s；优先对齐 BGM `energy_peaks` 重拍）、`transition_plan[]`（主转场时刻）、**`change_budget[]`（按每个重拍分配：cut / transition / hero / quiet / ambient-only）与 `quiet_downbeats[]`：每 20–30s 至少 1 个 quiet 重拍**（不新增离散变化，只允许持续层运动；保持呼吸感）；其余重拍不强行塞满；前 5 镜规划尽量合计 ≥8.6s，让样片覆盖完整钩子链。**不再由用户选“剪辑节奏”**。

- **镜头语法/动效/运镜/转场（自动，不再由用户选）**：按 `director_plan.visual_grammar` 生成；每镜至少 2 个运动层；默认多相推拉+微漂移+2.5D 视差；转场采用硬切卡拍+匹配转场+主转场，主转场每 20–30s≥1、同类型连续≤2、每个主转场配 whoosh/riser（若第8项选「不要音效」，改用 BGM 重拍/口播停顿/剪辑强调，不要求 SFX）；**禁止全片固定机位/同景别/同构图**——满足下方硬校验。



### 6.2 分镜表（shot-first）与镜头语言六问



**`storyboard.json` 字段**：`shot_id, scene_id, act, start, duration, copy_lines, beat_index, downbeat_index, change_events, shot_size, composition, subject_action, bg_motion, depth_layers, lighting, light_time, detail_notes, lens, camera_move, focus, gaze_target, text_role, narrative_purpose, narrative_link_to_next, retention_task, **dramatization_ref**, shot_function, state_change, visual_intensity, memory_point_refs, memory_symbol_ref, visual_peak, motif_before, motif_after, visual_metaphor, motion_verbs, motion_plan, motion_layers, transition_in, exit_transition, sfx_layer, sfx, assets, safe_note, rewrite_ref, shot_link`。**其中 `shot_link` 是 v1.4 新增的镜头缝合层（见 6.2.1）**。



每镜必须回答**镜头表六问**（写入字段；不是只写“放什么图”）：

1. **叙事目的 `narrative_purpose`**：这一镜在七拍叙事弧线中承担什么（引起冲突/给证据/制造代价/情绪转折/顿悟/回扣/留白）？删掉会损失什么？

2. **观众先看哪里 `focus` / `gaze_target`**：视觉落点/视线引导（主体/光/高对比/动作方向）。

3. **主体正在做什么 `subject_action`**：可见动作/变化/变形/生长/位移（不能只是“画面显示…”，不能只做静态缩放图片）。

4. **镜头如何运动 `camera_move` + `lens`**：推/拉/横移/跟随/环绕/升降/俯冲/视差；镜头焦段（广角/标准/长焦/微距）；有动机、有加减速。

5. **声音如何强化 `sfx_layer` + `sfx`**：谁发声、何时、落哪个重拍、情绪作用（自动设计，不用户确认）。**若第8项选「不要音效」：`sfx_layer=[]`、`sfx=[]`；声音锚点 `sound_bridge` 可来自 BGM 重拍/口播停顿/静默张力，不编 SFX 事件**。

6. **如何接下一镜 `exit_transition` + `narrative_link_to_next`**：形状/方向/运动/因果/情绪如何延续；禁止无意义碎片切换。



#### 6.2.-1 故事演出层 / `dramatization_plan.json`（v1.6 新增，硬规则；先决定“故事怎么被演出来”，再写分镜）



- **阶段3必须先产出 `02_story/dramatization_plan.json`，再写 `storyboard.json`**；校验脚本 `scripts/check_dramatization.py`（示例 `templates/dramatization_plan.example.json`）。不允许直接拿改写稿逐句配图/写标题卡。

- 必填顶层：`story_premise`、`protagonist`、`stakes`、`rule="show_dont_tell"`、`beats[]`、`scenes[]`。

- 每 `beat` 必填：`beat_id, beat_function, story_question, actor, desire, obstacle, visible_action, reaction, consequence, before_state, after_state, proof, on_screen_text_role, shots[], motif_transition, dramatization_type`。

  - `dramatization_type`：`physical_action / object_transformation / character_action / spatial_journey / experiment_demo / data_physicalization / metaphor_metamorphosis / typography_only`；

  - 抽象概念要拟人化/物化为“有目标、有阻力、有后果”的系统；`visible_action` 必须是可见动作/变形/碰撞/生长/拆解/聚合/移动，不能写“展示/说明/介绍/放大/滑入/淡入”；`proof` 必须是画面可见证据，不能只是字幕/旁白；`before_state ≠ after_state`。

- **硬门槛**：dramatized beat ratio（非 `typography_only`）**≥70%**；连续 2 个 `typography_only` 失败；前 3 个 beat 不得全为 `typography_only`；`scenes[]` 是 **3–5 镜小场**（setup→struggle→turn/payoff），每场写 `micro_arc` + `question_answered`，覆盖全部 beats/shots；一镜只能属于一个 beat。

- **故事board 每镜必须 `dramatization_ref = beat_id`**，且与 beat 的 `shots[]` 一致；`shot_function / state_change / subject_action / motion_plan / shot_link` 必须实现该 beat 的可见动作/后果/衔接。

- **“故事被演在画面里”的定义**：关掉声音、不看字幕，也能从画面看出“谁想要什么 → 遇到什么阻力 → 做了什么 → 发生什么反应 → 得到什么后果”；屏幕文字只承担 `on_screen_text_role`（关键词/数字/引语/字幕/标注/CTA），论证由动作、物体、空间事件承担。只换标题/数字/背景色、主体没有可见状态变化的镜头不算演出；`headline_card`/`typography_only` 不能成为主叙事。

- 渲染器必须消费 `dramatization_ref` 与 `visible_story_event`（7.2 `render_trace.json`）；只在 JSON 里写 beat、成片里仍是一页页大字 → 审计 FAIL。



#### 6.2.0 分镜设计强度（v1.4 新增，硬规则；专门解决“每镜单独看都弱、只是说明卡片/配图”）



每个镜头必须是一个**有变化的视觉事件**，不是一条文案+一张配图的插页。除已有字段外，每镜新增并必填：



| 字段 | 要求 |

|---|---|

| `shot_function` | 镜头在局部小段里的功能：`hook`（抓注意）/ `setup`（建场/立题）/ `escalate`（升级/加码）/ `evidence`（给画面证据）/ `turn`（反转/转折）/ `payoff`（释放/顿悟/峰值）/ `breathe`（留白/呼吸）/ `callback`（回扣/落点） |

| `state_change` | 本镜从开始到结束**画面/认知从 X 变成 Y**（如“完整晶体 → 裂成三块”“只有抽象结论 → 看见三层结构”）；必须是可见状态变化；不能写“展示…/说明…/介绍…” |

| `visual_intensity` | 本镜视觉强度 1–5（1 极克制留白、5 视觉峰值/hero 镜头）；用于编排快慢起伏与峰值 |



| `light_time` | 本镜/本段时段、光源、色温、阴影方向/长度变化（例：`06:00 冷蓝晨光 → 07:30 暖金裂光，阴影由长渐短`）；用光的变化讲时间，不得全片静态光晕 |

| `detail_notes[]` | 至少 3 条具体细节：主体材质/结构细节、环境/背景细节、微细节/时间痕迹/光影尘埃；越丰富越好但服务叙事与可读性 |



**电影感画面硬校验**：全片至少 1 个**大远景/远景/全景建立镜头** + 至少 1 个**贴身特写/微距/insert 细节镜头**；`light_time` 至少 2 个不同状态、随时间推进；每镜 `detail_notes` ≥3 条；与阶段0方案的 `大远景 / 贴身特写 / 光线时间线 / 细节密度 / 参考开源资产` 对应，禁止“大字+纯色背景/光晕”。



**分镜设计硬校验（与连续性校验并行）**：

- 每镜 `subject_action` 必须是具体可见动作/变化（位移/变形/生长/拆解/聚合/点亮/撞击/书写…），不能只是“放大/滑入字幕/展示图片”；`state_change` 必须是 `X→Y` 的状态变化，不能为空或缺 `→`。

- **任意连续 3 镜**的 `shot_function` 不得全部相同；`visual_intensity` 不得全部相同（必须至少一次升降）；**禁止连续 3 镜都是 `setup/evidence` 的纯解释段**。

- 每 3 镜小段至少含一次 **升级/转折/峰值/留白** 的功能变化；每 8–12s 的 `payoff`/`turn`（或 `visual_peak=true`）镜头应配视觉峰值。

- 每镜必须是**非文字视觉主角 + 主动作/变化 + 空间层次（depth_layers≥3）**三者同时成立；纯文字卡 ≤25%（高密 ≤35%）；禁止“标题 + 静态配图 + 字幕淡入”作为常态镜头；禁止连续 2 镜仅换字幕/换图片而无动作、空间或符号演进。

- **阅读节奏**：切镜 ≠ 切句；每句可读 ≥2.2s；单镜信息不要过满，一镜一变化/一个证据/一个情绪节点；所有镜头服务七拍故事线，镜头功能序列不得退化成资料目录。

- **与 6.2.1 联动**：设计强度解决“每镜本身有东西发生”，镜头缝合解决“上一镜的变化/形状/方向/声音怎么进入下一镜”；两者都过才不是 PPT。



#### 6.2.1 镜头缝合层 / 连续性设计（v1.4 新增，硬规则；专门解决“分镜之间没联系、像翻页/放 PPT”）



**问题定位**：每镜单独看都成立，但镜头 A 结束 → 镜头 B 开始没有共同元素、方向、位置、运动、光色或声音把观众带过去，于是观感就是“一张图换一张图”。**硬要求：每对相邻镜头都必须有一个明确的“缝合锚点”，后一镜必须接住前一镜抛出的东西，而不是重新开始。**



1. **每镜必填 `shot_link`（outgoing，接下一镜）**：

```json

"shot_link": {

  "to_shot": "S02",

  "primary_link": "shape_match",

  "secondary_links": ["motion_match", "sound_bridge"],

  "carried_anchor": "知识晶体裂开的三块 → 下一镜数据图的三根柱",

  "screen_anchor": "画面中心 → 左三分 / 左三分 → 左三分",

  "motion_direction": "由中心向右下展开（→ ↘）",

  "cut_on_action": false,

  "sound_bridge": "whoosh 尾音 0.2s + 下一镜 beat 1 的 riser 接住",

  "beat_index": 1,

  "link_strength": 4,

  "notes": "选择 shape_match 为主，因主角是同一记忆符号的变形；不是纯硬切"

}

```

   - `to_shot`：必须等于下一镜 `shot_id`；最后一镜填 `null`（`primary_link: "none"`，其余空/0）。

   - `primary_link` 只能取：`action_match`（动作切/动作接）、`shape_match`（形状/轮廓匹配）、`object_match`（同一物体/符号延续）、`motion_match`（运动方向/速度延续）、`gaze_match`（视线/焦点延续）、`camera_match`（镜头运动方向/速度延续）、`color_match`（色彩/光影/明暗延续）、`sound_bridge`（声音 J/L cut、whoosh/riser/静默接续）、`narrative_callback`（伏笔/回扣语义衔接）；最后镜为 `none`。

   - `secondary_links[]`：可叠加 0–3 个；`carried_anchor`（必须写具体“被接住的元素/形状/符号/方向/颜色/声音/问题”，不能写“自然的过渡”）、`screen_anchor`（上镜位置→下镜位置）、`motion_direction`（画面运动方向/速度，用箭头或角度）、`cut_on_action`（是否在动作进行中切镜）、`sound_bridge`（声音桥具体做法，禁止空白）、`beat_index`（切点重拍索引）、`link_strength`（1–5，剪辑师对这对衔接可感知程度的评分）。

2. **每一对相邻镜头必须满足**：

   - **至少 1 个视觉/动作锚点**：`primary_link` 或 `secondary_links` 属于视觉类型 `action_match / shape_match / object_match / motion_match / gaze_match / camera_match / color_match`；**并且至少 1 个声音或叙事锚点**（`sound_bridge` 或 `narrative_callback`）。

   - **carried_anchor 非空、具体、可指认**；`sound_bridge` 非空。

   - **`link_strength ≥3`（每对）；全片平均 ≥4.0**。任何一对 <3 → 重写该衔接或重拍该边，不得以“风格就是硬切”为由跳过。

   - `to_shot` 链完整连到片尾：S01→S02→…→Sn→null，不允许断链/自环。

3. **3 镜链规则（避免机械重复）**：连续 3 个切点不得使用同一种 `primary_link`（同一主链类型连续 ≤2）；全片至少使用 4 种不同 primary_link；每个 `visual_peak` / 情绪峰 / 记忆符号变形点的进入必须用 **视觉/动作主链**（action/shape/object/motion/gaze/camera/color），`link_strength ≥4`。

4. **`02_story/continuity_matrix.json`（必需、与分镜同步）**：按相邻对汇总 `pair_id, from_shot, to_shot, primary_link, secondary_links, carried_anchor, screen_anchor, motion_direction, cut_on_action, sound_bridge, beat_index, link_strength, pass(≥3), review_note`；`check` 报告 `pair_count / pair_pass_ratio（必须100%）/ avg_link_strength（≥4.0） / primary_link_types`；proof 时对每对看“相邻两帧/两镜连看”。矩阵由 `shot_link` 派生；改 `shot_link` 必须同步矩阵并重出样片。

5. **明确禁止的“幻灯片式衔接”**：

   - 相邻两镜没有共同元素/符号/位置/方向/声音桥（“上一镜讲完，下一镜另起一张图”）；

   - 每镜只是“标题 + 一张配图/图表”，没有动作或形状把两镜串起来；

   - 仅靠“字幕句结束”硬切，无视觉/动作锚点；

   - 连续 3 个切点都是同一 `primary_link`（如连切三次 shape_match）或长期靠 `sound_bridge` 掩盖画面无联系；

   - 只在 `narrative_link_to_next` 写一句“引出下一镜”但没有可指认的 `carried_anchor`（不算）。

6. **参考/可借力的开源资产（见参考清单）**：`SAOS-3624/dsh-video-storyboard`（把样片/竞品压成分镜图做连续性质检）、`FireRedTeam/FireRed-OpenStoryline`（Style Skills/可复用叙事资产）、`gre/diaporama`、`jdnichollsc/seam`、`yaojie-shen/AutoTransition`、`gl-transitions`（匹配/遮罩转场 helper）、`Breakthrough/PySceneDetect` / `TransNetV2` / `OmniShotCut`（检测成片真实切点，对照 `continuity_matrix`）；这些是可选工具/参考，采用前按阶段4许可/资格/proof 规则。

7. **样片与审片**：阶段 6 前 5 镜 A/B 必须覆盖前 4 对相邻镜头，`continuity_matrix` 4 对全部 `pass`；阶段 9 静音看一遍成片，每一对相邻镜必须能说出 `primary_link + carried_anchor`，抽帧看边界两帧是否接得住；不达标 → 回阶段 3 重写 `shot_link`/分镜/动作/转场或 `director_plan.visual_grammar`，必要时重跑阶段 4 选资产，再重出样片。**连续性不是“再加一个转场特效”，而是前一镜的形/向/位/光/声/问题在后一镜里继续。**



- **文案→镜头不一比一**：一句可跨多镜（字幕延续/关键词保留），每句可读停留 ≥2.2s；**切镜 ≠ 切句**。每镜至少一个非文字视觉主角，不能只是换一屏字；**画面演证据/情绪，不是把文案逐字画成插图**。

- **镜头语法校验（硬）**：

  - 每镜 `shot_size`（大远景/全景/中景/近景/特写/微距/图形抽象）、`composition`（中心/三分/对角线/网格/层叠/环绕等）、`subject_action`、`bg_motion`、`depth_layers`、`lighting`、`lens`、`focus`、`gaze_target`、`narrative_purpose`、`narrative_link_to_next`、**`shot_function`、`state_change`、`visual_intensity`**、`text_role`、`visual_peak`、`motion_layers`、**`shot_link`** 必填；**任意连续3镜 `shot_function` 不得全同、`visual_intensity` 不得全同；连续3镜全为 setup/evidence 纯解释段失败；`state_change` 必须写出 `X→Y` 可见变化；**

  - **连续 3 镜同景别或同构图 → 校验失败**；全片至少 3 种景别/构图；**连续固定机位/静态镜头 ≤1 镜**；**纯文字卡（无任何非文字主视觉）占成片时长 ≤25%**（高密度题材 ≤35% 必须写明），连续纯文字卡 ≤2 镜；

  - **立体/电影感**：每镜 `depth_layers` ≥3（前景/主体/背景/氛围中至少 3 层；扁平风格也必须通过遮挡/阴影/尺度/图形层实现层次）且至少 1 项深度线索（前景遮挡/视差/景深/体积光/分层雾/尺度对比）；每 30s 至少 1 个 hero 镜头；**连续平光、无景深、无运动层 ≤2 镜**；连续固定机位仅作强调/留白≤1 镜；

  - **记忆符号**：`memory_symbol_ref` 至少出现在 **3 镜**（开头/中段/结尾各≥1；可在 hook、转折、收尾/封面）；`memory_point_refs` 覆盖 `memory_points[]` 中至少 2 类；

  - **重拍对齐**：每个离散变化事件（切镜第 1 帧/转场中点/主视觉对象或版式入退场与变形起点/关键揭示起点）等于某个 `downbeats[k]` 时间、误差 ≤1 帧，`change_events[]` 与 `downbeats[]` 逐条对齐，`downbeat_hit_ratio = 100%`，未对齐 → 校验失败；

  - **叙事一致**：七拍全部落到镜头/段落；相邻段落有明确因果链；每个 10–15s 窗口至少 1 个新悬念/证据/转折或奖励；每个伏笔有回收；结尾有回扣/行动。



### 6.3 口播 / 无口播落地到分镜



- **有口播**：每镜 `copy_lines` 与口播稿对应，口播不逐字读字幕；字幕只显示关键词/关键数字/结论（≤2 行、安全区）；关键句前后 0.3–0.8s 呼吸停顿在配音/时间线中实际保留；画面用证据/动作演观点，避免“说一句换一张字幕卡”；画面文字不是文章全文。

- **无口播**：每镜只承载一个信息点；`copy_lines` 为改写后的短句（**仍保证原意覆盖 100%、每句可读≥2.2s**），用主/副字幕层级、关键词高亮、图形化知识装置呈现，不把整段长文堆满屏；画面必须由主体动作/镜头运动/空间层次/声音设计推动；**禁止图片轮播、文字堆砌、静态区停留超过允许时长**。

- **两种模式共同**：每镜的 `text_role` 必须服务叙事/证据/情绪，不是排版填充；每屏 ≤2 行、正文/字幕字号与对比度达标。



### 6.4 钩子 A/B、Look Kit、必做 animatic、留存



- **可读版分镜 `02_story/storyboard.md`（用户审阅版，必需；v1.4.1）**：由 `storyboard.json` 通过 `scripts/export_storyboard_md.py`（或等价脚本/模板）生成，**`storyboard.json` 仍是唯一事实来源**；md 必须包含：头部摘要（项目/版本/总时长/帧率/镜头数/钩子版本）、**镜头总表**、**逐镜可读卡片**（镜号、shot_function、时间/时长、重拍、视觉强度/峰值、叙事目的/留存任务、文案、state_change X→Y、景别/构图、主体动作/背景运动、camera_move/lens/lighting、depth_layers、motion_verbs/motion_plan/motion_layers、memory_symbol/memory_points、sfx、转场、**shot_link/衔接下一镜**、资产/安全/rewrite_ref、change_events）、**连续性矩阵**、自检摘要；**每次改 `storyboard.json` 后必须重新生成 md，二者版本一致**；**关口3 回执与提问必须同时给 `storyboard.json` 与 `storyboard.md` 的绝对路径+可点击链接（让用户先读 md 再确认）**；未提供可读版 md 不得进入关口3/不得生成样片。 **格式硬校验（v1.9.1）**：生成后必须运行 `python scripts/check_storyboard_md.py 02_story/storyboard.md` 并通过；**任何 Markdown 表格（总表/连续性矩阵等）必须表头+分隔行+数据行连续、行间不得有空行、每行列数一致**；自定义导出脚本也必须通过该校验（推荐直接用仓库 `scripts/export_storyboard_md.py`）；校验失败不得进入关口3、不得生成样片。

- **钩子 A/B 变体（`02_story/hook_variants.json`）**：基于 `rewrite.md` 钩子 A/B，为每个变体保存前 5 镜覆盖字段（`copy_lines/duration/shot_size/composition/subject_action/bg_motion/depth_layers/lighting/lens/focus/gaze_target/text_role/narrative_purpose/narrative_link_to_next/retention_task/memory_point_refs/memory_symbol_ref/visual_peak/motion_layers/camera_move/transition_in/exit_transition/sfx_layer/change_events`）；两版均通过重拍/镜头语法/反幻灯片校验；默认 A 写入主 `storyboard.json`，B 用于阶段 6 对照。 `shot_link`（每对相邻镜连续性对象）亦须保存与校验。

- **系列 Look Kit（`02_story/look_kit.md`）**：首次做片建立，后续复用：2–3 套标题/字体系统、1 个记忆符号/母题变形语法、5–7 个签名动效/转场、1 个签名音效（若本片选「不要音效」则跳过/仅作为系列可选）、2–3 个电影感镜头模板（含景别/镜头/光影/空间层次）；每集沿用 70–80% + 20–30% 新变化；阶段 4 选型优先复用 Look Kit 组件。

- **必做内部动态预演（Animatic，不新增人工关口）**：正式资产精修前，用低保真色块/大字/占位图按真实 `beatgrid/downbeats` 生成四段低清预演：① 开场前 5 镜（A/B 各一段更佳，至少 A）；② 第一次视觉高潮；③ 中段 5–8s；④ 收尾；落盘 `02_story/animatic/` + `animatic_report.md`（检查叙事七拍/弧线因果、镜长/景别/空间层次/运动覆盖/重拍对齐/留白重拍/记忆符号是否出现）；不达标先改分镜；**不替代阶段 6 的 A/B 前 5 镜真实样片**。

- **留存曲线**：`retention_curve.md` 覆盖 0–3s、3–8s、8.6s、**每 10–15s 新悬念/证据/转折/奖励**、结尾回扣/CTA；不能有 >20s 无新问题/无奖励的疲软段。



---



### 6.5 分镜落盘回执与分镜确认（新关口 3；确认采用后才进入阶段 4/5/6）



**阶段 3 全部分镜产物完成（`facts.md`、`visual_style.md`、`director_plan.json`、`rhythm_plan.json`、`storyboard.json`、`continuity_matrix.json`、`hook_variants.json`、`look_kit.md`、`animatic/animatic_report.md`）后，必须按以下顺序与用户确认，未确认不得进入阶段 4 资产选型/工具链或样片生产：**



1. **先发《分镜落盘回执》（不提问）**：在会话中给出以下文件的**绝对落盘路径 + 可点击 Markdown 链接**，并核对存在性、文件大小：

   - `02_story/storyboard.json`（主分镜、唯一事实来源）

   - **`02_story/storyboard.md`（可读版分镜；用户先读这个）**

   - **`02_story/dramatization_plan.json`（故事演出层）**

   - `02_story/continuity_matrix.json`（镜头缝合矩阵）

   - `02_story/director_plan.json`、`02_story/rhythm_plan.json`

   - `02_story/hook_variants.json`（A/B 前 5 镜覆盖）

   - `02_story/animatic/animatic_report.md`（四段预演自查）

   - 必要时附 `visual_style.md`、`look_kit.md`、`facts.md`

   回执摘要至少含：镜头数/总时长、**连续性 pair_count / pair_pass_ratio=100% / avg_link_strength≥4.0 / primary_link 类型数 ≥4 / 连续相同主链最大≤2**、`dramatized_beat_ratio≥70%`、大远景/贴身特写/光时间覆盖、每镜 `depth_layers`/hero 镜头统计、`shot_function`/`visual_intensity` 曲线摘要、七拍覆盖、`memory_symbol` 出场次数、钩子 A/B 差异、animatic 是否通过。示例链接：`[storyboard.json](<D:\...\project-<slug>\02_story\storyboard.json>)`、`[storyboard.md](<...>)`、`[continuity_matrix.json](<...>)`；**用户先读 md，再确认采用/修改**。

2. **回执发出之后，才可提出【关口 3 · 分镜确认】问题**：向用户确认——“是否采用当前分镜（adopt）？还是需要修改？”并列出可改项（镜号/时长/镜头衔接/构图/动作/运镜/动效/转场/镜头语法/记忆符号/钩子 A/B；对 9 项有影响时说明需回阶段2）。

   - 若可分两条消息：**先发《分镜落盘回执》，再发关口 3 问题**；若同一条消息：完整回执块必须出现在问题之前并用分隔线隔开。**不得先提问再补路径；未报绝对路径视为尚未交分镜，不得提问关口 3/4。**

3. **用户明确“采用/确认”后**：分镜基线锁定（记录 `storyboard.json` 与 `storyboard.md` 的版本/哈希与确认轮次），才可进入 **阶段 4 资产选型+工具链路由 → 阶段 5 音频轨 → 阶段 6 样片 A/B**；未获确认不得生成样片，也不得进入阶段 4/5 的生产执行（可先做只读资料调研，但不得落 `04_assets/`、不得出样片）。

4. **用户要修改**：按反馈修改 `storyboard.json` 后重新生成 `storyboard.md`，并同步 `continuity_matrix.json`/`director_plan.json`/`rhythm_plan.json`/`hook_variants.json`/`animatic`（若涉及 9 项中的时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效/交付物，先回阶段 2 重新确认，必要时回阶段 1 改稿）；改完**重新发《分镜落盘回执》→ 重新提问关口 3**，直到用户确认采用。

5. **后续阶段 7 若变更导致分镜重写**：同样先更新 `storyboard.json` → 重新生成 `storyboard.md`、同步 `continuity_matrix.json` → 发新的《分镜落盘回执》→ 问关口 3（采用/修改）→ 用户确认采用后才重出样片；不得跳过回执/确认。



---



## 七、阶段 4–5 · 资产 & 组件准备与音频轨（均在 前 5 镜样片之前）



### 阶段 4 · 导演主导的参考资产、组件与工具链准备（开源资产仅作参考；导演最终判断）



- **输入**：已确认文案/改写稿 + `narrative_arc.md`/`retention_curve.md` + `brief.md` **9 项确认结果**（视频时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效/交付物）+ `visual_style.md` + `director_plan.json` + `rhythm_plan.json` + `storyboard.json` 每镜 `narrative_purpose / shot_size / composition / subject_action / depth_layers / lighting / lens / motion_layers / visual_peak / memory_symbol_ref / transition_in / exit_transition` + `beatgrid.json` / `downbeats.md`。**同时按 7.1 选择并记录实际工具链/引擎路由（`02_story/toolchain_plan.json`）。**

### 7.1 工具链 / 引擎路由（v1.2 新增，必须；与资产选型同步做）



**不在开工时锁死单一引擎。** 先按**实际场景需求 + 本机真实环境 + 许可/成本 + 每镜要实现的叙事任务/立体/电影感/记忆点**选“主时间线引擎 + 每镜路由 + 预渲染资产”。**开源项目/引擎/资产/参考清单仅作参考与可行性证据，不是必须采用；导演可自研、用本机、组合、弃用或偏离推荐，记录理由即可。工具服务目标，不为用工具而用；简单 2D/图表/动效不强行上 3D，重 3D/光影/模拟也不硬用 2D 糊弄。**



| 实际场景/镜头需求 | 首选引擎/工具 | 何时选它 | 集成方式与注意 |

|---|---|---|---|

| 2D/2.5D 图形、字幕、动态字、数据图表、流程图、SVG 描边/变形、粒子/渐变/转场、快速可迭代 | **HyperFrames（默认主时间线）** | 大多数知识短片的字幕、图表、2D/2.5D 动效、转场；需要 HTML/CSS/SVG/Canvas/GSAP 高可控、逐帧确定性、快速局部重渲 | Apache-2.0；HTML→视频，Chrome 逐帧；作为主时间线编排器，可嵌入 Three.js canvas、引入 Blender 预渲素材；若项目已大量 React 模板另见 Remotion |

| 已有 React 工程/组件库、复杂 UI 状态、可复用 React 数据组件或团队已标准化 React | **Remotion** | React 组件复用与复杂交互式 UI 带来的收益 > 学习/授权成本；主时间线或子 composition | **许可注意**：个人/小团队 MIT 许可，>3 人公司商业使用需预算/取得公司授权后再选；与 HyperFrames 同为 HTML/JS 体系，但不要为“多引擎”混用两个主时间线；不必要不选 |

| 实时 WebGL 3D/2.5D 空间、可旋转相机、景深/透视、粒子/着色器、3D 模型/数据可视化、强立体 hero 镜头、交互式空间 | **Three.js** | 需要真实透视、相机环绕/推拉、世界空间层次、shader/后处理；或抽象概念需要“能走进去”的空间 | MIT；建议嵌入 HyperFrames/Remotion 同一 HTML 时间线（canvas + 显式时间驱动），或同参数预渲成素材；必须控制性能/逐帧确定（无运行时随机/网络）；降级：2.5D SVG/GSAP 分层视差或 Blender 预渲 |

| 离线高保真 3D hero 镜头：复杂几何/雕刻、光线追踪/全局光照、体积光/雾、玻璃/金属/布料、物理/流体/烟雾模拟、复杂材质/角色 | **Blender（bpy/脚本或手动工程）** | 2D/实时 WebGL 达不到电影质感，或一个高价值 hero 镜头值得投入离线渲染；不是每镜都用 | GPL（脚本/工程按其 GPL 义务；输出视频/图像通常不要求 GPL，具体用法自查）；**预渲染**为 PNG 序列/带 alpha 的 ProRes/WebM/MP4，作为 HyperFrames/Remotion 的素材，不直接做样片主时间线；显式估算 CPU/GPU 渲染时长与重渲成本；不满足预期时降级 Three.js/2.5D；缺 Blender/需安装/插件付费先取得同意 |

| 纯 2D 程序化绘制/数据可视化/粒子/生成式纹理/2.5D 视差、无需 WebGL 3D 的镜头 | **Canvas 2D（`canvas2d`）** | 需要逐帧可控的 Canvas 2D 绘制：数据图表、流程/网络/粒子、2D 形变、遮罩、程序化纹理、2.5D 分层；可作为 `master_engine` 或嵌入 HyperFrames 的 `embedded_canvas`；**必须画出主体状态变化/空间运动，不得只做背景光晕** | 浏览器/无头 Chrome 原生 Canvas 2D，无外部依赖；逐帧确定性、固定种子；2D 不是真 3D；若需真实透视/景深/强立体，升级 WebGL/Three.js 或 Blender 预渲 |

| Canvas 2.5D 分层视差/伪 3D 空间/前景遮挡/景深/视差镜头（无需真 3D 引擎，但要强空间感） | **Canvas 2.5D（`canvas25d`）** | 用多层 Canvas 2D 合成制造真实 2.5D 空间：≥3 个独立视差层、前景遮挡、尺度/景深/明暗/体积光、相机推拉/横移/环绕式 2D 变换；必须画主体运动与层间遮挡关系，不得只是平面大字+光晕；可作 `master_engine` 或嵌入 `embedded_canvas25d`；与纯平面 `canvas2d`、真 3D `threejs/webgl` 区分 | 无外部 3D 依赖；逐帧确定性、固定种子；不是真 3D 透视，强 hero 仍优先 WebGL/Three.js/Blender；proof 必须测到至少 3 层视差/遮挡；否则降级 `canvas2d` 或升级 `webgl`/`threejs` |

| 真实 WebGL 2D/3D、着色器、粒子/实例化、强立体/电影感 hero 镜头（非 Three.js 也可） | **WebGL（`webgl`）** | 需要真实透视、景深/遮挡/光线、shader、ray-march、粒子/实例化、后处理，且希望不引入 Three.js 时；可作 `master_engine` 或作为 `embedded_webgl` 嵌入主时间线；与 `threejs` 区分：Three.js 是 WebGL 上层框架，`webgl` 为原生/轻量 WebGL 路线 | WebGL 本身开放标准；自写 shader/库按其许可；需真实探测无头 Chrome/GPU 可用性；固定时间/种子、无运行时随机；性能不足降级 Three.js 轻量/2.5D 或 Blender 预渲 |

| 下一代 GPU 计算/高密度粒子/超大实例（仅本机已验证时） | **WebGPU（`webgpu`）** | 仅在无头浏览器/渲染器实测支持 WebGPU 且确有性能/效果收益时；不默认启用 | 兼容性/驱动风险高；不可用→fallback WebGL/Canvas2D/预渲；需记录探测结果与版本 |

| 参考开源效果/组件/项目（仅参考） | **340 参考池 + 本机/registry/Look Kit（按需检索）** | 需要灵感、现成转场/动效/图表/3D/shader/字体或素材时参考；**不强制全量检索、不强制评分、不强制采用**；导演可自研或不用 | 按导演判断取用；`engine_compatibility` 不再只写 HyperFrames，须列清可运行于 `hyperframes / remotion / threejs / blender / canvas2d / canvas25d / webgl / webgpu / fframes / kinetograph / videoflow / gsap / canvas / svg` 中哪些；动态库需外部安装/付费先同意；静态/UI 卡片不因 star 高入选 |

| 备选高性能代码视频引擎（可选） | **fframes（VK-312, MIT） / kinetograph（VK-313, Apache-2.0） / VideoFlow（VK-314, Apache-2.0）** | 本机已装/团队愿意试验，且目标场景是高速程序化渲染/Agent 批产/Web 可移植时；须与 H/R 同场对比（storyboard 复现、重拍对齐、确定性、可读、性能） | `toolchain_plan.master_engine/shot_routes` 可标 `fframes / kinetograph / videoflow`；每种必须做 0.5–2s proof；不达标或未安装/未获批则 fallback HyperFrames/Remotion；不因 fresh/star 直接当选 |

| 电影感后期（Three.js 路线） | **pmndrs/postprocessing（VK-325, Zlib）** | 选择 Three.js 做 hero/3D 镜头时作为默认后期候选：Bloom、景深、SSAO、色差、噪声、调色；先 proof 画面质感与性能 | 加进 `director_plan.cinematic_depth`/Three.js 子路线；性能超限降级轻量 shader/2.5D；不是独立主引擎 |

| 可选 AI 补充生成（仅经同意） | **Wan2.2（VK-323, Apache-2.0）/ LTX-2（VK-324, Apache-2.0）** | 仅当用户明确要求/批准、且本地算力与下载成本可接受时，用于补充镜头/AI 素材；不作为默认/必需路径 | 记录在 `external_tools`/`brief.md` 的付费与授权；未批准不得下载/运行/使用；不达标或成本超限 fallback 代码/2.5D/Blender |

| 其他（GSAP/SVG、Motion Canvas、Manim、AI 生图/生视频） | 补充工具 | 具体镜头确有优势；AI 生成只作经同意的补充镜头 | 同样过许可/成本/确定性/渲染时间审查；不让补充工具抢主叙事 |



**决策步骤（每片做一次，分镜/资产变动时重做）**：

1. 读 `narrative_arc.md`/`director_plan.json`/`storyboard.json` 每镜 `narrative_purpose` + `cinematic_depth` + `memory_symbol` + 视觉峰值；列出每镜“必须靠什么实现”（2D 数据/动字、2.5D 空间、实时 3D、离线电影 hero、React 模板等）。

2. **真实环境探测**：检查本机已装工具与版本/路径（HyperFrames、Remotion 依赖、Three.js 包、Blender、Canvas 2D/无头 Chrome、WebGL/WebGPU 支持、ffmpeg 等）和可用性/许可（尤其 Remotion 公司授权、Blender 是否安装）；不要声称可用未安装的引擎。**缺失工具的安装/下载/付费/授权先向用户取得明确同意**；未获批/未就绪必须走可用 fallback，不得阻塞也不得假装能渲。

3. 选 `master_engine`（主时间线通常 HyperFrames（默认）或 Remotion（React 复用且授权允许）；纯程序化 2D/2.5D/WebGL 片可用 `canvas2d`/`canvas25d`/`webgl` 作主引擎；不建双主时间线）+ `shot_routes[]`（每镜的 engine、integration_mode、purpose、fallback）。

4. 允许**混合**：如 S03/S04 的 3D 高峰用 **Three.js / WebGL 嵌入 HyperFrames** 或 **Blender 预渲 alpha 素材进 HyperFrames**；数据/粒子/生成式 2D 高峰可用 **Canvas 2D 嵌入（embedded_canvas）**；2.5D 分层视差镜头用 **Canvas 2.5D（embedded_canvas25d）**；其余字幕/图表/转场走 HyperFrames；若全片已有强 React 资产则整体 Remotion，3D 镜头仍可嵌 Three.js/Blender 素材。**一个主时间线最终合成，所有子渲输出带精确 `start/duration` 与帧率/分辨率/色彩一致**。

5. 写 **`02_story/toolchain_plan.json`**（必需）：`master_engine`、`master_engine_why`、`master_license_status`、`local_probe`（各工具是否就绪/版本/路径）、`shot_routes[]`（`shot_id, engine, integration_mode(native/embedded_canvas/embedded_webgl/embedded_webgpu/embedded_three/pre_render_asset), purpose, asset_ids, render_cost_estimate, local_ready, license_status, fallback_engine`）、`external_tools[]`（名称/版本/用途/许可/用户是否批准）、`proof_refs[]`、`decision_basis`（故事/立体/电影感/记忆符号/性能/成本/许可/团队复用）、`fallback_plan`。同步在 `brief.md` 记录所用付费/外装授权状态。

6. **小样 proof**：对每种拟用引擎/混合路线至少做一个目标镜头的 0.5–2s 低清 proof（Blender 可先用低采样单帧/短段；Three.js 嵌 HTML；Remotion 仅所需组件），验证它确实提升**立体层次/电影质感/记忆点/动作清晰度**、与重拍对齐、可读性/安全框不被破坏；效果不足或成本超预期→换 fallback 并更新评分/计划；proof 通过后才大规模使用。

7. **样片/全片缓存**：`manifest.json` 依赖哈希加入 `engine`/工具版本/渲染路线/子渲参数；引擎路线或工具版本变更 → 失效受影响镜头，重出样片（至少受影响 hero 镜头所在样片范围）。



### 7.2 反伪 PPT / 实现一致性审计（v1.5 新增，硬规则）



> 触发背景：分镜 JSON 写得很完整、指标也“全绿”，但实际成片仍是同一套大字模板 + 光晕/粒子。**写在 JSON 里的字段不等于成片实现；自评分不等于通过；`by construction` 的指标不等于独立验证。**



**A. 实现一致性（render trace，必需）**

- 阶段8渲染脚本/工程必须输出 `07_qa/render_trace.json`，逐镜记录：`shot_id, dramatization_ref, visible_story_event, template_id, layout_id, engine_route, renderer_files[], consumed_fields{shot_function,state_change,subject_action,visual_intensity,motion_plan,shot_link,dramatization_ref,light_time,detail_notes,depth_layers,...}（true/false + 代码/参数位置）, subject_motion_layers, background_motion_layers, depth_layers_real, text_area_ratio, boundary_link{primary, frames[], evidence}, proof_refs`。

- `shot_function / state_change / shot_link / motion_plan / subject_action / dramatization_ref / light_time / detail_notes` **必须被实际渲染实现消费**；`visible_story_event` 必须写明本镜实际可见的故事事件，不是文字摘要；如果渲染器只读 `copy_lines/duration/start`，或这些字段只用于写报告，审计直接 FAIL。不得用“已按分镜执行”的口头声明代替实现。

- 模板/布局审计（v2.3.0，阈值见 `config/thresholds.json`）：`template_id/layout_id` 逐镜可查；`distinct_layout_count ≥ min(8, max(4, ceil(shot_count×0.25)))`；`max_template_share ≤ 25%`；`max_same_layout_run ≤ 2`。同一模板/布局铺满全片、只换文字/数字，不算分镜设计。

- `07_qa/anti_ppt_audit.json`（必需、独立审计）字段：`self_assessed`（必须 false 才能 pass）、`independent_method`、`shot_count`、`distinct_layout_count`、`max_template_share`、`max_same_layout_run`、`pure_text_card_ratio_measured`、`background_only_motion_ratio`、`hero_motion_shot_ratio`、`boundary_visual_match_ratio`、`depth_layers_measured_avg`、`scene_cut_checked`、`downbeat_method`、`video_feel_score`、`verdict`、`dramatized_shot_ratio`、`headline_card_ratio_measured`、`max_visible_story_event_gap_s`、`muted_story_pass`。

- 阈值（任一不达标 → 审计 FAIL，回阶段3/4/8 修实现/分镜/引擎）：`pure_text_card_ratio_measured ≤ 0.25`；`background_only_motion_ratio ≤ 0.35`；`hero_motion_shot_ratio ≥ 0.40`；`boundary_visual_match_ratio ≥ 0.70`；`dramatized_shot_ratio ≥ 0.70`；`headline_card_ratio_measured ≤ 0.20`；`max_visible_story_event_gap_s ≤ 12`；`muted_story_pass=true`；`scene_cut_checked=true`；`downbeat_method` 不得只写 `by construction`；`self_assessed=false`；`video_feel_score≥85`。

**B. 口径（反作弊）**

- `depth_layers` 只算真实空间/视差/遮挡/景深/体积光/尺度层次；**CSS radial glow、渐变、粒子底噪、文字投影/光晕不算深度层**；`depth_layers_measured_avg` 按实际可测层数；hero 镜头必须有真实透视/相机运动/遮挡/景深或可测 2.5D 分层运动。

- `motion_layers` 只算独立可见运动层；**文字淡入/缩放/位移/弹入不算主体状态变化**；背景循环粒子/光晕/扫描线不算 hero 运动；`background_only_motion_ratio` = 只有背景/文字动、主体没有可见状态变化的镜头占比。

- `pure_text_card`：画面主体是文字（即使加了标签/粒子/光晕/背景板），且没有独立的非文字视觉主体动作 → 计入；不能因为“加了 tag/背景”就判 0。

- `shot_link`/连续性：`link_strength` 自评只是设计值，不是渲染证据；以边界帧/相邻镜头实看/实测为准；`carried_anchor` 必须在画面上可指认，`boundary_visual_match_ratio` 由独立审片（抽边界帧+静音看）填写；未在渲染中实现 → FAIL。

- `video_feel_report` 的 `self_assessed` 必须 false；`downbeat_hit_ratio` 需独立切点检测（PySceneDetect/ffmpeg scene detect/逐帧差）或注明人工逐切点实测方法与证据，不能只写 `by construction`；未跑检测不能宣称已实测。

**C. 引擎路线**

- 若目标包含强立体/强电影感：hero/峰值镜头必须使用 **WebGL / Three.js / Blender 或真实 Canvas 2D 2.5D 视差/遮挡** 等能产生真实空间运动的路线；全片只用 HyperFrames native CSS/SVG 文字模板 + 光晕不算满足电影感目标。可继续用 HyperFrames 做主时间线，但必须嵌入 WebGL/Three.js/Canvas 2D 或预渲 hero，或明确降级目标并让用户确认。

- `toolchain_plan.json` 每条 route 的 `purpose` 写明视觉角色（hero/space/data/typography/overlay）与实际效果；`engine` 可用 `hyperframes / remotion / threejs / blender / canvas2d / canvas25d / webgl / webgpu / fframes / kinetograph / videoflow / gsap / canvas / svg / other`（旧 `canvas` 兼容，推荐明确写 `canvas2d`/`canvas25d`/`webgl`）。

**D. 关口**

- 校验脚本：`scripts/check_anti_ppt.py --trace ... --storyboard ...`（检查阈值/独立性与渲染消费字段）；阶段8渲染前生成 `render_trace.json` 与 `anti_ppt_audit.json` 草案；阶段9独立审计通过才可关口5（成片预览）；`video_feel_report.json`/`production_report.md` 必须引用两者；失败→回阶段3改分镜/阶段4换引擎或实现/阶段8重渲，不得只改报告数字。



- **导演先列创作需求（needs，按需；不为填表而填表）**：从当前故事/文案与分镜抽出组件角色 `need_id`（例：hero visual 主视觉、持续 ambient/粒子层、记忆符号变形、数据生长/图表、kinetic typography、2.5D 视差/相机、主转场 shader、纹理/签名字体、前景遮挡/景深/体积光层等），逐条写：用于哪些 `shot_id`、要服务的**叙事拍 + 立体/电影/记忆点机制**（空间层次/镜头运动/视觉峰值/镜头衔接/符号形变）、硬约束（无眉脚/可读/安全框/落重拍/确定性逐帧渲染/时长）。**优先盘点 `02_story/look_kit.md` 的可复用组件**（Look Kit 组件占候选并可直接评为 primary），缺的再做新挖掘；落盘 `04_assets/selection/needs.md`。

- **全量开源资产检索与参考（阶段4必做）**：必须对 340 参考池**全部条目**做全量检索与参考（按 16 能力域/关键词/逐条；不得只查常用库/星标 top），记录 `04_assets/selection/scan_coverage.json`：`scanned_total=340`、`scanned_by_category` 与归档一致、`initial_hits/deep_reviewed/shortlisted/excluded_reasons/coverage_note`（示例 `templates/selection/scan_coverage.example.json`；`scripts/check_reference_scan.py` 校验）。**开源资产仅作参考，不要求逐项评分/采用/安装**；可自研/本机/原创/经批准商业方案；全量检索与参考是强制的，采用/优化/自研由导演在完整参考基础上决定。

- **深读与拆解**：对候选逐项看 README、示例/Demo、API/源码入口、最近维护、依赖与 LICENSE；从仓库拆出可复用的**具体资产/组件**（效果逻辑、参数、着色器、模板、3D/字体/图标/纹理、动效语法、镜头方案），不是整仓打包。以视频感效果为目标：普通 UI 卡片、静态模板、纯文字 SKU 不因 star 高入选；AI 生成视频/提示词只作参考或经同意的补充镜头，不冒充可执行组件。付费/外部下载/未声明许可仍按红线事先取得同意。

- **导演参考评估（可选、顾问性；不是投票或自动裁决）**：若有助于比较，可用以下六维做参考评估；不要求每个候选打分，也不要求填满表。导演有最终判断权：可基于故事感/画面感/电影感/爆款目标选择非最高分、弃用任何开源资产或采用自研方案，须写清理由与取舍。



| 维度 | 满分 | 看什么（必须附机制/示例证据） |

|---|---:|---|

| **电影感与立体感增益**（原视频感增益，键 `video_feel_gain`） | 30 | 能否直接制造镜头运动、空间纵深（2.5D/3D/遮挡/景深/体积光）、动态图形/粒子、有动机的转场、视觉峰值、持续运动层或光影质感；对“去 PPT/强立体/电影视觉感”的贡献（引用 demo/示例/机制） |

| 叙事与镜头节奏适配 | 20 | 与当前叙事拍/情绪曲线、`shot_size/composition/depth_layers/lighting/lens/rhythm_plan/visual_peak`、镜头时长/主体、落重拍（误差≤1帧）的匹配；能否强化主角欲望/阻力/代价或证据画面 |

| 风格/母题统一 | 15 | 与 `visual_style` 色板/字体/母题/运动人格/空间深度/材质一致；能否成为系列签名或贯穿母题变形 |

| 可控性与可组合 | 15 | 代码驱动/可调参/可局部复用/确定性逐帧渲染、可重渲；**明确列出 `engine_compatibility`（HyperFrames/Remotion/Three.js/Blender/GSAP/Canvas/SVG 等）**与是否需外部安装；不依赖运行时网络、定时器、无种子随机 |

| 记忆点/峰值效果 | 10 | 能否形成值得记住的“酷炫瞬间”而非通用淡入；与题材/文案匹配、避免噱头堆砌 |

| 落地成本与性能 | 10 | 本机就绪、安装体积、依赖、渲染耗时/显存、改造量；越省分越高 |



  总分 = 各维加权合计；每维与总分都必须附评分理由/证据（示例、参数、demo），不能只写“酷炫/高级”。**许可/付费是资格门槛，不参与加减分**：开放/明确/已授权可参评；未声明/自定义许可只作候选、不得入成片；付费/外部下载或安装须先获批，未获批不得当选 primary（标 `⏳待授权` 并选合格 backup）。如做评分，可写 `04_assets/selection/scoring.json`（仅供参考；非必需）；最终决定写入 `04_assets/selection/director_decision.md`（或 `chosen_assets.json.director_decision`）：导演最终选择/不用某资产的创作理由、取舍与风险。

- **导演决策规则（基于全量检索与参考）**：先过不可越过的硬条件（许可/付费资格、事实、安全、引擎可运行性、确定性渲染、可读性/安全框、时长/算力）；满足条件后，**由导演在完成全量 340 检索与参考的基础上，综合故事感/画面感/电影感/记忆点/爆款潜力做最终判断**：采用 / 优化 / 改造 / 自研 / 本机 / 经批准商业 / 弃用等均可；开源资产、评分、star、本机就绪度、清单推荐都只是参考——可选最高分、非最高分、自研、本机或不用任何开源；不强制 `primary=最高分`、不强制 backup/fallback 数量，但必须记录最终决定与理由/取舍/风险。写 `04_assets/selection/director_decision.md`（或 `chosen_assets.json` 的 `director_decision`）：最终方案/资产、参考了哪些资产（引用 scan_coverage/reference_hits）、采用/优化/自研/弃用理由、许可/成本/风险、替代方案（如有）；`chosen_assets.json`/`components` 仅在需要追溯时记录，不强制所有项目生成。

- **小样验证（内部，由导演决定范围；非强制逐候选）**：对关键/高风险选择（新引擎、新资产、重大风格变化）做 0.5–2s 低清动态 proof 或 2–3 个关键帧（存 `04_assets/selection/proof/`），核实是否**增加空间层次/镜头运动/光影质感/记忆符号/视觉峰值**、不破坏可读性/安全框/重拍对齐；导演据证据决定采用/调整/弃用。证明不足可换方案或改实现；非关键选择可由导演基于经验直接决定并记录理由。

- **落盘与红线**：只把选中的组件/素材（字体、图标、纹理、图片、3D 等）落 `04_assets/`，本地依赖就绪；**优先持续运动/可变形/可分层视差组件**，排除页眉/页脚常驻栏与固定顶底信息条模板；下载外部素材/安装模型/付费或未声明许可前先取得明确同意；来源与许可记录在 `00_input/授权与来源.md`、`brief.md` 与 `selection/chosen_assets.json`。未选中的仓库不得安装/下载进工程。

- **变更重跑**：后续 9 项（尤其视觉风格/画幅/背景音乐/口播音色/音效）、`director_plan`/样片意见调整（节奏/动效/镜头语法/运镜/转场/音效/记忆符号）、改稿导致视觉需求变化，或**工具链/引擎路由变化（proof 不达标/本机不可用/成本/许可/更优开源组件）** → **由导演重新判断 7.1 工具链路由与参考资产选择**（按需检索参考池；不强制全量/逐项评分/采用）；必要时做小样验证；更新 `toolchain_plan.json`、`director_decision`、`components` 与缓存依赖。

- **样片前必须就绪**：选中的组件/素材落盘、本地依赖就绪；样片与全片使用同一套资产。



### 阶段 5 · 音频轨（背景音乐/音效全量 + 口播音色试配样片段；仍在样片之前）

- **先定音频再定剪（同一份 beatgrid）**：以阶段 3 已生成的 `05_audio/doc/beatgrid.json` 为唯一节拍时间基准（阶段 2 背景音乐确认后即分析：BPM、time_signature、beats[]、每个重拍时间 downbeats[]、onset、能量曲线）；**音效按阶段2第8项选定方案 + `director_plan.sound_design` 合成**；若第8项选「不要音效」→ 不生成 `sfx.wav`、不建 SFX 事件表，只用 `bgm.wav` +（有口播时）`vo.wav`；本阶段把**样片所需的基础音轨**备好：`bgm.wav` +（若启用 SFX）SFX 事件表/`sfx.wav` + 有口播时**按前 5 镜样片段真实试配 `vo_sample.wav`**（样片段时长 = 前 5 镜 `duration` 之和）→ 样片混音 `mix_sample.wav`；**音效不是用户确认项，由 `director_plan.sound_design` 自动设计并在此合成**；所有离散画面变化（切镜、文字入场、数字跳动、转场中点、主视觉事件起点）只能从 `beatgrid.downbeats[]` 重拍表取时间，误差 ≤1 帧；非重拍不得启动新的可见变化；SFX 起点同步落在对应重拍；若配乐/音效事件有变则重算 beatgrid 并回灌。

- **声音驱动剪辑（视频感）**：以 beatgrid 的 `energy_peaks[]`、`sections[]` 与阶段 3 的 `rhythm_plan.json` 对齐；**若第8项启用 SFX：每个主转场必须有 whoosh/riser，每个 `visual_peak` 前有 riser 后/同期有 hit 或低频 impact，关键动作（弹出/盖章/数据跳/描边）有 foley**；**若第8项选「不要音效」→ 以上 SFX 均不要求；由 BGM 重拍、口播停顿/语气、画面运动与剪辑强调转场/峰值**；留白镜头可环境底噪/air；每拍 ≤1–2 个主 SFX，不堆砌；`sfx` 事件写入分镜/事件表（`t, type, gain, bus, sync_to`）。

- **用户自带音乐的时长适配（硬规则）**：当配乐由用户提供曲目/链接时，先核对 `05_audio/bgm.wav` 的实际时长必须**等于** `brief.md` 确认的视频时长；不一致时按「5) 配乐 · 用户自带音乐适配」剪裁到确认时长并在剪裁处淡出（长于 → 裁剪尾部 + 剪裁处淡出；短于 → 节拍/乐句循环续接 + 交叉淡化补足、结尾淡出，不改视频时长）；剪裁后重算 `beatgrid.json` 并只使用剪裁版进入混音；`bgm_source.*` 原曲另存备查，QA 记录见「5) 配乐」。

- **完整音轨构成**：配乐 `bgm.wav`（完整成片时长，用户自带音乐按确认时长剪裁并淡出；生成/CC0 曲按确认时长取用）→ （仅启用 SFX 时）音效事件表与合成（Tone.js / CC0 / 内置 cue，完整时长）→ 有口播时**样片前只做前 5 镜样片段真实试配 `vo_sample.wav`**（验证音色气质、语速、拍点；Frank-V1 60s 全片约 10 分钟，样片未锁定前不浪费全量合成）→ 取 `bgm.wav`、（若启用）`sfx.wav` 从片头起与样片段同长（前 5 镜总时长）的连续片段混成 `mix_sample.wav`（-14 LUFS / -1 dBTP 测试混音）；**若「不要音效」，混音仅 `bgm.wav`（有口播再加 `vo`），不生成/不引 `sfx.wav`**。

- **样片锁定后补全**：样片经关口4确认锁定后，在阶段 8 开头把剩余配音按同一音色/已对齐时间补全成 `vo.wav`（逐句按文本哈希缓存，改哪句只重配哪句），再用完整 `bgm.wav`+（若启用 SFX）`sfx.wav`+`vo.wav` 合成 `final_mix.wav`（「不要音效」→ `bgm.wav`+`vo.wav`）；若配音很短或成本可忽略，阶段 5 也可直接全量生成。

- **后续背景音乐/口播音色/音效/用户自带音乐变更**（9 项确认项）或导演组/样片意见调整音效事件 → 重做本阶段相关音频与 beatgrid（配音只重配受影响句/样片段），再重出样片。



---



## 八、阶段 6–11 · 样片、全片、审片、交付与发布后复盘



### 阶段 6 · 前 5 镜冷开场样片 A/B（关口 4）

- **只做前 5 个分镜**：取成片按时间顺序的第 1–5 镜（冷开场 + 第一次镜头转换）连续渲染成样片；**样片段时长 = 前 5 镜 `duration` 之和，不固定 10 秒**（无固定下限，随分镜时长变化）。首句 0.5s 内可读完；3s 内抛出反常识钩子（样片覆盖到 3s 时验证）；8.6s 内点题（样片覆盖到 8.6s 时验证，否则在阶段 8 全片前 8.6s 自检与阶段 9 审片验证）。

- **A/B 双版样片（钩子对照）**：A = 阶段 1 推荐钩子（主 `storyboard.json` 前 5 镜）；B = 备选钩子（`02_story/hook_variants.json` 的 B 版前 5 镜覆盖字段完整，且通过同样的重拍/镜头语法/反幻灯片校验）。两版均取成片第 1–5 镜连续渲染、样片段时长 = 该版前 5 镜 `duration` 之和（不固定 10 秒）；分别输出 `sample_first5.mp4`（A）/`sample_first5_B.mp4`（B）与 `check.md`/`check_B.md`。若 B 不需要改文案/镜头，可不单出。

- **按所选背景音乐卡点出样片（A/B）**：两版样片共享阶段 4 同一套组件/素材与 `bgm.wav`（若启用 SFX 则含 `sfx.wav`）样片段；A 用 `mix_sample.wav`（有口播 `vo_sample.wav`）；B 前 5 镜文案不同且有口播时用同长 `vo_sample_B.wav`/`mix_sample_B.wav`，无配音共用 `mix_sample.wav`。两版均按阶段 3 的 `beatgrid.json` 排时间——样片中**每一次画面变化（切镜、转场中点、主视觉/标题/数据入场与变形起点）都落在 `downbeats[]` 重拍上，误差 ≤1 帧**，不得落在弱拍/空拍；开场钩子、数字跳动、第一次转折同步落重拍；换配乐则先重算 beatgrid（含 `downbeats[]`）、重做阶段 5 音频轨，再重出样片。

- **连续性自检**：`continuity_matrix` 前 4 对（S01→S02→S03→S04→S05）每对 `pass=true`、`link_strength≥3`、至少 1 个视觉/动作锚点 + 声音/叙事锚点；每对能指出 `carried_anchor`；任何一对不成立先改分镜/衔接再出样片。

- **引擎/路线自检**：A/B 样片按 `toolchain_plan.json` 实际运行（主时间线、嵌入 Three.js、Blender 预渲素材），确认关键镜头路线已做 proof；混合路线的时间码/帧率/分辨率/色彩/透明通道对齐；某路线在本机不可用或 proof 不达标时走记录的 fallback，更新 toolchain_plan 后重出样片。

- **必过项（A/B 两版同标准）**：文字可读、视觉母题/记忆符号成立、背景音乐/口播拍点对得上、开头不无聊、**画面无页眉/页脚常驻栏**；**叙事必过项**：前 5 镜至少完成七拍弧线中的**钩子 → 常态/代入 → 冲突/打破 + 留出 open loop/问题**，观众能在 8.6s（若样片覆盖）知道“这条片要回答什么”，不是信息摘要；**反幻灯片/立体电影感必过项**：样片内至少 1 次景别或构图变化、1 个视觉峰值、1 次带声效的转场（若「不要音效」→ 1 次带 BGM 重拍/口播停顿/剪辑强调的转场）、≥2 个持续运动层；每镜 `depth_layers`≥3，至少 2 镜同时具备前景遮挡/分层视差/景深/体积光之一且 ≥1 镜有主动运镜（镜头推拉/横移/环绕/俯冲等）；前 5 镜至少出现 1 次记忆符号（首次出现或第一次变化）；不得连续 2 镜同构图纯文字卡，不得出现无明显动作的“图片字幕页”。

- 交付：**A/B 双版样片 + 各自自查表**（钩子时间、BPM、拍号、重拍时间表、变化点-重拍对齐率 100%、覆盖率、安全框、`downbeat_hit_ratio`、叙事拍覆盖、记忆符号次数、`depth_layers`/hero 镜头统计、口播模式检查）+ 改写稿摘要 + 分镜表摘要，交用户选择 A 或 B 并确认；未确认不做全片。若用户选 B，以 B 样片为当前主样片进入阶段 7（更新主分镜前 5 镜覆盖字段后重新自检）。

- **交样片会话顺序（硬，v1.4；确认后才进入后面的流程）**：

  1. **先发《样片落盘回执》（不提问、不要求确认）**：给出 A/B 样片与 `check.md`/`check_B.md` 的**绝对落盘路径 + 可点击 Markdown 链接**；报存在性（文件存在/大小）、ffprobe 时长/分辨率/帧率、所在 `round-NN`、回执摘要（重拍对齐、`continuity_matrix` 前 4 对 pass、反幻灯片、所用引擎路线）。示例：`[sample_first5.mp4](<D:\...\03_preview\round-01\sample_first5.mp4>)`、`[sample_first5_B.mp4](<...>)`、`[check.md](<...>)`、`[check_B.md](<...>)`。B 与 A 无差异未生成须说明。

  2. **回执发出之后，才进入关口 4 提问**：请用户确认**采用哪一版（A 推荐 / B 对照）**，或提出要修改的点（镜头/衔接/节奏/文案/9项影响）；未明确确认不得继续。若用户要改 → 按阶段 7 变更映射修改并重出受影响样片 → **重新发《样片落盘回执》，再重新问关口 4**。

  3. 用户明确确认采用某版（A 推荐 / B 对照）后，**样片确认通过并锁定**已确认的 9 项、`brief.md`、`storyboard.json/md`、音效/音频方案 → **直接进入阶段 8 全片渲染**；**不再按固定顺序复核 9 项**（原关口5样片锁定并入关口4，不再另设关口5）。

  - **未报绝对路径/未先发回执视为尚未交样片**：不得要求确认、不得提问关口 4、不得解锁全片。



### 阶段 7 · 样片修订（仅按需）→ 确认后直接进入阶段 8（不设新关口，不再逐项复核 9 项）



- **默认路径（无修改意见）**：用户在关口4明确回复“采用 A / 采用 B / 确认样片”后，**直接锁定并进入阶段8全片渲染**。不再按固定顺序复核9项，也不逐项弹窗；已确认的9项、`brief.md`、`storyboard.json/storyboard.md`、音效/音频方案以样片确认版本为准。

- **仅当用户提出样片修改意见时才进入本阶段**（如节奏/镜头/衔接/动效/运镜/转场/立体电影感/记忆符号/文案/时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效等）：

  1. 按下方映射只重做受影响部分；**不重新逐项复核未变更的 9 项**。

  2. 若用户明确要改某一项已确认的 9 项内容（如时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效/交付物）：只针对该项按阶段2候选/自定义规则重新选择并更新 `brief.md`；若涉及相反口播模式/删减改写，先回阶段1重写并确认；**不得顺带把其他8项再问一遍**。

  3. 若修改涉及分镜/视觉资产/音乐拍点 → 按映射重做分镜/资产/音频 → **重出受影响前5镜样片** → 先发新的《样片落盘回执》→ 再问【关口4】采用哪版/是否满意；**用户确认后直接进入阶段8**，不再走9项复核。

  4. 若用户明确选了 B 版钩子：把 `hook_variants.json` 的 B 前5镜覆盖字段合并入主 `rewrite.md` 与 `storyboard.json`，重新生成 `storyboard.md` 并重验镜头语法/连续性/重拍/立体电影感；`brief.md` 记录选用B版。

  5. 若修改导致分镜重写：先更新 `storyboard.json` → 重新生成 `storyboard.md`、同步 `continuity_matrix.json` → 发新的《分镜落盘回执》→ 问【关口3】确认采用/修改；确认采用后才重出样片。



**变更影响映射（按变更项只重做受影响部分）**：



| 变更项 | 需要重做的部分 |

|---|---|

| 钩子版本 A/B | 选 A：保持主分镜/主改写稿；选 B：合并 B 前 5 镜覆盖字段到 `rewrite.md` 与 `storyboard.json`，重验镜头语法/重拍/立体电影感，使用 B 版样片；再改钩子/前 5 镜须重出 A/B 样片 |

| 视频时长 | 低于改写稿承载下限：先取得删减/合并授权并回阶段 1 改 `rewrite.md` 确认；否则重排时间码 → 用户自带音乐重新剪裁并剪裁处淡出（重算 beatgrid）→ director_plan/rhythm_plan/分镜 → 阶段 5 音频轨 → 重出样片 |

| 视觉风格 | `visual_style.md` → 更新 `director_plan.cinematic_depth/visual_grammar` → 阶段 4 **由导演重新判断参考资产与工具链；必要时做 proof** → 分镜/资产更新 → 全部画面样片重出 |

| 画幅 | 重新排版样片与分镜（含阶段 4 组件/素材重排、竖屏安全区/构图重算） |

| 画质 / 帧率 | 只影响渲染参数（样片可按新参数重渲；若为 60fps 需重渲高动态镜头并说明成本） |

| 背景音乐 | 重选 BGM（用户自带音乐按确认时长剪裁并剪裁处淡出）→ 重新分析 `beatgrid.json` + `downbeats.md` → 重做阶段 5 音频轨 → `director_plan`/`rhythm_plan` 全部变化点/转场/SFX 重排 → 重出 A/B 样片（不得沿用旧拍点） |

| **引擎/工具链路由调整**（proof 不达标、本机不可用、成本/许可变化、发现更合适的开源项目/引擎） | 回阶段4重做 7.1 路由（HyperFrames/Remotion/Three.js/Blender/混合）+ 资产选型 + proof；更新 `toolchain_plan.json`；重渲受影响镜头并重出受影响前5镜样片（A/B 受影响版）；9项确认不自动改变，但若带来可见风格/画质/时长差异仍需用户确认 |

| 口播音色 | **若切换到与已确认 `narrative_arc.md`/`rewrite.md` 相反的口播模式：先回阶段 1 按新模式重写 `rewrite.md`（口播稿/屏幕文案分工、停顿、句子长度）并重新确认；再回阶段 2/此处重确认视频时长/口播音色/背景音乐**；仅换音色/语速/表演：重录 `vo_sample.wav`（B 版差异时 `vo_sample_B.wav`）→ 重做阶段 5 音频 → 重出样片 |

| 音效 | 重选音效包/方案：重新确认 `brief.md` 音效方案 → 更新 `director_plan.sound_design`（SFX 事件表/重拍触发）→ 重做阶段5 `sfx.wav`（若选「不要音效」则不生成）/样片混音 → 重出样片；新增 CC0/开源音效生成/付费包先获批；仅换包内 cue 也须重验证主转场/峰值/动作/留白覆盖 |

| 交付物 | 只影响最终交付包，不影响样片；若用户仅改交付物，更新交付约定后确认样片即可直接进入阶段8–11，不需重出样片 |

| **样片意见 / 导演调整**（剪辑节奏、动效、镜头语法、运镜、转场、立体感/电影感、记忆符号表现） | 阶段 3 重写受影响 `director_plan` 字段/`rhythm_plan.json`/`storyboard.json` 对应镜头（重新过镜头/立体/重拍/记忆符号校验）→ 若选型受影响按阶段 4 由导演重新判断参考资产/工具链并做必要验证 → 更新音频/缓存 → **重出受影响前 5 镜样片**；如涉及故事/弧线见下一行 |

| **叙事弧线 / 故事母题 / 记忆符号 / 钩子**（样片让人看不懂、没冲突、记不住） | **回阶段 1（必要时回阶段 0）重写 `narrative_arc.md`/`retention_curve.md`/`rewrite.md` 并重新确认改写稿** → 重做 `director_plan`/分镜；如时长/口播模式/背景音乐受影响，再重确认相应确认项 → 重出 A/B 样片 |

| 交付物/文案句式微调不影响故事 | 对应句/镜改起 → 重做该镜与样片（若改文案，回阶段 1 改 rewrite 并重新确认） |



- **涉及视觉资产的变更**：视觉风格/画幅变更，或导演调整使画面资产（3D/着色器/纹理/镜头运动/记忆符号装置）需要替换 → **按阶段 4 由导演重新判断参考资产与工具链**（按需检索/验证；不强制全量/逐项评分）；更新 `selection/chosen_assets.json` 与 `components`。

- **修订/确认规则**：只有用户提出修改时才按影响范围重做并**重出受影响的前5镜样片**（钩子受影响则 A/B 两版都重出，否则重出受影响版本）→ 先发《样片落盘回执》→ 再问【关口4】；**用户确认采用/满意后直接解锁阶段8–11出全片，不再逐项复核9项**。逐轮存档 `03_preview/round-01/… round-NN/`（新目录、不覆盖旧样片）；每轮同样在交确认时给出当轮 `sample_first5.mp4`、`sample_first5_B.mp4`（若生成）与 `check.md`/`check_B.md` 的**绝对落盘路径（可点击链接）**；每轮产出 `03_preview/round-NN/changed_nodes.json`（见阶段 8 缓存规则），`brief.md` 记录轮次确认项快照、样片意见与变更点。

- 未经【关口4】样片确认不得解锁全片渲染；“部分确认”不算通过；但**确认通过后不再设9项复核循环**，直接进入阶段8。



### 阶段 8 · 全片编码与渲染

- **样片锁定后先补全音频**：若阶段 5 只做了前 5 镜样片段口播试配 `vo_sample.wav`（B 版差异时 `vo_sample_B.wav`），本阶段开头用同一音色与已定口播稿补全剩余 `vo.wav`（逐句按文本哈希缓存，改哪句只重配哪句；已配的样片段复用），再与完整 `bgm.wav`、（若启用）`sfx.wav` 混成 `final_mix.wav`（「不要音效」只用 bgm+vo）（-14 LUFS / -1 dBTP）；然后才进入全片渲染。

- **镜头级缓存与失效清单**：每个镜头在 `06_video/cache/manifest.json` 登记依赖哈希——`rewrite_ref` 句文本哈希、`visual_style` 版本、所用组件/素材版本、音频片段与 `beatgrid.json` 版本；依赖变化才失效该镜。每轮输出 `03_preview/round-NN/changed_nodes.json`：`{变更项, 失效镜头列表, 重渲镜头列表, 复用缓存镜头列表, 原因哈希}`；只重渲失效镜头，未变镜头复用缓存；**样片与全片共享渲染缓存**；复用镜头必须依赖哈希一致，交付前抽查。

- **电影感/立体感/记忆点自动统计（`07_qa/video_feel_report.json`）**：用 `storyboard.json` + `director_plan.json` + `rhythm_plan.json` + `beatgrid.json` + `sfx` 事件表 + 成片帧差/场景检测（ffmpeg 帧间差 / OpenCV）+ 抽帧计算：`shot_count / avg_shot_len / shot_len_std / longest_shot`、`shot_size_dist`、`max_consecutive_same_size/_composition`、`motion_covered_shot_ratio`、`motion_layers_avg`、`static_run_max`、`pure_text_ratio`、`visual_peak_intervals`、`peak_energy_alignment`、`transition_type_count`、`transition_sfx_coverage`、`sfx_action_sync_ratio`、`bpm`、`downbeat_count`、`change_events_total`、`downbeat_hit_count`、`downbeat_hit_ratio`（目标 100%）、`depth_layers_avg`、`depth_cue_shot_ratio`、`hero_shot_count`、`flat_light_run_max`、`memory_symbol_appearances`、`narrative_beats_covered`、`voice_mode_rule_pass`、`video_feel_score`（口径见硬门槛）；未达门槛不得进入交付。

- **引擎/工具链（按 `toolchain_plan.json` 实际执行，不再无条件 HyperFrames）**：

  - `master_engine`：通常 HyperFrames（Apache-2.0；HTML/CSS/SVG/GSAP、逐帧确定性）或 Remotion（React 模板/组件复用；**>3 人公司商业使用需授权**）；纯程序化 2D/2.5D/WebGL 片可用 `canvas2d`/`canvas25d`/`webgl` 作主引擎；不同时维护两个主时间线。

  - `Canvas 2D`：按镜嵌入（`embedded_canvas`）或独立主引擎，必须画出主体变化/视差/空间，不是仅背景粒子。

  - `Canvas 2.5D`（`canvas25d`）：用 ≥3 个 Canvas 2D 独立视差层+前景遮挡/景深/尺度/体积光+相机 2D 变换做 2.5D 空间；必须测到层间视差与主体运动，不只是平面大字+光晕；可嵌入 `embedded_canvas25d`；强 3D hero 仍优先 WebGL/Three.js/Blender。

  - `WebGL`（原生/轻量 WebGL）与 `WebGPU`（仅实测支持时）：真实透视/着色器/实例化 hero 镜头；不把 WebGL 仅用于发光背景；`Three.js` 路线仍单独标记 `threejs`。

  - `Three.js`：按镜嵌入主时间线 canvas 或同参预渲；显式时间驱动、固定种子、无运行时随机/联网；性能超限时降级 2.5D/预渲。

  - `Blender`：离线预渲 hero 镜头（PNG 序列/带 alpha ProRes/WebM），作为主时间线资产引入；记录 blender 版本、采样/渲染耗时、是否重渲；缺工具/需安装先取得同意；未就绪走 fallback。

  - 所有混合路线：统一帧率/分辨率/色彩空间/时长与 `downbeats` 对齐；子渲素材 `start_sec/duration_sec` 写入 orchestration；任何引擎/工具版本/路线变更使受影响镜头缓存失效。

  - 许可与合规：Remotion（公司授权）、Blender（GPL 工程/脚本义务；输出自查）、Three.js（MIT）、HyperFrames（Apache-2.0）等来源/版本/许可记录在 `toolchain_plan.json` 与工程清单。

- **每镜一个子 composition**，所有元素带 `class="clip" data-start data-duration`；动画只走 GSAP transform/opacity/color；禁止 `Date.now()`、无种子随机、定时器、无限循环，保证同一帧重渲像素一致；**画面不渲染页眉/页脚常驻栏**。

- **使用已备好的输入**：阶段 4 的 `toolchain_plan.json` 与组件/素材清单、阶段 5 的 `bgm.wav`/（若启用）`sfx.wav` + 本阶段补全的 `vo.wav`/`final_mix.wav` 与 `beatgrid.json`、阶段 3 的 `storyboard.json`；按 `downbeats[]` 重拍表排所有离散画面变化：切镜第一帧、文字入场、数字跳动、转场中点、主视觉事件起点、SFX 起点，全部落重拍、误差 ≤1 帧；非重拍只允许延续已有运动。

- **渲染前审查回执 `07_qa/review_receipt.md`（参考 VK-308 claude-video-kit 的 review receipt 结构）**：渲染前必须列出——已锁定的 9 项、`brief.md` 版本、`storyboard`/`continuity_matrix` 版本、前 5 镜样片锁定版本、`director_plan`/`toolchain_plan` 路线与 fallback、口播/无口播模式与音效/音乐方案、未解决项（必须为空才可渲染）；由 QA 确定性检查与本轮用户确认记录生成，改动后重新签收。

- **反伪 PPT / 实现一致性审计（v1.5，7.2）**：渲染前/后输出 `07_qa/render_trace.json`（逐镜模板/布局/引擎路线/实际消费的分镜字段/真实深度层/主体 vs 背景运动/边界帧衔接证据）；阶段9独立输出 `07_qa/anti_ppt_audit.json` 并过阈值。不得把 CSS 光晕/渐变/粒子/文字投影计作 depth_layers；不得把文字入场/背景循环计作主体状态变化；不得把 `link_strength` 自评分当渲染连续性证据；`self_assessed=true` 或 `downbeat_method=by construction` 不能 pass。

- **真实切点检测（可选开源 QA；推荐已安装时使用）**：用 **PySceneDetect（VK-326）** 对成片抽镜检测真实切点/转场，输出 `07_qa/scene_cuts.json`（`detected_cut_times`、`mapped_shot_ids`、`beat_mismatch`），与 `storyboard.change_events`/`downbeats` 对照；可选 **TransNetV2（VK-327）/ OmniShotCut（VK-328）** 做二次复核；未安装时用 ffmpeg scene detect/抽帧替代，不得伪造或强制安装；`scene_cuts.json` 进入审片证据。

- **渲染**：先 `check` 零错误 → Studio 预览 → 无头逐帧渲染 → ffmpeg 合成音轨并做响度归一（成片 -14 LUFS / 真峰 ≤ -1 dBTP）。



- **一页式制作报告 `07_qa/production_report.md`**：由确定性 QA 脚本/模板生成，输出 BPM/拍号、全部重拍摘要、`downbeat_hit_ratio`、镜长分布/最长镜、静止段/运动覆盖率/纯文字卡占比/视觉峰值间隔、`depth_layers_avg`/`depth_cue_shot_ratio`/hero 镜头/平光连续段、**实际引擎/路线统计（hyperframes/remotion/threejs/blender/预渲/fallback 次数与原因）**、`memory_symbol` 出场次数、**连续性统计（`continuity_pair_count`、`continuity_pair_pass_ratio=100%`、`continuity_avg_link_strength≥4.0`、`continuity_primary_link_types≥4`、`same_primary_link_run_max≤2`、`continuity_carry_anchor_missing=0`）**、七拍覆盖、口播/无口播模式检查、`video_feel_score`、阶段 4 选型 Top3（含总分/许可状态/是否 primary）、留存曲线与 `memory_points` 检查；必须与 `video_feel_report.json` 一致，不靠口述。



### 阶段 9 · 多轮审片（关口 5）

- 帧审 / 动效审 / **画面变化-重拍对齐率 100%** / **叙事弧线审片** / **立体感与电影视觉感审片** / **口播/无口播模式审片** / 留存曲线与记忆点检查 / 响度 / 覆盖率 / 事实出处 / 对比度 / 安全框 / **页眉页脚检查（不得出现常驻顶栏/底栏、水印、页码等）** / **反幻灯片审片**；多轮修复。

- **反幻灯片审片清单**：① 读 `video_feel_report.json`，`video_feel_score` 必须 ≥80；② 看连续镜头：景别/构图是否连续 3 镜相同、纯文字卡是否超占比、最长静态段是否超 1.5s、视觉峰值是否 ≤14s 间隔；③ 抽 12 帧（每 5–10s 一帧）看是否像同一版式复用；④ 静音看一遍（动效/镜头是否成立）+ 1.25× 速览（节奏与峰值分布）+ 0.5× 抽帧（重拍对齐/运动连续性）；⑤ 声音/转场覆盖按硬门槛。未过 → 回阶段 3 改分镜/节奏，或回对应阶段重做，不在交付前硬凑。

- **留存/记忆点审片**：对照 `retention_curve.md` 核对 0–3s 停住、3–8s 承诺/悬念、8.6s 点题、每 10–15s 新钩子/证据/转折或奖励、结尾回扣或 CTA；核对至少 2 类 `memory_points[]`（含反常识金句或可截图知识装置之一）是否在画面/音效/标题/封面可感知；不成立回阶段 1 或 3 改，不靠标题封面补救。

- **叙事弧线审片**：对照 `narrative_arc.md` 检查七拍是否都能在成片中被感知（钩子/常态代入/冲突打破/升级代价/机制证据/顿悟记忆句/回扣行动）；是否有明确主角/欲望/阻力/代价；冲突、画面证据、情绪转折、记忆符号四要素是否成立；每个伏笔有回收；2 个不熟悉题材的人能否用一句话复述故事与金句。缺失或只有信息罗列 → 回阶段 1（必要时阶段 0）改故事并重新确认，不能靠配音/字幕补。

- **立体感 / 电影视觉感审片**：核对 `spatial_depth` 默认 2.5D+、每镜 `depth_layers`≥3、≥60% 镜头有前景遮挡/视差/景深/体积光等深度线索、每 30s 至少 1 个 hero 镜头、连续平光/无景深/固定机位≤2 镜；抽帧看空间层次、光影质感、镜头运动是否有动机；静音看仍成立；不足回阶段 3 改 `director_plan`/分镜（必要时阶段 4 重选资产）。

- **镜头缝合 / 连续性审片**：对照 `continuity_matrix.json` 与 `storyboard.shot_link`，**静音看一遍**，每个相邻切点必须能说出 `primary_link` 与 `carried_anchor`（图像/动作/方向/位置/光色/声音是否接住）；抽 12 帧 + 每对边界帧检查；再用 `PySceneDetect`/已安装镜头检测对照真实切点；任一对 `link_strength<3`、缺视觉锚点或连续 3 切点同主链 → 回阶段3改分镜/衔接，必要时阶段4 换资产，不得交付。

- **口播/无口播模式审片**：有口播：每句≤18–25 汉字/一意一句、术语有解释、每 10–15s 新悬念/证据/转折、关键句前后 0.3–0.8s 停顿、字幕只关键词/关键数字/结论且≤2 行、画面不逐字配图、不机械念稿；无口播：一镜一信息、改写句 100% 上屏且≥2.2s/句、字幕有主副层级/关键词高亮/知识装置、音乐/音效/画面证据承担叙事、无图片轮播/无文字堆砌/无静止无动作镜头。

- **真实切点复核（阶段8 `scene_cuts.json`）**：核对检测到的每个真实切点/转场在 `downbeats[]` 上（≤1帧）；检测到未被 storyboard 计划的多余切镜/跳切或漏切 → 回阶段3修分镜/衔接/渲染，不靠肉眼放过。PySceneDetect 默认，TransNetV2/OmniShotCut 可选；未安装时用 ffmpeg 抽帧/逐帧审片替代。

- **OCR 可读性复核（可选开源 QA）**：已安装/获同意时用 **PaddleOCR（VK-330）**（主）或 **Tesseract（VK-329）**（轻量）识别成片字幕/图表文字，输出 `07_qa/ocr_readability.json`：漏字、文字溢出/裁切、边缘安全区、与 `copy_lines` 不一致、关键数字错误等；OCR 不替代人工看片；未安装/中文/花字识别不稳时用人工抽帧复核，不允许以 OCR 误识别当结论。

- **样本/竞品拆解（可选）**：需要从参考片提取镜头/文本证据时，可在已安装 `dsh-video-storyboard`（VK-307）的 DSH 环境中输出带时间码的分镜图/transcript/音频包络，存 `07_qa/ref_storyboards/`；未安装用 PySceneDetect/ffmpeg 抽帧 + WhisperX + 人工分镜表替代，且不得将参考片素材未经许可直接拼入成片。

- **反伪 PPT / 实现一致性审计（阶段9，7.2）**：逐项核对 `07_qa/render_trace.json` + `07_qa/anti_ppt_audit.json`（独立审片，非自评）：模板/布局多样性、`pure_text_card_ratio_measured`、`background_only_motion_ratio`、`hero_motion_shot_ratio`、`boundary_visual_match_ratio`、`dramatized_shot_ratio`、`headline_card_ratio_measured`、`max_visible_story_event_gap_s`、`muted_story_pass`、独立 `scene_cut_checked`、`downbeat_method`；关掉声音看片，确认能复述“谁想要什么→阻力→动作→后果”；任一项不达标或 `self_assessed=true` → 回阶段3/4/8 修实现，不得进入成片预览/交付。

- 成片预览确认后才出发布版。



### 阶段 10 · 交付包

- 横屏主片 MP4 + 竖屏衍生、**封面（每版成片 2–3 张同风格候选，含 A/B 双主推各 1 张 + 至少 1 张备选；由已确认改写文案 + 视频成片生成；**封面主视觉须复用成片记忆符号/母题与叙事母题**；风格/画幅/画质与对应成片版本匹配，详见「13) 封面」）**。`08_export/publish.md` 必含：**3 个标题候选（A/B 双主推各 1 条 + 1 条备选；每条以「Vibe知识大赏」开头、附实验假设/实验 ID、话题 #vibe知识大赏 @抖音科技；标题回扣故事母题/金句**）、**A/B 各配一张主推封面与 1 张备选**、置顶评论/首评互动引导 CTA、出处清单（含事实来源字段）。另交付 QA 报告（含 `07_qa/video_feel_report.json` + `07_qa/production_report.md`）、工程源码；可选追加 15 秒高能切片、动态封面/预告 GIF、animatic 预览、`video_feel_report` 独立文件。

- **A/B 实验登记 `09_growth/experiments.json`**：`experiment_id, hook_variant(A/B), title_A, title_B, cover_A, cover_B, publish_at, hypotheses, metrics_to_collect`；用于阶段 11 复盘。



---



### 阶段 11 · 发布后复盘与数据迭代（不新增关口；发布 24–72h 后）

- 从发布平台采集并写入 `09_growth/post_publish_review.md`：2s 跳出率、5s 完播率、完整播放率/完播率、平均播放时长、互动率（点赞/评论/转发/收藏）、封面点击率（如可得）、主页访问/涨粉；按 A/B 实验（钩子、标题、封面）对照，标明样本量与时间窗。

- 复盘结论：哪个钩子/标题/封面/节奏/视觉母题/选题表现更好，哪些假设被证实/推翻；区分选题、钩子、留存、画面、发布时间因素，不能只看单条播放量。

- **回写资产**：把有效结论写回 `02_story/look_kit.md`、故事母题/叙事弧线模板、记忆符号库、钩子库、模板/评分权重与 `09_growth/experiments.json`；失败项也记录原因。下一支片从阶段 0 正常重走流程，不复用未经验证的“成功学”。



---



## 九、逐维度细则



### 1) 提示词

分三层，全部模板化：



**a. 导演层提示词（写给我自己执行）**：输入用户文案 + `narrative_arc.md`/`rewrite.md` + `brief.md`（9 项），输出 `director_plan.json`、`rhythm_plan.json` 与 storyboard。结构固定为：

```

角色：叙幕Vibe 知识短片导演

输入：<用户文案原文> + <已确认 narrative_arc.md / rewrite.md / retention_curve.md> + <brief.md（9 项）>

约束：按已确认 9 项（视频时长/视觉风格/画幅/画质/帧率/背景音乐/口播音色/音效/交付物）+ 七拍叙事弧线/记忆符号/口播模式；导演语法（剪辑节奏/动效/镜头语法/运镜/转场/音效）由你自动设计写入 director_plan；不改知识点事实、不改故事弧线

任务：

1) 先产出 director_plan.json（narrative/memory_symbol/visual_grammar/cinematic_depth/sound_design/mode_grammar）+ rhythm_plan.json（acts/energy_curve/visual_peaks/shot_length_targets/transition_plan/change_budget），再输出逐镜 shot-first 分镜表（字段见 storyboard.schema），每镜与 rewrite_ref 对应，每镜回答叙事目的/看哪里/主体动作/镜头运动/声音/如何接下一镜

2) 每镜必须写：narrative_purpose、gaze_target、shot_size、composition、subject_action、bg_motion、depth_layers、lighting、lens、focus、text_role、retention_task、narrative_link_to_next、memory_point_refs/memory_symbol_ref、visual_peak、motif_before→motif_after、motion_verbs、motion_layers、camera_move、transition_in、exit_transition、sfx_layer、assets；填 downbeat_index 与 change_events（所有离散变化必须落 beatgrid.downbeats[]）

3) 标出每镜拍号/时长（按最终确认时长）与视觉峰值；景别/构图连续≤2镜，连续静态机位≤1镜，纯文字卡占比≤25%，每镜运动层≥2、depth_layers≥3、每30s≥1个 hero 镜头、连续平光/无景深≤2镜、memory_symbol 至少出现3镜；所有离散画面变化（切镜/转场中点/主视觉事件起点）落 beatgrid.downbeats[] 重拍、误差≤1帧、对齐率100%

验收：七拍叙事弧线完整可复述 / 开头 0.5s 首句可读 / 3s 抛钩 / 8.6s 点题 / 无口播每句停留 ≥2.2s / 口播模式纪律通过 / 立体与电影感检查通过 / video_feel_score ≥80 / downbeat_hit_ratio = 100%

```

另加**改写方案层提示词模板**：`角色：叙幕Vibe 爆款改写策划/故事导演；输入：用户文案；任务：读文案→遍历本机素材/能力+开源清单→输出 2–3 套改写方案（含故事母题、七拍叙事弧线、主角/欲望/阻力/代价、冲突/画面证据/情绪转折/记忆符号、开场钩子 A/B、口播适配、来源/风险/成本、六维制作分+传播力留存分、推荐）；验收：每套字段齐全、叙事弧线完整、有总分与推荐，缺关键拍不得推荐`。



**b. 生图提示词（仅补充素材）**：`[逐字重复的风格锁] + [主体与动作] + [构图/镜头/光线] + [材质/色彩] + [负面：no text, no watermark, ...]`。图内不生成文字，所有文字用代码叠加；图表和信息图一律代码绘制。



**c. 生视频提示词（可选补充镜头）**：遵守 OpenMontage Seedance 2.0 结构——开头先声明镜头结构（如 `Single continuous shot ... no cuts, no zoom` 或 montage 开场），再写主体/动作/环境/光线；身份锁句式重复叠加；单镜 2.5s 一个动作节拍；单段 4–15s。写前读 `<OpenMontage 知识库>/.agents/skills/seedance-2-0\` 和 `flux-best-practices\`。



### 2) 工作流

- 全流程以 `storyboard.json` 为中心；镜级独立、可重跑单镜；素材、音频、渲染分目录。

- 任何阶段产出都带“自证物”（coverage.json、beatgrid.json、QA 报告），不靠口头声称完成。



### 3) 组件

- 第一层：HyperFrames registry（约 450 个现成块：转场、覆盖层、标题、动态字、图表、地图、3D、运镜），先查再加，不手写已有命名效果。

- 第二层：自建“系列签名组件库”：逐词字幕条、数字滚动计数、SVG 描边绘制、rough.js 手绘线、粒子/星野、扫描线/颗粒/HUD 边框、柱状图/环形进度、黑场标题卡。

- 每个组件固定接口（时长、文案、强调色、起始拍），风格统一才像系列号。

- **导演主导选型（开源仅参考）**：阶段 4 不要求全量检索/评分/采用开源；导演围绕故事/画面/电影感/爆款目标按需参考 340 清单、本机与 registry，可用六维评估作为参考（非自动裁决），最终由导演决定；许可/付费先过资格门槛；详见阶段 4 与 `selection/` 记录。

- **立体/电影感优先**：优先选用「可持续运动 / 可变形 / 可分层视差 / 可数据驱动 / 有空间纵深与光影质感」的组件（如数字增长、路径描画、2.5D/3D 场景、前景遮挡/景深/体积光、图表生长、记忆符号变形）；静态版式块只作容器；每个镜头用 1 个主视觉对象（非文字）+ ≥2 运动层 + ≥3 空间层；不要拿同一版式模板贯穿全片。



### 4) 素材

- 图标：Lucide / Tabler（MIT），不拿 emoji 凑数。

- 字体：本地 Noto Sans SC / Noto Serif SC / 思源黑体 / 文楷等，必须 `@font-face` 到本地文件，禁止依赖运行时联网字体。

- 纹理/颗粒/纸张/网格：代码生成或 CC0 贴图。

- 写实图片：优先自有/CC0/已授权素材；AI 生成只做补充，保存提示词与种子以便复现。

- 所有素材落本地 `assets/`，渲染阶段零网络请求。



### 5) 背景音乐（配乐）

- 选曲：1 条片只用 1 首 BGM，不串烧；首选 CC0 曲库（`duru-ai-cc0-bgm`、`SoundSafari/CC0-1.0-Music`）或 ACE-Step（MIT，本地 <4GB 显存）生成；或本机 HeyGen 曲库检索（需凭证）；避免版权风险。

- 结构：BGM 的 drop/段落变化对应全片的转折/情绪弧线；开场 3s 内要有可感知的节奏；结尾在重拍或长音上收。

- **视频感要求**：优先选有明显能量曲线（intro/build/drop/break/outro）的曲目；候选必须标注 BPM 与段落；纯 loop/无起伏的 BGM 仅适合明确选择的沉浸/极简路线；`beatgrid.json` 写出 `energy_peaks[]`、`sections[]`，并与 `rhythm_plan.visual_peaks` 对齐（每 8–12s 一个峰值，峰值间隔≤14s）。

- **用户自带音乐适配（硬规则）**：当配乐由用户提供曲目/链接时，**最终 BGM 时长必须与视频需求确认的时长完全一致**：

  - **原曲长于确认时长**：保留曲目开头，裁剪到确认时长；**在剪裁处做淡出**——建议在确认时长前 1.0–2.0s 开始线性/等功率淡出，到确认时长处降到 0（不硬切、不爆音、尾巴不超出确认时长；可按邻近重拍/乐句选择保留起点/淡出起点，但总时长不变）；

  - **原曲短于确认时长**：不得截短视频迁就音乐；按节拍/乐句无缝循环或交叉淡化拼接补足到确认时长，收尾同样淡出；无法自然延展时说明并给换曲/自定义选项；

  - 剪裁后的音频存 `05_audio/bgm.wav`（原曲另存 `bgm_source.*` 备查），后续混音与成片只使用与确认时长一致的剪裁版；

  - **剪裁后按实际保留段重新做节拍分析**生成 `beatgrid.json`（只覆盖确认时长内）；确认时长或配乐后续有变 → 重新剪裁 + 剪裁处淡出 + 重算 beatgrid + 重排卡点 + 重出前 5 镜样片。

- **可执行校验（帧/采样级）**：`bgm.wav` 统一导出 48kHz 立体声；样本数 = 确认时长(s) × 48000（容器封装层 |视频时长−音频时长| ≤1 帧）；用 ffmpeg `atrim=0:DUR` 截到确认时长 + `afade=t=out:st=(DUR−fade):d=fade` 做淡出（1.0–2.0s、线性/等功率）；成片封装以视频时长封顶，禁止音频尾巴超出画面；QA 用 ffprobe 核对时长差 ≤1 帧，并检查剪裁点最后 100ms 无爆音/硬切。

- **QA 报告字段**：`bgm_source_duration`、`confirmed_duration`、`bgm_trimmed_duration`、`trim_point`、`fade_out_start`、`fade_out_duration`、`fade_curve`、`looped_or_crossfaded`（原曲短于确认时长时）、`source_authorization`（用户提供音乐：由你在 `brief.md` 确认有权使用并记录来源/授权；AI/CC0 记录来源许可）。

- 响度：成片 -14 LUFS、真峰 ≤ -1 dBTP；无配音时 BGM 可占主导，SFX 峰值约 -6 dBFS；有配音时人声约 -16 LUFS，BGM 自动闪避到 -24 LUFS 以下。所有轨道单独保留。



### 6) 音效（**第8项已由用户确认音效方案；`director_plan.sound_design` 仅在已选方案内编排具体事件**）

- 声音三层：进/出场 whoosh 与 hit、画面动作的拟声（点击、描边、数字跳、盖章、翻页）、低沉氛围垫音。

- 事件表由分镜表驱动：每个 SFX 有 `t, type, gain, bus`，精确到帧；关键转折前可留 0.2–0.5s 静默制造冲击。

- 来源：Tone.js / numpy 代码合成（可确定性复现）为主；CC0 音效包 `wyzowl/sfx-kit`、`soundza/soundkit`、`@remotion/sfx` 补充。每拍最多 1–2 个音效，不要每个元素都配“嗖”。



### 7) 口播音色（含是否口播）

- 是否口播与音色由阶段 2 的「口播音色」确认项一次确定；默认推荐不要口播（字幕即解说，但须遵循 1.3 无口播纪律）。选与已确认改写稿相反的口播模式 → 回阶段 1 重写 `rewrite.md` 并重新确认。

- **双模式纪律**（详见 1.3）：有口播句子≤18–25汉字、一意一句、术语通俗解释、每10–15s新悬念/证据/转折、关键句前后0.3–0.8s停顿、字幕只关键词/关键数字/结论且≤2行、画面不逐字配图；无口播一镜一信息、100%上屏且≥2.2s/句、主副字幕/图形化知识装置、音乐/音效/画面证据承担叙事、无图片轮播/文字堆砌/静置无声。

- 要配音时：本机 Frank-V1（IndexTTS 2.5，`local_tts` 已登记，8s 参考音；约 45–60s/句，单条 60s 成片约 10 分钟，后台跑；每句按哈希缓存，改哪句只重配哪句）。其他音色（Kokoro、CosyVoice、F5-TTS、GPT-SoVITS 等）按开源清单备选。

- 口播稿与屏幕文字分工：配音说逻辑连接与情绪，屏幕只留关键词、数字、金句；不要让配音逐字念屏幕大段文字。

- 对齐：faster-whisper / WhisperX 出词级时间戳，字幕逐词高亮；只有数字人口播才需要口型（LatentSync / MuseTalk），纯知识片不用数字人。



### 8) 画面

- 主体用代码画：SVG 描边、Canvas 2D 动态图表、Three.js 3D 世界、Manim 数学公式（数学/物理类优先 Manim 或 MathJax+GSAP）。

- 风格统一：全片同一线宽、圆角、阴影、颗粒；图表颜色只从色板取。

- 每屏 1 个视觉主角 + ≤2 个辅助元素；10 个以内图元，避免信息堆砌和“PPT 感”。

- 关键数字用“先算后写、固定种子、屏上计数”；概念变化用“形态渐变/拆解/对比”而不是换一张新图。

- **强立体/电影感**：默认 2.5D+；每镜 `depth_layers`≥3（前景/主体/背景/氛围）；≥60% 镜头使用前景遮挡/视差/景深/体积光等深度线索；每 30s≥1 个 hero 镜头；所有镜头写清 `lighting`（主光/轮廓光/体积光/光比/光温变化）与 `lens`（焦段/景深）；连续平光/无景深/无运动层≤2镜；不要“把标题换个颜色”。

- **无页眉、无页脚**：不设常驻顶部页眉（大标题顶栏、栏目名/系列名、期号、日期、页码、账号/Logo 水印、版权条、口号条、装饰边框）和常驻底部页脚（固定信息条、底栏装饰、版权/出处条、进度条式页脚等）；画面只呈现当屏内容。**字幕是解说内容，不是页脚装饰**：仍按安全区显示（横屏正文 ≥40px、竖屏字幕 ≥60px、每屏 ≤2 行），不放进固定页脚栏；标题/关键词要出现时作为当屏叙事的入场/退场元素，不常驻。



### 9) 动效

- 每个元素必须有动词：SLAMS / DRAWS / GROWS / COUNTS UP / FLOATS / ORBITS / LOCKS IN / TYPES ON…；每个镜头 2–4 条原子规则组合即可，不自创怪效果。

- 缓动：入场用 `power3.out` / `expo.out`，出场用 `power2.in`；数字滚动、条形增长用 stagger；连续环境运动用有限重复的 sine，不用无限循环。

- 密度：每 1.5–3s 至少一次可见变化，但静态结论句必须安全停留 ≥2.2s，用轻微呼吸/粒子维持生命感；全片不允许 >1.5s 完全无变化（刻意停顿除外）。

- **反幻灯片编排（硬）**：每镜 `motion_layers` ≥2（主体 / 镜头 / 背景 / 图形 / 粒子中至少两层）；同屏动效层次 ≤3；元素入场后进入「持续层」（缓推、视差、粒子、图形呼吸、数据流动、形变），不允许入场完即全静止；同屏元素错峰入场，不同时一起飞入；纯文字字幕不得作为唯一动效载体，必须配非文字主视觉运动；每 8–12s 的视觉峰值用图形变形/数据爆出/镜头爆发承载。



### 10) 转场

- 13 类转场按能量选：主体切用硬切/速度匹配推拉/缩放穿越，解释递进用推/擦除/网格溶解，转折揭示用 shader（domain-warp、ridged-burn、whip-pan、sdf-iris 等）。

- 节奏：普通镜头靠硬切卡拍；每 20–30s 安排一次“主转场”；同一转场不连续用三次；单次转场 0.2–0.8s，不拖沓。

- 禁止默认淡入淡出从头用到尾。

- **转场编排（视频感）**：硬切卡点为主 + 视觉匹配转场（match-cut：形状/方向/颜色/运动连续）+ 主转场（shader/穿越/甩镜）；每 8–12s 至少一次视觉衔接；60s 内 ≥2 类转场、120s+ ≥3 类；每个主转场配 whoosh/riser（若第8项「不要音效」→ 改用 BGM/口播/剪辑强调）；与相邻运镜方向匹配（甩镜接甩镜、推近接放大）。



### 11) 运镜

- 代码片里运镜=虚拟摄影机：`.world` 包裹层的 `translate + scale` 推拉摇移；Three.js 真实相机；多层视差（背景/主体/前景不同速度）。

- 每镜只有一个主导运镜动机：推近强调、拉远揭示全貌、横移转场、俯冲冲击、环绕展示 3D；用 ease 有加减速，不用匀速线性。

- 实拍/AI 生成片段：明确写 `no cuts / no zoom` 或指定 dolly/pan，避免模型自行乱切；生成素材再加统一调色/颗粒/叠加层融入代码画面。

- **反静态覆盖（硬）**：**≥60% 镜头有主动运镜/主体动作/背景运动**；每 8–12s 至少一次明显推拉/横移/视差；默认「多相推拉+微漂移+2.5D视差」；固定机位仅作强调/留白，不得连续超过 1 镜（刻意收尾定格≤1.5s）；2.5D 用前景/主体/背景不同速度视差做空间层次，成本低但视频感明显。



### 12) 卡点（重拍驱动，硬规则）



- **顺序固定**：阶段 2 选定背景音乐 → 立即分析该曲：BPM（每分钟拍数）、`time_signature`（拍号，如 4/4、3/4、6/8）、每拍时间 `beats[]`、每小节重拍（downbeat）时间表 `downbeats[]`、onset、能量峰/sections → 产出 `05_audio/doc/beatgrid.json` 与可读 `05_audio/doc/downbeats.md` → 再写分镜；**分镜、前 5 镜样片与全片都用这一份表**，不得另估拍点。

- **重拍表逐条列出**：`beatgrid.json` 必须含：`bpm`（每分钟拍数）、`time_signature`、`beats_per_bar`、`bar_length_sec`、`beats[]`（每拍时间）、`downbeats[]`（每个重拍的 `bar_index`、`time_sec`、`timecode`，从片头 `00:00:00.000` 起）；`downbeats.md` 用表格逐条列出：小节序号 | 重拍时间（秒） | 时码（如 `00:04.000`）。示例格式（数值以实际分析为准）：BPM 120、4/4 → 每拍 0.5s、每小节 2.0s，downbeats = 0.0s / 2.0s / 4.0s…

- **重拍定义**：重拍 = 每小节第一拍（强拍），通常每小节一次（4/4 每 4 拍 1 个；BPM 是每分钟拍数；重拍数/分 ≈ BPM ÷ `beats_per_bar`）。用 librosa / madmom / aubio / beat_this 初测，并以波形/听感复核 BPM、拍号与 downbeat 相位；记录 `bpm_confidence`、`alignment_notes`。无清晰重拍/不稳定 → 换曲或重新剪裁，不得硬跑。

- **画面每变一次都落重拍（样片与全片同标准）**：把可独立计数的**离散画面变化事件**登记为 `change_events[]`（每条 `shot_id/type/time`）：①切镜（新镜头第 1 帧）；②转场（主变化中点）；③主视觉对象/版式/构图的入场、出场、变形、切换起点；④关键数据/标题/图形揭示等显性事件的起点。**每个 `change_events[]` 必须等于某个 `downbeats[k].time_sec`，误差 ≤1 帧**；禁止落在普通拍/弱拍/空拍。连续补间、缓动与持续运动层（缓推/粒子/视差/呼吸）不算新的离散变化，但不得在非重拍启动新的可见变化；同一重拍可承载多个同时变化（切镜+主视觉入场+转场中点）。

- **重拍间隔与节奏适配**：剪辑节奏选型时核对所选 BGM 的 downbeat 间隔（`bar_length_sec = 60 / BPM × beats_per_bar`），目标 1.5–3s（约 20–40 个重拍/分）；若重拍间隔 >3s、重拍微弱或不稳，则换曲/剪裁到稳定小节/调整节奏方案，**不得用非重拍变化补密度**。

- **联动元素**：所有离散画面变化、文字入场、数字定格/跳动、转场中点、运镜的启动/切换点、SFX 起点，均取同一个 `downbeats[]` 时间；主转场配 whoosh/riser，视觉峰值配 hit/riser（误差 ≤1 帧）；**若第8项选「不要音效」→ 不生成/不要求 SFX，只保留 BGM/口播/画面变化落重拍**。

- **换曲重算**：背景音乐一旦更换，重算 `beatgrid.json`（含 `beats[]`、`downbeats[]`、`energy_peaks`），重排所有 `change_events[]`、`beat_index`/`downbeat_index`、剪点、转场中点、SFX 与总时长，并重出前 5 镜样片；不得沿用旧曲拍点。

- **自检（硬门槛）**：输出 `change_events_total`、`downbeat_hit_count`、`downbeat_hit_ratio = downbeat_hit_count / change_events_total`，**目标 100%**（误差 ≤1 帧，样片与全片同标准）；另检查视觉峰值与能量峰对齐率 ≥80%、配乐段落与叙事段落对齐（开场/递进/转折/收束）。任何一次未对齐都必须修分镜/重排或换曲后重出样片/重渲，不得带病交付。

- **用户自带音乐**：先剪裁/补足到确认时长并在剪裁处淡出，再对实际保留段分析生成 `beatgrid.json`（`downbeats[]` 只覆盖确认时长内），并重排所有变化点。



### 13) 封面

- **由我生成，不需要你提供素材**：封面根据**已确认的爆款改写文案**（主标题/钩子/关键词/金句）+ **视频成片**（复用成片同一套风格锁与主视觉，可从成片选干净英雄帧或代码重绘同款构图）生成。

- **三项必须与成片匹配**：

  - **风格匹配**：与成片同一套色板/字体/母题/材质/颗粒/光感，像同一支片的封面，不套无关模板；

  - **画幅匹配**：按成片版本一一对应——16:9 主片配 16:9 封面、9:16 竖屏衍生配 9:16 封面；若另出其他比例，统一同风格并按对应画幅排版；

  - **画质匹配**：不低于对应成片的分辨率与清晰度，同一色彩标准，高清导出（PNG 或高质量 JPG）。

- **内容**：主标题（取自改写文案）+ 主视觉/钩子词；文字用代码/设计层排版，禁止让 AI 生图直接生成标题文字；标题与钩子必须能在手机信息流小图里一眼读清（对比度 ≥4.5:1、无裁切溢出、在安全区）。

- **候选与 A/B 主推**：每版成片交付 **2–3 张同风格封面候选**，其中 **A/B 双主推各 1 张**（分别配 `publish.md` 的 A/B 标题；其余为备选）；全部候选必须满足三条匹配（风格/画幅/画质）；A/B 主推与备选都写入 `publish.md` / `experiments.json`。

- **验收**：交付包内每版成片都有对应封面候选（2–3 张/版，含 A/B 双主推 + 备选）；风格/画幅/画质三项逐项核对成片版本一致；封面纳入 QA 报告；无 A/B 封面或仅 1 张封面不得交付。



---



## 十、爆款门槛（硬验收）



| 维度 | 门槛 |

|---|---|

| 叙事弧线 / 故事线 | `narrative_arc.md` 完整七拍（钩子→常态代入→冲突打破→升级代价→机制与画面证据→顿悟记忆句→回扣行动）；明确主角/欲望/阻力/代价；冲突、画面证据、情绪转折、记忆符号四要素齐全；每个伏笔有回收；结尾回扣开头并给行动/CTA；阶段 9 两位陌生观众能复述故事/金句；缺关键拍或纯信息罗列不得交付 |

| 钩子 | 0.5s 内首句可读；3s 内反常识/冲突/悬念/身份代入；8.6s 内点题（样片覆盖则样片验证，未覆盖则全片前 8.6s 自检与阶段 9 验证）；前 5 镜覆盖七拍前三拍并留下 open loop |

| 文案覆盖 | 用户原句 100% 上屏（无口播模式；经授权删减/合并的以最终确认 `rewrite.md` 原意保留表为 100% 基准）；每句停留 ≥2.2s |

| 时长 | 默认 **60–180s**；竖屏衍生默认同样遵循 60–180s（可按内容压到 30–60s，须确认） |

| 节奏 / 重拍 | 每 1.5–3s 一次可见变化；平均镜长 2.2–3.5s、**镜长标准差 ≥0.6s**、最长镜 ≤5s（明确慢推沉浸 ≤6s）；**画面每变一次都落在 downbeat 重拍上：`downbeat_hit_ratio = 100%`（误差 ≤1 帧，样片与全片同标准）**；每 8–12s 一个视觉峰值（间隔 ≤14s）；每 20–30s 至少 1 个 quiet 留白重拍 |

| 可读 | 横屏正文 ≥40px、竖屏字幕 ≥60px；每屏 ≤2 行；对比度 ≥4.5:1；在 90% 动作安全框内 |

| 画面 | 每屏 1 主角；**无页眉、无页脚常驻栏**；无文字溢出/遮挡/错位；无字体回退；无未授权素材 |

| 封面 | 每版成片配 2–3 张对应封面候选（含 A/B 双主推各 1 张 + 至少 1 张备选）；由改写文案 + 成片生成，主视觉复用成片记忆符号/母题；风格/画幅/画质与成片版本匹配；标题可读、无裁切 |

| 音频 | 无削波；成片 -14 LUFS / -1 dBTP；SFX 与画面动作误差 ≤1 帧；用户自带音乐已剪裁到确认时长（样本数=确认时长×48000）、剪裁处有 1.0–2.0s 淡出、|视频−音频时长| ≤1 帧且无爆音/超尾 |

| 事实 | 每个数字/断言有来源 URL/资料名 + 检索日期 + 原文摘录，或降级为定性；无编造 |

| 资产选型（导演决策，基于全量检索） | **阶段0必须提交 `reference_scan_stage0.json`（全量340+参考≥3）；阶段4必须提交 `scan_coverage.json`（全量340）**；开源资产仅作参考，不要求逐项评分/采用/安装；导演在完整参考基础上最终决定采用/优化/自研/弃用，写 `director_decision`（含参考依据/理由/取舍）；许可/付费/安全/事实红线不可越过；未声明/未授权不入 `04_assets/`；关键选择有 proof/证据（非逐候选强制） |

| 复现 | 同一帧两次渲染像素差为 0；源文件可重渲；缓存复用镜头的依赖哈希一致且在 `changed_nodes.json` 中可追溯 |

| 留存 / 记忆点 | `retention_curve.md` 覆盖 0–3s/3–8s/8.6s/**每 10–15s 新钩子/证据/转折或奖励**/结尾回扣或 CTA；`memory_points[]` ≥2 类且含反常识金句或可截图知识装置至少一种；**`memory_symbol` 至少 3 次出现（开头/中段/结尾）且有初始→形变→回报态**；A/B 钩子/标题/封面列入实验记录 |

| 口播 / 无口播模式 | 有口播：每句≤18–25 汉字、一意一句、术语有通俗解释、每 10–15s 新悬念/证据/转折、关键句前后 0.3–0.8s 停顿、字幕只留关键词/关键数字/结论（≤2 行）、画面不逐字配图、不机械念稿；无口播：一镜一信息、改写句 100% 上屏且≥2.2s/句、主副字幕/关键词/知识装置层级、音乐/音效/画面证据承担叙事、无图片轮播/无文字堆砌/无无动作静镜 |

| **分镜设计强度 / 可读版** | 每镜 `shot_function`、`state_change`（必须 X→Y 可见状态变化）、`visual_intensity` 1–5、具体 `subject_action`；连续 3 镜 shot_function/visual_intensity 不得全同；连续 3 镜不得全为 setup/evidence；每 3 镜小段有升级/转折/峰值/留白；非文字主视觉+主动作+空间层次三者成立，禁止“标题+静态配图+字幕淡入”常态；**必须同时交 `storyboard.md`（由 storyboard.json 派生、用户可读），JSON 修改后重新生成，md/json 版本一致，关口3 回执同时报两者绝对路径** | `storyboard.shot_function/state_change/visual_intensity` + 抽帧/审片 |

| **镜头缝合 / 连续性** | 每对相邻镜有 `shot_link` 且 `to_shot` 链完整；每对至少 1 视觉/动作锚点 + 1 声音/叙事锚点；`carried_anchor`/`sound_bridge` 非空；每对 `link_strength≥3`、全片平均≥4.0；连续 3 切点不得同 primary_link；全片≥4 种 primary_link；每个 `visual_peak` 入点用视觉/动作主链且强度≥4；`continuity_matrix.json` pair_pass_ratio=100%；完整规则见 6.2.1 | `continuity_matrix.json` + storyboard `shot_link` + 抽帧/静音审 |

| **电影感画面（大远景/贴身细节/光时间）** | 阶段0每套方案有大远景建立 + 贴身特写/微距细节 + 光线时间线 + 关键镜头≥3类细节 + ≥3项开源参考资产；阶段3 storyboard 至少1个大远景/远景/全景 + 至少1个特写/微距/近景，`light_time` 至少2种且随时间变化，每镜 `detail_notes≥3`；渲染必须消费 `light_time`/`detail_notes`；无光变/只有静态光晕或只有中景文字卡 → 不得推荐/不得过关 | `rewrite`/`storyboard.light_time/detail_notes/shot_size` + `check_storyboard.py` + 抽帧审片 |

| **故事被演在画面里** | 阶段3必须先写 `02_story/dramatization_plan.json`（`rule=show_dont_tell`；每 beat 有 actor/desire/obstacle/visible_action/reaction/consequence/before→after/proof；dramatized beat ratio≥70%；连续 typography_only≤1；前3 beat 不全为 typography_only；3–5镜小场覆盖全部 beats/shots；每镜 `dramatization_ref` 对应 beat）；`muted_story_pass=true`、`dramatized_shot_ratio≥75%`、`headline_card_ratio_measured≤12%`、`max_visible_story_event_gap_s≤10s`；详见 6.2.-1/7.2 | `dramatization_plan.json` + storyboard `dramatization_ref` + `check_dramatization.py` + `check_storyboard_md.py` 通过 + 静音复述/抽帧 |

| **反伪 PPT / 实现一致性** | 阶段8输出 `07_qa/render_trace.json` + `07_qa/anti_ppt_audit.json`；`shot_function/state_change/shot_link/motion_plan/subject_action` 被实际渲染消费（不是只写 JSON）；`distinct_layout_count≥min(8,max(4,ceil(shot_count×0.25)))`、`max_template_share≤25%`、`max_same_layout_run≤2`；`pure_text_card_ratio_measured≤15%`、`background_only_motion_ratio≤20%`、`hero_motion_shot_ratio≥60%`、`boundary_visual_match_ratio≥85%`、`scene_cut_checked=true`、`downbeat_method` 非 `by construction`、`self_assessed=false`、`video_feel_score≥85`；详见 7.2 | `render_trace.json`+`anti_ppt_audit.json`+独立审片/切点/抽帧 |

| **工具链 / 引擎路由** | 阶段4 必须写 `toolchain_plan.json`：master_engine、每镜 shot_routes（engine/integration_mode/purpose/fallback）、local_probe、许可/授权批准、decision_basis；按实际场景选择 HyperFrames/Remotion/Three.js/Blender 或其混合（允许嵌入/预渲），不强制单一引擎、不为用工具而用；关键路线已做 proof 且至少覆盖最复杂 hero/3D/仿真镜头；缺工具/付费/公司授权（尤其 Remotion >3人公司）须先获批，否则走 fallback；混合路线统一帧率/分辨率/色彩/时长/重拍对齐；引擎/工具版本进入缓存依赖，路线变更重出受影响样片；实际路线/fallback 记录进 `production_report.md` | `toolchain_plan.json` + `production_report.md` + 抽帧/渲染记录 |

| 发布 | 主片 + 竖屏 + 封面 + 标题（以“Vibe知识大赏”开头）+ 话题 #vibe知识大赏 @抖音科技 |



> 说明：以上是“达到可发布门槛”的标准，不承诺平台流量；爆款还受选题、账号权重与时机影响。



### 反幻灯片 / 立体 / 电影感 / 记忆符号硬门槛（视频感，必须与上表同过）



| 指标 | 门槛 | 核验方式 |

|---|---|---|

| 镜头长度分布 | 平均 2.2–3.5s（60–180s 片）；镜长标准差 ≥0.6s；最长 ≤5s（慢推路 ≤6s）；禁止 ≥80% 镜头等长 | `rhythm_plan.json` + `video_feel_report.json` |

| 景别 / 构图 | 60s 内 ≥3 种景别或构图；**连续相同景别/构图 ≤2 镜** | storyboard 字段 + 抽帧 |

| 运动覆盖 | **≥60% 镜头有主动运镜/主体/背景运动**；连续静态机位 ≤1 镜；**每镜 `motion_layers` ≥2**（主体/镜头/背景/图形/粒子中至少两层） | storyboard + 抽帧/帧差 |

| 连续静态时长 | 任意连续无可感知运动（除片尾定格）**≤1.5s**；刻意停顿全片 ≤2 次且每次 ≤2.5s | ffmpeg/OpenCV 帧间差 + 抽帧复核 |

| **立体感 / 电影视觉** | 每镜 `depth_layers` ≥3（前景/主体/背景/氛围中至少 3 层）；默认 `spatial_depth` ≥2.5D；**≥60% 镜头有前景遮挡/分层视差/景深/体积光/尺度层次至少 1 项**；**每 30s ≥1 个 hero 镜头**（推近/拉远/环绕/低机位/轴测变空间 + 明显光影/景深）；连续平光、无景深、无运动层 ≤2 镜；所有镜头须填 `lighting` 与 `lens`（焦段/景深） | storyboard `depth_layers/lighting/lens/camera_move` + 抽帧/静音审 |

| 叙事 / 情绪曲线 | 七拍完整；主角/欲望/阻力/代价可见；情绪强度随拍变化（1–5），至少 1 个峰值与 1 个回扣；每 10–15s 新问题/奖励；不得全程平直 | `narrative_arc.md` + `storyboard.narrative_purpose/retention_task` + 审片复述测试 |

| 记忆符号 | `memory_symbol` 至少 3 次出现（开头/中段/结尾各≥1）；有初始→形变→回报态；简单/可重复/有变化/可截图/可口播；封面与至少 1 个标题/置顶评论复用它；`memory_points` ≥2 类含金句或知识装置之一 | `storyboard.memory_symbol_ref/memory_point_refs` + 抽帧 + `production_report.md` |

| 视觉峰值 | 每 **8–12s** 一个视觉峰值（间隔 ≤14s）；与 BGM `energy_peaks` 或叙事爆点对齐率 ≥80% | `rhythm_plan.json` + `beatgrid.json` |

| 纯文字卡占比 | 无任何非文字主视觉的纯文字卡占成片时长 **≤25%**（高文字密度题材 ≤35%，须在 brief 注明）；连续纯文字卡 ≤2 镜 | storyboard `text_role` + 抽帧 |

| 转场 | 主转场 ≥1 次/20–30s；60s 内 ≥2 类、120s+ ≥3 类；同类型连续 ≤2（不得连续用 3 次）；每个主转场配 whoosh/riser（若第8项选「不要音效」→ 改用 BGM 重拍/口播停顿/剪辑强调，不要求 whoosh） | `transition_plan` + `sfx` / `director_plan` |

| 声画协同 | **若第8项启用 SFX**：动作/转场/峰值 SFX 命中率 ≥90%；主转场 100% 有 whoosh/riser；视觉峰值/关键动作有 hit/riser/foley；**若用户选「不要音效」：以上 SFX 指标不适用/豁免，改为检查 BGM/口播重拍对齐、转场剪辑/A 画面运动与响度**；**画面变化-重拍对齐率 100%（`downbeat_hit_ratio`，误差 ≤1 帧）** | `video_feel_report.json` |

| **video_feel_score** | **镜头语法与叙事目的 20 + 动效编排与持续运动 15 + 节奏与重拍 15 + 空间立体与电影视觉 25 + 声画协同 15 + 记忆符号与回扣 10**，**≥80** | `video_feel_report.json`；阶段 9 必过 |



> **切镜 ≠ 切句**：允许一句文案跨多个镜头（字幕延续/关键词保留），但每句可读停留仍 ≥2.2s；不可用“快切”牺牲可读性，也不可用“字幕淡入”冒充镜头/动效变化。**去 PPT 感靠：景别/构图变化 + 立体分层 + 有动机运镜 + 光影质感 + 镜头衔接 + 声音驱动 + 记忆符号，而不是多加粒子。**



---



## 十一、工程目录与交付物



```

project-<slug>/

├─ 00_input/ copy.md  授权与来源.md

├─ 00_brief/ brief.md  options_seen.json   # options_seen：rewrite_scheme + 8 确认项

├─ 01_rewrite/ schemes.json  narrative_arc.md  retention_curve.md  rewrite.md  facts.md  coverage.json

├─ 02_story/ visual_style.md  dramatization_plan.json  director_plan.json  toolchain_plan.json  rhythm_plan.json  storyboard.json  storyboard.md  continuity_matrix.json  hook_variants.json  look_kit.md  animatic/（必做四段低清预演 + animatic_report.md）

├─ 03_preview/ round-01/ … round-NN/（sample_first5.mp4、sample_first5_B.mp4、check.md、check_B.md、确认项快照、changed_nodes.json 与变更记录）

├─ 04_assets/ selection/ needs.md（按需） director_decision.md  proof/（按需） reference_notes.md（可选）  icons/ fonts/ textures/ images/ bgm/ sfx/ vo/

├─ 05_audio/ doc/beatgrid.json  downbeats.md（重拍时间表）  bgm_source.*（原曲）  bgm.wav（剪裁淡出后）  sfx.wav  vo_sample.wav  mix_sample.wav  vo_sample_B.wav  mix_sample_B.wav  vo.wav  final_mix.wav

├─ 06_video/ index.html  compositions/scene-*.html  cache/manifest.json

├─ 07_qa/ frames/ review.md  metrics.json  video_feel_report.json  production_report.md  review_receipt.md  scene_cuts.json  ocr_readability.json

├─ 08_export/ master_16x9.mp4  vertical_9x16.mp4  cover_16x9_*.png  cover_9x16_*.png  publish.md

└─ 09_growth/ post_publish_review.md  experiments.json

```



---



## 十二、参考项目在各环节的落点



| 环节 | 采用 |

|---|---|

| 改写方案 / 结构 / 审片规则 | xiazhuo123456789/vibe-knowledge-video、LuZhong-Li/vibe-knowledge-video-skill、gnipbao/vibe-zhishi、wchhywizd/vibe-knowledge-interactive、HeyChengC/vibe-knowledge-film |

| 风格套系（44 套 / 47 款） | andyhuo520/vibe-knowledge、wangshuosss34/vibe-knowledge-director |

| 手绘/白板 MG | liangdabiao/whiteboard-teacher-video（rough.js） |

| 渲染底座 | heygen-com/hyperframes（默认）、remotion-dev/remotion（备选）、OpenMontage（知识库） |

| 组件/模板 | HyperFrames registry（约 450 块）、ali-abassi/remotion-templates、degueba/onda、RenderComp/free-remotion-templates、Remocn/remocn、av/remotion-bits |

| 动效规则 | OpenMontage hyperframes-animation、hyperframes-creative |

| 数学/原理可视化 | 3b1b/manim、ManimCommunity/manim、three.js、D3 |

| 提示词 | ZeroLu/awesome-seedance、geekjourneyx/awesome-ai-video-prompts、ofoxai/awesome-ai-video-prompts、OpenMontage seedance-2-0 / flux-best-practices |

| 音频素材 | wyzowl/sfx-kit、soundza/soundkit、duru-ai-cc0-bgm、CC0-1.0-Music、@remotion/sfx |

| 本地音乐生成 | ACE-Music/ACE-Step-1.5、YuE（备选） |

| 配音/对齐 | 本机 local_tts（Frank-V1 / IndexTTS 2.5）、faster-whisper / WhisperX、Kokoro / CosyVoice / F5-TTS / GPT-SoVITS（备选） |

| 图标/字体 | lucide、tabler-icons、iconoir、thesvg、google/fonts、noto-cjk、lxgw/LxgwWenKai |

| 运镜提示词 | Rylaispirit/cinematic-video-prompt-skill、sirioberati/ai-filmmaking-camera-control-seedance-2-5、yinxiaowai/awesome-ai-video-camera-movement-prompts 等 |

| 2026-12-18 按需求维度扩充 | 详见《Vibe知识大赏视频创作开源项目参考清单》第十九节（风格/画幅/画质/帧率/配乐/配音/音效/动效/运镜/转场）与第二十节选型速查 |



---



## 十三、本机就绪度（2026-12-16 核查）



- 已确认可用：Node v24.21.0、npm 11.19.0、Edge 159、ffmpeg 9.0.2、Python 3.12（Pillow 12.3 / numpy 2.3.5）。

- 已装技能：hyperframes / hyperframes-cli / hyperframes-registry、remotion-* 系列、media-use、openmontage-video-knowledge；OpenMontage 知识库在 `<OpenMontage 知识库>/.agents/skills/`。

- 已确认存在：本机 Frank-V1 参考音与 IndexTTS 2.5 q8 模型（`local_tts\`）。

- 尚未预装、首次开工前需准备：HyperFrames CLI（npx 拉取）、Remotion（备选，默认不用）、CC0 BGM/SFX 素材库落盘（首期前下载并做节拍分析）、ACE-Step（默认不依赖）。

- 未验证/按需再开：AI 生图/生视频通道（仅作可选补充，默认纯代码不调用）。



---



## 十四、你给文案后的启动方式



你给文案后，按以下顺序走，**不先问视频规格**：



1. **先出爆款改写方案（核心是叙事弧线）**：读你的文案 → 遍历本机素材与能力、Vibe知识大赏视频创作开源项目参考清单 → 给出 2–3 套改写方案。每套标明：**故事母题公式**（大家以为 A，但真相是 B；因为 C，所以 D；如果你正在 E，必须记住 F）、**主角/处境/欲望/阻力/代价**、**七拍叙事弧线**（Hook 0–3s → 常态代入 3–8s → 冲突打破 8.6s → 升级/代价 → 机制与画面证据 → 顿悟/记忆句 → 回扣/行动）、**张力/情绪曲线**、**冲突/画面证据/情绪转折/记忆符号**、**记忆符号 `memory_symbol`**（初始→形变→回报；开头/中段/结尾≥3 次；可截图/可口播）、**开场钩子 A/B**、口播适配、依赖来源与许可付费状态、成本、**六维制作分（叙事弧线力 30 / 钩子与传播力 20 / 画面证据与可视化动效潜力 20 / 记忆符号与回扣 10 / 口播·无口播适配 10 / 本机落地与成本 10）+ 传播力/留存评分（100）**，按 **爆款综合分 = 制作六维×70% + 传播力×30%** 排序，并**明确告诉你最推荐哪套及理由**。**缺关键叙事拍、无主角/欲望/阻力/代价或制作/传播<60 的方案不得推荐**。

   - 方案选项末尾有独立的 **`换一批`**，**之后**是独立的 **`自定义`**。对方案不满意就选 `换一批`：按文案重新遍历本机+清单、排除此前出现过的方案，给下一批同规格方案、评分与推荐，直到选定满意方案。

   - 每批在「叙事弧线类型 / 冲突类型 / 开场钩子类型 / 口播适配」中至少两项明显不同；每批至少 1 套强叙事弧线+强记忆符号+强画面证据方案；评分理由引用原文具体句/段与受众证据；自定义方案同样按六维+传播力评分、只有综合分最高者标推荐；付费/外部下载/未声明许可前另行征得你同意。

2. **出故事改写成稿给你确认**：按选定方案产出 `01_rewrite/narrative_arc.md`（故事骨架）、`retention_curve.md`（留存曲线）与 `rewrite.md`（逐句定稿：原意保留表、钩子 A/B、按七拍重排、句子重写、口播模式锁定、口播音色/无口播双模式纪律、记忆点 `memory_points[]`≥2 类且含金句或知识装置、记忆符号引用）。**交稿时我必须把 `rewrite.md` 的绝对落盘路径做成可点击链接发你**，并附 `narrative_arc.md`、`retention_curve.md` 的绝对链接与要点摘要；未报路径视为未交稿。**你确认后**才进入下一步；不满意就改稿或回阶段 0 换方案。若阶段 2 的「口播音色」选了与已确认改写稿相反的模式（无口播稿→要口播 / 有口播稿→不要口播），先回阶段 1 重写对应模式 `rewrite.md` 并重新确认，再回阶段 2 重确认时长/口播音色/背景音乐等。

3. **视频需求确认 9 项**：确认改写稿后，逐项弹选确认：

   1. 视频时长

   2. 视觉风格

   3. 画幅

   4. 画质

   5. 帧率

   6. 背景音乐

   7. 口播音色（含是否口播）

   8. 音效

   9. 交付物

   - 每题给 2–3 个按「爆款改写文案 + 已确认故事/改写稿 + 前面已选项」遍历本机素材与能力 + 参考清单匹配的候选；每个候选有 **来源、匹配理由、就绪/成本、五维评分（维度分+总分+推荐理由：内容契合30 / 口播无口播一致20 / 前后协同20 / 本机就绪15 / 效果成本15）**；弹题时明确最推荐哪个选项及理由。选项末尾先 `换一批` 再 `自定义`；`换一批` 排除本题已出现候选、从未出现里给 2–3 个 + 评分 + 推荐，池尽如实说明。推荐项置顶，可单步「采用推荐并下一题」，仍逐题展示、不跳题；`brief.md` 自动列与推荐不同的项及影响。

   - **背景音乐**：选定后立即分析 BPM/拍号/beats[]/全部 downbeats[]/能量峰并写 `beatgrid.json` + `downbeats.md`；**画面每变一次都必须落重拍（误差≤1帧、对齐率100%）**；用户音乐与确认时长不一致则剪裁/补足到确认时长并在剪裁处淡出（48kHz、样本级校验、1–2s 淡出、无爆音/超尾）。

   - **口播音色**：选项含不要口播（纯字幕）／Frank-V1／开源音色／仅关键段落；首选推荐必须与已确认改写稿口播模式一致；相反模式先回阶段 1 重写确认。

   - **时长下限**：弹时长前按已确认改写稿算最短可行时长（无口播 = 句数×2.2s + 安全余量；有口播 = 口播试配/语速估算 + 屏幕停留）；低于下限的候选标「冲突，不可直接选」；坚持更短须明确授权删减/合并句子并回阶段 1 改稿重新确认。

   - **付费/许可**：付费 API、外部下载/安装、未声明或自定义许可项目在选项标注，执行/下载前另行取得你的明确同意；未声明许可只作候选，不入成片。

   - **剪辑节奏、动效、镜头语法、运镜、转场不在 9 项里**（**音效已列为第 8 项、由你确认音效包**）：这些由阶段 3 的故事导演组基于 `narrative_arc.md`/9 项选择/音乐/音效方案/口播模式自动决策，写入 `director_plan.json`（节奏/镜头/立体电影感/声音设计），不拿技术题消耗你；你通过样片与成片意见调整。

   - 9 项选完后汇总 `brief.md`，你回「确认」后开始分镜。

4. **故事导演设计 → 全量资产深挖 → 音频 → 前 5 镜 A/B 样片 → 样片确认（直接进入全片）**：

   - 阶段 3：`facts.md` 字段化；`beatgrid`/`downbeats.md`；**先写 `02_story/dramatization_plan.json`（故事演出层：actor/desire/obstacle/visible_action/reaction/consequence/proof；`dramatized beat ratio≥70%`；3–5镜小场；`check_dramatization.py`）**；把 `narrative_arc.md` 翻成 `02_story/director_plan.json`（七拍落点、张力、记忆符号≥3次、剪辑节奏/动效/镜头语法/运镜/转场、立体/电影感、`sound_design`按第8项已选音效方案编排、口播双模式纪律）；`rhythm_plan.json`（每 10–15s 新悬念/证据/转折或奖励，每 20–30s≥1 留白重拍，前 5 镜尽量≥8.6s）；`storyboard.json`（每镜六问 + `narrative_purpose/gaze_target/subject_action/camera_move/lens/lighting/depth_layers≥3/memory_symbol_ref/change_events/shot_function/state_change/visual_intensity/shot_link` 等）**+ 由它生成的 `storyboard.md` 可读版**；`hook_variants.json` A/B；`look_kit.md`；**必做 animatic 四段低清预演**（不设新人工关口）。

   - 阶段 4（**工具链路由**）：按 7.1 先探测本机已装工具/版本与许可成本，按每镜实际场景选择主时间线+每镜引擎/混合路线（HyperFrames/Remotion/Three.js/Blender/Canvas 2D/WebGL/WebGPU 等），写 `toolchain_plan.json` 并对关键路线做 proof；缺工具/付费/公司授权先取得同意，否则走 fallback。再按文案+故事+9 项需求列 `needs.md`，优先复用 Look Kit，再对 **全量 340 仓 + 本机/registry** 同池检索、拆具体组件、按**电影感与立体感增益 30 / 叙事与镜头节奏适配 20 / 风格母题统一 15 / 可控性与可组合 15 / 记忆点与回扣 10 / 落地成本 10** 六维评分；许可/付费先过资格门槛；eligible 最高分为 primary + backups + fallback，并做小样 proof；写 `selection/`（含 `scan_coverage.json`）；只把选中资产落 `04_assets/`。优先强化空间纵深、光影质感、镜头运动、记忆符号与叙事证据的资产；静态卡片不做整镜画面。

   - 阶段 5：`bgm.wav`/`sfx.wav` 全量；有口播时先按前 5 镜总时长试配 `vo_sample.wav`/`mix_sample.wav`（B 版差异时 `vo_sample_B.wav`/`mix_sample_B.wav`）；锁定后阶段 8 补全 `vo.wav`/`final_mix.wav`。

   - 阶段 6：出 **A/B 双版前 5 镜样片**（`sample_first5.mp4` / `sample_first5_B.mp4` + `check.md` / `check_B.md`），时长=各版前 5 镜 duration 之和（**不固定 10 秒**）；前 5 镜须走完七拍弧线前三拍且留 open loop；**两版均需 pass 重拍 100%、镜头语法、立体/电影感、记忆符号、反幻灯片**；交样片必须报两版绝对路径+可点击链接；未报视为未交样片。

   - 阶段 7（仅按需）：**不再逐项复核9项**。你确认样片采用某版后直接进入阶段8；只有你提出修改时才按变更映射重做并重出受影响样片（新 `round-NN`）→ 重新发落盘回执 → 关口4再确认；故事/弧线问题回阶段0/1重写确认。

5. **才出全片**：补全口播 `vo.wav`（逐句哈希缓存）并混出 `final_mix.wav` → 用阶段 4 选好的资产/组件+Look Kit + 音频/依赖缓存 → **按 `toolchain_plan.json` 组装主时间线/嵌入 Three.js/Blender 预渲素材并分镜编码与逐帧渲染**（只重渲失效镜头、记录引擎版本与 fallback）→ 多轮审片（含叙事弧线/立体/电影感/口播双模式/记忆符号/重拍对齐检查）→ 交付全套：横竖 MP4、**每版 2–3 张封面候选（含 A/B 双主推各 1 张 + 备选）**、`publish.md`（3 个标题候选 A/B 双主推 + 备选；以「Vibe知识大赏」开头 + #vibe知识大赏 @抖音科技；置顶评论 CTA）、`09_growth/experiments.json`、出处清单、QA 报告（`video_feel_report.json`+`production_report.md`）、工程源码；可选交付 15 秒高能切片/动态封面/animatic。封面由我根据已确认改写文案 + 视频成片生成，**复用成片记忆符号/母题**，风格、画幅、画质均与对应成片版本匹配。

6. **发布后复盘（阶段 11）**：发布 24–72h 后按 `experiments.json` 采集 2s 跳出/5s 完播/完播率/平均播放/互动/封面点击，写 `09_growth/post_publish_review.md`；把有效结论回写 `look_kit.md`、叙事母题/记忆符号库、钩子库与模板；下一支从阶段 0 重走流程。





---



## 十五、重点开源项目接入工作流（v1.4，2026-12-18）



> 原则：这些是**可选/受控依赖**，不是装不上就跑不了的硬依赖；采用前按阶段4的**许可/付费/本机探测**规则；缺工具/未获批必须走 fallback，不得假装可用，也不得为使用工具而使用。清单编号对应《Vibe知识大赏视频创作开源项目参考清单》v2.0。



| 接入位置 / 产物 | 项目（VK） | 具体接入方式 | 许可/未就绪 fallback |

|---|---|---|---|

| 阶段0/2/3 风格与电影感参考 | **Cinema DNA（VK-320）** | 作为 `visual_style` / `director_plan` 的**风格参考与分镜灵感**（机位/光线/色彩/胶片质感/三联-九镜分镜模板）；具体镜头仍要落 `storyboard.shot_link`/`depth_layers`/`lighting` 与 proof；不整仓复制 | 未声明许可：只作参考/灵感，不直接安装/复制进工程；用 `mg-styles-15`/`reelmimic`/本机 preset/OpenMontage gallery 替代 |

| 阶段2 口播音色候选池 | **VoxCPM（VK-331）/ LuxTTS（VK-332）/ sopro（VK-333）/ ZONOS3-Mini（VK-334）/ yovoice（VK-335）** | 加入「口播音色」第 7 项的开源候选池（Frank-V1 仍默认本机已就绪）；必须按选项规则给来源/许可/成本/评分；选中后先做短句试配/`vo_sample` 音色 proof，再用于全片；yovoice 也可参考本地多轨音频/配乐实验 | 安装/下载/模型权重先确认；未获批/显存/速度不达标→用 Frank-V1（本机）或清单现有 Kokoro/CosyVoice 等已获批方案 |

| 阶段3 分镜/连续性/参考片拆解 | **dsh-video-storyboard（VK-307）** | 已安装该 DSH 插件时，对参考片/竞品/样片生成「分镜图 + 带时间码文本 + 音频包络」用于 **6.2.1 镜头缝合与连续性审片/竞品拆解**，存 `07_qa/ref_storyboards/`；用于辅助检查，不替代主 `storyboard.json` | Apache-2.0；未安装不自动装；fallback：PySceneDetect/ffmpeg 抽帧 + WhisperX + 人工分镜表 |

| 阶段3 导演/风格技能库 | **FireRed-OpenStoryline（VK-338）** | 参考其 **Style Skills / LLM planning / 人机协同**结构：把可复用的风格与叙事规则拆进 `look_kit.md`（签名镜头/色彩/光线/衔接 recipe）与 `director_plan.visual_grammar`；不把整仓直接当运行时 | Apache-2.0；只作架构与工作流参考，不要求直接跑；不可用时保持本工作流自身 `look_kit/director_plan` |

| 阶段3/8 预渲染审查与交付门 | **runesleo/claude-video-kit（VK-308）** | 借鉴其 **brief/script → review receipt → 成片**：在阶段8渲染前生成 `07_qa/review_receipt.md`（锁定项/版本/连续性/9项/工具链/未解决项为空才渲染）；若使用其本地 Remotion fallback 示例，按工具链规则检查依赖/许可/proof | MIT；无该工具也要按 receipt 模板自查；不强制装 Node/Remotion 依赖 |

| 阶段4 工具链 / 多引擎 | **fframes（VK-312）/ kinetograph（VK-313）/ VideoFlow（VK-314）** | 加入 7.1 的 `master_engine`/`shot_routes` **备选**引擎；须真实探测本机安装/版本与许可，按场景在快速程序化渲染/Agent 批产/Web 可移植时，与 HyperFrames/Remotion 做同镜头对比+0.5–2s proof；写入 `toolchain_plan.json` 与缓存依赖 | MIT/Apache-2.0；未安装/未获批或 proof 失败→fallback HyperFrames/Remotion；不替代默认路线，不为新鲜度选型 |

| 阶段4/8 强立体/电影质感 | **pmndrs/postprocessing（VK-325）** | 当 `shot_routes` 使用 Three.js 时，作为后期处理默认候选（Bloom/景深/SSAO/色差/噪声/调色）；写入 `director_plan.cinematic_depth` 或 Three.js 子路线，用 proof 验证质感/性能 | Zlib；未装/性能不足→轻量自定义 shader 或 2.5D 分层；无 Three.js 路线时不需要 |

| 阶段8–9 真实切点/韵律 QA | **PySceneDetect（VK-326）** + **TransNetV2（VK-327）** / **OmniShotCut（VK-328）** | PySceneDetect 作为已安装时的默认切点检测；TransNetV2/OmniShotCut 作二次复核；输出 `07_qa/scene_cuts.json`，与 `downbeats/change_events/storyboard` 比对，检查漏切/多切/切点是否落重拍及镜头节奏 | BSD-3/MIT；未安装→ffmpeg scene detect + 抽帧 + 人眼复核；任何安装先获同意 |

| 阶段9 字幕/文字可读性 QA | **PaddleOCR（VK-330）/ Tesseract（VK-329）** | 对成片抽帧/字幕做 OCR，输出 `07_qa/ocr_readability.json`：缺字、裁切/溢出、安全区、与 `copy_lines`/关键数字不一致；PaddleOCR 主，Tesseract 轻量 fallback | Apache-2.0；识别不稳/未安装→人工抽帧复核；OCR 不替代人工审片 |

| 阶段8–9 镜头连续性资产/衔接参考 | 现有 P06 `gre/diaporama`、`jdnichollsc/seam`、`yaojie-shen/AutoTransition`、`gl-transitions`；**FireRed** Style Skills | 作为 6.2.1 `shot_link` 的**实现/参考**：匹配形状/颜色/运动转场、前景遮挡/动作切、跨镜 signal；用于 `shot_link` 的 primary/secondary link 与 transition 选择，不把它当“万能转场特效” | 安装/许可按阶段4；无合适转场时用硬切 + 动作/形变/声音桥 + `continuity_matrix` 设计解决，不允许无锚点硬切 |

| 阶段0/4–8 可选 AI 补充镜头 | **Wan2.2（VK-323）/ LTX-2（VK-324）** | 仅当用户明确同意、已评估下载/显存/时间、并标注为可选补充镜头时；写入 `brief.md`/`toolchain_plan.external_tools`；生成内容按事实/授权/角色连续性检查 | Apache-2.0；未批准/算力不足→不用 AI，走纯代码/Three.js/Blender 预渲（若可用）；不进入默认选项 |



**使用顺序**：阶段3 先落 storyboard/continuity → **分镜落盘回执 + 关口3** → 用户确认采用 → 阶段4 导演主导参考资产/工具链路由（开源仅参考；按上表按需启用）→ 阶段5 音频 → 阶段6 样片 → **样片落盘回执 + 关口4** → 9项确认循环 → 阶段8 `review_receipt` → 渲染/`scene_cuts` → 阶段9 OCR/连续性/审片 → 交付。

