---
name: vibe-knowledge-video-workflow
description: Vibe知识大赏 知识短片/知识视频创作的全流程工作流。用户给文案要做知识短片、知识动画、科普视频、Vibe知识大赏 风格成片，或说"按 Vibe知识大赏 工作流做视频"时先加载本技能。覆盖：先出爆款改写方案（2–3 套，遍历本机素材与能力+开源参考清单，每套含结构、视觉母题链、钩子、口播/无口播适配、来源/许可与付费、成本、五维评分并引用原文证据，明确最推荐；方案末尾先换一批后自定义）→ 改写稿确认（报绝对落盘路径）→ 视频需求确认 14 项（时长/风格/画幅/画质/帧率/配乐/配音/音效/剪辑节奏/动效/镜头语法/运镜/转场/交付物；逐项弹选，候选带来源/理由/就绪成本/许可付费状态+五维评分并明确最推荐，末尾先换一批后自定义并排除已出现候选）→ 事实核查+导演设计+shot-first 分镜（含 rhythm_plan、卡点前置 beatgrid：BPM/拍号/beats[]/全部 downbeats[] 重拍表、能量峰、视觉峰值；画面每变一次都必须落重拍）→ 资产组件准备（按当前文案+需求对开源清单全量 306 仓+本机候选做视频感六维评分选优+小样验证）与音频轨（配音先按前 5 镜样片段试配）→ 前 5 镜冷开场样片（反幻灯片必过项，报绝对落盘路径）→ 样片后重走 14 项确认循环直到锁定 → HyperFrames 全片渲染（video_feel_report≥80、反幻灯片硬门槛、缓存清单）→ 交付包（横竖 MP4、每版2–3张匹配封面候选+主推、QA、源码）。阶段10含标题/封面 A/B 双主推与 experiments.json；阶段11发布后复盘回写 Look Kit。触发词：Vibe知识大赏、知识视频、知识短片、知识动画、科普视频、爆款改写、改写方案、前5镜样片、逐项确认。
---

# Vibe知识大赏 · 爆款视频创作工作流

## 何时用

用户要制作 Vibe知识大赏 风格知识短片（或说"做一条知识视频/知识动画/科普短片"），或给出一段文案要求按 Vibe知识大赏 工作流创作时，加载本技能。

配套资料（`references/`，另有工作区原件）：
- `references/workflow.md` —— 完整工作流方案（逐维度细则、提示词模板、硬验收门槛、反幻灯片硬门槛）
- `references/Vibe知识大赏视频创作开源项目参考清单.md` —— 306 个规范仓库的开源参考清单（原 18 节 + 十九节 95 个按需求维度增补 + 二十节选型速查）

> 任何视频任务仍须先加载 `openmontage-video-knowledge` 并按其路由读知识包；实际渲染用 `hyperframes` / `remotion-*` / `media-use` 等 DSH 技能。

## 铁律

1. **改写前置**：收到文案后的第一件事是**先出爆款改写方案**，不是先问视频需求。每批 2–3 套，附评分、口播适配、推荐；选项末尾先是独立的 `换一批`，之后是独立的 `自定义`；可一直换到用户选定满意方案。
2. **改写稿确认后才做视频需求确认**：按选定方案写出 `rewrite.md`，用户确认改写稿之后，才进入 14 项视频需求确认。
3. **先样片，后全片**：先出 前 5 镜冷开场样片；样片后**再走一遍 14 项确认**；不变项确认放行，变更项换选项或自定义重选，**任何变更都重出样片**，直到用户对样片满意且不再改任何确认项，才解锁全片。
4. **默认路线**：推荐 A 纯代码·无字幕旁白·字幕即解说（HyperFrames 逐帧渲染，合成/CC0 配乐 + 事件拟音，成本≈0）。B 代码+配音（默认 Frank-V1 / IndexTTS 2.5）、C 代码+AI 生成片段、D 歌曲模式均为选项，**不自行默认**。是否配音/配乐在 14 项确认中定；默认不调用付费 AI 生视频。
5. **一份分镜表是唯一事实来源**：`storyboard.json` 驱动画面、字幕、音效、动效、运镜、转场、审片与发布包；改哪镜只重渲哪镜。
6. **付费与许可红线（不占 14 项确认）**：默认纯代码 + 本机已装技能/素材 + CC0/已授权；任何方案或候选用到**付费 API**（AI 生图/生视频/TTS/音乐等）、**需下载外部素材/模型**或**「未声明/自定义许可」项目**时，必须在方案/选项的「依赖与成本」「许可与付费状态」里标明费用、下载量、许可风险，并在执行/下载前取得用户明确同意；未声明许可只作候选与灵感，未经同意不得进入 `04_assets/` 或成片；每个进入成片的素材/模型记录在 `00_input/授权与来源.md` 或 `brief.md`。
7. **无页眉、无页脚**：视频画面不设页眉/页脚或常驻顶部/底部信息栏——不放大标题顶栏、栏目名/系列名、期号、页码、日期、账号/Logo 水印、版权条、口号条、固定装饰边框/底栏；画面只呈现当屏内容。字幕按安全区显示，**是内容字幕不是页脚装饰**；确需标题/关键词时作为当屏叙事元素入场/退场，不常驻。
8. **视频感（反幻灯片）红线**：画面不是「一句一屏 + 文字淡入」。每镜必须写 **景别/构图/主体动作/背景运动/视觉落点/文字角色**；剪辑有长度变化与峰值（平均镜长 2.2–3.5s、镜长标准差 ≥0.6s、每 8–12s 一个视觉峰值）；**连续相同景别/构图 ≤2 镜、连续静态机位 ≤1 镜、任意连续无可感知运动 ≤1.5s**；每镜 **≥2 个运动层**（主体/镜头/背景/图形/粒子中至少两层）；纯文字卡占成片时长 **≤25%**（高密度 ≤35% 须注明）；声音驱动剪辑（主转场 whoosh/riser、视觉峰值 hit/riser、关键动作 foley）；成片 `video_feel_score ≥80`（口径见硬门槛）。**切镜 ≠ 切句**：句子可跨镜，每句可读停留仍 ≥2.2s。

9. **阶段 4 全量资产挖掘与视频感评分**：除自动匹配本机能力与参考素材外，必须按当前文案+14 项需求对开源清单**全量 306 个仓库**做能力检索、深读拆解，与本机/registry 候选同池做**六维评分**（视频感增益30/镜头节奏适配20/风格母题统一15/可控性与可组合15/记忆点峰值10/落地成本10；许可/付费为资格门槛），取 eligible 最高分做 primary + backups，留 selection/ 记录与小样 proof；不得仅用常用库、星标 top 或本机就绪默认胜出。

10. **传播力与 A/B 迭代**：阶段 0 按**爆款综合分 = 五维制作分×70% + 传播力/留存评分×30%**排序（传播力 100：受众清晰20/钩子留存30/情绪转述25/互动收藏25；制作或传播<60不得推荐）；阶段 1 写留存曲线、`memory_points[]`≥2类、钩子 A/B；阶段 3 做 `hook_variants.json`、`look_kit.md`、`change_budget`+留白重拍、必做四段 animatic；阶段 6 出 A/B 双版前 5 镜样片；阶段 10 标题/封面 A/B 双主推 + `publish.md`/`experiments.json`；阶段 11 发布 24–72h 复盘回写 Look Kit；阶段 2 推荐项置顶可单步采用但逐题不跳。

## 阶段 0 · 爆款改写方案（先于一切确认；关口 0）

收到文案**先不进入视频需求确认、不写分镜、不写提示词、不建工程、不渲染**。先读文案，遍历**本机素材与能力 + Vibe知识大赏视频创作开源项目参考清单**，给**2–3 套改写方案**。

