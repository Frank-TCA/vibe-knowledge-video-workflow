# Vibe知识大赏视频创作开源项目参考清单 · 分类归档

> 归档对象：[Vibe知识大赏视频创作开源项目参考清单](Vibe知识大赏视频创作开源项目参考清单.md)（2026-12-18 更新版，507 行）
> 归档日期：2026-12-18 ｜ 机器可读：[projects.json](archive/projects.json) · [projects.csv](archive/projects.csv)

## 0. 归档口径（先看这里）

- 源清单共解析出 **308 个 GitHub 链接条目**（含表格与列表）；按规范仓库名合并 2 组别名并修正 1 个迁移链接后，得到 **306 个规范仓库**。全量归档以 306 个仓库为单位，每个仓库一个归档编号、一个主分类，采用提示仅作初筛。
- **别名/迁移合并**：`AIDC-AI/Pixelle-Video` → `ATH-MaaS/Pixelle-Video`；`comfyanonymous/ComfyUI` → `Comfy-Org/ComfyUI`；原清单 `hakanensari/openmoji`（GitHub API 404）按现行仓 `hfg-gmuend/openmoji` 归档（OpenMoji 官网方向）。原条目保留在对应主记录的原清单来源中。
- **星标**：来自原清单（2026-12-18 核查/检索）；原清单未给出星标的 27 个条目，于 2026-12-18 通过 GitHub API 补充，表内以 `†` 标注。`—` 表示未获取/未知，**不是 0**。星标只作热度信号，不等于质量或适配。
- **许可**：以原清单/API 返回为准，仅作归档分桶、不构成法律意见。未标注/未声明/自定义/非 OSI（含 Remotion 源码可用条款、AGPL/GPL 等）都需在采用前读 LICENSE；本归档的「采用提示」按“许可是否清晰 + 星标”粗分，不是采购/法务结论。
- **主分类**：16 个能力域（P00–P15），一个项目只归一个主分类，避免重复计数；跨域能力用原清单标签/能力描述与「按确认项反查」表达。原清单中「二、渲染底座」等章节是来源位置，不等同主分类。
- **未纳入 306 仓库的源清单内容**：少量非 GitHub 链接（如 `@remotion/sfx`、Pexels/Pixabay、部分官网/文档链接）不在本归档表内，仍保留在原清单。

## 1. 数据总览

**规范仓库 306 个** ｜ 源清单 308 个链接条目 ｜ 新增（§19–20）95 条 / 旧条目 213 条（合并别名前） ｜ 层：表现力引擎 105；声音层 84；生产方法层 63；质量与画幅层 27；素材资产层 18；生产底座 9

### 1.1 主分类分布（16 类）

| 代码 | 能力域 | 数量 | 占比 | 对应确认项/阶段 | 层 | 代表项目（按星标，仅参考） |
|---|---|---:|---:|---|---|---|
| **P00** | 整片Skill与生产方法 | 42 | 13.7% | 改写方案 / 分镜（阶段 0–3） | 生产方法层 | Vincentwei1021/video-shotcraft（27,432）、mromidev/claude-animated-shorts（7,104）、Vincentwei1021/anything2explainer（4,130） |
| **P01** | 渲染引擎与工程底座 | 9 | 2.9% | 全片渲染（阶段 8） | 生产底座 | heygen-com/hyperframes（108,205）、3b1b/manim（97,822）、OpenMontageInc/OpenMontage（88,980） |
| **P02** | 动效/组件/模板/图形库 | 55 | 18.0% | 动效、组件（阶段 3–4、8） | 表现力引擎 | mrdoob/three.js（121,389）、d3/d3（114,143）、animate-css/animate.css（83,140） |
| **P03** | 风格/视觉参考/设计原则 | 11 | 3.6% | 风格（阶段 0、2、3） | 表现力引擎 | 3b1b/videos（11,621）、Vincentwei1021/mg-styles-15（4,953）、edenfunf/reelmimic（2,077） |
| **P04** | AI提示词与生图/生视频 | 9 | 2.9% | 可选 AI 补充镜头 / 提示词参考（阶段 0、2） | 表现力引擎 | ZeroLu/awesome-seedance（2,923）、YouMind-OpenLab/awesome-seedance-2-prompts（2,297）、rediumvex/ai-video-generator-claude（533） |
| **P05** | 运镜与镜头语言 | 13 | 4.2% | 运镜（阶段 3、8） | 表现力引擎 | pmndrs/drei（10,291）、yomotsu/camera-controls（2,465）、sirioberati/ai-filmmaking-camera-control-seedance-2-5（765） |
| **P06** | 转场/着色器/后期 | 17 | 5.6% | 转场 / 后期（阶段 3、8） | 表现力引擎 | gl-transitions/gl-transitions（2,293）、0beqz/realism-effects（1,765）、f0e/blur（1,001） |
| **P07** | 画幅/版式/竖屏/封面 | 7 | 2.3% | 画幅 / 交付物（阶段 2、8、10） | 质量与画幅层 | jwagner/smartcrop.js（12,963）、lumtekvn/lumreels（902）、chenwr727/ShortDeck（260） |
| **P08** | 画质/编码/超分/QA | 12 | 3.9% | 画质 / QA（阶段 2、8–10） | 质量与画幅层 | opencv/opencv（92,064）、FFmpeg/FFmpeg（69,741）、HandBrake/HandBrake（25,426） |
| **P09** | 帧率/插帧 | 8 | 2.6% | 帧率（阶段 2、8） | 质量与画幅层 | k4yt3x/video2x（23,150）、AaronFeng753/Waifu2x-Extension-GUI（17,374）、baowenbo/DAIN（8,305） |
| **P10** | 配乐/音乐/节拍 | 22 | 7.2% | 配乐 / 卡点前置（阶段 2、3、5） | 声音层 | deezer/spleeter（28,570）、facebookresearch/audiocraft（24,036）、ACE-Music/ACE-Step-1.5（16,107） |
| **P11** | 配音/TTS/声音克隆 | 29 | 9.5% | 配音（阶段 2、5、8） | 声音层 | debpalash/VoiceStudio（129,480）、bilibili/GPT-SoVITS（64,646）、microsoft/VibeVoice（57,851） |
| **P12** | 音效/Foley/混音素材 | 20 | 6.5% | 音效（阶段 2、5、8） | 声音层 | Tonejs/Tone.js（15,065）、Leonxlnx/earshot（7,382）、OpenMOSS/MOSS-TTS（4,464） |
| **P13** | 字幕/对齐/口型 | 13 | 4.2% | 配音/字幕（阶段 2、5、8） | 声音层 | openai/whisper（114,904）、ggml-org/whisper.cpp（56,169）、SYSTRAN/faster-whisper（27,558） |
| **P14** | 素材/字体/图标/3D/配色 | 18 | 5.9% | 风格/交付物（阶段 4、10） | 素材资产层 | lxgw/LxgwWenKai（27,548）、lucide-icons/lucide（26,582）、tabler/tabler-icons（23,059） |
| **P15** | 剪辑/自动化/卡点剪辑/流水线 | 21 | 6.9% | 自动化 / 交付包（阶段 8–10） | 生产方法层 | n8n-io/n8n（214,345）、Comfy-Org/ComfyUI（151,594）、harry0703/MoneyPrinterTurbo（149,403） |

### 1.2 许可分布（需先核许可的不要直接采用）

| 许可桶 | 数量 | 占比 | 说明 |
|---|---:|---:|---|
| 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | 185 | 60.5% | 可代码复用；仍读 NOTICE/署名要求 |
| 未标注/未声明 | 67 | 21.9% | 原清单未列许可或 API 无许可信息 |
| 自定义/非OSI | 17 | 5.6% | 自定义/源码可用/fair-code；商用或再分发前核对 |
| CC0 | 9 | 2.9% | 公有领域贡献，音频/素材友好 |
| AGPL-3.0 | 8 | 2.6% | 网络分发/衍生需评估 AGPL 义务 |
| GPL 系列 | 8 | 2.6% | 衍生分发通常需同许可开源 |
| 未声明/需核对 | 4 | 1.3% | GitHub 返回未声明或清单写未声明；先查 LICENSE |
| LGPL | 3 | 1.0% | 链接方式/分发需评估 LGPL |
| CC-BY | 2 | 0.7% | 需署名 |
| OFL（字体） | 2 | 0.7% | 字体嵌入/再分发遵循 OFL |
| MPL-2.0 | 1 | 0.3% | 文件级 copyleft |

### 1.3 星标热度分布

| 星标区间 | 数量 | 占比 |
|---|---:|---:|
| ≥10k | 80 | 26.1% |
| 1k–10k | 93 | 30.4% |
| 100–1k | 61 | 19.9% |
| <100 | 72 | 23.5% |
| 未标星/未知 | 0 | 0.0% |

### 1.4 能力分层

| 层 | 包含分类 | 仓库数 | 在视频感里的作用 |
|---|---|---:|---|
| 生产方法层 | P00、P15 整片Skill与生产方法 / 剪辑/自动化/卡点剪辑/流水线 | 63 | 生产流程/方法论（Agent skills、流水线、自动化）——决定结构，不直接等于画面质感 |
| 生产底座 | P01 渲染引擎与工程底座 | 9 | HyperFrames / Remotion / Manim 等渲染引擎与工程，以及 AI 素材流水线 |
| 表现力引擎 | P02、P03、P04、P05、P06 动效/组件/模板/图形库 / 风格/视觉参考/设计原则 / AI提示词与生图/生视频 / 运镜与镜头语言 / 转场/着色器/后期 | 105 | 风格/提示词/动效/运镜/转场——决定画面“像视频还是像 PPT” |
| 声音层 | P10、P11、P12、P13 配乐/音乐/节拍 / 配音/TTS/声音克隆 / 音效/Foley/混音素材 / 字幕/对齐/口型 | 84 | 配乐/节拍/配音/音效/字幕——决定节奏、情绪与声画同步 |
| 质量与画幅层 | P07、P08、P09 画幅/版式/竖屏/封面 / 画质/编码/超分/QA / 帧率/插帧 | 27 | 画幅/画质/帧率/QA——决定交付规格与成片稳定 |
| 素材资产层 | P14 素材/字体/图标/3D/配色 | 18 | 字体/图标/3D/配色——决定视觉上限与统一性 |

> 读法：表现力引擎 + 声音层合计 189 / 306（61.8%），说明“素材/能力”并不缺；缺的是把这些能力编排成**镜头语法 + 节奏 + 动效设计 + 声画同步**的工作流约束。仅按「每句一张卡 + 每屏文字」出片，即使引擎再强也会像幻灯片。

## 2. 全量分类归档（P00–P15）

### P00 · 整片Skill与生产方法（42）