### 遍历来源
- **本机素材与能力**：HyperFrames `frame-presets` 13 套、OpenMontage visual-style gallery 5 套、`palettes` 9 套、本地字体（NotoSansSC / NotoSerifSC / 楷体 / 文楷等）、图标（Lucide/Tabler 等）、3D 资产、`local_tts` registry（Frank-V1）、`hyperframes-media` 内置 BGM/SFX、OpenMontage `hyperframes-animation` 规则与 blueprints、`transitions` 目录、本地工具链（Node/ffmpeg/Python/Edge/HyperFrames/Remotion 技能）；可用改写规则：xiazhuo123456789/vibe-knowledge-video 的 `structure-bible.md` / `copywriting-rules.md` / `visualization-design.md`、gnipbao/vibe-zhishi 的 10 秒开头、wchhywizd/vibe-knowledge-interactive 的互动式反常识开场、HeyChengC/vibe-knowledge-film 的导演分镜表、LuZhong-Li/vibe-knowledge-video-skill 的带旁白规范、OpenMontage narration 等。
- **Vibe知识大赏视频创作开源项目参考清单**：`references/Vibe知识大赏视频创作开源项目参考清单.md` 全部条目（结构规则、钩子模板、动效组件、转场、配音、音乐音效、素材、整条流水线等）。

### 每套方案必须写清（缺一不可）
`方案名`（纯名称）、`核心思路`、`结构编排`（逐段：冷开场钩子→悬念/母题→三段递进→反直觉转折→现实落点/收束）、**`视觉母题链`**（1 个贯穿母题 + 它在各段如何 `motif_before → motif_after` 地变形/推进/收束）、**`视觉峰值规划`**（每 8–12s 的峰值内容与承载方式）、`开场钩子示例`（1–3 个 0–3s 句）、**`口播适配`（必须明确：适合有口播 / 适合无口播 / 两可 + 理由）**、`依赖与来源`（本机哪套预设/文件或开源哪个项目；**标注许可与付费/下载状态**）、`优点 / 风险`、`制作成本`（时长、难度、算力；付费 API/外部素材另标费用）、`五维评分与总分`（**评分理由必须引用文案具体原句/段落**）。

**方案差异度**：同批 2–3 套必须在「结构骨架 / 开场钩子类型 / 口播适配（有口播·无口播·两可）」三项中**至少两项明显不同**；`换一批` 新批次同样满足且与已出现过的方案保持差异。

**防幻灯片约束**：纯文字堆叠型改写方案不得标「推荐」（除非用户明确要求极简字幕流）；每批至少 1 套「镜头驱动方案」（母题可变形、有 8–12s 视觉峰值与镜头变化空间）。

### 评分（100 分制，统一口径）
| 维度 | 满分 | 看什么 |
|---|---|---|
| 钩子抓取力 | 25 | 0–3 秒反常识/悬念/利益点强度；首句 0.5s 可读 |
| 结构与节奏适配 | 25 | 是否符合冷开场→悬念→三段递进→反转→落点；60–180s 密度；有无疲软段 |
| 可视化 / 动效潜力 | 20 | 母题可动性 8 + 镜头变化潜力 6 + 视觉峰值设计 6；能否用代码图表/3D/公式/粒子/动效演绎；是否省素材 |
| 口播 / 无口播适配度 | 15 | 标注的模式与文本是否匹配（无口播每句独立上屏；有口播口语顺、屏幕不念稿） |
| 本机落地与成本 | 15 | 本机素材/技能复用度、渲染耗时、付费调用、版权风险 |

每套方案逐维度打分 + 总分；**另做传播力/留存评分（100 分）**：受众清晰与场景匹配 20 / 钩子与留存曲线 30 / 情绪唤起与可转述性 25 / 互动收藏动机 25（均需受众/文案证据）；**爆款综合分 = 制作五维总分×70% + 传播力留存评分×30%**，按综合分从高到低排序；**第 1 名标「推荐」，并明确说「最推荐的是哪个方案」及推荐理由**。展示三类分数（制作分、传播分、综合分）与证据；**制作或传播分<60 不得推荐**（用户明确指定时如实说明风险）。评分理由引用文案原句/段落，不能只写“感觉强/很稳/容易火”。

### 选项与「换一批」（强制）
- 用交互选项弹给用户选（一次一题）。候选项只写**纯方案名**（可带「推荐」标记与简短理由）；**任何候选项前不加「换一批」前缀**。选项列表末尾并列两个独立选项：**`换一批`** 与 **`自定义`**。
- 用户选 `换一批`（都不满意）时：**再次根据文案内容遍历本机素材与能力 + Vibe知识大赏视频创作开源项目参考清单，按相同要求（2–3 套、字段齐全、五维评分、口播适配、推荐）给出下一批方案选项**；**排除此前已出现过的方案**（记在 `00_brief/options_seen.json` 的 `rewrite_scheme` 下）。可反复 `换一批`，**直到用户选定满意方案**。未出现过候选不足时如实说明并给自定义/扩充方向选项。
- 用户选 `自定义`：按用户意见形成自定义方案（同样补齐五维评分、口播适配与评分理由；**仍按同一评分标准排序，只有最高分标「推荐/最推荐」**，自定义方案得分低时如实说明分数、风险与差距，不得自动称其“推荐”）。
- 选定结果写入 `01_rewrite/schemes.json`。

## 阶段 1 · 爆款改写成稿与确认（关口 1）

按选定方案改写原文案，产出 `01_rewrite/rewrite.md`，必须包含：
1. **原意保留表**（原句→保留/改写为/位置；用户要求不删句时逐句可追溯，`coverage.json` 登记）；
2. **开场钩子 A/B**：2–3 个不同类型（反常识/悬念/利益/身份），标 A/B/C 并说明推荐；A/B 对应阶段 6 的 A/B 样片对照；
3. **结构重排**（按选定方案逐段成稿，标注估算时长；最终时长在随后需求确认中定，分镜按确认时长重排时间码）；
4. **句子重写**：长句拆短、书面改口语、一个具体比喻用到底；数字保留精确值并补口径/出处；
5. **口播适配落实**：无口播——每句必须上屏，标注预计停留（≥2.2s）与拍点；有口播——分「口播稿」与「屏幕文案」两列，口播说逻辑与情绪，屏幕只留关键词/数字/金句；
6. **逐条改写说明**（依据哪条规则/为何适配所选口播模式）；
7. **收尾金句** + 封面/标题候选（标题以「Vibe知识大赏」开头）；
8. **待核查清单**（数字/年份/人名/结论）；
9. **口播模式锁定**：记录本次落定的口播模式（`有口播` 或 `无口播`），与选定方案「口播适配」一致；
10. **节奏提示**：每段/每句标注节奏角色 `[起势/推进/加速/爆点/留白/收束]`，供阶段 2 剪辑节奏与阶段 3 分镜使用。
11. **目标受众与留存曲线**：`01_rewrite/retention_curve.md`（或 `rewrite.md` 专节）：时间/句段→观众此刻的问题→答案/奖励→新钩子/下一段期待→对应改写句/镜头；覆盖 0–3s、3–8s、8.6s 点题、每 15–20s 新钩子或奖励、结尾回扣/CTA；开头写清目标受众与观看场景。
12. **记忆点 `memory_points[]`**：至少 2 类：①反常识金句；②可截图知识装置（清单/模型/公式/流程图）；③贯穿视觉母题/签名装置；④首尾回扣；必须包含①或②至少一种，供分镜 `memory_point_refs` 引用。
13. **钩子 A/B 变体草稿**：A/B 钩子的文案与口播适配差异带入阶段 3，由 `02_story/hook_variants.json` 固化前 5 镜覆盖字段供阶段 6 真实样片对照。

**改写稿交用户过目确认后才进入阶段 2**：交稿时必须在同一条消息给出 `rewrite.md` 的**绝对落盘路径**并做成可点击 Markdown 链接（如 `[rewrite.md](<D:\...\01_rewrite\rewrite.md>)`），附要点摘要（原意保留、钩子候选、估算时长、口播模式、待核查清单）；未报绝对路径视为尚未交稿，不得要求确认。确认 → 下一步；不满意 → 按反馈改 `rewrite.md` 再确认，或回阶段 0 换方案。

**口播模式切换回退规则**：若阶段 2「配音」选了与已确认改写稿相反的模式（无口播稿→要配音 / 有口播稿→不要配音），不得直接继续：先回阶段 1 按新模式重写 `rewrite.md`（有口播：分「口播稿/屏幕文案」两列；无口播：全部句子可上屏并重算最短可行时长），重新确认改写稿，再回阶段 2 重确认时长/配音/音效等受影响项。

## 阶段 2 · 视频需求确认（14 项，逐项弹选；关口 2）

**前提：改写稿已确认。**

### 交互方式（强制）
- 一题一题弹交互选项，不是一次贴一张确认单。有交互控件（选项卡片/`ask_user_question` 式单选）就用控件；纯文字环境逐题发问。
- 每题给**2–3 个按「爆款改写文案内容 + 已确认改写稿 + 前面确认项已选结果」遍历本机素材与能力 + Vibe知识大赏视频创作开源项目参考清单匹配的候选**；每候选标注：**来源**（本机哪套/哪个文件，或开源清单哪个项目）、**匹配理由**、**是否本机就绪**、**预估成本/耗时**、**许可与付费状态（本机就绪/CC0/需安装/需付费/未声明许可）**，并**逐项打分**（维度分 + 总分 + 评分理由）；按总分排序，**第 1 名标「推荐」**；**弹题时明确告诉用户最推荐的是哪个选项及理由**，并展示选项评分表。
- **候选项只写纯候选名**，前不加任何「换一批」前缀；选项列表末尾固定并列 **`换一批`** 与 **`自定义`** 两个独立选项。示例：`A（推荐） | B | C | 换一批 | 自定义`。**14 项全部如此，无一例外。**
- **`换一批` 语义**：对当前给出的选项都不满意时选它。**同样根据文案内容 + 已确认改写稿 + 前面确认项已选结果，再次遍历本机素材与Vibe知识大赏视频创作开源项目参考清单重新打分**；**排除本题此前已出现过的所有候选**（首轮 + 历次换一批，记录 `00_brief/options_seen.json`），从**未出现过**的候选里给最匹配的 2–3 个 + 其中推荐项（这批里匹配分最高者，附匹配理由）；不随机抽、不重复已展示候选。未出现过候选不足 3 个：有几个给几个并说明接近池尾；一个都没有：如实告知候选池已穷尽，并给 `自定义` 或扩充来源/放宽条件的选项。`换一批` 不消耗确认、不改已确认项。
- 每题用户选定后复述一句再弹下一题；未拿到当前题明确选择不得跳题、不得开始创作。**低摩擦但逐项**：每题推荐项置顶高亮，可单步选「采用推荐并下一题」；仍逐题展示、不跳题；其他候选注明与推荐不同的影响；`brief.md` 自动列与推荐不同的项及影响。
- 14 项选完后汇总成一行 `brief.md` 摘要回给用户，用户回「确认」后进入阶段 3。时长低于改写稿承载下限且未授权改稿确认时不得锁定进入阶段 3。

### 视频需求选项评分标准（100 分制，14 项统一口径）

| 维度 | 满分 | 看什么 |
|---|---|---|
| 爆款改写文案内容契合度 | 30 | 与已确认改写稿主题、信息点、语气、观众对象是否对得上 |
| 与改写稿口播/无口播模式一致度 | 20 | 与已确认的有口播/无口播适配（无口播看字幕可读；有口播看音色气质、不抢画面） |
| 与前序已选项协同度 | 20 | 与已选时长、风格、画幅、画质、帧率、配乐、配音、音效、剪辑节奏、动效、镜头语法等是否搭配统一 |
| 本机素材与能力就绪度 | 15 | 本机已有预设/文件/模型/技能可直接复用程度 |
| 成片效果 / 成本耗时 | 15 | 对爆款效果（抓取力、节奏、质感、视频感）的贡献相对渲染/算力/授权成本 |

每候选逐维度打分 + **总分（100 制）** + 一句评分理由，按总分从高到低展示；**第 1 名标「推荐」，明确说「最推荐的是哪个选项」及理由**。`换一批` 给出的下一批同样必须五维评分 + 标推荐 + 给最推荐结论。用户仍可任选、换一批或自定义。