从选题/文案到成片的 Skill、方法论文档与整片提示结构。对应确认项/阶段：改写方案 / 分镜（阶段 0–3）。层：生产方法层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-001 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 27,432 | Apache-2.0 | §3 | 124 张分镜配方卡、150 个动效预览、卡点、音效设计、剪映导出 | 主力候选 |
| VK-002 | [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | 7,104 | MIT | §3 | three.js + Remotion 的 2D 角色 3D 世界动画短片 | 按需候选 |
| VK-003 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,130 | 自定义 | §3 | 主题 → 旁白讲解视频，纯代码逐帧 | 先核许可（候选/灵感） |
| VK-004 | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 3,921 | 自定义 | §3 | 180 个 Agent 视频 skill 的分类索引，按类型分级 | 先核许可（候选/灵感） |
| VK-005 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3,631 | 自定义 | §3 | 15 个剪辑 skill、406 张动效卡、HyperFrames 模板 | 先核许可（候选/灵感） |
| VK-006 | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 2,969 | MIT | §3 | 16 种动画风格（PS2/Sims/Vox/Kurzgesagt 等） | 按需候选 |
| VK-007 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | 2,859 | 自定义 | §3 | 旁白驱动的解说动画，逐词同步、109 张动效卡 | 先核许可（候选/灵感） |
| VK-008 | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | 2,524 | MIT | §3 | 复刻 100+ 爆款频道视觉风格（Vox / Kurzgesagt / 3B1B 等），Three.js + Canvas | 按需候选 |
| VK-009 | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 2,273 | Apache-2.0 | §3 | 动效品味提升 skill | 按需候选 |
| VK-010 | [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) | 2,004 | 自定义 | §1 | 拆解爆款视频，导演分镜表，自动配音效，一键出片 | 先核许可（候选/灵感） |
| VK-011 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 1,850 | MIT | §3 | Remotion 全流程（剪辑、B-roll、字幕、音效设计） | 按需候选 |
| VK-012 | [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) | 1,200 | MIT | §1 | 知识点 → 有旁白、每句有出处的短片；44 套风格；代码逐帧成片 | 按需候选 |
| VK-013 | [feicaiclub/video-spec-builder](https://github.com/feicaiclub/video-spec-builder) | 1,103 | MIT | §3 | 把想法逼成精确到秒的 video-spec.md，交 HyperFrames 渲染 | 按需候选 |
| VK-014 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1,042 | MIT | §3 | 13 个发布级动效 skill，每帧都是代码 | 按需候选 |
| VK-015 | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 964 | MIT | §3 | HTML + Playwright + ffmpeg 纯代码动效设计，不用 AE / Remotion 授权 | 小样验证 |
| VK-016 | [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | 862 | MIT | §3 | 长视频 → 短视频，动效字幕、音频感知切点 | 小样验证 |
| VK-017 | [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) | 647 | 自定义 | §1 | 手绘白板 MG 动画（rough.js 逐笔绘制），零生图 API 成本，本地 Chrome 秒级重渲 | 先核许可（候选/灵感） |
| VK-018 | [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 491 | MIT | §3 | 先给三个方案和预览，确认后逐帧渲染（Canvas/WebGL/Three/Remotion/HyperFrames） | 小样验证 |
| VK-019 | [geekjourneyx/hyperframes-motion-director](https://github.com/geekjourneyx/hyperframes-motion-director) | 489 | AGPL-3.0 | §3 | 中文优先的 HyperFrames 动效视频生产 skill | 小样验证 |
| VK-020 | [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video) | 271 | 自定义 | §1 | 逆向 8 条爆款原片（1091 帧分析）；讲解设计、结构圣经、画面语法、质量门、渲染手册全套 reference | 先核许可（候选/灵感） |
| VK-021 | [LuZhong-Li/vibe-knowledge-video-skill](https://github.com/LuZhong-Li/vibe-knowledge-video-skill) | 75 | MIT | §1 | 全流程 Skill（文案→分镜→HTML 动画→渲染→音效→发布），带可复现验收脚本与成片样例 | 专项参考 |
| VK-022 | [wchhywizd/vibe-knowledge-interactive](https://github.com/wchhywizd/vibe-knowledge-interactive) | 53 | MIT | §1 | Canvas 逐帧 + Playwright + ffmpeg；互动反常识开场模板、100 条爆款样本、25 个选题 | 专项参考 |
| VK-023 | [mini-yifan/open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) | 49 | 未声明 | §18 | Vibe Video：一句话想法→成片；MiniMax H3 + AutoDL GPU，10 个技能组成的 AI 剧组（编剧/美术/导演/配乐/配音） | 先核许可（候选/灵感） |
| VK-024 | [itwanger/chao-remotion](https://github.com/itwanger/chao-remotion) | 39 | MIT | §1 | Markdown 知识稿 → 小超风格 Remotion 动效视频，本地合成提示音 | 专项参考 |
| VK-025 | [liangdabiao/stem-explainer-video](https://github.com/liangdabiao/stem-explainer-video) | 36 | 未声明 | §18 | 面向 Vibe知识大赏 与老师课件的严格科学作图 STEM 讲解视频 skill | 先核许可（候选/灵感） |
| VK-026 | [worlds3/vibe-knowledge](https://github.com/worlds3/vibe-knowledge) | 33 | — | §1 | 纯前端 Canvas 科普动画 + 制作流程 Skill | 先核许可（候选/灵感） |
| VK-027 | [Jogzh/concept-reel](https://github.com/Jogzh/concept-reel) | 31 | 自定义 | §1 | Canvas 动画 + 字幕 + 确定性渲染 + 事件音效 | 先核许可（候选/灵感） |
| VK-028 | [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) | 26 | MIT | §1 | HyperFrames 卡点成片；查证→文案→卡点→音效→逐帧审片→多平台封面文案 | 专项参考 |
| VK-029 | [syydaniel/juzu](https://github.com/syydaniel/juzu) | 25 | MIT | §3 | 一人剧组：文案到 4K 成片的 B 站知识视频 skill | 专项参考 |
| VK-030 | [YT-smart/vibe-knowledge-video](https://github.com/YT-smart/vibe-knowledge-video) | 21 | — | §1 | vibe知识大赏 skill | 先核许可（候选/灵感） |
| VK-031 | [imjszhang/awesome-code-video](https://github.com/imjszhang/awesome-code-video) | 19 | CC0-1.0 | §3 | 267 个 code-video 模板/食谱/风格索引（Remotion、HyperFrames、Manim、GSAP、Three.js） | 专项参考 |
| VK-032 | [mixailab-team/handdraw-video-skill](https://github.com/mixailab-team/handdraw-video-skill) | 15 | MIT | §18 | 手绘风知识视频：把中文文章交给 Agent 自动成片 | 专项参考 |
| VK-033 | [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video) | 10 | 未声明 | §18 | Claude Code skill：输入主题自动生成 Remotion 卡点动画 + 拟音的中文知识短片 | 先核许可（候选/灵感） |
| VK-034 | [Anlon-27/vibe-video-studio](https://github.com/Anlon-27/vibe-video-studio) | 10 | 未声明 | §18 | 电影级 AI 知识视频引擎 + 抖音爆款流水线：六阶叙事剧本、Canvas 物理动力学、胶囊字幕、BGM/SFX 轨、D3D11+NVENC 导出 | 先核许可（候选/灵感） |
| VK-035 | [xxjj2024/Vibe-Knowledge-Awards-Video-Production](https://github.com/xxjj2024/Vibe-Knowledge-Awards-Video-Production) | 10 | 未声明 | §18 | Vibe知识大赏 视频生产 skill | 先核许可（候选/灵感） |
| VK-036 | [GuanLi22/vibe-knowledge-video-skill](https://github.com/GuanLi22/vibe-knowledge-video-skill) | 8 | MIT | §1 | Remotion 卡点科普，自动 BPM/downbeat 检测、代码合成拟音 | 专项参考 |
| VK-037 | [wangshuosss34/vibe-knowledge-director](https://github.com/wangshuosss34/vibe-knowledge-director) | 7 | MIT | §1 | 47 款风格，Remotion，横屏主片 + 竖屏衍生 | 专项参考 |
| VK-038 | [AlbertPine/vibe-knowledge-video-director](https://github.com/AlbertPine/vibe-knowledge-video-director) | 5 | 未声明 | §18 | Codex skill：先查证、故事优先的中文知识视频，连续动效 + 语义屏上文字 + 渲染级 QA | 先核许可（候选/灵感） |
| VK-039 | [steseven/vibe-make](https://github.com/steseven/vibe-make) | 5 | 自定义 | §1 | 选题到成片，配 HyperFrames | 先核许可（候选/灵感） |
| VK-040 | [huihui20020206-gif/vibe-motion-director](https://github.com/huihui20020206-gif/vibe-motion-director) | 1 | MIT | §18 | 无旁白中文字幕知识视频：选题查证→导演构思→逐镜计划→Remotion 合成→审片返工 | 专项参考 |
| VK-041 | [createsomethingq3k/vibe-knowledge-film](https://github.com/createsomethingq3k/vibe-knowledge-film) | 0 | MIT | §18 | 无旁白代码渲染知识短片 skill | 专项参考 |
| VK-042 | [S-Fan-ZJU/vibe-knowledge-video](https://github.com/S-Fan-ZJU/vibe-knowledge-video) | 0 | 未声明 | §18 | 中文优先的 Agent skill，覆盖科学/历史/数学知识视频 | 先核许可（候选/灵感） |

### P01 · 渲染引擎与工程底座（9）

把代码/HTML/React/向量图形渲染成视频的引擎与迁移工程。对应确认项/阶段：全片渲染（阶段 8）。层：生产底座。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-043 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 108,205 | Apache-2.0 | §2 | 写 HTML，渲 MP4；Agent 友好；本机已装 hyperframes 技能 | 主力候选 |
| VK-044 | [3b1b/manim](https://github.com/3b1b/manim) | 97,822 | MIT | §2 | 数学讲解动画引擎（3Blue1Brown） | 主力候选 |
| VK-045 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 88,980 | AGPL-3.0 | §2 | 自然语言 → 完整视频的 AI agent 生产系统；本机有知识库 | 主力候选 |
| VK-046 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 79,839 | 源码可用（非 OSI，>3 人公司需商业授权） | §2 | React 写视频；本机已装 remotion-* 技能 | 先核许可（候选/灵感） |
| VK-047 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | 44,267 | MIT | §2 | Manim 社区维护版，文档更友好 | 主力候选 |
| VK-048 | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 21,206 | MIT | §2 | 矢量讲解动画 + 实时编辑器 | 主力候选 |
| VK-049 | [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5,030 | Apache-2.0 | §2 | 本地 HTML→MP4，21 模板，AI soundtrack | 按需候选 |
| VK-050 | [midrender/revideo](https://github.com/midrender/revideo) | 4,278 | MIT | §2 | TypeScript 生成器 + 无头渲染 API，适合批量服务端渲染 | 按需候选 |
| VK-051 | [itsjwill/vanta](https://github.com/itsjwill/vanta) | 191 | 自定义 | §13 | 流水线：基于 Remotion 的开源 AI 视频引擎（声音克隆、数字人、动画） | 先核许可（候选/灵感） |

### P02 · 动效/组件/模板/图形库（55）

动画组件、Remotion/HyperFrames 模板、动效 Skill、Canvas/WebGL/2D 图形与代码动效库。对应确认项/阶段：动效、组件（阶段 3–4、8）。层：表现力引擎。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-052 | [mrdoob/three.js](https://github.com/mrdoob/three.js) | 121,389 | MIT | §5 | 3D / WebGL 场景 | 主力候选 |
| VK-053 | [d3/d3](https://github.com/d3/d3) | 114,143 | ISC | §14 | 画面：数据可视化（动态图表、比例尺、过渡） | 主力候选 |
| VK-054 | [animate-css/animate.css](https://github.com/animate-css/animate.css) | 83,140 | 未声明 | §14 | 动效：CSS 动画预设，做即时入场/强调效果 | 先核许可（候选/灵感） |
| VK-055 | [juliangarnier/anime](https://github.com/juliangarnier/anime) | 75,964 | MIT | §5 | JS 动画引擎（CSS/SVG/Canvas/WebGL） | 主力候选 |
| VK-056 | [pixijs/pixijs](https://github.com/pixijs/pixijs) | 49,149 | MIT | §14 | 画面/动效：2D WebGL/WebGPU 渲染引擎，做粒子、滤镜、大图层动效 | 主力候选 |
| VK-057 | [motiondivision/motion](https://github.com/motiondivision/motion) | 36,863† | MIT | §5 | Framer Motion，React 动画 | 主力候选 |
| VK-058 | [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 34,479† | MIT | §14 | 画面/3D：React 写 Three.js，做 3D 知识场景与运镜 | 主力候选 |
| VK-059 | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 33,060 | MIT | §5 | AE 导出的 Lottie 播放 | 主力候选 |
| VK-060 | [greensock/GSAP](https://github.com/greensock/GSAP) | 32,385 | 自定义（多数免费，部分插件收费） | §5 | 时间线动画 | 先核许可（候选/灵感） |
| VK-061 | [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | 31,589† | MIT | §14 | 画面：Canvas 图形库，做对象变换与交互式图形 | 主力候选 |
| VK-062 | [processing/p5.js](https://github.com/processing/p5.js) | 24,545 | LGPL-2.1 | §14 | 画面/动效：创意编程，生成艺术、粒子、程序动画 | 主力候选 |
| VK-063 | [rough-stuff/rough](https://github.com/rough-stuff/rough) | 21,629 | MIT | §5 | 手绘草图风格图形 | 主力候选 |
| VK-064 | [KaTeX/KaTeX](https://github.com/KaTeX/KaTeX) | 20,614 | MIT | §14 | 画面/公式：更快的公式渲染，适合实时逐帧渲染 | 主力候选 |
| VK-065 | [Popmotion/popmotion](https://github.com/Popmotion/popmotion) | 20,173 | 未声明 | §14 | 动效：轻量动画/物理缓动库 | 先核许可（候选/灵感） |
| VK-066 | [plotly/plotly.js](https://github.com/plotly/plotly.js) | 18,407 | MIT | §14 | 画面：交互图表，可导出动画帧 | 主力候选 |
| VK-067 | [maxwellito/vivus](https://github.com/maxwellito/vivus) | 15,511 | MIT | §19.8 | SVG 描边绘制动画 → 白板/手绘「画出来」效果（与 lazy-line-painter 互为备选） | 主力候选 |
| VK-068 | [konvajs/konva](https://github.com/konvajs/konva) | 15,292 | MIT | §14 | 画面：Canvas 2D 场景图，适合做可编辑的图形动画 | 主力候选 |
| VK-069 | [theatre-js/theatre](https://github.com/theatre-js/theatre) | 13,327 | Apache-2.0 | §5 | Web 动效编辑器（注意 2024 后更新放缓） | 主力候选 |
| VK-070 | [mathjax/MathJax](https://github.com/mathjax/MathJax) | 10,959 | Apache-2.0 | §14 | 画面/公式：网页数学公式渲染，配 GSAP 做公式推演 | 主力候选 |
| VK-071 | [mattdesl/canvas-sketch](https://github.com/mattdesl/canvas-sketch) | 5,346 | MIT | §5 | Canvas 生成艺术框架 | 按需候选 |
| VK-072 | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 4,675 | MIT | §19.8 | 动效原则 Skill：timing、easing、choreography、Disney 原则 → 动效方案评分与生成规则 | 按需候选 |
| VK-073 | [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 3,799 | MIT | §12 | 动效：Agent skill，片头/宣传/栏目包装/动态文字（kinetic typography） | 按需候选 |
| VK-074 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,217 | MIT | §12 | 动效：56 个开源 skill 教编码 Agent 做动效图形 | 按需候选 |
| VK-075 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 2,966 | MIT | §19.8 | 代码动效片：coding agent 导演的电影感发布片与 motion design → 片头/开场参考 | 按需候选 |
| VK-076 | [daybrush/scenejs](https://github.com/daybrush/scenejs) | 2,797 | MIT | §14 | 动效：JS/CSS 时间线动画库 | 按需候选 |
| VK-077 | [Remocn/remocn](https://github.com/Remocn/remocn) | 2,209 | MIT | §12 | 组件/风格：Remotion 用的动效、转场、背景、场景，复制即用，适合做系列视觉签名 | 按需候选 |
| VK-078 | [merri-ment/lazy-line-painter](https://github.com/merri-ment/lazy-line-painter) | 1,977 | MIT | §14 | 动效：SVG 路径描边动画库，做“画出来”的白板/线稿效果 | 按需候选 |
| VK-079 | [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | 1,750 | MIT | §19.8 | 动效设计/审片 skill：双模式（构建有意图的动效 or 审查现有动画）→ 动效审片规则 | 按需候选 |
| VK-080 | [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | 1,280 | MIT | §5 | Rive 2D 绑定动画运行时 | 按需候选 |
| VK-081 | [pixijs/filters](https://github.com/pixijs/filters) | 1,168 | MIT | §14 | 特效：PixiJS 显示滤镜集（发光、模糊、位移） | 按需候选 |
| VK-082 | [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | 1,157 | MIT | §12 | 动效：编码 Agent 用的动效工具箱 | 按需候选 |
| VK-083 | [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | 981 | MIT | §5 | 新一代 dotLottie 播放器（Rust/WASM） | 小样验证 |
| VK-084 | [pixijs-userland/particle-emitter](https://github.com/pixijs-userland/particle-emitter) | 857 | MIT | §14 | 动效：PixiJS 粒子系统（星野、火花、尘埃） | 小样验证 |
| VK-085 | [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) | 736 | 未声明 | §19.8 | 复用 skills 库：creation / recreation / motion design / openers / QA → 流程模板 | 先核许可（候选/灵感） |
| VK-086 | [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | 624 | MIT | §12 | 动效：用代码做产品发布级动效视频 | 小样验证 |
| VK-087 | [av/remotion-bits](https://github.com/av/remotion-bits) | 529 | 未声明 | §12 | 组件：现成动画组件——图表、转场、文字揭示 | 先核许可（候选/灵感） |
| VK-088 | [DanteAlighieri13210914/pv-tool](https://github.com/DanteAlighieri13210914/pv-tool) | 466 | 未声明 | §19.8 | 自动 kinetic typography → 动态文字排版参考 | 先核许可（候选/灵感） |
| VK-089 | [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | 319† | — | §2·模板 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） | 先核许可（候选/灵感） |
| VK-090 | [aykutucesai/motionforge](https://github.com/aykutucesai/motionforge) | 318 | MIT | §12 | 动效：开源 AI 动效设计工具链 | 小样验证 |
| VK-091 | [remotion-dev/template-audiogram](https://github.com/remotion-dev/template-audiogram) | 283† | — | §2·模板 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） | 先核许可（候选/灵感） |
| VK-092 | [remotion-dev/template-code-hike](https://github.com/remotion-dev/template-code-hike) | 227† | — | §2·模板 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） | 先核许可（候选/灵感） |
| VK-093 | [DojoCodingLabs/remotion-superpowers](https://github.com/DojoCodingLabs/remotion-superpowers) | 220 | MIT | §12 | 工作流：给 Remotion 的完整视频制作工作室，支持 Claude Code/Codex/Gemini | 小样验证 |
| VK-094 | [codrops/KineticTypePageTransition](https://github.com/codrops/KineticTypePageTransition) | 134 | MIT | §19.8 | 动态文字转场概念 → 字体转场灵感 | 小样验证 |
| VK-095 | [remotion-dev/template-three](https://github.com/remotion-dev/template-three) | 130† | MIT | §2·模板 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） | 小样验证 |
| VK-096 | [ali-abassi/remotion-templates](https://github.com/ali-abassi/remotion-templates) | 72† | — | §2·模板 | ali-abassi/remotion-templates — 72★，100 个模板族 / 1000 个模板，附 Agent 配方 | 先核许可（候选/灵感） |
| VK-097 | [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | 57 | MIT | §12 | 动效：卡点动态字体 skill，文字随拍点入场 | 专项参考 |
| VK-098 | [svgdotjs/svg.pathmorphing.js](https://github.com/svgdotjs/svg.pathmorphing.js) | 57 | MIT | §14 | 动效：SVG 路径形变，做形态渐变/概念变形 | 专项参考 |
| VK-099 | [degueba/onda](https://github.com/degueba/onda) | 34† | MIT | §2·模板 | degueba/onda — 34★，MIT，可复制粘贴的 Remotion 动效组件 | 专项参考 |
| VK-100 | [VisualxIntelligence/motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) | 34 | MIT | §12 | 动效：AI 辅助动效设计的 skill 与工具（发布片、开场等） | 专项参考 |
| VK-101 | [RenderComp/free-remotion-templates](https://github.com/RenderComp/free-remotion-templates) | 29† | MIT | §2·模板 | RenderComp/free-remotion-templates — 29★，50 个 MIT 模板 | 专项参考 |
| VK-102 | [remotion-dev/template-music-visualization](https://github.com/remotion-dev/template-music-visualization) | 28† | — | §2·模板 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） | 先核许可（候选/灵感） |
| VK-103 | [shreefentsar/remotion-video-toolkit](https://github.com/shreefentsar/remotion-video-toolkit) | 25 | 未声明 | §12 | 工作流/组件：本机 remotion-video-toolkit 技能的上游仓库 | 先核许可（候选/灵感） |
| VK-104 | [POUND0423/claude-animated-text](https://github.com/POUND0423/claude-animated-text) | 17 | MIT | §12 | 动效/中文字幕：64 种中文文字动态展示页，附 AI 指令与 MP4 输出脚本 | 专项参考 |
| VK-105 | [beast-ofcourse/awesome-motion-graphics](https://github.com/beast-ofcourse/awesome-motion-graphics) | 15 | MIT | §5 | 免费动效资源索引（字体、效果、着色器、粒子、转场） | 专项参考 |
| VK-106 | [vargHQ/code2video-templates](https://github.com/vargHQ/code2video-templates) | 8 | MIT | §12 | 组件：给 AI Agent 的 code2video 模板 | 专项参考 |

### P03 · 风格/视觉参考/设计原则（11）

风格套系、爆款视觉风格复刻、动效设计原则与风格示例。对应确认项/阶段：风格（阶段 0、2、3）。层：表现力引擎。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-107 | [3b1b/videos](https://github.com/3b1b/videos) | 11,621 | 未声明 | §19.1 | 数学/物理解说风：3Blue1Brown 官方 Manim 场景源码 → 公式、动画节奏与分镜风格参考 | 先核许可（候选/灵感） |
| VK-108 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 4,953 | MIT | §19.1 | 风格/动效：15 种 motion design 风格，每种由 Opus 5.5 用一个 prompt 写成代码成片；可看片、抄 prompt、读源码 → 直接做改写方案/风格选项的参考池 | 按需候选 |
| VK-109 | [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) | 2,077 | MIT | §19.1 | 风格复刻：AI video style cloning（2D 动画）——给参考视频/YouTube 链接，Claude Code/Codex 重建其节奏与风格 → 「参考片风格拆解」能力 | 按需候选 |
| VK-110 | [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) | 1,754 | MIT | §19.1 | 口播讲解风：topic → narrated explainer video 的 Agent skill → 有口播路线参考 | 按需候选 |
| VK-111 | [vincentsch/explainroo](https://github.com/vincentsch/explainroo) | 1,683 | MIT | §19.1 | 讲解视频流水线：本地 Kokoro 声音 + Whisper 词级时间 + Canvas 渲染；topic → explainer/product demo → 带字幕同步的风格方案 | 按需候选 |
| VK-112 | [petergyang/video-explainer](https://github.com/petergyang/video-explainer) | 886 | MIT | §19.1 | 多风格解释片：topic/doc/codebase/URL → 1 分钟 explainer，Motion / Illustrated / 3D 三种风格 → 风格切换与选型对照 | 小样验证 |
| VK-113 | [guanmo-ai/awesome-ai-motion](https://github.com/guanmo-ai/awesome-ai-motion) | 761 | 未声明 | §19.8 | 动效灵感索引：动效/创意视频/交互艺术案例 + 源码 + prompts + making-of → 方案参考 | 先核许可（候选/灵感） |
| VK-114 | [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | 649 | 未声明 | §19.1 | 风格 Skill：Claude Code 视频制作 skills，一种风格一个 skill（含手绘动画），每帧与音符代码生成 → 多风格方案候选 | 先核许可（候选/灵感） |
| VK-115 | [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) | 475 | MIT | §19.1 | Vox 风讲解：一个 topic prompt → Vox-style explainer（脚本、关键帧、动画、配音、音乐）→ Vox 风改写方案参考 | 小样验证 |
| VK-116 | [HiAPIAI/awesome-opus-5-5-video-styles](https://github.com/HiAPIAI/awesome-opus-5-5-video-styles) | 88 | CC-BY-4.0 | §19.1 | 风格词库：425 条视频提示词按 12 种视觉风格归档，带可复制风格配方 → 风格候选池、匹配理由词表 | 专项参考 |
| VK-117 | [vawe-hq/awesome-motion-design](https://github.com/vawe-hq/awesome-motion-design) | 0 | CC0-1.0 | §12 | 动效/风格：动效设计资源索引（灵感、缓动与时间、视频资源） | 专项参考 |

### P04 · AI提示词与生图/生视频（9）

Seedance/Veo/Kling 等 AI 视频与生图提示词、AI 生成技能与工作流。对应确认项/阶段：可选 AI 补充镜头 / 提示词参考（阶段 0、2）。层：表现力引擎。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-118 | [ZeroLu/awesome-seedance](https://github.com/ZeroLu/awesome-seedance) | 2,923 | MIT | §4 | Seedance 2.0 高保真提示词合集（电影级过渡、角色一致性、动作序列） | 按需候选 |
| VK-119 | [YouMind-OpenLab/awesome-seedance-2-prompts](https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts) | 2,297 | 自定义 | §11 | 提示词：2000+ 条 Seedance 2.0 生成提示词（电影感/动漫/UGC 等），找风格参考句式 | 先核许可（候选/灵感） |
| VK-120 | [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude) | 533 | MIT | §4 | 10 个 Claude skill 生成 Seedance 2.0 提示词 | 小样验证 |
| VK-121 | [Anil-matcha/awesome-seedance-2.5-api-prompts](https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts) | 340 | 未声明 | §11 | 提示词：Seedance 2.5 提示词与 API 用法（注意版本兼容） | 先核许可（候选/灵感） |
| VK-122 | [geekjourneyx/awesome-ai-video-prompts](https://github.com/geekjourneyx/awesome-ai-video-prompts) | 94 | MIT | §4 | Veo / Sora / Runway / Pika / Kling 官方指南与提示词模板 | 专项参考 |
| VK-123 | [ZeroLu/seedance2.0-how-to](https://github.com/ZeroLu/seedance2.0-how-to) | 61 | 未声明 | §11 | 工作流：Seedance 2.0 在即梦等平台的接入/使用教程 | 先核许可（候选/灵感） |
| VK-124 | [cliprise/awesome-image-to-video-prompts](https://github.com/cliprise/awesome-image-to-video-prompts) | 9 | 未声明 | §11 | 提示词/运镜：图生视频提示词与工作流示例 | 先核许可（候选/灵感） |
| VK-125 | [ofoxai/awesome-ai-video-prompts](https://github.com/ofoxai/awesome-ai-video-prompts) | 7 | CC0-1.0 | §4 | 276 个已验证案例（Seedance 2.5、Hailuo 3、Wan 3.0），含参数与可播放输出 | 专项参考 |
| VK-126 | [cliprise/awesome-seedance-2-prompts](https://github.com/cliprise/awesome-seedance-2-prompts) | 4 | 未声明 | §11 | 提示词：Seedance 2.0 提示词、多模态工作流、图生视频示例 | 先核许可（候选/灵感） |

### P05 · 运镜与镜头语言（13）

相机运动提示词、镜头语言、3D 相机控制与摄影参考。对应确认项/阶段：运镜（阶段 3、8）。层：表现力引擎。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-127 | [pmndrs/drei](https://github.com/pmndrs/drei) | 10,291 | MIT | §19.9 | react-three-fiber 辅助组件（相机、环境、后期等）→ Three.js 3D 场景与相机动画实现参考 | 主力候选 |
| VK-128 | [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | 2,465 | MIT | §19.9 | three.js 相机控制：类似 OrbitControls 但支持平滑过渡与更多运镜参数 → 代码虚拟摄影机主力参考 | 按需候选 |
| VK-129 | [sirioberati/ai-filmmaking-camera-control-seedance-2-5](https://github.com/sirioberati/ai-filmmaking-camera-control-seedance-2-5) | 765 | MIT | §11 | 运镜：用 Seedance 2.5 + Three.js 做镜头控制，从参考片反推相机运动，可迁移到代码虚拟摄影机 | 小样验证 |
| VK-130 | [fujc683/seedance-2-5-flash-camera-movements](https://github.com/fujc683/seedance-2-5-flash-camera-movements) | 434 | 未声明 | §19.9 | 12 种 AI 视频运镜短语：text-to-video 可复制运镜提示词 → 运镜词库/候选池 | 先核许可（候选/灵感） |
| VK-131 | [liyue-aigc/xianxia-cinematic-video-director](https://github.com/liyue-aigc/xianxia-cinematic-video-director) | 286 | 未声明 | §19.9 | 仙侠电影分镜+运镜+连续性 Codex Skill → 古风/叙事运镜结构参考 | 先核许可（候选/灵感） |
| VK-132 | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | 246 | MIT | §11 | 运镜：电影摄影提示词速查 + Agent Skill，镜头角度、运镜词、光线配方 | 小样验证 |
| VK-133 | [gulucaptain/CameraNoise](https://github.com/gulucaptain/CameraNoise) | 221 | 未声明 | §19.9 | AI 视频相机运动忠实控制（ICML'26 研究）→ 生成视频运镜一致性参考 | 先核许可（候选/灵感） |
| VK-134 | [Carmenw1203/DanceCamera3D-Official](https://github.com/Carmenw1203/DanceCamera3D-Official) | 119 | MIT | §19.9 | 音乐+舞蹈驱动 3D 相机轨迹（CVPR 2024）→ 按音乐节奏/动作排运镜轨迹的研究参考 | 小样验证 |
| VK-135 | [nikolasfaria/video-sharingan](https://github.com/nikolasfaria/video-sharingan) | 37 | MIT | §11 | 运镜：从参考视频反推相机运动（「复制任意运镜」），可迁移到代码虚拟摄影机 | 专项参考 |
| VK-136 | [yinxiaowai/awesome-ai-video-camera-movement-prompts](https://github.com/yinxiaowai/awesome-ai-video-camera-movement-prompts) | 4 | 未声明 | §11 | 运镜：镜头运动提示词图库，带可播放示例 | 先核许可（候选/灵感） |
| VK-137 | [patipanpealt/alt-cinematography-reference](https://github.com/patipanpealt/alt-cinematography-reference) | 3 | 未声明 | §11 | 运镜/镜头语言：单页参考——景别、机位角度、运动、光线术语 | 先核许可（候选/灵感） |
| VK-138 | [haimian01/ai-video-director](https://github.com/haimian01/ai-video-director) | 1 | 未声明 | §11 | 分镜/运镜：AI 视频导演与提示词工程 skill，含 storyboard 与运镜 | 先核许可（候选/灵感） |
| VK-139 | [quanluo/awesome-gemini-omni-prompts](https://github.com/quanluo/awesome-gemini-omni-prompts) | 1 | 未声明 | §11 | 运镜：Gemini Omni 视频提示词，含运镜控制公式与关键帧导演 | 先核许可（候选/灵感） |

### P06 · 转场/着色器/后期（17）

转场集合、GLSL/FFmpeg 转场、滤镜、后期合成与特效。对应确认项/阶段：转场 / 后期（阶段 3、8）。层：表现力引擎。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-140 | [gl-transitions/gl-transitions](https://github.com/gl-transitions/gl-transitions) | 2,293 | 未声明（各 shader 见仓库） | §19.10 | 开源 GLSL 转场集合：WebGL/视频转场的标准库 → 新 shader 转场来源（可与本机 14 shader 互补） | 先核许可（候选/灵感） |
| VK-141 | [0beqz/realism-effects](https://github.com/0beqz/realism-effects) | 1,765 | MIT | §13 | 画面/3D：three.js 的 SSGI、运动模糊、TAA 后处理 | 按需候选 |
| VK-142 | [f0e/blur](https://github.com/f0e/blur) | 1,001 | GPL-3.0 | §13 | 后期/动效：给视频加运动模糊，让代码动画更有速度感 | 按需候选 |
| VK-143 | [transitive-bullshit/ffmpeg-concat](https://github.com/transitive-bullshit/ffmpeg-concat) | 996 | 未声明 | §19.10 | ffmpeg + OpenGL 转场串接视频 → 代码片成片后加转场 | 先核许可（候选/灵感） |
| VK-144 | [gre/diaporama](https://github.com/gre/diaporama) | 781 | ISC | §13 | 转场：图片/视频内容幻灯片引擎，高质量过渡效果 | 小样验证 |
| VK-145 | [gre/gl-transition-libs](https://github.com/gre/gl-transition-libs) | 776 | MIT | §19.10 | 运行 GL Transitions 的库+源码 → 接入渲染管线 | 小样验证 |
| VK-146 | [transitive-bullshit/ffmpeg-gl-transition](https://github.com/transitive-bullshit/ffmpeg-gl-transition) | 720 | 未声明 | §13 | 转场：FFmpeg + GLSL 在视频流间做 GPU 转场，适合代码片成片后加转场 | 先核许可（候选/灵感） |
| VK-147 | [akella/webGLImageTransitions](https://github.com/akella/webGLImageTransitions) | 499 | 未声明 | §19.10 | WebGL 图像转场集合 → 图片/贴图序列转场 | 先核许可（候选/灵感） |
| VK-148 | [alexiscn/MTTransitions](https://github.com/alexiscn/MTTransitions) | 258 | MIT | §19.10 | iOS 端 GL Transitions 移植 → 移动端/原理参考 | 小样验证 |
| VK-149 | [dmitrykurash/vhs-productions](https://github.com/dmitrykurash/vhs-productions) | 168 | MIT | §13 | 风格/特效：69 种浏览器端复古 VHS/CRT/视频合成滤镜 | 小样验证 |
| VK-150 | [scriptituk/xfade-easing](https://github.com/scriptituk/xfade-easing) | 128 | MIT | §19.10 | FFmpeg xfade 缓动扩展：自定义表达式、CSS easing、GLSL 转场移植 → 成片转场缓动细化 | 小样验证 |
| VK-151 | [yaojie-shen/AutoTransition](https://github.com/yaojie-shen/AutoTransition) | 70 | 未声明 | §19.10 | ECCV 2022 自动推荐视频转场 → 按内容选转场的模型参考 | 先核许可（候选/灵感） |
| VK-152 | [alnitak/shader_presets](https://github.com/alnitak/shader_presets) | 31 | Apache-2.0 | §19.10 | 现成 shader 预设：gl-transitions 转场 + ShaderToy 特效 → 转场/滤镜扩展 | 专项参考 |
| VK-153 | [jdnichollsc/seam](https://github.com/jdnichollsc/seam) | 29 | MIT | §19.10 | 首尾帧 → AI 视频转场（烟雾、水波、甩镜等），Web 端渲染 → 可选 AI 转场（需模型/接口） | 专项参考 |
| VK-154 | [seanghay/studio](https://github.com/seanghay/studio) | 26 | Apache-2.0 | §19.10 | 带 GL 转场的视频编辑器 studio → 编辑器/转场实现参考 | 专项参考 |
| VK-155 | [Rhitottam/transition-studio](https://github.com/Rhitottam/transition-studio) | 2 | MIT | §13 | 转场：WebGL shader + Web Worker 视频转场效果 | 专项参考 |
| VK-156 | [zalramadhan/clipframes](https://github.com/zalramadhan/clipframes) | 0 | 未声明 | §13 | 转场：React 里可逐帧 scrub 的 25 种 WebGL 视频转场 | 先核许可（候选/灵感） |

### P07 · 画幅/版式/竖屏/封面（7）

画幅转换、9:16 竖屏、自动 reframe、版式与封面裁切。对应确认项/阶段：画幅 / 交付物（阶段 2、8、10）。层：质量与画幅层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-157 | [jwagner/smartcrop.js](https://github.com/jwagner/smartcrop.js) | 12,963 | MIT | §19.2 | 内容感知裁剪：图片 smart crop → 封面、配图按成片画幅（16:9 / 9:16 / 1:1）智能裁切 | 主力候选 |
| VK-158 | [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) | 902 | MIT | §19.2 | 9:16 生成+风格：文本 → 160+ 风格竖屏视频；每场 HTML/SVG/WebGL 代码、渲 9:16 MP4（配乐 + 英文/越南语配音）→ 竖屏画幅与风格候选 | 小样验证 |
| VK-159 | [chenwr727/ShortDeck](https://github.com/chenwr727/ShortDeck) | 260 | MIT | §19.2 | 1080×1920 竖屏口播：文章 URL → 1080×1920 竖屏口播视频（AI 写稿、Edge TTS、自动素材、剧本/素材/版式两处确认）→ 竖屏整链参考 | 小样验证 |
| VK-160 | [pycodebr/heditor](https://github.com/pycodebr/heditor) | 126 | 未声明 | §19.2 | 竖屏代码剪辑 skill：创作者向 vertical video editing skill（named styles、HyperFrames）→ 竖屏动效/剪辑方案 | 先核许可（候选/灵感） |
| VK-161 | [GrepCut/OpenClipper](https://github.com/GrepCut/OpenClipper) | 81 | MIT | §19.2 | 长转短 + auto-reframe：本地 Opus Clip 替代，长视频/播客→Shorts/Reels/TikToks（高光、自动重构图）→ 画幅重构流水线 | 专项参考 |
| VK-162 | [KazKozDev/auto-vertical-reframe](https://github.com/KazKozDev/auto-vertical-reframe) | 31 | MIT | §19.2 | 自动竖屏重构 CLI：YOLO 主体跟踪、9:16 保主体在框 → 横改竖工具参考 | 专项参考 |
| VK-163 | [bmezaris/RetargetVid](https://github.com/bmezaris/RetargetVid) | 30 | MIT | §19.2 | 视频画幅重定向：快速 smart-cropping 方法与数据集 → 16:9→9:16 时保护主体的裁切/重排算法参考 | 专项参考 |

### P08 · 画质/编码/超分/QA（12）

编码转码、超分修复、感知画质评估与 QA。对应确认项/阶段：画质 / QA（阶段 2、8–10）。层：质量与画幅层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-164 | [opencv/opencv](https://github.com/opencv/opencv) | 92,064 | Apache-2.0 | §17 | 后期：帧检测/画面分析，做自动化 QA（黑帧、模糊帧、跳帧） | 主力候选 |
| VK-165 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | 69,741 | 未声明（LGPL/GPL 混合） | §19.3 | 画幅/画质/帧率总控：缩放、裁剪、fps、x264/x265 编码、CRF/码率、色彩空间 → 最终封装的底座（本机已装 ffmpeg 9.0.2） | 主力候选 |
| VK-166 | [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | 25,426 | 未声明（GPL 系列） | §19.3 | 转码质量参考：开源转码器，4K/编码预设/滤镜 → 画质与体积平衡的参数参考 | 主力候选 |
| VK-167 | [bloc97/Anime4K](https://github.com/bloc97/Anime4K) | 21,786 | MIT | §19.3 | 实时超分：面向动漫/插画风视频的高质量实时放大（GLSL shader）→ 2D 动画风成片画质提升 | 主力候选 |
| VK-168 | [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds) | 12,183 | MIT（构建脚本） | §19.3 | 各平台 FFmpeg 最新构建：含 libx264/x265 等编码器 → 本机/服务器安装与升级来源 | 主力候选 |
| VK-169 | [Netflix/vmaf](https://github.com/Netflix/vmaf) | 5,691 | 未声明（BSD 系） | §19.3 | 感知画质评测：VMAF 客观分数 → 画质 QA、编码参数对比（不只看码率） | 先核许可（候选/灵感） |
| VK-170 | [Djdefrag/QualityScaler](https://github.com/Djdefrag/QualityScaler) | 3,269 | MIT | §19.3 | AI 放大应用：图像/视频超分（Real-ESRGAN）→ 素材放大参考 | 按需候选 |
| VK-171 | [staxrip/staxrip](https://github.com/staxrip/staxrip) | 3,061 | MIT | §19.3 | 批量编码 GUI：Windows 视频编码（x264/x265/SVT-AV1 等）→ 参数参考与批量转码 | 按需候选 |
| VK-172 | [numz/ComfyUI-SeedVR2_VideoUpscaler](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) | 3,035 | Apache-2.0 | §19.3 | SeedVR2 官方 ComfyUI 节点：视频超分修复 → ComfyUI 画质增强工作流 | 按需候选 |
| VK-173 | [TNTwise/REAL-Video-Enhancer](https://github.com/TNTwise/REAL-Video-Enhancer) | 2,517 | AGPL-3.0 | §19.3 | 本地画质修复：插帧、超分、解压、降噪一体 → 低清素材增强 | 按需候选 |
| VK-174 | [alexheretic/ab-av1](https://github.com/alexheretic/ab-av1) | 1,073 | MIT | §19.3 | AV1 自动寻优：ffmpeg + SVT-AV1 + VMAF 自动选画质/体积折中点 → 高画质小体积成片 | 按需候选 |
| VK-175 | [VQAssessment/DOVER](https://github.com/VQAssessment/DOVER) | 543 | 未声明 | §19.3 | UGC 画质评估：ICCV 2023 美学+技术质量评估 → 画质 QA 参考 | 先核许可（候选/灵感） |

### P09 · 帧率/插帧（8）

视频帧插值与 30→60fps 等帧率提升。对应确认项/阶段：帧率（阶段 2、8）。层：质量与画幅层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-176 | [k4yt3x/video2x](https://github.com/k4yt3x/video2x) | 23,150 | AGPL-3.0 | §19.4 | 超分+插帧框架：ML 视频超分与帧插值 → 30fps→60fps / 放大到 4K | 主力候选 |
| VK-177 | [AaronFeng753/Waifu2x-Extension-GUI](https://github.com/AaronFeng753/Waifu2x-Extension-GUI) | 17,374 | 未声明 | §19.4 | 超分+插帧 GUI：Waifu2x/Real-ESRGAN/Real-CUGAN 等集成、视频/GIF 插帧 → 一体化工具 | 先核许可（候选/灵感） |
| VK-178 | [baowenbo/DAIN](https://github.com/baowenbo/DAIN) | 8,305 | MIT | §19.4 | DAIN 深度感知插帧（CVPR 2019 老牌）→ 对比/学术参考 | 按需候选 |
| VK-179 | [hzwer/ECCV2022-RIFE](https://github.com/hzwer/ECCV2022-RIFE) | 5,781 | MIT | §19.4 | RIFE 帧插值：实时中间流估计（ECCV 2022）→ 30→60fps 主力方案 | 按需候选 |
| VK-180 | [google-research/frame-interpolation](https://github.com/google-research/frame-interpolation) | 3,156 | Apache-2.0 | §19.4 | FILM：大运动场景帧插值 → 复杂运动镜头的 60fps 参考 | 按需候选 |
| VK-181 | [nihui/rife-ncnn-vulkan](https://github.com/nihui/rife-ncnn-vulkan) | 1,159 | MIT | §19.4 | RIFE ncnn Vulkan 实现：轻量本地推理 → 无 CUDA 环境插帧 | 按需候选 |
| VK-182 | [Fannovel16/ComfyUI-Frame-Interpolation](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) | 1,106 | MIT | §19.4 | ComfyUI 插帧节点集 → 工作流接入 | 按需候选 |
| VK-183 | [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | 1,077 | MIT | §19.4 | 实用版 RIFE：更实用的插帧训练/推理 → 成片插帧备选 | 按需候选 |

### P10 · 配乐/音乐/节拍（22）

音乐生成、曲库、节拍/重拍分析、混音母带与音频处理。对应确认项/阶段：配乐 / 卡点前置（阶段 2、3、5）。层：声音层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-184 | [deezer/spleeter](https://github.com/deezer/spleeter) | 28,570 | MIT | §15 | 音频处理：分轨（人声/鼓/贝斯等），做音轨分析或再混音 | 主力候选 |
| VK-185 | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 24,036 | MIT | §6 | MusicGen / AudioGen 等基础模型 | 主力候选 |
| VK-186 | [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | 16,107 | MIT | §6 | 本地音乐生成，<4GB 显存，A100 上 2 秒一首歌，可 LoRA 个性化 | 主力候选 |
| VK-187 | [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | 14,052 | Apache-2.0 | §6 | YuE2 歌曲生成，带旋律和和弦规划、翻唱与编辑 | 主力候选 |
| VK-188 | [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | 10,452 | MIT | §15 | 音频处理：人声/伴奏分离，做闪避混音或提取纯伴奏 | 主力候选 |
| VK-189 | [librosa/librosa](https://github.com/librosa/librosa) | 10,155 | ISC | §15 | 卡点/音频分析：BPM、拍点、onset、节拍网格提取（做 beatgrid.json 的首选） | 主力候选 |
| VK-190 | [spotify/pedalboard](https://github.com/spotify/pedalboard) | 6,569 | GPL-3.0 | §19.5 | Python 音频效果：EQ、压缩、限制器、降噪等插件链 → 配乐/混音母带处理与闪避 | 按需候选 |
| VK-191 | [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | 5,360 | 未声明 | §19.5 | ACE-Step 1.5 专业 UI：本地音乐生成工作台（底层 ACE-Step 1.5 见旧清单六节）→ 批量生成/替换配乐 | 先核许可（候选/灵感） |
| VK-192 | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | 4,875 | 未声明 | §19.5 | 纯 C++/ggml 音频推理：支持 TTS、STT、VAD、语音转换、音乐生成 → 本地一体化音频后端候选 | 先核许可（候选/灵感） |
| VK-193 | [riffusion/riffusion-hobby](https://github.com/riffusion/riffusion-hobby) | 3,909 | MIT | §19.5 | 实时音乐生成：Stable Diffusion for audio → 短循环/氛围 BGM 实验 | 按需候选 |
| VK-194 | [aubio/aubio](https://github.com/aubio/aubio) | 3,803 | GPL-3.0 | §15 | 卡点：实时节拍与音高检测 | 按需候选 |
| VK-195 | [gcui-art/suno-api](https://github.com/gcui-art/suno-api) | 3,334 | LGPL-3.0 | §19.5 | Suno API 封装：用 API 调 Suno 音乐生成并接到 agent → 仅作可选外部路径（需额度、核对合规） | 按需候选 |
| VK-196 | [lucidrains/musiclm-pytorch](https://github.com/lucidrains/musiclm-pytorch) | 3,291 | MIT | §19.5 | MusicLM PyTorch 实现（研究）→ 文本→音乐生成参考 | 按需候选 |
| VK-197 | [bbc/audiowaveform](https://github.com/bbc/audiowaveform) | 2,181 | GPL-3.0 | §19.5 | 波形数据与图像：音频波形 JSON/PNG → 配乐波形可视化、卡点对齐核对 | 按需候选 |
| VK-198 | [CPJKU/madmom](https://github.com/CPJKU/madmom) | 1,752 | 未声明 | §15 | 卡点：音乐信号处理，节拍/downbeat 检测更专业 | 先核许可（候选/灵感） |
| VK-199 | [Stability-AI/stable-audio-3](https://github.com/Stability-AI/stable-audio-3) | 941 | MIT | §6 | Stable Audio 3，含 Small-SFX（CPU 可跑音效模型） | 小样验证 |
| VK-200 | [CPJKU/beat_this](https://github.com/CPJKU/beat_this) | 526 | MIT | §19.5 | 节拍/重拍跟踪：精准 beat tracker → 生成 beatgrid.json 的高精度替代/补充 | 小样验证 |
| VK-201 | [adamstark/BTrack](https://github.com/adamstark/BTrack) | 432 | GPL-3.0 | §19.5 | 实时节拍跟踪（C++）→ 本地节拍分析 | 小样验证 |
| VK-202 | [inikolax/remiqora](https://github.com/inikolax/remiqora) | 395 | MIT | §15 | 音乐：本地 AI 音乐工作室，封装 ACE-Step 1.5 / YuE2，文字生成配乐 | 小样验证 |
| VK-203 | [SoundSafari/CC0-1.0-Music](https://github.com/SoundSafari/CC0-1.0-Music) | 88 | CC0-1.0 | §6 | 约 7,000 首 CC0 音乐（约 40GB） | 专项参考 |
| VK-204 | [WildHoneyPie/BEAST](https://github.com/WildHoneyPie/BEAST) | 49 | MIT | §19.5 | 联合 beat/downbeat 跟踪（ICASSP 2024）→ 小节重拍检测 | 专项参考 |
| VK-205 | [uncle-sheepsky/duru-ai-cc0-bgm](https://github.com/uncle-sheepsky/duru-ai-cc0-bgm) | 0 | CC0-1.0 | §6 | 纯代码合成 BGM，无版权风险 | 专项参考 |

### P11 · 配音/TTS/声音克隆（29）

TTS、声音克隆、配音工作室、语音增强。对应确认项/阶段：配音（阶段 2、5、8）。层：声音层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-206 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 129,480 | AGPL-3.0 | §19.6 | 全本地 ElevenLabs 替代：声音克隆、音色设计、视频配音、转写 → 全本地配音工作室（AGPL，注意分发） | 主力候选 |
| VK-207 | [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | 64,646 | MIT | §16 | 音色：1 分钟数据 few-shot 声音克隆；适合做专属播客音色 | 主力候选 |
| VK-208 | [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) | 57,851 | MIT | §16 | 旁白/音色：前沿长语音与多说话人语音 AI | 主力候选 |
| VK-209 | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 46,342 | MPL-2.0 | §19.6 | TTS 工具箱：多模型、多语种、XTTS 类声音克隆 → 备用音色/研究 | 主力候选 |
| VK-210 | [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | 40,066 | AGPL-3.0 | §16 | 旁白：对话感强的 TTS，适合口语化知识旁白（注意 AGPL） | 主力候选 |
| VK-211 | [RVC-Project/Retrieval-based-Voice-Conversion-WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | 39,668 | MIT | §16 | 音色：≤10 分钟语料训练变声模型，把已合成旁白换成本人音色 | 主力候选 |
| VK-212 | [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | 38,452 | MIT | §19.6 | 即时声音克隆（MIT / MyShell）→ 音色克隆候选 | 主力候选 |
| VK-213 | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 34,192 | 自定义 | §7 | SOTA 开源 TTS | 先核许可（候选/灵感） |
| VK-214 | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | 28,906 | MIT | §19.6 | Chatterbox：开源 TTS 强候选 → 多语配音候选（先实测中文效果） | 主力候选 |
| VK-215 | [index-tts/index-tts](https://github.com/index-tts/index-tts) | 25,580 | 自定义（B 站模型协议，商用需核对） | §7 | 工业级零样本 TTS（本机已有 Frank-V1 音色链路） | 先核许可（候选/灵感） |
| VK-216 | [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | 24,767 | Apache-2.0 | §7 | 多语言声音克隆 + 情感控制 | 主力候选 |
| VK-217 | [DrewThomasson/ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) | 20,849 | Apache-2.0 | §19.6 | 长文转语音流水线：e-book → 有声书，50+ TTS 引擎、声音克隆、多语 → 长旁白/批量生成参考 | 主力候选 |
| VK-218 | [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | 18,526 | Apache-2.0 | §19.6 | 高质量声音克隆 TTS：600+ 语言 → 多语配音、跨语种 | 主力候选 |
| VK-219 | [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | 15,768 | MIT | §7 | 流匹配 TTS，声音克隆 | 主力候选 |
| VK-220 | [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | 15,178 | Apache-2.0 | §19.6 | Qwen3-TTS：稳定、表现力强、流式语音合成 → 中文配音强候选 | 主力候选 |
| VK-221 | [abus-aikorea/voice-pro](https://github.com/abus-aikorea/voice-pro) | 13,558 | GPL-3.0 | §19.6 | 配音 WebUI：Edge-TTS、Kokoro、零样本克隆（E2/F5-TTS/CosyVoice）等集成 → 一把梭试音/克隆 | 主力候选 |
| VK-222 | [rany2/edge-tts](https://github.com/rany2/edge-tts) | 12,853 | 未声明 | §19.6 | Edge 在线神经语音：Python 库/CLI，免 API Key，多语 + SRT → 快速占位/多语旁白（在线服务，核对条款） | 先核许可（候选/灵感） |
| VK-223 | [rhasspy/piper](https://github.com/rhasspy/piper) | 11,349 | MIT | §19.6 | Piper：快速本地神经 TTS → 低资源本地配音 | 主力候选 |
| VK-224 | [SparkAudio/Spark-TTS](https://github.com/SparkAudio/Spark-TTS) | 10,968 | Apache-2.0 | §19.6 | Spark-TTS：LLM 驱动 TTS → 备用音色 | 主力候选 |
| VK-225 | [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | 10,843 | Apache-2.0 | §7 | 82M 参数轻量 TTS，快且可本地部署 | 主力候选 |
| VK-226 | [jianchang512/clone-voice](https://github.com/jianchang512/clone-voice) | 8,954 | 未声明 | §16 | 音色：带 Web 界面的声音克隆工具 | 先核许可（候选/灵感） |
| VK-227 | [myshell-ai/MeloTTS](https://github.com/myshell-ai/MeloTTS) | 7,747 | MIT | §19.6 | MeloTTS：多语高质量 TTS（英/中/日/韩等）→ 轻量备选 | 按需候选 |
| VK-228 | [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | 5,238† | MIT/Apache-2.0 | §15 | 旁白后处理：实时语音降噪增强 | 按需候选 |
| VK-229 | [WhisperSpeech/WhisperSpeech](https://github.com/WhisperSpeech/WhisperSpeech) | 4,661 | MIT | §16 | 旁白：以 Whisper 反演构建的开源 TTS | 按需候选 |
| VK-230 | [rsxdalv/TTS-WebUI](https://github.com/rsxdalv/TTS-WebUI) | 3,332 | MIT | §19.6 | 多 TTS 聚合 WebUI：ACE-Step、OmniVoice、Piper、GPT-SoVITS、CosyVoice、XTTSv2、Kokoro 等 → 多引擎同台对比 | 按需候选 |
| VK-231 | [resemble-ai/resemble-enhance](https://github.com/resemble-ai/resemble-enhance) | 2,531† | 未声明 | §15 | 旁白后处理：语音增强/降噪，提升真人或克隆旁白清晰度 | 先核许可（候选/灵感） |
| VK-232 | [OpenMOSS/MOSS-TTSD](https://github.com/OpenMOSS/MOSS-TTSD) | 1,436 | Apache-2.0 | §19.6 | 多说话人长对话 TTS：长文本、多角色、零样本克隆 → 双人/对话型旁白 | 按需候选 |
| VK-233 | [zai-org/GLM-TTS](https://github.com/zai-org/GLM-TTS) | 1,075 | Apache-2.0 | §19.6 | GLM-TTS：可控、情感表现力强的零样本 TTS → 带情绪旁白 | 按需候选 |
| VK-234 | [netease-youdao/Confucius4-TTS](https://github.com/netease-youdao/Confucius4-TTS) | 875 | 未声明 | §19.6 | Confucius4-TTS：多语种、跨语种零样本 TTS → 中英混合旁白 | 先核许可（候选/灵感） |

### P12 · 音效/Foley/混音素材（20）

音效生成、Foley、CC0/UI 音效库与代码合成。对应确认项/阶段：音效（阶段 2、5、8）。层：声音层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-235 | [Tonejs/Tone.js](https://github.com/Tonejs/Tone.js) | 15,065 | MIT | §6 | 浏览器内 Web Audio 合成器，代码合成卡点音效（Vibe 片标志做法） | 主力候选 |
| VK-236 | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | 7,382 | MIT | §19.7 | 代码拟音（新）：给编码 agent 的音效工具——自然语言描述→代码生成音效，仅 CPU、无音频模型 → 与代码合成拟音天然契合 | 按需候选 |
| VK-237 | [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | 4,464 | Apache-2.0 | §19.7 | 语音/音效模型家族：长语音、对话、音色设计、音效、实时流式 TTS → 音效+配音一体化参考 | 按需候选 |
| VK-238 | [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | 3,937 | MIT | §19.7 | 条件音频生成工具箱（含音效/音乐）→ 训练/推理参考（配合 Stable Audio 3 Small-SFX） | 按需候选 |
| VK-239 | [tidalcycles/strudel](https://github.com/tidalcycles/strudel) | 3,051 | AGPL-3.0 | §19.7 | 算法音乐/节奏 live coding（Web，已迁 Codeberg）→ 节奏型/程序化音效灵感（注意迁移） | 按需候选 |
| VK-240 | [haoheliu/AudioLDM](https://github.com/haoheliu/AudioLDM) | 2,925 | 未声明 | §19.7 | 文本→语音/音效/音乐（AudioLDM）→ 通用音效生成 | 先核许可（候选/灵感） |
| VK-241 | [hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio) | 2,323 | MIT | §6 | 视频/文本 → 同步音效（CVPR 2025） | 按需候选 |
| VK-242 | [declare-lab/tango](https://github.com/declare-lab/tango) | 1,243 | 未声明 | §19.7 | Tango 文本→音频扩散模型 → 音效/BGM 生成参考 | 先核许可（候选/灵感） |
| VK-243 | [increpare/bfxr](https://github.com/increpare/bfxr) | 1,038 | 未声明 | §19.7 | 复古 8-bit 程序化音效生成器（基于 Sfxr）→ 游戏感/8bit 风格片拟音参考 | 先核许可（候选/灵感） |
| VK-244 | [romainsimon/uisfx](https://github.com/romainsimon/uisfx) | 994 | MIT | §19.7 | UI 音效集合：hover/click/notification 等 — 轻拟音备选 | 小样验证 |
| VK-245 | [kapishdima/soundcn](https://github.com/kapishdima/soundcn) | 990 | MIT | §19.7 | UI 音效库：700+ 精选 UI 音效（点击、通知、过渡）→ 界面/展示类拟音素材 | 小样验证 |
| VK-246 | [wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit) | 468 | CC0-1.0 | §6 | 320 个原创音效，带 AI 可用的元数据（何时用、长度、同步点、电平） | 小样验证 |
| VK-247 | [mirli-ai/soundbox](https://github.com/mirli-ai/soundbox) | 354 | MIT | §15 | 音效/旁白：开源替代 ElevenLabs/Suno 的本地声音效果与语音生成 | 小样验证 |
| VK-248 | [pwilkin/thinksound.cpp](https://github.com/pwilkin/thinksound.cpp) | 45 | 未声明 | §15 | 音效：ThinkSound 文字→音效本地推理 | 先核许可（候选/灵感） |
| VK-249 | [soundza/soundkit](https://github.com/soundza/soundkit) | 28 | MIT（音频 CC0） | §6 | 250 个音效 + 25 条音乐垫底，适配 Remotion，可 shadcn 安装 | 专项参考 |
| VK-250 | [Robj1925/free-sfx-library](https://github.com/Robj1925/free-sfx-library) | 5 | CC0-1.0 | §6 | 7,863 个 CC0 音效聚合（约 2GB） | 专项参考 |
| VK-251 | [code4fukui/sound-cc0](https://github.com/code4fukui/sound-cc0) | 1† | CC0-1.0 | §15 | 音效：少量 CC0 音效（铃、礼花、开关、笑声等） | 专项参考 |
| VK-252 | [hazelpe/foleydiff](https://github.com/hazelpe/foleydiff) | 1 | MIT | §15 | 音效：紧凑的潜扩散音效工具包（文本→音频） | 专项参考 |
| VK-253 | [novincode/atomcut-library](https://github.com/novincode/atomcut-library) | 1 | 未声明 | §15 | 音效/素材：700 个公有领域音效 + 公有领域内容 | 先核许可（候选/灵感） |
| VK-254 | [moyuwanq-ai/moyutv-sound-library](https://github.com/moyuwanq-ai/moyutv-sound-library) | 0 | 未声明 | §15 | 音效/素材：MoyuTV CC0 音效与来源清单 | 先核许可（候选/灵感） |

### P13 · 字幕/对齐/口型（13）

ASR、强制对齐、字幕工具、口型同步与数字人。对应确认项/阶段：配音/字幕（阶段 2、5、8）。层：声音层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-255 | [openai/whisper](https://github.com/openai/whisper) | 114,904 | MIT | §7 | 语音识别 + 词级时间戳 | 主力候选 |
| VK-256 | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 56,169 | MIT | §16 | 字幕对齐：whisper 的 C/C++ 移植，CPU 也能跑词级时间戳 | 主力候选 |
| VK-257 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 27,558 | MIT | §7 | Whisper 加速版，字幕对齐首选 | 主力候选 |
| VK-258 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | 26,872 | BSD-2-Clause | §7 | 词级时间戳 + 说话人分离，70x 实时 | 主力候选 |
| VK-259 | [modelscope/FunASR](https://github.com/modelscope/FunASR) | 21,325 | MIT | §16 | 字幕对齐：开源语音识别工具包，中文词级时间戳 | 主力候选 |
| VK-260 | [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | 16,664 | Apache-2.0 | §7 | 端侧 ASR/TTS/VAD 全家桶 | 主力候选 |
| VK-261 | [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | 14,252 | 未声明 | §16 | 口型（可选）：静态图/数字人张口播报 | 先核许可（候选/灵感） |
| VK-262 | [QwenAudio/SenseVoice](https://github.com/QwenAudio/SenseVoice) | 9,935 | MIT | §16 | 字幕对齐：多语种语音识别/情感，做旁白转写 | 按需候选 |
| VK-263 | [OpenTalker/video-retalking](https://github.com/OpenTalker/video-retalking) | 7,306 | Apache-2.0 | §16 | 口型（可选）：已有视频重配音并对口型 | 按需候选 |
| VK-264 | [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | 7,251 | MIT | §7 | 实时高质量唇形同步 | 按需候选 |
| VK-265 | [bytedance/LatentSync](https://github.com/bytedance/LatentSync) | 6,409 | Apache-2.0 | §7 | 扩散口型同步 | 按需候选 |
| VK-266 | [buxuku/SmartSub](https://github.com/buxuku/SmartSub) | 6,353 | MIT | §16 | 字幕/配音：视频转字幕、翻译、AI 配音、字幕烧录一站式桌面工具 | 按需候选 |
| VK-267 | [readbeyond/aeneas](https://github.com/readbeyond/aeneas) | 2,884 | AGPL-3.0 | §16 | 字幕对齐：给已有文本与音频做强制对齐，输出逐句/逐词时间 | 按需候选 |

### P14 · 素材/字体/图标/3D/配色（18）

图标、字体、3D、贴图、配色与配色/调色工具。对应确认项/阶段：风格/交付物（阶段 4、10）。层：素材资产层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-268 | [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | 27,548 | OFL-1.1 | §14 | 素材/字体：霞鹜文楷，中文人文/历史知识片的高辨识度正文字体 | 主力候选 |
| VK-269 | [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | 26,582† | NOASSERTION | §9 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji | 先核许可（候选/灵感） |
| VK-270 | [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | 23,059† | MIT | §9 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji | 主力候选 |
| VK-271 | [google/fonts](https://github.com/google/fonts) | 20,907† | — | §9 | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans | 先核许可（候选/灵感） |
| VK-272 | [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | 17,593† | NOASSERTION | §9 | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans | 先核许可（候选/灵感） |
| VK-273 | [iconify/iconify](https://github.com/iconify/iconify) | 6,452† | MIT | §9 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji | 按需候选 |
| VK-274 | [iconoir-icons/iconoir](https://github.com/iconoir-icons/iconoir) | 4,748 | MIT | §14 | 素材/图标：1,383 个 SVG 图标，统一线性风格 | 按需候选 |
| VK-275 | [hfg-gmuend/openmoji](https://github.com/hfg-gmuend/openmoji) | 4,602† | CC-BY-SA-4.0 | §9 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji | 按需候选 |
| VK-276 | [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) | 4,218† | — | §9 | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans | 先核许可（候选/灵感） |
| VK-277 | [glincker/thesvg](https://github.com/glincker/thesvg) | 3,265 | MIT | §14 | 素材/图标：8000+ 品牌与云图标 | 按需候选 |
| VK-278 | [jdecked/twemoji](https://github.com/jdecked/twemoji) | 1,961† | MIT | §9 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji | 按需候选 |
| VK-279 | [basmilius/meteocons](https://github.com/basmilius/meteocons) | 1,711 | MIT | §14 | 素材/动效图标：手绘动画天气图标 | 按需候选 |
| VK-280 | [lxgw/LxgwWenkaiGB](https://github.com/lxgw/LxgwWenkaiGB) | 1,646 | OFL-1.1 | §14 | 素材/字体：霞鹜文楷 GB（简体优化） | 按需候选 |
| VK-281 | [meodai/poline](https://github.com/meodai/poline) | 1,278 | MIT | §14 | 风格/配色：生成协调色板的小库，快速给系列定色板 | 按需候选 |
| VK-282 | [ozwaldorf/lutgen-rs](https://github.com/ozwaldorf/lutgen-rs) | 616 | MIT | §14 | 风格/调色：程序化生成 LUT 并应用，统一画面色调 | 小样验证 |
| VK-283 | [ToxSam/open-source-3D-assets](https://github.com/ToxSam/open-source-3D-assets) | 183 | 未声明（内容多为 CC0） | §14 | 素材/3D：991+ 个 GLB 模型注册表，3D 场景素材 | 先核许可（候选/灵感） |
| VK-284 | [ToxSam/os3a-gallery](https://github.com/ToxSam/os3a-gallery) | 54 | 未声明 | §14 | 素材/3D：3D 资产发现站 | 先核许可（候选/灵感） |
| VK-285 | [shorepine/kenney](https://github.com/shorepine/kenney) | 20 | 未声明（Kenney 资产为 CC0） | §14 | 素材/3D：Kenney CC0 游戏/场景资产组织版 | 先核许可（候选/灵感） |

### P15 · 剪辑/自动化/卡点剪辑/流水线（21）

剪辑自动化、卡点剪辑、端到端流水线工具与发布自动化。对应确认项/阶段：自动化 / 交付包（阶段 8–10）。层：生产方法层。

| 编号 | 项目 | ★ | 许可 | 原清单位置 | 原清单要点/能力 | 采用提示 |
|---|---|---:|---|---|---|---|
| VK-286 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,345 | 自定义（fair-code，非 MIT） | §17 | 工作流自动化：可视化编排「文案→配音→生图→渲片→发布」的流水线（延时/排程） | 先核许可（候选/灵感） |
| VK-287 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 151,594 | GPL-3.0 | §17 | 工作流：节点式生成流水线（图/视频/音频模型都接），与 Pixelle-Video 配套 | 主力候选 |
| VK-288 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 149,403 | MIT | §8 | 主题/关键词 → 脚本+素材+配音+字幕+BGM+成片；WebUI/API/CLI | 主力候选 |
| VK-289 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) | 30,943 | Apache-2.0 | §8 | 基于 ComfyUI 工作流的全自动短视频引擎，支持 Wan/Kling/Seedance 等 | 主力候选 |
| VK-290 | [Zulko/moviepy](https://github.com/Zulko/moviepy) | 15,322 | MIT | §16 | 字幕/合成：Python 剪辑，做字幕叠加、音频混流、成片封装（HyperFrames 的主要替代/补充） | 主力候选 |
| VK-291 | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | 8,100 | MIT | §8 | 短视频自动化框架，含多语言配音/翻译（更新放缓） | 按需候选 |
| VK-292 | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6,465 | Unlicense | §17 | 剪辑：按静音/运动自动粗剪，长素材先粗剪再进入精编 | 按需候选 |
| VK-293 | [darkzOGx/youtube-automation-agent](https://github.com/darkzOGx/youtube-automation-agent) | 5,655 | MIT | §17 | 工作流：端到端运营 YouTube 频道的自托管 AI Agent | 按需候选 |
| VK-294 | [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) | 4,331 | 自定义 | §8 | LTX-2.5 ComfyUI 视频+音频工作流示例 | 先核许可（候选/灵感） |
| VK-295 | [LuoGen-AI/LuoGen-agent](https://github.com/LuoGen-AI/LuoGen-agent) | 909† | — | §8 | 对标文案提取 → 仿写 → 声音克隆 → 数字人口播 → 多平台发布 | 先核许可（候选/灵感） |
| VK-296 | [yuxuant2025/vision-video-in-a-weekend](https://github.com/yuxuant2025/vision-video-in-a-weekend) | 246 | 未声明 | §17 | 工作流：只用 AI 工具一个周末做出 2–3 分钟产品愿景视频 | 先核许可（候选/灵感） |
| VK-297 | [notivn/AIEV](https://github.com/notivn/AIEV) | 169 | MIT | §17 | 工作流/动效：Claude 调度 HyperFrames（HTML + GSAP 动效图形）的自动视频剪辑 | 小样验证 |
| VK-298 | [notivn/AIEVv2](https://github.com/notivn/AIEVv2) | 151 | MIT | §19.8 | 自动剪辑＋动效：Claude 调 HyperFrames（HTML+GSAP）+ Remotion，卡拉OK字幕、动态字幕等 → 自动剪辑/动效联动（旧清单收录 AIEV） | 小样验证 |
| VK-299 | [Tencent/WeVisCut](https://github.com/Tencent/WeVisCut) | 129 | 未声明 | §17 | 工作流：把知识文章/旁白转成知识视频的工具型 Agent（9B） | 先核许可（候选/灵感） |
| VK-300 | [chanlyccc/VibeFilming](https://github.com/chanlyccc/VibeFilming) | 125 | MIT | §17 | 卡点/歌曲模式：AI 音乐视频导演，节拍同步剪辑与逐字歌词字幕 | 小样验证 |
| VK-301 | [guigulaoshi/music-video-director-skill](https://github.com/guigulaoshi/music-video-director-skill) | 83 | MIT | §17 | 卡点：音乐 + 素材 → 按拍点剪辑 MV 的 skill | 专项参考 |
| VK-302 | [mfahsold/montage-ai](https://github.com/mfahsold/montage-ai) | 76 | 未声明 | §17 | 工作流：本地优先的 AI 视频剪辑器，基于转写剪辑并同步节拍 | 先核许可（候选/灵感） |
| VK-303 | [DarkPancakes/clipforge](https://github.com/DarkPancakes/clipforge) | 29† | — | §8 | 命令行短视频生成，11 种内容风格 + 25 个爆款 hook 模板 | 先核许可（候选/灵感） |
| VK-304 | [AbdullahNaveed/ai-shorts-generator](https://github.com/AbdullahNaveed/ai-shorts-generator) | 23† | — | §8 | 主题 → 带卡拉 OK 字幕的竖屏成片，AI 素材或免费库存素材 | 先核许可（候选/灵感） |
| VK-305 | [vrgamegirl19/StemSyncVideoEditor](https://github.com/vrgamegirl19/StemSyncVideoEditor) | 18 | MIT | §17 | 卡点：多轨分轨同步的音乐视频自动剪辑 | 专项参考 |
| VK-306 | [ZiadAbdelkarim/beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | 16 | MIT | §17 | 卡点：喂一首歌 + 原始素材，自动分析节拍并做卡点剪辑 | 专项参考 |

## 3. 未声明/自定义许可的重点项目（采用前先读 LICENSE）

共 88 个仓库（含原清单未列许可与明确自定义/未声明）。下面是星标较高或与画面表现直接相关的代表，**不表示可商用**：

| 编号 | 项目 | ★ | 许可 | 主分类 | 采用提示 |
|---|---|---:|---|---|---|
| VK-286 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214345 | 自定义（fair-code，非 MIT） | P15 剪辑/自动化/卡点剪辑/流水线 | 先核 LICENSE 再试用 |
| VK-054 | [animate-css/animate.css](https://github.com/animate-css/animate.css) | 83140 | 未声明 | P02 动效/组件/模板/图形库 | 先核 LICENSE 再试用 |
| VK-046 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 79839 | 源码可用（非 OSI，>3 人公司需商业授权） | P01 渲染引擎与工程底座 | 先核 LICENSE 再试用 |
| VK-213 | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 34192 | 自定义 | P11 配音/TTS/声音克隆 | 先核 LICENSE 再试用 |
| VK-060 | [greensock/GSAP](https://github.com/greensock/GSAP) | 32385 | 自定义（多数免费，部分插件收费） | P02 动效/组件/模板/图形库 | 先核 LICENSE 再试用 |
| VK-269 | [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | 26582 | NOASSERTION | P14 素材/字体/图标/3D/配色 | 先核 LICENSE 再试用 |
| VK-215 | [index-tts/index-tts](https://github.com/index-tts/index-tts) | 25580 | 自定义（B 站模型协议，商用需核对） | P11 配音/TTS/声音克隆 | 先核 LICENSE 再试用 |
| VK-271 | [google/fonts](https://github.com/google/fonts) | 20907 | — | P14 素材/字体/图标/3D/配色 | 先核 LICENSE 再试用 |
| VK-065 | [Popmotion/popmotion](https://github.com/Popmotion/popmotion) | 20173 | 未声明 | P02 动效/组件/模板/图形库 | 先核 LICENSE 再试用 |
| VK-272 | [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | 17593 | NOASSERTION | P14 素材/字体/图标/3D/配色 | 先核 LICENSE 再试用 |
| VK-177 | [AaronFeng753/Waifu2x-Extension-GUI](https://github.com/AaronFeng753/Waifu2x-Extension-GUI) | 17374 | 未声明 | P09 帧率/插帧 | 先核 LICENSE 再试用 |
| VK-261 | [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | 14252 | 未声明 | P13 字幕/对齐/口型 | 先核 LICENSE 再试用 |
| VK-222 | [rany2/edge-tts](https://github.com/rany2/edge-tts) | 12853 | 未声明 | P11 配音/TTS/声音克隆 | 先核 LICENSE 再试用 |
| VK-107 | [3b1b/videos](https://github.com/3b1b/videos) | 11621 | 未声明 | P03 风格/视觉参考/设计原则 | 先核 LICENSE 再试用 |
| VK-226 | [jianchang512/clone-voice](https://github.com/jianchang512/clone-voice) | 8954 | 未声明 | P11 配音/TTS/声音克隆 | 先核 LICENSE 再试用 |
| VK-169 | [Netflix/vmaf](https://github.com/Netflix/vmaf) | 5691 | 未声明（BSD 系） | P08 画质/编码/超分/QA | 先核 LICENSE 再试用 |
| VK-191 | [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | 5360 | 未声明 | P10 配乐/音乐/节拍 | 先核 LICENSE 再试用 |
| VK-192 | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | 4875 | 未声明 | P10 配乐/音乐/节拍 | 先核 LICENSE 再试用 |
| VK-294 | [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) | 4331 | 自定义 | P15 剪辑/自动化/卡点剪辑/流水线 | 先核 LICENSE 再试用 |
| VK-276 | [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) | 4218 | — | P14 素材/字体/图标/3D/配色 | 先核 LICENSE 再试用 |
| VK-003 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4130 | 自定义 | P00 整片Skill与生产方法 | 先核 LICENSE 再试用 |
| VK-004 | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 3921 | 自定义 | P00 整片Skill与生产方法 | 先核 LICENSE 再试用 |
| VK-005 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3631 | 自定义 | P00 整片Skill与生产方法 | 先核 LICENSE 再试用 |
| VK-240 | [haoheliu/AudioLDM](https://github.com/haoheliu/AudioLDM) | 2925 | 未声明 | P12 音效/Foley/混音素材 | 先核 LICENSE 再试用 |
| VK-007 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | 2859 | 自定义 | P00 整片Skill与生产方法 | 先核 LICENSE 再试用 |

> 清单中已明确为 CC0 / CC-BY / OFL / MIT 的条目也不能跳过署名、字体嵌入、音频再分发等条款；本表只做许可风险提示。

## 4. 别名、补充与复核记录

- 别名合并：`AIDC-AI/Pixelle-Video`（原§九素材段落）与 `ATH-MaaS/Pixelle-Video`（原§八）为同仓 → 归档为 `ATH-MaaS/Pixelle-Video`（★30,943，Apache-2.0，原主表数据）。
- 别名合并：`comfyanonymous/ComfyUI`（原§九素材段落）与 `Comfy-Org/ComfyUI`（原§十七）为同仓 → 归档为 `Comfy-Org/ComfyUI`（★151,594，GPL-3.0；API 2026-12-18 显示 151,774，归档表沿用原表主值）。
- 迁移修正：原清单 `hakanensari/openmoji` GitHub API 404 → 按 `hfg-gmuend/openmoji` 归档（★4,602，CC-BY-SA-4.0，API 2026-12-18；原条目保留说明）。
- 补全元数据：原清单未给星标/许可的 27 个条目（Remotion 模板、部分图标/字体/工具）已按 GitHub API 2026-12-18 补；原清单未给星标但 API 获取失败的以 `—` 标出并标识「未知」。
- 本次不改写项目本身，仅做归档；实操采用前以小样验证（渲染耗时/兼容性/许可/本机依赖）。