### 14 项（固定顺序）
1. **时长** —— **弹题前先按已确认改写稿算最短可行时长**（无口播 = 句数×2.2s + 开场/收尾安全余量；有口播 = 口播稿试配/语速估算 + 屏幕停留），默认 **60–180s**，只在 ≥ 下限的候选里给 2–3 个 + 推荐，同时给**建议镜头数 / 平均镜长 / 视觉峰值间隔**；低于下限的时长标「冲突，不可直接选」。低于下限时须说明会违反的硬门槛（100% 上屏 / 每句停留 ≥2.2s），并要求用户明确授权删减/合并句子 → 回阶段 1 改 `rewrite.md` 重新确认后，才能锁定该时长。可自定义任意秒数（区间外先说明影响）。
2. **风格** —— 本机 13 套 Frame 预设（Biennale Yellow、BlockFrame、Blue Professional、Bold Poster、Broadside、Capsule、Cartesian、Cobalt Grid、Code editorial、Coral、Creative Mode、Daisy Days、Editorial Forest）+ OpenMontage gallery 5 套（瑞士网格、Saul Bass、Neville Brody、Game Boy Color、HeyGen AI Video）+ 色板 9 套（dark-premium、neon-electric、jewel-rich、pastel-soft、warm-editorial、bold-energetic、clean-corporate、monochrome、nature-earth）+ Vibe skill 44/47 套；**每候选标运动人格（锐利几何/机械 HUD/胶片颗粒/手绘有机/3D 电影感/社论杂志）与空间深度（扁平/2.5D 视差/3D/混合）**；给 2–3 个 + 推荐。写入 `visual_style.md` 的 `motion_personality`、`spatial_depth`、`texture`。
3. **画幅** —— 16:9 / 9:16 / 1:1 / 4:3 / 3:4；**每候选带构图策略**（16:9 横向镜头/分屏/左右调度；9:16 纵向堆叠/竖向推进/安全区）；推荐 16:9 主片 + 9:16 衍生；主片与竖屏分别给安全区/重排方案，不粗暴裁剪。
4. **画质** —— 1080p 标准 / 1080p 高码率（推荐）/ 4K；运动镜头默认高码率、防色带/运动糊；可自定义分辨率/码率/编码。
5. **帧率** —— **按运动强度推荐**：大量运镜/粒子/3D/快速推拉 → 60fps；文字为主/极简/静态 → 30fps；24fps 仅刻意电影感；可自定义；60fps 渲染成本先说明。
6. **配乐** —— 本机 HeyGen 曲库检索 → 无凭证回落 CC0/用户指定；本地 Lyria→MusicGen；ACE-Step 1.5、YuE2；CC0 曲库（duru-ai-cc0-bgm、SoundSafari/CC0-1.0-Music、soundza/soundkit 25 条垫乐）；用户曲目；**候选标注 BPM + 能量曲线/段落（intro/build/drop/break/outro）**，优先有明确起伏/drop 的曲；给 2–3 个 + 推荐。**选定后立即分析 BPM（每分钟拍数）、time_signature、beats[]、downbeats[]（逐条列出每个重拍 bar_index/time_sec/timecode，另导出 `downbeats.md`）、onset、能量峰 → `05_audio/doc/beatgrid.json`；画面每变一次都必须落重拍、误差≤1帧；换配乐重算重排重出样片。用户自带音乐与确认时长不一致：剪裁/循环补足到确认时长并在剪裁处淡出（见阶段 5 硬规则）。纯 loop 曲只适合明确选择的沉浸/极简路线。**
7. **配音** —— 不要配音（无口播稿时推荐）／Frank-V1（本机 IndexTTS 2.5）／开源音色（Kokoro-82M、CosyVoice、F5-TTS、Fish-Speech、GPT-SoVITS、ChatTTS、VibeVoice、WhisperSpeech 等）／仅关键段落配音；**首选推荐必须与已确认 `rewrite.md` 的口播模式一致**；要配音时加**表演风格（冷静讲解/高能/故事叙述）+ 语速/情绪/停顿感**；可自定义。若选与已确认改写稿相反的模式（无口播稿→要配音 / 有口播稿→不要配音），不得直接继续：先回阶段 1 重写对应模式并重新确认。
8. **音效** —— 改为**声音设计包候选**：「电影冲击包」（whoosh/riser + hit + foley）／「克制 UI 包」（pop/ping/click/typing）／「拟真环境包」；来源：本机 `hyperframes-media` 内置 19 cue（whoosh、whoosh-short、whoosh-cinematic、impact-bass-1/2、riser、glitch-1/2/3、pop、ping、click、click-soft、key-press、typing、chime、notification、sparkle、error）+ HeyGen 音效库 + Tone.js + CC0 包（sfx-kit 320、soundkit 250、free-sfx-library 7,863、@remotion/sfx）+ MMAudio/Stable Audio Small-SFX/ThinkSound/foleydiff；可自定义；**主转场必 whoosh/riser、视觉峰值 hit/riser、关键动作 foley、留白可环境底噪；每拍 ≤1–2 个主 SFX**。
9. **剪辑节奏（新增）** —— 给 2–3 个节奏方案 + 推荐：**① 三幕递进·疏密相间（通用推荐）**：0–10s 快切钩子 1.2–2.2s/镜 → 展开 2.5–3.5s/镜 → 转折/爆点 0.8–1.8s/镜 → 收束 3.5–5s；每 8–12s 视觉峰值、每 20–30s 主转场；**② 高能信息流**：平均 1.8–2.4s/镜、峰值 6–8s；**③ 沉浸慢推**：3.5–5s/长镜 + 持续缓推/视差/移焦，靠景别与空间层次；可自定义。**禁止全片镜长同一档；镜长标准差≥0.6s、最长镜≤5s（慢推≤6s）；切镜≠切句**；写入 `02_story/rhythm_plan.json`；**所有离散画面变化（切镜/转场中点/主视觉事件起点）必须对齐 `beatgrid.downbeats[]` 重拍，误差 ≤1 帧；选曲时核对重拍间隔目标 1.5–3s**。
10. **动效** —— 改为**动效编排方案**候选：①「持续层+入场层+形变层」（推荐：每镜 ≥2 运动层，入场后保持缓动/视差/粒子/形变）；②强强调/弹跳入场；③数据生长+路径描画+粒子；④极简留白（需配空间/运镜）；来源 OpenMontage `hyperframes-animation` 原子规则与 15 blueprint + 开源动效库（GSAP、anime.js、motion、Lottie、Rive、pixi.js、three.js、rough.js、manim、Remotion 模板等）；可自定义。**每镜 `motion_layers` ≥2（主体/镜头/背景/图形/粒子中至少两层）；同屏层次 ≤3；入场后不得全静止**；写入 `motion_verbs` / `motion_plan` / `motion_layers`。
11. **镜头语法（新增）** —— 给 2–3 个方案 + 推荐：①动态编辑/杂志式（网格破坏重组、大字与色块硬切、局部放大、资料卡穿插）；②电影叙事式（远景建立→中景解释→特写强调→机位/视角转换）；③图解轴测式（等距/轴测、流程拆解、爆炸视图、数据生长、局部放大）；④2.5D 空间漫游（前景/主体/背景/粒子分层+相机平移/推进/视差+少量 3D 资产；通用推荐）；可自定义。**每镜声明 `shot_size`（大远景/全景/中景/近景/特写/微距/图形抽象）、`composition`、`subject_action`、`bg_motion`、`focus`、`text_role`；全片 ≥3 种景别/构图；连续相同景别/构图 ≤2 镜；连续固定机位/静态 ≤1 镜；纯文字卡 ≤25%（高密度≤35% 须注明），连续纯文字卡≤2 镜；每个 `visual_peak` 配爆点镜头**；写入 `storyboard.json` 对应字段。
12. **运镜** —— 镜头/空间类规则 + blueprints + registry 运镜块 + OpenMontage 知识包 + 开源运镜提示词项目（Rylaispirit、sirioberati、yinxiaowai、`camera-controls`、`seedance-2-5-flash-camera-movements` 等）；**默认推荐「多相推拉 + 微漂移 + 2.5D 视差」**；给 2–3 个 + 推荐；**≥60% 镜头有主动运镜/主体/背景运动，每 8–12s 至少一次明显推拉/横移/视差；固定机位仅作强调/留白，不得连续超过 1 镜；与转场方向匹配**；可自定义；写入 `camera_move`。
13. **转场** —— 改为**转场编排策略**：硬切卡拍为主 + 视觉匹配转场（match-cut 形状/方向/颜色连续）+ 主转场（domain-warp、ridged-burn、whip-pan、sdf-iris、zoom-through、穿越、甩镜）；本机 13 类 CSS + 14 shader + 开源转场库（gl-transitions 等）；**每 20–30s ≥1 次主转场、每 8–12s 一次视觉衔接；同一转场不连续用 3 次；每个主转场配 whoosh/riser；前 5 镜样片至少含 1 个带声效衔接**；可自定义；写入 `transition_in`/`exit_transition`/转场表。
14. **交付物** —— 全套交付（推荐：主片+竖屏衍生+封面+标题与发布文案+QA 报告+工程源码）／投稿最小包／主片+源码 等；**可选追加**：15 秒高能切片版、动态封面/预告 GIF、animatic 预览、`video_feel_report`；可自定义增删；封面必含：每版成片 2–3 张同风格封面候选，含 A/B 双主推各 1 张 + 1 张备选，风格/画幅/画质与对应成片版本匹配。

**注意**：原 16 项里的「组件」「素材」「是否允许 AI 生视频」**不再列入视频需求确认项**。组件与素材由我在制作阶段按已确认的文案、改写稿、风格自动匹配（HyperFrames registry 约 450 块/组件、本地字体图标 3D、开源素材清单），写入 `storyboard.json` 的 `components` 与 `04_assets/`；默认不调用付费 AI 生视频；若改写方案依赖 AI 补充镜头，已在阶段 0 方案「依赖与成本」中写明并另行确认。

## 阶段 3 · 事实核查 + 导演设计 + 分镜

- **规格以阶段 2 的 14 项确认结果与已确认改写稿为准**；推荐规格 1920×1080、H.264 yuv420p、AAC 48kHz、帧率按已选策略；时长默认 60–180s。
- **卡点前置**：阶段 2 配乐确认后立即用本地节拍分析（librosa / madmom / aubio / beat_this 初测 + 波形/听感复核）算出 BPM（每分钟拍数）、time_signature、每拍时间 `beats[]`、每个重拍时间表 `downbeats[]`（逐条列 bar_index/time_sec/timecode；另导出可读 `05_audio/doc/downbeats.md`）、onset、能量峰 → 写 `05_audio/doc/beatgrid.json`；之后 前 5 镜样片与全片只用这一份。配乐为用户自带 → 先按确认时长剪裁+剪裁处淡出，再对剪裁后的实际音频分析；换配乐 → 重算 beatgrid（含 all downbeats）→ 重排全部变化点/剪点/转场/SFX → 重出样片。
- **画面每变一次都落重拍（硬规则，样片与全片同标准）**：离散画面变化事件登记 `change_events[]`（切镜第 1 帧 / 转场主变化中点 / 主视觉对象或版式的入退场·变形·切换起点 / 关键数据或标题揭示起点）；**每个变化点必须等于某个 `downbeats[k].time_sec`、误差 ≤1 帧，禁止落普通拍/弱拍/空拍**。连续补间/缓动/持续运动层（缓推/粒子/视差/呼吸）不算新变化但不得在非重拍启动新可见变化；同一重拍可同时承载切镜+转场中点+主视觉入场。重拍=每小节第一拍；`downbeat_hit_ratio = downbeat_hit_count/change_events_total = 100%`。重拍间隔目标 1.5–3s（`bar_length_sec=60/BPM×beats_per_bar`）；>3s 或重拍不清则换曲/剪裁/调整节奏，不得用弱拍变化补密度。
- **事实核查（字段化）**：`facts.md` 每个数字/年份/人名/结论逐条记录：断言原文 → 来源 URL/资料名 → 检索日期 → 原文摘录 → 核定状态（已核实 / 流行说法 / 待核实）；无法核实的改定性或删去，不编造出处与链接；来源无法访问时标注「仅二手/未验证」。
- **锁定 `visual_style.md`**：色板/字体/母题/材质/颗粒/网格/构图；新增 `motion_personality`、`spatial_depth`、`texture`（颗粒/暗角/运动模糊/光照）；风格不只是配色。
- **节奏计划 `02_story/rhythm_plan.json`**：`acts[]`、`shot_length_targets`、`energy_curve[]`、`visual_peaks[]`（每 8–12s 一个，间隔≤14s）、`transition_plan[]`、**`change_budget[]`（每个重拍标 cut/transition/hero/quiet/ambient-only）与 `quiet_downbeats[]`：每 20–30s 至少 1 个 quiet 重拍（不新增离散变化、仅持续层运动）**；视觉峰值优先落在 BGM energy_peaks 重拍；前 5 镜尽量合计≥8.6s 让样片覆盖完整钩子。
- **分镜表（shot-first）字段**：`shot_id, scene_id, act, start, duration, copy_lines, beat_index, downbeat_index, change_events, shot_size, retention_task, memory_point_refs, composition, subject_action, bg_motion, focus, text_role, visual_peak, motif_before, motif_after, visual_metaphor, motion_verbs, motion_plan, motion_layers, camera_move, transition_in, exit_transition, sfx_layer, sfx, assets, safe_note, rewrite_ref`；与改写稿一一对应；时间码按最终确认时长重新分配；每镜按无页眉无页脚设计（`safe_note` 注明）。
- **镜头语法校验**：连续 3 镜同景别/同构图 → 失败；全片 ≥3 种景别/构图；连续固定机位/静态 ≤1 镜；纯文字卡 ≤25%（高密度≤35% 须注明），连续纯文字卡 ≤2 镜；每镜 ≥2 运动层；每个 `visual_peak` 配爆点类型（数据爆出/图形生长/镜头俯冲/空间环绕/大字冲击）；**每个 `change_events[]` 必须命中 `downbeats[]`（±1 帧），`downbeat_hit_ratio=100%`，否则校验失败**。
- **文案→镜头不 1:1**：一句可跨多镜（字幕延续/关键词保留），每句可读停留仍 ≥2.2s；每镜须有非文字主视觉主角。
- **留存/记忆点校验**：每镜 `retention_task` 对齐留存曲线（0–3s/3–8s/8.6s/每15–20s新钩子/结尾回扣或 CTA）；全片≥2类记忆点且含金句或可截图知识装置之一，分镜有 `memory_point_refs`；不达标改分镜/文案。
- **钩子 A/B 变体 `02_story/hook_variants.json`**：A（推荐，默认写入主分镜）与 B 两版前 5 镜覆盖字段（copy_lines/duration/shot_size/composition/subject_action/bg_motion/focus/text_role/visual_peak/motion_layers/camera_move/transition_in/exit_transition/sfx_layer/change_events），均须通过重拍/镜头语法/反幻灯片校验；供阶段 6 A/B 真实样片。
- **系列 Look Kit `02_story/look_kit.md`**：2–3 套标题/字体系统、1 个母题变形语法、5–7 个签名动效/转场、1 个签名音效、2–3 个镜头模板；每集复用 70–80% + 20–30% 新变化；阶段 4 优先复用。
- **必做内部动态预演（Animatic，不新增人工关口）**：用低保真色块/大字按真实 `beatgrid/downbeats` 生成**四段**：①开场前 5 镜（至少 A，A/B 更佳）②第一次视觉高潮 ③中段 5–8s ④收尾；落盘 `02_story/animatic/` + `animatic_report.md`，检查镜长/景别/运动覆盖/重拍对齐/留白重拍；不达标先改分镜；不替代阶段 6 的 A/B 前 5 镜真实样片。

## 阶段 4 · 资产 & 组件准备（全量开源资产挖掘 + 视频感评分选优；样片之前）

- **输入**：已确认文案/改写稿 + `brief.md` 14 项确认结果（风格/画幅/画质/帧率/剪辑节奏/动效/镜头语法/运镜/转场/交付物等）+ `visual_style.md` + `rhythm_plan.json` + `storyboard.json`（每镜 `visual_metaphor/shot_size/composition/motion_layers/visual_peak/transition_in/exit_transition`）+ `beatgrid.json/downbeats.md`。
- **先列 needs**：从当前文案与分镜抽出组件角色 `need_id`（hero visual 主视觉、ambient/粒子持续层、主视觉变形、数据生长/图表、kinetic typography、2.5D 视差/相机、主转场 shader、纹理/签名字体等），写清用于哪些 `shot_id`、要制造的**视频感机制**（空间/运动/视觉峰值/镜头衔接）、硬约束（无眉脚/可读/安全框/落重拍/确定性逐帧渲染/时长）→ `04_assets/selection/needs.md`。
- **全量扫描（不是只查常用库/星标 top）**：把开源参考清单规范化后的 **全量 306 个仓库**（16 个归档能力域 P00–P15；用 `references/archive/projects.json` 的 category/tags/notes + 原清单逐条检索；P01/P02/P03/P04/P05/P06/P14 等所有可能供视觉资产/组件的域全看，必要时也看 P00/P15 的可复用组件思路）全部纳入初筛；把**Look Kit 组件优先作为可复用候选**；**本机素材、自建签名组件、HyperFrames registry 作为同池候选**一并评分。每个角色至少留 3–5 个合格候选（不足如实标注，不硬凑）→ `04_assets/selection/candidates.json`（另写 `scan_coverage.json`：`scanned_total=306`、按分类扫描数、初筛命中、深读、eligible、shortlisted、排除原因；禁止把只查常用库写成全量已扫描）：`need_id, source(local/opensource), archive_id, repo_url, capability_tags, subcomponent（从仓库提炼的具体组件/效果，不必整仓采用）, license, license_status, stars(仅参考), dependencies/size, engine_compatibility, evidence/demo`。
- **深读拆解**：逐候选查 README、示例/Demo、API/源码入口、最近维护、依赖、LICENSE；**拆出具体可复用资产/组件**（效果逻辑、参数、着色器、模板、3D/字体/图标/纹理、动效语法、镜头方案），不是整仓打包；普通 UI 卡片、静态模板、纯文字 SKU 不因 star 高入选；AI 生成视频/提示词只作参考或经同意的补充镜头，不冒充可执行组件。
- **视频感六维评分（100 分制，必须附证据）**：①**视频感增益 30**（直接制造镜头运动/空间纵深/动态图形/粒子/转场/视觉峰值/持续运动层，反幻灯片贡献；引用 demo/机制）；②**镜头与节奏适配 20**（当前文案、`shot_size/composition/rhythm_plan/visual_peak`、镜头时长/主体、落重拍误差≤1帧；可按镜参数化）；③**风格/母题统一 15**（色板/字体/母题/运动人格/空间深度/材质一致，能成系列签名或贯穿变形）；④**可控性与可组合 15**（代码驱动、可调参、可局部复用、确定性逐帧渲染可重渲、兼容 HyperFrames/GSAP/Three/Canvas、无运行时联网/定时器/无种子随机）；⑤**记忆点/峰值效果 10**（值得记住的酷炫瞬间，不是普通淡入；与题材/文案匹配、避免噱头）；⑥**落地成本与性能 10**（本机就绪/安装体积/依赖/渲染耗时/显存/改造量）；总分=加权合计。**许可/付费是资格门槛不计分**：开放/明确/已授权可参评；未声明/自定义只作候选不入成片；付费/外部下载或安装先获批，未获批不得当 primary（标 `⏳待授权`，选合格 backup）。每维/总分写理由与示例参数，不能只写“酷炫/高级” → `04_assets/selection/scoring.json`（逐候选维度分+总分+理由+eligible+资格/风险）。
- **选优规则**：先过滤硬条件（许可资格、引擎兼容性、确定性渲染、无眉脚、安全框、可读性、时长/算力）→ eligible 候选按总分降序；**第 1 名 = `primary`，必须是 eligible 最高分**；另列 1–2 个 `backup` + 1 个本机/代码 fallback（无合格者用 SVG/Canvas/GSAP 自建）。同分或分差≤2：视频感增益 > 镜头节奏适配 > 成本低。**不得因本机就绪或 star 高自动胜出**；开源候选明显提升视频感且许可/成本可接受就选它并记录批准 → `04_assets/selection/chosen_assets.json`：`need_id`→primary/backup/fallback、适用 `shot_id`、采纳 `subcomponent`、来源/版本（commit/tag）、许可与授权状态、使用次数上限、替代方案；回写 `storyboard.json.components`。
- **小样验证（内部，不新增人工关口）**：主选针对目标镜头做 0.5–2s 低清动态 proof 或 2–3 关键帧（`04_assets/selection/proof/`），核实确实增加运动/空间/峰值且不破坏可读性、安全框、重拍对齐；不足则换 `backup` 更新记录；通过后才落 `04_assets/` 并在 `components` 引用。
- **落盘与红线**：只把选中组件/素材（字体、图标、纹理、图片、3D 等）落 `04_assets/`，本地依赖就绪；**优先持续运动/可变形/可分层视差组件，排除页眉/页脚常驻栏与固定顶底信息条模板**；下载外部素材/安装模型/付费/未声明或自定义许可前按「付费与许可红线」取得明确同意；来源/许可记录 `00_input/授权与来源.md`、`brief.md`、`selection/chosen_assets.json`；未选中仓库不得安装/下载进工程。样片与全片使用同一套资产。
- **变更重跑**：后续风格/画幅/动效/镜头语法/运镜/转场/镜头目标变更或改稿改变视觉需求 → **重跑全量 306 仓扫描 → 六维评分 → 小样验证**，更新 `selection/`、`components` 与缓存依赖（`chosen_assets` 版本/哈希）；不得沿用旧选型凑合。

## 阶段 5 · 音频轨（配乐/音效全量 + 配音先试配前 5 镜样片段；样片之前）

- **先定音频再定剪**：以阶段 3 的 `beatgrid.json` 为唯一节拍基准（含 `energy_peaks[]`/`sections[]`）；本阶段备好样片所需基础音轨：完整 `bgm.wav` + 完整 SFX 事件表/`sfx.wav` + 有配音时**只先做前 5 镜样片段（时长 = 前 5 镜 `duration` 之和）真实试配 `vo_sample.wav`** → 取同长 `bgm.wav`/`sfx.wav` 连续片段混成样片音轨 `mix_sample.wav`；所有离散画面变化（剪点/入场/数字跳/转场中点/主视觉事件起点）与 SFX 起点从 `beatgrid.downbeats[]` 取时间、落重拍（误差 ≤1 帧）；非重拍不得启动新可见变化；换配乐重算回灌。
- **用户自带音乐时长适配（硬规则）**：时长与确认时长不一致时，最终 BGM 必须剪裁到确认时长并在剪裁处淡出——原曲更长：裁剪尾部，确认时长前 1.0–2.0s 起线性/等功率淡出至 0，不硬切不爆音尾巴不超时；原曲更短：按节拍/乐句循环或交叉淡化补足到确认时长、结尾同样淡出，不得截短视频迁就音乐；剪裁后存 `05_audio/bgm.wav`（原曲 `bgm_source.*` 备查），按保留段重算 `beatgrid.json`（只覆盖确认时长内），只使用剪裁版进入混音；时长/配乐变更 → 重新剪裁+淡出+重算+重排卡点+重出样片。
- **可执行校验（帧/采样级）**：`bgm.wav` 48kHz 立体声，样本数=确认时长×48000；`atrim=0:DUR` + `afade=t=out:st=(DUR−fade):d=fade`（1.0–2.0s 线性/等功率）；成片封装以视频时长封顶；ffprobe 核对 |视频−音频时长|≤1 帧，检查最后 100ms 无爆音/硬切。QA 字段：`bgm_source_duration, confirmed_duration, bgm_trimmed_duration, trim_point, fade_out_start, fade_out_duration, fade_curve, looped_or_crossfaded, source_authorization`。
- **声音驱动剪辑**：`beatgrid.energy_peaks[]`/`sections[]` 与 `rhythm_plan.visual_peaks` 对齐；主转场 whoosh/riser、视觉峰值 hit/低频 impact、关键动作 foley、留白环境底噪；每拍 ≤1–2 个主 SFX；SFX 事件 `(t, type, gain, bus, sync_to)` 写入 `sfx` 字段/事件表。
- **完整音轨与 A/B 样片音轨**：`bgm.wav` 全量 + `sfx.wav` 全量 + A 版按前 5 镜总时长的 `vo_sample.wav`/`mix_sample.wav`；B 版若前 5 镜文案/配音不同，另做同长 `vo_sample_B.wav`/`mix_sample_B.wav`（无配音则共用 `mix_sample.wav`）；**样片锁定后**在阶段 8 开头补全 `vo.wav`（Frank-V1 = `local_tts/local_voiceover.py --voice Frank-V1`，IndexTTS 2.5，逐句哈希缓存，改哪句只重配哪句；短/成本可忽略可阶段 5 全量）。音频规格：-14 LUFS / 真峰 ≤ -1 dBTP；SFX 峰值约 -6 dBFS；有配音时人声约 -16 LUFS、配乐闪避到 -24 LUFS 以下。

## 阶段 6 · 前 5 镜冷开场样片 A/B（关口 3）

- **A/B 双版样片**：A = 阶段 1 推荐钩子（主 `storyboard.json` 前 5 镜）；B = 备选钩子（`02_story/hook_variants.json` 的 B 前 5 镜覆盖字段，且已通过同样的重拍/镜头语法/反幻灯片校验）。两版均取成片第 1–5 镜连续渲染，**样片段时长 = 该版前 5 镜 `duration` 之和，不固定 10 秒**。A/B 共享阶段 4 同一套资产与阶段 5 `bgm.wav/sfx.wav`；A 用 `mix_sample.wav`（有配音 `vo_sample.wav`），B 若前 5 镜文案/配音不同用同长 `vo_sample_B.wav`/`mix_sample_B.wav`，无配音共用 `mix_sample.wav`。文件：`sample_first5.mp4`（A）/`sample_first5_B.mp4`（B），`check.md`/`check_B.md`。
- **每版必过**：文字可读、视觉母题成立、配乐/配音拍点对得上、无眉脚常驻栏；**反幻灯片必过项**：≥1 次景别/构图变化、1 个视觉峰值、1 次带声效转场、≥2 个持续运动层，且不得连续 2 镜同构图纯文字卡；**每一次离散画面变化落 `downbeats[]`、误差≤1帧、`downbeat_hit_ratio=100%`**。首句 0.5s 可读、3s 抛钩（样片覆盖到 3s 时验证）；8.6s 点题（样片覆盖到 8.6s 时验证，否则阶段 8 前 8.6s 自检与阶段 9 审片验证）。
- **交样片必须报落盘路径**：A/B 两版样片与 `check.md`/`check_B.md` 均在同一条消息给出绝对落盘路径并做成可点击链接（`[sample_first5.mp4](<D:\...\03_preview\round-01\sample_first5.mp4>)`、`[...sample_first5_B.mp4...]`）；未报视为未交样片，不得要求确认/解锁全片；B 版若与 A 无差异/无脚本不生成须明确说明。
- 交付 A/B 双版样片 + 各自自查表（钩子时间、BPM/拍号、重拍时间表、变化点-重拍对齐率 100%、覆盖率、安全框、`downbeat_hit_ratio`）+ 改写稿摘要 + 分镜表摘要，交用户选择 A 或 B 并确认；未确认不做全片。

## 阶段 7 · 样片确认 → 重走 14 项确认（关口 4，循环直到锁定）

- **先选钩子 A/B**：A 为推荐钩子；若选 B，将 `hook_variants.json` 的 B 前 5 镜覆盖字段合并入主 `rewrite.md`（钩子段）与 `storyboard.json`，重验镜头语法/重拍对齐（100%）并用 B 版样片继续。选择写入 `brief.md`；再改钩子或前 5 镜须重出 A/B 样片。
- 样片给用户后，**按固定顺序逐项弹选重走一遍 14 个确认项**（时长、风格、画幅、画质、帧率、配乐、配音、音效、剪辑节奏、动效、镜头语法、运镜、转场、交付物）。每题选项：沿用当前值（「不变」）/ `换一批` / `自定义`；`换一批` 是独立选项（按文案+已选项+已确认改写稿再遍历匹配，排除本题已出现候选，给未出现过下一批+推荐）。
- **不变** → 选「确认/不变」放行；**要改** → 换一批/改选其他候选，或选「自定义」填任意值；也可对样片本身提意见。
- 按变更影响范围只重做受影响部分：
  - 时长 → 若低于改写稿承载下限须先取得删减/合并授权并回阶段 1 改 `rewrite.md` 重新确认；否则若用户自带音乐按新时长重新剪裁+剪裁处淡出（重算 beatgrid）→ 重排时间码 → 分镜 → 阶段 5 音频轨 → 样片；
  - 风格 → visual_style → 视觉隐喻 → 阶段 4 资产/组件 → 全部画面样片；
  - 画幅 → 重排版（含阶段 4 组件/素材重排）；
  - 画质/帧率 → 只重渲；
  - 配乐 → 重选 BGM（用户自带音乐先按确认时长剪裁+剪裁处淡出）→ 重算 beatgrid（BPM/time_signature/beats[]/全部 downbeats[]/energy_peaks/sections）→ 重做阶段 5 音频轨 → 重排所有 `change_events[]`/`beat_index`/`downbeat_index`/剪点/转场/SFX → 重出前 5 镜样片（不得沿用旧拍点）；
  - 配音 → 若切换口播↔无口播模式（与已确认 rewrite 相反）：先回阶段 1 重写对应模式 `rewrite.md` 并重新确认 → 重走时长/配音/音效确认；仅换音色/比例：口播稿/旁白稿 + TTS（或换音色）+ 对齐 + 字幕 → 重做阶段 5 音频轨 → 样片；
  - 音效 → SFX 事件表 → 重做阶段 5 音频轨 → 样片混音与拟声；
  - **剪辑节奏** → 重写 `rhythm_plan.json` → 重排分镜时间码/镜长/视觉峰值 → 阶段 5 混音 → 重出样片；
  - 动效 → 该镜 `motion_verbs / motion_plan / motion_layers` 与规则/blueprint → 重做该镜（每镜 ≥2 运动层）；
  - **镜头语法** → 该镜 `shot_size / composition / subject_action / bg_motion / focus / text_role / visual_peak / motif_before/after` → 重验景别/构图连续性/纯文字卡占比 → 重做受影响镜头并重出样片；
  - 运镜 → 该镜 `camera_move` 与运镜规则（≥60% 主动运动、固定机位连续≤1）→ 重做该镜运镜；
  - 转场 → `transition_in`/`exit_transition` 与转场策略表（含对应 whoosh/riser）→ 重做转场与声效；
  - 交付物 → 只影响最终包；
  - 文案/分镜/样片意见 → 从 rewrite/storyboard 对应句/镜改起 → 重做该镜（需改文案先改 rewrite 并重新确认）。
- **循环规则**：有任何变更 → 按影响范围重做（含阶段 4/5 受影响资产与音频）→ **重新出前 5 镜样片（钩子/前 5 镜受影响时 A/B 两版都重出；否则只重出受影响版）**（新 `round-NN` 目录、不覆盖旧样片，重新报当轮样片与自查表绝对路径/可点击链接）→ 再走 14 项确认；**直到用户对样片满意且不再改变任何确认项，才解锁阶段 8–10**。每轮产出 `03_preview/round-NN/changed_nodes.json`；“部分确认”不算通过。

## 阶段 8 · 全片编码与渲染

- **样片锁定后先补全音频**：若阶段 5 只做了前 5 镜样片段配音试配 `vo_sample.wav`，本阶段开头用同一音色与已定口播稿补全剩余 `vo.wav`（逐句哈希缓存，已配样片段按哈希复用），与完整 `bgm.wav`、`sfx.wav` 混出 `final_mix.wav`（-14 LUFS / -1 dBTP），然后才进入全片渲染。
- **镜头级缓存与失效清单**：`06_video/cache/manifest.json` 为每镜登记依赖哈希（`rewrite_ref` 句文本、`visual_style` 版本、组件/素材版本、音频片段与 `beatgrid.json` 版本）；依赖变才失效该镜。每轮输出 `03_preview/round-NN/changed_nodes.json`：`{变更项, 失效镜头, 重渲镜头, 复用缓存镜头, 原因哈希}`；只重渲失效镜头，未变镜头复用缓存，**样片与全片共享缓存**；复用镜头依赖哈希必须一致。
- **视频感自动统计 `07_qa/video_feel_report.json`**：用 `storyboard.json` + `rhythm_plan.json` + `beatgrid.json` + `sfx` 事件表 + 成片帧差/场景检测（ffmpeg 帧间差 / OpenCV）计算 `shot_count / avg_shot_len / shot_len_std / longest_shot`、`shot_size_dist`、`max_consecutive_same_size/_composition`、`motion_covered_shot_ratio`、`motion_layers_avg`、`static_run_max`、`pure_text_ratio`、`visual_peak_intervals`、`peak_energy_alignment`、`transition_type_count`、`transition_sfx_coverage`、`sfx_action_sync_ratio`、`bpm`、`downbeat_count`、`change_events_total`、`downbeat_hit_count`、`downbeat_hit_ratio`（目标 100%）、`video_feel_score`；未达门槛不得进入交付。
- **引擎**：HyperFrames 默认（Apache-2.0）；Remotion 仅需复用 React 模板时用（>3 人公司需商业授权）。
- 每镜一个子 composition，元素带 `class="clip" data-start data-duration`；只动画 transform/opacity/color；禁止 `Date.now()`、无种子随机、定时器、无限循环，保证同帧重渲一致；**画面不渲染页眉/页脚常驻栏**。
- **一页式制作报告 `07_qa/production_report.md`**：由确定性 QA 脚本/模板生成，记录 BPM/拍号、重拍表摘要、`downbeat_hit_ratio`、镜长分布/最长镜、静止段/运动覆盖/纯文字卡占比/视觉峰值间隔、`video_feel_score`、阶段 4 选型 top3（总分/许可/primary）、留存曲线与 `memory_points` 检查；须与 `video_feel_report.json` 一致，不靠口述。
- **使用已备好的输入**：阶段 4 的组件/素材、阶段 5 的 `bgm.wav`/`sfx.wav` + 本阶段补全的 `vo.wav`/`final_mix.wav` 与 `beatgrid.json`、阶段 3 的 `rhythm_plan.json`/`storyboard.json`；按 `downbeats[]` 重拍表排所有离散画面变化（剪点、文字入场、数字跳、转场中点、主视觉事件起点）与 SFX 起点，全部落重拍、误差 ≤1 帧；非重拍只延续已有运动。
- **渲染**：先 `check` 零错误 → Studio 预览 → 无头逐帧渲染 → ffmpeg 合成音轨并做响度归一。

## 阶段 9 · 多轮审片（关口 5）

- 帧审 / 动效审 / **画面变化-重拍对齐率 100%（样片与全片同标准）** / 响度 / 覆盖率 100% / 事实出处 / 对比度 / 安全框 / 页眉页脚检查 / **反幻灯片审片**。
- **反幻灯片审片清单**：① `video_feel_report.json` 的 `video_feel_score` ≥80；② 连续镜头不得 3 镜同景别/构图、连续静态机位 ≤1、纯文字卡不超占比、最长静态段 ≤1.5s、视觉峰值间隔 ≤14s；③ 抽 12 帧（每 5–10s 一帧）看版式/景别是否复用；④ 静音看动效/镜头是否成立 + 1.25× 速览节奏峰值 + 0.5× 抽帧查重拍对齐/运动连续性；⑤ 声音/转场覆盖按硬门槛。未过 → 回阶段 3 改分镜/节奏或对应阶段重做。
- **留存/记忆点审片**：核对 0–3s/3–8s/8.6s 钩子、每 15–20s 新钩子/奖励、结尾回扣或 CTA；`memory_points[]` ≥2 类且含反常识金句或可截图知识装置之一，须在画面/声音/标题/封面可感知；不成立回阶段 1 或 3 改，不靠标题封面补救。
- 成片预览确认后才出发布版。

## 阶段 10 · 交付包

- **交付**：横屏主片 + 竖屏衍生 MP4、**封面（每版成片 2–3 张同风格候选，含 A/B 双主推各 1 张 + 至少 1 张备选；与 A/B 标题配对，三项匹配成片；详见封面规范）**、**`08_export/publish.md`**（3 个标题候选：A/B 双主推各 1 条 + 1 条备选；以「Vibe知识大赏」开头 + 话题 #vibe知识大赏 @抖音科技；每条附实验假设/实验 ID；置顶评论/首评 CTA）、出处清单、QA 报告（`video_feel_report.json` + `production_report.md`）、工程源码。
- **A/B 实验登记 `09_growth/experiments.json`**：`experiment_id, hook_variant(A/B), title_A/B, cover_A/B, publish_at, hypotheses, metrics_to_collect`。
- **可选追加**（若交付物选了）：15 秒高能切片版、动态封面/预告 GIF、animatic 预览、`video_feel_report` 独立文件；与主片共用样式锁/同画幅/同画质匹配。
- **封面规范（必含）**：由我根据已确认的爆款改写文案（主标题/钩子/关键词/金句）+ 视频成片生成；**风格/画幅/画质**与对应成片版本匹配；标题文字用代码/设计层排版，手机信息流小图可读、无裁切；**A/B 双主推各 1 张 + 其余候选作为备选**。

## 阶段 11 · 发布后复盘与数据迭代（不新增关口；发布 24–72h 后）

- 采集并写入 `09_growth/post_publish_review.md`：2s 跳出率、5s 完播率、完整播放率/完播率、平均播放时长、互动率（赞/评/转/收藏）、封面点击率（如可得）、涨粉/主页访问；按 A/B 实验对照钩子/标题/封面，标样本量与时间窗。
- 复盘结论：哪个钩子/标题/封面/节奏/视觉母题/选题更好，哪些假设被证实/推翻；区分选题、钩子、留存、画面、发布时间因素，不能只看单条播放量。
- **回写资产**：有效结论写回 `02_story/look_kit.md`、模板/评分权重/钩子库与 `experiments.json`；失败项记录原因；下一支片从阶段 0 重走流程。

## 爆款门槛（达标记为可发布，不承诺流量）

- 钩子：0.5s 首句可读 / 3s 抛钩 / 8.6s 点题
- 覆盖率：用户原句 100% 上屏（无口播；经授权删减/合并的以最终确认 `rewrite.md` 原意保留表为 100% 基准）；每句停留 ≥2.2s
- 时长：默认 60–180s
- 节奏：每 1.5–3s 一次可见变化；平均镜长 2.2–3.5s；**镜长标准差 ≥0.6s**；最长镜 ≤5s（慢推≤6s）；**画面每变一次都落 downbeat：`downbeat_hit_ratio=100%`（±1 帧，样片与全片同标准）**；每 8–12s 视觉峰值（间隔≤14s）
- 可读：横屏正文 ≥40px、竖屏字幕 ≥60px；每屏 ≤2 行；对比度 ≥4.5:1；在 90% 动作安全框内
- 画面：每屏 1 主角；无页眉、无页脚常驻栏（无固定顶/底栏、栏目名/Logo/页码/日期/版权条、底栏装饰）；无溢出/遮挡/错位；无字体回退；无未授权素材
- 封面：每版成片配 2–3 张对应封面候选（含 A/B 双主推各 1 张 + 1 张备选）；由改写文案 + 成片生成；风格/画幅/画质与成片版本匹配；标题可读、无裁切
- 音频：无削波；-14 LUFS / -1 dBTP；SFX 与动作误差 ≤1 帧；用户自带音乐已剪裁到确认时长（样本数=确认时长×48000）、剪裁处 1.0–2.0s 淡出、|视频−音频时长| ≤1 帧且无爆音/超尾
- 事实：每个数字/断言有来源 URL/资料名 + 检索日期 + 原文摘录，或降级定性
- 复现：同帧两次渲染像素差为 0；缓存复用镜头依赖哈希一致并在 `changed_nodes.json` 可追溯
- 留存/记忆点：retention_curve 覆盖 0–3s/3–8s/8.6s/每 15–20s 新钩子或奖励/结尾回扣或 CTA；`memory_points[]` ≥2 类且含反常识金句或可截图知识装置之一；A/B 钩子/标题/封面写入实验记录
- 资产选型：每个视觉组件角色有 needs → 全量 306 仓+本机候选 → 视频感六维评分（视频感增益30/镜头节奏适配20/风格母题统一15/可控性与可组合15/记忆点峰值10/落地成本10；许可/付费为资格门槛）→ primary+backup 记录；主选为 eligible 最高分（不得按 star/本机就绪自动胜出）；许可/来源可追溯，未声明/未授权不入 `04_assets/`；小样 proof 已做

### 反幻灯片硬门槛（视频感，必须与上表同过）

| 指标 | 门槛 |
|---|---|
| 镜头长度分布 | 平均 2.2–3.5s（60–180s 片）；镜长标准差 ≥0.6s；最长 ≤5s（慢推≤6s）；禁止 ≥80% 镜头等长 |
| 景别 / 构图 | 60s 内 ≥3 种景别或构图；连续相同景别/构图 ≤2 镜 |
| 运动覆盖 | ≥60% 镜头有主动运镜/主体/背景运动；连续静态机位 ≤1 镜；每镜 `motion_layers` ≥2（主体/镜头/背景/图形/粒子中至少两层） |
| 连续静态时长 | 任意连续无可感知运动（除片尾定格）≤1.5s；刻意停顿全片 ≤2 次且每次 ≤2.5s |
| 视觉峰值 | 每 8–12s 一个（间隔 ≤14s）；与 BGM `energy_peaks` 或叙事爆点对齐率 ≥80% |
| 纯文字卡占比 | 无任何非文字主视觉的纯文字卡占成片时长 ≤25%（高密度题材≤35% 须在 brief 注明）；连续纯文字卡 ≤2 镜 |
| 转场 | 主转场 ≥1 次/20–30s；60s 内 ≥2 类、120s+ ≥3 类；同类型连续 ≤2（不得连续用 3 次）；主转场必配 whoosh/riser |
| 声画协同 | 动作/转场/峰值 SFX 命中率 ≥90%；主转场 100% 有 whoosh/riser；视觉峰值有 hit/riser；**画面变化-重拍对齐率 100%（`downbeat_hit_ratio`，误差 ≤1 帧）** |
| **video_feel_score** | 镜头语法 25 + 动效编排 20 + 节奏重拍 20 + 空间质感 15 + 声画协同 20，**≥80** 才出全片/交付 |

> **切镜 ≠ 切句**：句子可跨镜（字幕延续/关键词保留），每句可读停留仍 ≥2.2s；不可用快切牺牲可读性，也不可用字幕淡入冒充镜头/动效变化。

## 工程目录

```
project-<slug>/
├─ 00_input/ copy.md  授权与来源.md
├─ 00_brief/ brief.md  options_seen.json   # options_seen：rewrite_scheme + 14 确认项
├─ 01_rewrite/ schemes.json  rewrite.md  facts.md  coverage.json
├─ 02_story/ visual_style.md  rhythm_plan.json  storyboard.json  hook_variants.json  look_kit.md  animatic/（必做四段低清预演 + animatic_report.md）
├─ 03_preview/ round-01/ … round-NN/（sample_first5.mp4、sample_first5_B.mp4、check.md、check_B.md、确认项快照、changed_nodes.json）
├─ 04_assets/ selection/ needs.md  candidates.json  scoring.json  chosen_assets.json  scan_coverage.json  proof/  icons/ fonts/ textures/ images/ bgm/ sfx/ vo/
├─ 05_audio/ doc/beatgrid.json  downbeats.md（重拍时间表）  bgm_source.*（原曲）  bgm.wav（剪裁淡出后）  sfx.wav  vo_sample.wav  mix_sample.wav  vo.wav  final_mix.wav
├─ 06_video/ index.html  compositions/scene-*.html  cache/manifest.json
├─ 07_qa/ frames/ review.md  metrics.json  video_feel_report.json  production_report.md
├─ 08_export/ master_16x9.mp4  vertical_9x16.mp4  cover_16x9_*.png  cover_9x16_*.png  publish.md
└─ 09_growth/ post_publish_review.md  experiments.json
```

## 许可注意

- Remotion 源码可用非 OSI（>3 人公司商用需授权）；HyperFrames Apache-2.0、Revideo/Motion Canvas/Manim MIT；OpenMontage AGPL-3.0；多个 Vibe skill 仓库为 NOASSERTION 或自定义许可，二次分发/商用前先读 LICENSE；CC0 音频（ACE-Step MIT、YuE Apache-2.0）最省心。
- 归档清单 306 个仓库中 88 个（28.8%）为未声明/未标注/自定义许可，先核 LICENSE，未确认不得进入成片；`references/Vibe知识大赏视频创作开源项目参考清单.md` 与配套分类归档有逐项标注。
