# Vibe知识大赏视频创作开源项目参考清单（GitHub，2026-12-18 更新）

> 说明：星标数为 2026-12-18 通过 GitHub Search API 检索所得，会随时间变化。许可证以仓库当前显示为准；标注「未声明/自定义」的商用、二次分发前请自行核对 LICENSE。
> 历史更新（2026-12-16）：新增「十一～十八」按能力维度分类，均不与前文重复；每条按「能力 → 项目 → 怎么用」标注。
> 分类归档与深度分析：[reference-archive.md](reference-archive.md) · [project-analysis.md](project-analysis.md)
>
> 本次更新（2026-12-18）：① 清单更名为《Vibe知识大赏视频创作开源项目参考清单》；② 新增「十九、视频需求确认各维度补充参考项目（2026-12-18 检索）」与「二十、各维度选型速查」，覆盖**风格 / 画幅 / 画质 / 帧率 / 配乐 / 配音 / 音效 / 动效 / 运镜 / 转场**十个维度及配套 QA 工具。

## 一、专门做 Vibe知识大赏 的 Skill（最直接，装上即用）

| 项目 | 星标 | 许可 | 特点 |
|---|---|---|---|
| [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) | 2,004 | 自定义 | 拆解爆款视频，导演分镜表，自动配音效，一键出片 |
| [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) | 1,200 | MIT | 知识点 → 有旁白、每句有出处的短片；44 套风格；代码逐帧成片 |
| [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) | 647 | 自定义 | 手绘白板 MG 动画（rough.js 逐笔绘制），零生图 API 成本，本地 Chrome 秒级重渲 |
| [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video) | 271 | 自定义 | 逆向 8 条爆款原片（1091 帧分析）；讲解设计、结构圣经、画面语法、质量门、渲染手册全套 reference |
| [LuZhong-Li/vibe-knowledge-video-skill](https://github.com/LuZhong-Li/vibe-knowledge-video-skill) | 75 | MIT | 全流程 Skill（文案→分镜→HTML 动画→渲染→音效→发布），带可复现验收脚本与成片样例 |
| [wchhywizd/vibe-knowledge-interactive](https://github.com/wchhywizd/vibe-knowledge-interactive) | 53 | MIT | Canvas 逐帧 + Playwright + ffmpeg；互动反常识开场模板、100 条爆款样本、25 个选题 |
| [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) | 26 | MIT | HyperFrames 卡点成片；查证→文案→卡点→音效→逐帧审片→多平台封面文案 |
| [itwanger/chao-remotion](https://github.com/itwanger/chao-remotion) | 39 | MIT | Markdown 知识稿 → 小超风格 Remotion 动效视频，本地合成提示音 |
| [Jogzh/concept-reel](https://github.com/Jogzh/concept-reel) | 31 | 自定义 | Canvas 动画 + 字幕 + 确定性渲染 + 事件音效 |
| [worlds3/vibe-knowledge](https://github.com/worlds3/vibe-knowledge) | 33 | — | 纯前端 Canvas 科普动画 + 制作流程 Skill |
| [steseven/vibe-make](https://github.com/steseven/vibe-make) | 5 | 自定义 | 选题到成片，配 HyperFrames |
| [GuanLi22/vibe-knowledge-video-skill](https://github.com/GuanLi22/vibe-knowledge-video-skill) | 8 | MIT | Remotion 卡点科普，自动 BPM/downbeat 检测、代码合成拟音 |
| [wangshuosss34/vibe-knowledge-director](https://github.com/wangshuosss34/vibe-knowledge-director) | 7 | MIT | 47 款风格，Remotion，横屏主片 + 竖屏衍生 |
| [YT-smart/vibe-knowledge-video](https://github.com/YT-smart/vibe-knowledge-video) | 21 | — | vibe知识大赏 skill |

## 二、代码生成视频引擎（渲染底座）

| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 108,205 | Apache-2.0 | 写 HTML，渲 MP4；Agent 友好；本机已装 hyperframes 技能 |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 79,839 | 源码可用（非 OSI，>3 人公司需商业授权） | React 写视频；本机已装 remotion-* 技能 |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 88,980 | AGPL-3.0 | 自然语言 → 完整视频的 AI agent 生产系统；本机有知识库 |
| [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5,030 | Apache-2.0 | 本地 HTML→MP4，21 模板，AI soundtrack |
| [midrender/revideo](https://github.com/midrender/revideo) | 4,278 | MIT | TypeScript 生成器 + 无头渲染 API，适合批量服务端渲染 |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 21,206 | MIT | 矢量讲解动画 + 实时编辑器 |
| [3b1b/manim](https://github.com/3b1b/manim) | 97,822 | MIT | 数学讲解动画引擎（3Blue1Brown） |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | 44,267 | MIT | Manim 社区维护版，文档更友好 |

### Remotion 模板 / 组件
- [ali-abassi/remotion-templates](https://github.com/ali-abassi/remotion-templates) — 72★，100 个模板族 / 1000 个模板，附 Agent 配方
- [RenderComp/free-remotion-templates](https://github.com/RenderComp/free-remotion-templates) — 29★，50 个 MIT 模板
- [degueba/onda](https://github.com/degueba/onda) — 34★，MIT，可复制粘贴的 Remotion 动效组件
- 官方模板：[template-tiktok](https://github.com/remotion-dev/template-tiktok)（逐词字幕）、[template-music-visualization](https://github.com/remotion-dev/template-music-visualization)（音乐可视化）、[template-audiogram](https://github.com/remotion-dev/template-audiogram)、[template-code-hike](https://github.com/remotion-dev/template-code-hike)（代码动画）、[template-three](https://github.com/remotion-dev/template-three)（3D）

## 三、通用「一句话出片」Agent Skill（可借模板和套路）

| 项目 | 星标 | 许可 | 特点 |
|---|---|---|---|
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 27,432 | Apache-2.0 | 124 张分镜配方卡、150 个动效预览、卡点、音效设计、剪映导出 |
| [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | 7,104 | MIT | three.js + Remotion 的 2D 角色 3D 世界动画短片 |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,130 | 自定义 | 主题 → 旁白讲解视频，纯代码逐帧 |
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 3,921 | 自定义 | 180 个 Agent 视频 skill 的分类索引，按类型分级 |
| [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3,631 | 自定义 | 15 个剪辑 skill、406 张动效卡、HyperFrames 模板 |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 2,969 | MIT | 16 种动画风格（PS2/Sims/Vox/Kurzgesagt 等） |
| [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | 2,859 | 自定义 | 旁白驱动的解说动画，逐词同步、109 张动效卡 |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | 2,524 | MIT | 复刻 100+ 爆款频道视觉风格（Vox / Kurzgesagt / 3B1B 等），Three.js + Canvas |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 2,273 | Apache-2.0 | 动效品味提升 skill |
| [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 1,850 | MIT | Remotion 全流程（剪辑、B-roll、字幕、音效设计） |
| [feicaiclub/video-spec-builder](https://github.com/feicaiclub/video-spec-builder) | 1,103 | MIT | 把想法逼成精确到秒的 video-spec.md，交 HyperFrames 渲染 |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1,042 | MIT | 13 个发布级动效 skill，每帧都是代码 |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 964 | MIT | HTML + Playwright + ffmpeg 纯代码动效设计，不用 AE / Remotion 授权 |
| [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | 862 | MIT | 长视频 → 短视频，动效字幕、音频感知切点 |
| [geekjourneyx/hyperframes-motion-director](https://github.com/geekjourneyx/hyperframes-motion-director) | 489 | AGPL-3.0 | 中文优先的 HyperFrames 动效视频生产 skill |
| [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 491 | MIT | 先给三个方案和预览，确认后逐帧渲染（Canvas/WebGL/Three/Remotion/HyperFrames） |
| [imjszhang/awesome-code-video](https://github.com/imjszhang/awesome-code-video) | 19 | CC0-1.0 | 267 个 code-video 模板/食谱/风格索引（Remotion、HyperFrames、Manim、GSAP、Three.js） |
| [syydaniel/juzu](https://github.com/syydaniel/juzu) | 25 | MIT | 一人剧组：文案到 4K 成片的 B 站知识视频 skill |

## 四、提示词库（AI 生视频 / 生图）

| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [ZeroLu/awesome-seedance](https://github.com/ZeroLu/awesome-seedance) | 2,923 | MIT | Seedance 2.0 高保真提示词合集（电影级过渡、角色一致性、动作序列） |
| [geekjourneyx/awesome-ai-video-prompts](https://github.com/geekjourneyx/awesome-ai-video-prompts) | 94 | MIT | Veo / Sora / Runway / Pika / Kling 官方指南与提示词模板 |
| [ofoxai/awesome-ai-video-prompts](https://github.com/ofoxai/awesome-ai-video-prompts) | 7 | CC0-1.0 | 276 个已验证案例（Seedance 2.5、Hailuo 3、Wan 3.0），含参数与可播放输出 |
| [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude) | 533 | MIT | 10 个 Claude skill 生成 Seedance 2.0 提示词 |

> 提醒：Vibe知识大赏 的核心「提示词」其实是各 Skill 里的 SKILL.md / references（选题、结构圣经、画面语法、审片质量门）。做完这一轮检索，最值得直接读的就是 xiazhuo123456789 与 LuZhong-Li 两个仓库的 `references/` 和 `SKILL.md`。

## 五、动效 / 动画组件库

| 项目 | 星标 | 许可 | 用途 |
|---|---|---|---|
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 121,389 | MIT | 3D / WebGL 场景 |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | 75,964 | MIT | JS 动画引擎（CSS/SVG/Canvas/WebGL） |
| [greensock/GSAP](https://github.com/greensock/GSAP) | 32,385 | 自定义（多数免费，部分插件收费） | 时间线动画 |
| [rough-stuff/rough](https://github.com/rough-stuff/rough) | 21,629 | MIT | 手绘草图风格图形 |
| [motiondivision/motion](https://github.com/motiondivision/motion) | — | MIT | Framer Motion，React 动画 |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | 13,327 | Apache-2.0 | Web 动效编辑器（注意 2024 后更新放缓） |
| [mattdesl/canvas-sketch](https://github.com/mattdesl/canvas-sketch) | 5,346 | MIT | Canvas 生成艺术框架 |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 33,060 | MIT | AE 导出的 Lottie 播放 |
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | 981 | MIT | 新一代 dotLottie 播放器（Rust/WASM） |
| [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | 1,280 | MIT | Rive 2D 绑定动画运行时 |
| [beast-ofcourse/awesome-motion-graphics](https://github.com/beast-ofcourse/awesome-motion-graphics) | 15 | MIT | 免费动效资源索引（字体、效果、着色器、粒子、转场） |

## 六、音乐与音效

### 程序化 / AI 生成
| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | 16,107 | MIT | 本地音乐生成，<4GB 显存，A100 上 2 秒一首歌，可 LoRA 个性化 |
| [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | 14,052 | Apache-2.0 | YuE2 歌曲生成，带旋律和和弦规划、翻唱与编辑 |
| [Stability-AI/stable-audio-3](https://github.com/Stability-AI/stable-audio-3) | 941 | MIT | Stable Audio 3，含 Small-SFX（CPU 可跑音效模型） |
| [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 24,036 | MIT | MusicGen / AudioGen 等基础模型 |
| [hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio) | 2,323 | MIT | 视频/文本 → 同步音效（CVPR 2025） |
| [Tonejs/Tone.js](https://github.com/Tonejs/Tone.js) | 15,065 | MIT | 浏览器内 Web Audio 合成器，代码合成卡点音效（Vibe 片标志做法） |

### 现成 CC0 素材
| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit) | 468 | CC0-1.0 | 320 个原创音效，带 AI 可用的元数据（何时用、长度、同步点、电平） |
| [soundza/soundkit](https://github.com/soundza/soundkit) | 28 | MIT（音频 CC0） | 250 个音效 + 25 条音乐垫底，适配 Remotion，可 shadcn 安装 |
| [Robj1925/free-sfx-library](https://github.com/Robj1925/free-sfx-library) | 5 | CC0-1.0 | 7,863 个 CC0 音效聚合（约 2GB） |
| [SoundSafari/CC0-1.0-Music](https://github.com/SoundSafari/CC0-1.0-Music) | 88 | CC0-1.0 | 约 7,000 首 CC0 音乐（约 40GB） |
| [uncle-sheepsky/duru-ai-cc0-bgm](https://github.com/uncle-sheepsky/duru-ai-cc0-bgm) | 0 | CC0-1.0 | 纯代码合成 BGM，无版权风险 |
| [@remotion/sfx](https://remotion.dev/docs/sfx) | — | MIT | Remotion 官方音效包（URL 直接引用） |

## 七、配音 / 字幕 / 口型（做带旁白版本时）

| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | 10,843 | Apache-2.0 | 82M 参数轻量 TTS，快且可本地部署 |
| [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | 24,767 | Apache-2.0 | 多语言声音克隆 + 情感控制 |
| [index-tts/index-tts](https://github.com/index-tts/index-tts) | 25,580 | 自定义（B 站模型协议，商用需核对） | 工业级零样本 TTS（本机已有 Frank-V1 音色链路） |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 34,192 | 自定义 | SOTA 开源 TTS |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | 15,768 | MIT | 流匹配 TTS，声音克隆 |
| [openai/whisper](https://github.com/openai/whisper) | 114,904 | MIT | 语音识别 + 词级时间戳 |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 27,558 | MIT | Whisper 加速版，字幕对齐首选 |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | 26,872 | BSD-2-Clause | 词级时间戳 + 说话人分离，70x 实时 |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | 16,664 | Apache-2.0 | 端侧 ASR/TTS/VAD 全家桶 |
| [bytedance/LatentSync](https://github.com/bytedance/LatentSync) | 6,409 | Apache-2.0 | 扩散口型同步 |
| [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | 7,251 | MIT | 实时高质量唇形同步 |

## 八、整条流水线工具（主题 → 成片）

| 项目 | 星标 | 许可 | 说明 |
|---|---|---|---|
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 149,403 | MIT | 主题/关键词 → 脚本+素材+配音+字幕+BGM+成片；WebUI/API/CLI |
| [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) | 30,943 | Apache-2.0 | 基于 ComfyUI 工作流的全自动短视频引擎，支持 Wan/Kling/Seedance 等 |
| [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | ~8,100 | MIT | 短视频自动化框架，含多语言配音/翻译（更新放缓） |
| [AbdullahNaveed/ai-shorts-generator](https://github.com/AbdullahNaveed/ai-shorts-generator) | — | — | 主题 → 带卡拉 OK 字幕的竖屏成片，AI 素材或免费库存素材 |
| [DarkPancakes/clipforge](https://github.com/DarkPancakes/clipforge) | — | — | 命令行短视频生成，11 种内容风格 + 25 个爆款 hook 模板 |
| [LuoGen-AI/LuoGen-agent](https://github.com/LuoGen-AI/LuoGen-agent) | — | — | 对标文案提取 → 仿写 → 声音克隆 → 数字人口播 → 多平台发布 |
| [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) | 4,331 | 自定义 | LTX-2.5 ComfyUI 视频+音频工作流示例 |

## 九、图标 / 字体 / 图片素材

- 图标：[lucide-icons/lucide](https://github.com/lucide-icons/lucide)、[tabler/tabler-icons](https://github.com/tabler/tabler-icons)、[iconify/iconify](https://github.com/iconify/iconify)、[jdecked/twemoji](https://github.com/jdecked/twemoji)（Twemoji）、[openmoji/openmoji](https://github.com/hakanensari/openmoji)
- 字体：[google/fonts](https://github.com/google/fonts)（20,904★），中文可用 [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk)、[adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans)
- 库存素材：Pexels / Pixabay API（MoneyPrinterTurbo、ai-shorts-generator 都内置对接）
- 生成素材：[AIDC-AI/Pixelle-Video](https://github.com/AIDC-AI/Pixelle-Video) 的 ComfyUI 工作流、[ComfyUI](https://github.com/comfyanonymous/ComfyUI)

## 十、针对 Vibe知识大赏 的组合建议

**路线 A · 纯代码无旁白（这个赛道的主流形态）**
`Vibe skill（xiazhuo123456789 / LuZhong-Li / gnipbao）` → `Remotion 或 HyperFrames` → `Tone.js 代码合成拟音` → `ACE-Step / CC0 BGM` → 逐帧渲染 + ffmpeg。
本机已装 `hyperframes`、`remotion-*` 技能与 OpenMontage 知识库，可直接复用；纯代码路线无需生图 API，成本几乎为零。

**路线 B · 带旁白讲解**
`LuZhong-Li 分支 A`（带旁白规范）或 `MoneyPrinterTurbo / Pixelle-Video` 出初剪 → `Kokoro / CosyVoice` 配音 → `faster-whisper / whisperX` 词级对齐 → `template-tiktok` 逐词字幕。

**路线 C · AI 生成画面 + 动效包装**
`awesome-seedance / awesome-ai-video-prompts` 写提示词 → Seedance / Wan / Kling 出片段 → 用 `Remotion / HyperFrames` 叠加统一动效、字幕、卡点音效。

**许可证注意**
- Remotion 是源码可用而非 OSI 开源：3 名以上员工的公司商用需购买授权；HyperFrames（Apache-2.0）、Revideo（MIT）、Motion Canvas（MIT）、Manim（MIT）更宽松。
- OpenMontage 为 AGPL-3.0，商用/闭源分发需评估。
- 多个 Vibe skill 仓库标注 NOASSERTION 或自定义许可，二次分发或商用时先读 LICENSE。
- CC0 音频与空格键的 frontier 模型输出（ACE-Step MIT、YuE Apache-2.0）商用最省心。

---

## 十一、补充：提示词与镜头语言（运镜 / 转场 / 风格词）

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [YouMind-OpenLab/awesome-seedance-2-prompts](https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts) | 2,297 | 自定义 | **提示词**：2000+ 条 Seedance 2.0 生成提示词（电影感/动漫/UGC 等），找风格参考句式 |
| [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | 246 | MIT | **运镜**：电影摄影提示词速查 + Agent Skill，镜头角度、运镜词、光线配方 |
| [sirioberati/ai-filmmaking-camera-control-seedance-2-5](https://github.com/sirioberati/ai-filmmaking-camera-control-seedance-2-5) | 765 | MIT | **运镜**：用 Seedance 2.5 + Three.js 做镜头控制，从参考片反推相机运动，可迁移到代码虚拟摄影机 |
| [Anil-matcha/awesome-seedance-2.5-api-prompts](https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts) | 340 | 未声明 | **提示词**：Seedance 2.5 提示词与 API 用法（注意版本兼容） |
| [ZeroLu/seedance2.0-how-to](https://github.com/ZeroLu/seedance2.0-how-to) | 61 | 未声明 | **工作流**：Seedance 2.0 在即梦等平台的接入/使用教程 |
| [yinxiaowai/awesome-ai-video-camera-movement-prompts](https://github.com/yinxiaowai/awesome-ai-video-camera-movement-prompts) | 4 | 未声明 | **运镜**：镜头运动提示词图库，带可播放示例 |
| [quanluo/awesome-gemini-omni-prompts](https://github.com/quanluo/awesome-gemini-omni-prompts) | 1 | 未声明 | **运镜**：Gemini Omni 视频提示词，含运镜控制公式与关键帧导演 |
| [cliprise/awesome-seedance-2-prompts](https://github.com/cliprise/awesome-seedance-2-prompts) | 4 | 未声明 | **提示词**：Seedance 2.0 提示词、多模态工作流、图生视频示例 |
| [haimian01/ai-video-director](https://github.com/haimian01/ai-video-director) | 1 | 未声明 | **分镜/运镜**：AI 视频导演与提示词工程 skill，含 storyboard 与运镜 |
| [nikolasfaria/video-sharingan](https://github.com/nikolasfaria/video-sharingan) | 37 | MIT | **运镜**：从参考视频反推相机运动（「复制任意运镜」），可迁移到代码虚拟摄影机 |
| [patipanpealt/alt-cinematography-reference](https://github.com/patipanpealt/alt-cinematography-reference) | 3 | 未声明 | **运镜/镜头语言**：单页参考——景别、机位角度、运动、光线术语 |
| [cliprise/awesome-image-to-video-prompts](https://github.com/cliprise/awesome-image-to-video-prompts) | 9 | 未声明 | **提示词/运镜**：图生视频提示词与工作流示例 |

## 十二、补充：风格、画面与动效组件（Remotion / HyperFrames 生态）

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [Remocn/remocn](https://github.com/Remocn/remocn) | 2,209 | MIT | **组件/风格**：Remotion 用的动效、转场、背景、场景，复制即用，适合做系列视觉签名 |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 3,799 | MIT | **动效**：Agent skill，片头/宣传/栏目包装/动态文字（kinetic typography） |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,217 | MIT | **动效**：56 个开源 skill 教编码 Agent 做动效图形 |
| [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | 57 | MIT | **动效**：卡点动态字体 skill，文字随拍点入场 |
| [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | 1,157 | MIT | **动效**：编码 Agent 用的动效工具箱 |
| [aykutucesai/motionforge](https://github.com/aykutucesai/motionforge) | 318 | MIT | **动效**：开源 AI 动效设计工具链 |
| [av/remotion-bits](https://github.com/av/remotion-bits) | 529 | 未声明 | **组件**：现成动画组件——图表、转场、文字揭示 |
| [DojoCodingLabs/remotion-superpowers](https://github.com/DojoCodingLabs/remotion-superpowers) | 220 | MIT | **工作流**：给 Remotion 的完整视频制作工作室，支持 Claude Code/Codex/Gemini |
| [POUND0423/claude-animated-text](https://github.com/POUND0423/claude-animated-text) | 17 | MIT | **动效/中文字幕**：64 种中文文字动态展示页，附 AI 指令与 MP4 输出脚本 |
| [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | 624 | MIT | **动效**：用代码做产品发布级动效视频 |
| [vargHQ/code2video-templates](https://github.com/vargHQ/code2video-templates) | 8 | MIT | **组件**：给 AI Agent 的 code2video 模板 |
| [VisualxIntelligence/motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) | 34 | MIT | **动效**：AI 辅助动效设计的 skill 与工具（发布片、开场等） |
| [vawe-hq/awesome-motion-design](https://github.com/vawe-hq/awesome-motion-design) | 0 | CC0-1.0 | **动效/风格**：动效设计资源索引（灵感、缓动与时间、视频资源） |
| [Shreefentsar/remotion-video-toolkit](https://github.com/shreefentsar/remotion-video-toolkit) | 25 | 未声明 | **工作流/组件**：本机 `remotion-video-toolkit` 技能的上游仓库 |

## 十三、补充：转场、着色器与后期特效

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [transitive-bullshit/ffmpeg-gl-transition](https://github.com/transitive-bullshit/ffmpeg-gl-transition) | 720 | 未声明 | **转场**：FFmpeg + GLSL 在视频流间做 GPU 转场，适合代码片成片后加转场 |
| [gre/diaporama](https://github.com/gre/diaporama) | 781 | ISC | **转场**：图片/视频内容幻灯片引擎，高质量过渡效果 |
| [dmitrykurash/vhs-productions](https://github.com/dmitrykurash/vhs-productions) | 168 | MIT | **风格/特效**：69 种浏览器端复古 VHS/CRT/视频合成滤镜 |
| [Rhitottam/transition-studio](https://github.com/Rhitottam/transition-studio) | 2 | MIT | **转场**：WebGL shader + Web Worker 视频转场效果 |
| [zalramadhan/clipframes](https://github.com/zalramadhan/clipframes) | 0 | 未声明 | **转场**：React 里可逐帧 scrub 的 25 种 WebGL 视频转场 |
| [f0e/blur](https://github.com/f0e/blur) | 1,001 | GPL-3.0 | **后期/动效**：给视频加运动模糊，让代码动画更有速度感 |
| [0beqz/realism-effects](https://github.com/0beqz/realism-effects) | 1,765 | MIT | **画面/3D**：three.js 的 SSGI、运动模糊、TAA 后处理 |
| [itsjwill/vanta](https://github.com/itsjwill/vanta) | 191 | 自定义 | **流水线**：基于 Remotion 的开源 AI 视频引擎（声音克隆、数字人、动画） |

## 十四、补充：动效/绘图基础库与视觉素材

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | 49,149 | MIT | **画面/动效**：2D WebGL/WebGPU 渲染引擎，做粒子、滤镜、大图层动效 |
| [pixijs-userland/particle-emitter](https://github.com/pixijs-userland/particle-emitter) | 857 | MIT | **动效**：PixiJS 粒子系统（星野、火花、尘埃） |
| [pixijs/filters](https://github.com/pixijs/filters) | 1,168 | MIT | **特效**：PixiJS 显示滤镜集（发光、模糊、位移） |
| [konvajs/konva](https://github.com/konvajs/konva) | 15,292 | MIT | **画面**：Canvas 2D 场景图，适合做可编辑的图形动画 |
| [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | — | MIT | **画面**：Canvas 图形库，做对象变换与交互式图形 |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | — | MIT | **画面/3D**：React 写 Three.js，做 3D 知识场景与运镜 |
| [processing/p5.js](https://github.com/processing/p5.js) | 24,545 | LGPL-2.1 | **画面/动效**：创意编程，生成艺术、粒子、程序动画 |
| [d3/d3](https://github.com/d3/d3) | 114,143 | ISC | **画面**：数据可视化（动态图表、比例尺、过渡） |
| [plotly/plotly.js](https://github.com/plotly/plotly.js) | 18,407 | MIT | **画面**：交互图表，可导出动画帧 |
| [mathjax/MathJax](https://github.com/mathjax/MathJax) | 10,959 | Apache-2.0 | **画面/公式**：网页数学公式渲染，配 GSAP 做公式推演 |
| [KaTeX/KaTeX](https://github.com/KaTeX/KaTeX) | 20,614 | MIT | **画面/公式**：更快的公式渲染，适合实时逐帧渲染 |
| [merri-ment/lazy-line-painter](https://github.com/merri-ment/lazy-line-painter) | 1,977 | MIT | **动效**：SVG 路径描边动画库，做“画出来”的白板/线稿效果 |
| [svgdotjs/svg.pathmorphing.js](https://github.com/svgdotjs/svg.pathmorphing.js) | 57 | MIT | **动效**：SVG 路径形变，做形态渐变/概念变形 |
| [animate-css/animate.css](https://github.com/animate-css/animate.css) | 83,140 | 未声明 | **动效**：CSS 动画预设，做即时入场/强调效果 |
| [daybrush/scenejs](https://github.com/daybrush/scenejs) | 2,797 | MIT | **动效**：JS/CSS 时间线动画库 |
| [Popmotion/popmotion](https://github.com/Popmotion/popmotion) | 20,173 | 未声明 | **动效**：轻量动画/物理缓动库 |

**素材/字体/3D 资产（补充）**

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | 27,548 | OFL-1.1 | **素材/字体**：霞鹜文楷，中文人文/历史知识片的高辨识度正文字体 |
| [lxgw/LxgwWenkaiGB](https://github.com/lxgw/LxgwWenkaiGB) | 1,646 | OFL-1.1 | **素材/字体**：霞鹜文楷 GB（简体优化） |
| [iconoir-icons/iconoir](https://github.com/iconoir-icons/iconoir) | 4,748 | MIT | **素材/图标**：1,383 个 SVG 图标，统一线性风格 |
| [glincker/thesvg](https://github.com/glincker/thesvg) | 3,265 | MIT | **素材/图标**：8000+ 品牌与云图标 |
| [basmilius/meteocons](https://github.com/basmilius/meteocons) | 1,711 | MIT | **素材/动效图标**：手绘动画天气图标 |
| [ToxSam/open-source-3D-assets](https://github.com/ToxSam/open-source-3D-assets) | 183 | 未声明（内容多为 CC0） | **素材/3D**：991+ 个 GLB 模型注册表，3D 场景素材 |
| [ToxSam/os3a-gallery](https://github.com/ToxSam/os3a-gallery) | 54 | 未声明 | **素材/3D**：3D 资产发现站 |
| [shorepine/kenney](https://github.com/shorepine/kenney) | 20 | 未声明（Kenney 资产为 CC0） | **素材/3D**：Kenney CC0 游戏/场景资产组织版 |
| [meodai/poline](https://github.com/meodai/poline) | 1,278 | MIT | **风格/配色**：生成协调色板的小库，快速给系列定色板 |
| [ozwaldorf/lutgen-rs](https://github.com/ozwaldorf/lutgen-rs) | 616 | MIT | **风格/调色**：程序化生成 LUT 并应用，统一画面色调 |

## 十五、补充：音乐生成、音频分析与声音设计

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [inikolax/remiqora](https://github.com/inikolax/remiqora) | 395 | MIT | **音乐**：本地 AI 音乐工作室，封装 ACE-Step 1.5 / YuE2，文字生成配乐 |
| [mirli-ai/soundbox](https://github.com/mirli-ai/soundbox) | 354 | MIT | **音效/旁白**：开源替代 ElevenLabs/Suno 的本地声音效果与语音生成 |
| [librosa/librosa](https://github.com/librosa/librosa) | 10,155 | ISC | **卡点/音频分析**：BPM、拍点、onset、节拍网格提取（做 `beatgrid.json` 的首选） |
| [CPJKU/madmom](https://github.com/CPJKU/madmom) | 1,752 | 未声明 | **卡点**：音乐信号处理，节拍/downbeat 检测更专业 |
| [aubio/aubio](https://github.com/aubio/aubio) | 3,803 | GPL-3.0 | **卡点**：实时节拍与音高检测 |
| [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | 10,452 | MIT | **音频处理**：人声/伴奏分离，做闪避混音或提取纯伴奏 |
| [deezer/spleeter](https://github.com/deezer/spleeter) | 28,570 | MIT | **音频处理**：分轨（人声/鼓/贝斯等），做音轨分析或再混音 |
| [pwilkin/thinksound.cpp](https://github.com/pwilkin/thinksound.cpp) | 45 | 未声明 | **音效**：ThinkSound 文字→音效本地推理 |
| [hazelpe/foleydiff](https://github.com/hazelpe/foleydiff) | 1 | MIT | **音效**：紧凑的潜扩散音效工具包（文本→音频） |
| [novincode/atomcut-library](https://github.com/novincode/atomcut-library) | 1 | 未声明 | **音效/素材**：700 个公有领域音效 + 公有领域内容 |
| [moyuwanq-ai/moyutv-sound-library](https://github.com/moyuwanq-ai/moyutv-sound-library) | 0 | 未声明 | **音效/素材**：MoyuTV CC0 音效与来源清单 |
| [code4fukui/sound-cc0](https://github.com/code4fukui/sound-cc0) | — | CC0-1.0 | **音效**：少量 CC0 音效（铃、礼花、开关、笑声等） |
| [resemble-ai/resemble-enhance](https://github.com/resemble-ai/resemble-enhance) | — | 未声明 | **旁白后处理**：语音增强/降噪，提升真人或克隆旁白清晰度 |
| [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | — | MIT/Apache-2.0 | **旁白后处理**：实时语音降噪增强 |

## 十六、补充：旁白、音色（TTS / 声音克隆）与字幕对齐

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | 64,646 | MIT | **音色**：1 分钟数据 few-shot 声音克隆；适合做专属播客音色 |
| [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | 40,066 | AGPL-3.0 | **旁白**：对话感强的 TTS，适合口语化知识旁白（注意 AGPL） |
| [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) | 57,851 | MIT | **旁白/音色**：前沿长语音与多说话人语音 AI |
| [jianchang512/clone-voice](https://github.com/jianchang512/clone-voice) | 8,954 | 未声明 | **音色**：带 Web 界面的声音克隆工具 |
| [RVC-Project/Retrieval-based-Voice-Conversion-WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | 39,668 | MIT | **音色**：≤10 分钟语料训练变声模型，把已合成旁白换成本人音色 |
| [WhisperSpeech/WhisperSpeech](https://github.com/WhisperSpeech/WhisperSpeech) | 4,661 | MIT | **旁白**：以 Whisper 反演构建的开源 TTS |
| [buxuku/SmartSub](https://github.com/buxuku/SmartSub) | 6,353 | MIT | **字幕/配音**：视频转字幕、翻译、AI 配音、字幕烧录一站式桌面工具 |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | 15,322 | MIT | **字幕/合成**：Python 剪辑，做字幕叠加、音频混流、成片封装（HyperFrames 的主要替代/补充） |
| [modelscope/FunASR](https://github.com/modelscope/FunASR) | 21,325 | MIT | **字幕对齐**：开源语音识别工具包，中文词级时间戳 |
| [QwenAudio/SenseVoice](https://github.com/QwenAudio/SenseVoice) | 9,935 | MIT | **字幕对齐**：多语种语音识别/情感，做旁白转写 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 56,169 | MIT | **字幕对齐**：whisper 的 C/C++ 移植，CPU 也能跑词级时间戳 |
| [readbeyond/aeneas](https://github.com/readbeyond/aeneas) | 2,884 | AGPL-3.0 | **字幕对齐**：给已有文本与音频做强制对齐，输出逐句/逐词时间 |
| [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | 14,252 | 未声明 | **口型（可选）**：静态图/数字人张口播报 |
| [OpenTalker/video-retalking](https://github.com/OpenTalker/video-retalking) | 7,306 | Apache-2.0 | **口型（可选）**：已有视频重配音并对口型 |

## 十七、补充：卡点、节拍与视频剪辑/工作流自动化

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [ZiadAbdelkarim/beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | 16 | MIT | **卡点**：喂一首歌 + 原始素材，自动分析节拍并做卡点剪辑 |
| [chanlyccc/VibeFilming](https://github.com/chanlyccc/VibeFilming) | 125 | MIT | **卡点/歌曲模式**：AI 音乐视频导演，节拍同步剪辑与逐字歌词字幕 |
| [guigulaoshi/music-video-director-skill](https://github.com/guigulaoshi/music-video-director-skill) | 83 | MIT | **卡点**：音乐 + 素材 → 按拍点剪辑 MV 的 skill |
| [vrgamegirl19/StemSyncVideoEditor](https://github.com/vrgamegirl19/StemSyncVideoEditor) | 18 | MIT | **卡点**：多轨分轨同步的音乐视频自动剪辑 |
| [mfahsold/montage-ai](https://github.com/mfahsold/montage-ai) | 76 | 未声明 | **工作流**：本地优先的 AI 视频剪辑器，基于转写剪辑并同步节拍 |
| [notivn/AIEV](https://github.com/notivn/AIEV) | 169 | MIT | **工作流/动效**：Claude 调度 HyperFrames（HTML + GSAP 动效图形）的自动视频剪辑 |
| [Tencent/WeVisCut](https://github.com/Tencent/WeVisCut) | 129 | 未声明 | **工作流**：把知识文章/旁白转成知识视频的工具型 Agent（9B） |
| [yuxuant2025/vision-video-in-a-weekend](https://github.com/yuxuant2025/vision-video-in-a-weekend) | 246 | 未声明 | **工作流**：只用 AI 工具一个周末做出 2–3 分钟产品愿景视频 |
| [darkzOGx/youtube-automation-agent](https://github.com/darkzOGx/youtube-automation-agent) | 5,655 | MIT | **工作流**：端到端运营 YouTube 频道的自托管 AI Agent |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,345 | 自定义（fair-code，非 MIT） | **工作流自动化**：可视化编排「文案→配音→生图→渲片→发布」的流水线（延时/排程） |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 151,594 | GPL-3.0 | **工作流**：节点式生成流水线（图/视频/音频模型都接），与 Pixelle-Video 配套 |
| [opencv/opencv](https://github.com/opencv/opencv) | 92,064 | Apache-2.0 | **后期**：帧检测/画面分析，做自动化 QA（黑帧、模糊帧、跳帧） |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6,465 | Unlicense | **剪辑**：按静音/运动自动粗剪，长素材先粗剪再进入精编 |

## 十八、补充：Vibe知识大赏 新发现的 Skill（非重复）

| 项目 | 星标 | 许可 | 特点 |
|---|---|---|---|
| [AlbertPine/vibe-knowledge-video-director](https://github.com/AlbertPine/vibe-knowledge-video-director) | 5 | 未声明 | Codex skill：先查证、故事优先的中文知识视频，连续动效 + 语义屏上文字 + 渲染级 QA |
| [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video) | 10 | 未声明 | Claude Code skill：输入主题自动生成 Remotion 卡点动画 + 拟音的中文知识短片 |
| [Anlon-27/vibe-video-studio](https://github.com/Anlon-27/vibe-video-studio) | 10 | 未声明 | 电影级 AI 知识视频引擎 + 抖音爆款流水线：六阶叙事剧本、Canvas 物理动力学、胶囊字幕、BGM/SFX 轨、D3D11+NVENC 导出 |
| [xxjj2024/Vibe-Knowledge-Awards-Video-Production](https://github.com/xxjj2024/Vibe-Knowledge-Awards-Video-Production) | 10 | 未声明 | Vibe知识大赏 视频生产 skill |
| [S-Fan-ZJU/vibe-knowledge-video](https://github.com/S-Fan-ZJU/vibe-knowledge-video) | 0 | 未声明 | 中文优先的 Agent skill，覆盖科学/历史/数学知识视频 |
| [createsomethingq3k/vibe-knowledge-film](https://github.com/createsomethingq3k/vibe-knowledge-film) | 0 | MIT | 无旁白代码渲染知识短片 skill |
| [huihui20020206-gif/vibe-motion-director](https://github.com/huihui20020206-gif/vibe-motion-director) | 1 | MIT | 无旁白中文字幕知识视频：选题查证→导演构思→逐镜计划→Remotion 合成→审片返工 |
| [mini-yifan/open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) | 49 | 未声明 | Vibe Video：一句话想法→成片；MiniMax H3 + AutoDL GPU，10 个技能组成的 AI 剧组（编剧/美术/导演/配乐/配音） |
| [liangdabiao/stem-explainer-video](https://github.com/liangdabiao/stem-explainer-video) | 36 | 未声明 | 面向 Vibe知识大赏 与老师课件的严格科学作图 STEM 讲解视频 skill |
| [mixailab-team/handdraw-video-skill](https://github.com/mixailab-team/handdraw-video-skill) | 15 | MIT | 手绘风知识视频：把中文文章交给 Agent 自动成片 |

---

## 十九、视频需求确认各维度补充参考项目（2026-12-18 检索）

> 按能力维度分节，均为旧清单（一～十八节）未收录的新增参考项；星标与许可来自 2026-12-18 GitHub Search API。所有项目先作为候选池与知识来源，实际采用前先核对仓库 LICENSE、README 与运行环境，不默认全部安装。

### 19.1 风格

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 4,953 | MIT | **风格/动效**：15 种 motion design 风格，每种由 Opus 5.5 用一个 prompt 写成代码成片；可看片、抄 prompt、读源码 → 直接做改写方案/风格选项的参考池 |
| [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) | 2,077 | MIT | **风格复刻**：AI video style cloning（2D 动画）——给参考视频/YouTube 链接，Claude Code/Codex 重建其节奏与风格 → 「参考片风格拆解」能力 |
| [HiAPIAI/awesome-opus-5-5-video-styles](https://github.com/HiAPIAI/awesome-opus-5-5-video-styles) | 88 | CC-BY-4.0 | **风格词库**：425 条视频提示词按 12 种视觉风格归档，带可复制风格配方 → 风格候选池、匹配理由词表 |
| [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | 649 | 未声明 | **风格 Skill**：Claude Code 视频制作 skills，一种风格一个 skill（含手绘动画），每帧与音符代码生成 → 多风格方案候选 |
| [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) | 475 | MIT | **Vox 风讲解**：一个 topic prompt → Vox-style explainer（脚本、关键帧、动画、配音、音乐）→ Vox 风改写方案参考 |
| [vincentsch/explainroo](https://github.com/vincentsch/explainroo) | 1,683 | MIT | **讲解视频流水线**：本地 Kokoro 声音 + Whisper 词级时间 + Canvas 渲染；topic → explainer/product demo → 带字幕同步的风格方案 |
| [petergyang/video-explainer](https://github.com/petergyang/video-explainer) | 886 | MIT | **多风格解释片**：topic/doc/codebase/URL → 1 分钟 explainer，Motion / Illustrated / 3D 三种风格 → 风格切换与选型对照 |
| [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) | 1,754 | MIT | **口播讲解风**：topic → narrated explainer video 的 Agent skill → 有口播路线参考 |
| [3b1b/videos](https://github.com/3b1b/videos) | 11,621 | 未声明 | **数学/物理解说风**：3Blue1Brown 官方 Manim 场景源码 → 公式、动画节奏与分镜风格参考 |

> 本机 Vibe 风格候选池旧清单已有 44/47 套（andyhuo520、wangshuosss34）、frame-presets 13 套、OpenMontage gallery 5 套；本节项目用于补齐「风格词、风格拆解、Vox/3B1B/手绘/口播」等具体参考与生成能力。

### 19.2 画幅

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) | 902 | MIT | **9:16 生成+风格**：文本 → 160+ 风格竖屏视频；每场 HTML/SVG/WebGL 代码、渲 9:16 MP4（配乐 + 英文/越南语配音）→ 竖屏画幅与风格候选 |
| [chenwr727/ShortDeck](https://github.com/chenwr727/ShortDeck) | 260 | MIT | **1080×1920 竖屏口播**：文章 URL → 1080×1920 竖屏口播视频（AI 写稿、Edge TTS、自动素材、剧本/素材/版式两处确认）→ 竖屏整链参考 |
| [pycodebr/heditor](https://github.com/pycodebr/heditor) | 126 | 未声明 | **竖屏代码剪辑 skill**：创作者向 vertical video editing skill（named styles、HyperFrames）→ 竖屏动效/剪辑方案 |
| [bmezaris/RetargetVid](https://github.com/bmezaris/RetargetVid) | 30 | MIT | **视频画幅重定向**：快速 smart-cropping 方法与数据集 → 16:9→9:16 时保护主体的裁切/重排算法参考 |
| [KazKozDev/auto-vertical-reframe](https://github.com/KazKozDev/auto-vertical-reframe) | 31 | MIT | **自动竖屏重构 CLI**：YOLO 主体跟踪、9:16 保主体在框 → 横改竖工具参考 |
| [GrepCut/OpenClipper](https://github.com/GrepCut/OpenClipper) | 81 | MIT | **长转短 + auto-reframe**：本地 Opus Clip 替代，长视频/播客→Shorts/Reels/TikToks（高光、自动重构图）→ 画幅重构流水线 |
| [jwagner/smartcrop.js](https://github.com/jwagner/smartcrop.js) | 12,963 | MIT | **内容感知裁剪**：图片 smart crop → 封面、配图按成片画幅（16:9 / 9:16 / 1:1）智能裁切 |

> 画幅落地优先用本机 HyperFrames/Remotion 的 `16:9 / 9:16 / 1:1 / 4:3` 模板（旧清单二节）。竖屏必须单独重排版；上表用于竖屏能力扩充与横改竖素材处理。

### 19.3 画质

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | 69,741 | 未声明（LGPL/GPL 混合） | **画幅/画质/帧率总控**：缩放、裁剪、fps、x264/x265 编码、CRF/码率、色彩空间 → 最终封装的底座（本机已装 ffmpeg 9.0.2） |
| [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds) | 12,183 | MIT（构建脚本） | **各平台 FFmpeg 最新构建**：含 libx264/x265 等编码器 → 本机/服务器安装与升级来源 |
| [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | 25,426 | 未声明（GPL 系列） | **转码质量参考**：开源转码器，4K/编码预设/滤镜 → 画质与体积平衡的参数参考 |
| [Netflix/vmaf](https://github.com/Netflix/vmaf) | 5,691 | 未声明（BSD 系） | **感知画质评测**：VMAF 客观分数 → 画质 QA、编码参数对比（不只看码率） |
| [alexheretic/ab-av1](https://github.com/alexheretic/ab-av1) | 1,073 | MIT | **AV1 自动寻优**：ffmpeg + SVT-AV1 + VMAF 自动选画质/体积折中点 → 高画质小体积成片 |
| [staxrip/staxrip](https://github.com/staxrip/staxrip) | 3,061 | MIT | **批量编码 GUI**：Windows 视频编码（x264/x265/SVT-AV1 等）→ 参数参考与批量转码 |
| [bloc97/Anime4K](https://github.com/bloc97/Anime4K) | 21,786 | MIT | **实时超分**：面向动漫/插画风视频的高质量实时放大（GLSL shader）→ 2D 动画风成片画质提升 |
| [TNTwise/REAL-Video-Enhancer](https://github.com/TNTwise/REAL-Video-Enhancer) | 2,517 | AGPL-3.0 | **本地画质修复**：插帧、超分、解压、降噪一体 → 低清素材增强 |
| [Djdefrag/QualityScaler](https://github.com/Djdefrag/QualityScaler) | 3,269 | MIT | **AI 放大应用**：图像/视频超分（Real-ESRGAN）→ 素材放大参考 |
| [numz/ComfyUI-SeedVR2_VideoUpscaler](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) | 3,035 | Apache-2.0 | **SeedVR2 官方 ComfyUI 节点**：视频超分修复 → ComfyUI 画质增强工作流 |
| [VQAssessment/DOVER](https://github.com/VQAssessment/DOVER) | 543 | 未声明 | **UGC 画质评估**：ICCV 2023 美学+技术质量评估 → 画质 QA 参考 |

### 19.4 帧率

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [k4yt3x/video2x](https://github.com/k4yt3x/video2x) | 23,150 | AGPL-3.0 | **超分+插帧框架**：ML 视频超分与帧插值 → 30fps→60fps / 放大到 4K |
| [hzwer/ECCV2022-RIFE](https://github.com/hzwer/ECCV2022-RIFE) | 5,781 | MIT | **RIFE 帧插值**：实时中间流估计（ECCV 2022）→ 30→60fps 主力方案 |
| [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | 1,077 | MIT | **实用版 RIFE**：更实用的插帧训练/推理 → 成片插帧备选 |
| [google-research/frame-interpolation](https://github.com/google-research/frame-interpolation) | 3,156 | Apache-2.0 | **FILM**：大运动场景帧插值 → 复杂运动镜头的 60fps 参考 |
| [nihui/rife-ncnn-vulkan](https://github.com/nihui/rife-ncnn-vulkan) | 1,159 | MIT | **RIFE ncnn Vulkan 实现**：轻量本地推理 → 无 CUDA 环境插帧 |
| [AaronFeng753/Waifu2x-Extension-GUI](https://github.com/AaronFeng753/Waifu2x-Extension-GUI) | 17,374 | 未声明 | **超分+插帧 GUI**：Waifu2x/Real-ESRGAN/Real-CUGAN 等集成、视频/GIF 插帧 → 一体化工具 |
| [Fannovel16/ComfyUI-Frame-Interpolation](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) | 1,106 | MIT | **ComfyUI 插帧节点集** → 工作流接入 |
| [baowenbo/DAIN](https://github.com/baowenbo/DAIN) | 8,305 | MIT | **DAIN 深度感知插帧**（CVPR 2019 老牌）→ 对比/学术参考 |

> 使用建议：代码片优先原生 **60fps 逐帧渲染**（文字/公式最干净）；插帧只用于实拍/AI 素材或低帧率源；插帧后逐帧检查文字边缘与公式是否伪影。

### 19.5 配乐

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [CPJKU/beat_this](https://github.com/CPJKU/beat_this) | 526 | MIT | **节拍/重拍跟踪**：精准 beat tracker → 生成 `beatgrid.json` 的高精度替代/补充 |
| [adamstark/BTrack](https://github.com/adamstark/BTrack) | 432 | GPL-3.0 | **实时节拍跟踪**（C++）→ 本地节拍分析 |
| [WildHoneyPie/BEAST](https://github.com/WildHoneyPie/BEAST) | 49 | MIT | **联合 beat/downbeat 跟踪**（ICASSP 2024）→ 小节重拍检测 |
| [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | 5,360 | 未声明 | **ACE-Step 1.5 专业 UI**：本地音乐生成工作台（底层 ACE-Step 1.5 见旧清单六节）→ 批量生成/替换配乐 |
| [riffusion/riffusion-hobby](https://github.com/riffusion/riffusion-hobby) | 3,909 | MIT | **实时音乐生成**：Stable Diffusion for audio → 短循环/氛围 BGM 实验 |
| [gcui-art/suno-api](https://github.com/gcui-art/suno-api) | 3,334 | LGPL-3.0 | **Suno API 封装**：用 API 调 Suno 音乐生成并接到 agent → 仅作可选外部路径（需额度、核对合规） |
| [lucidrains/musiclm-pytorch](https://github.com/lucidrains/musiclm-pytorch) | 3,291 | MIT | **MusicLM PyTorch 实现**（研究）→ 文本→音乐生成参考 |
| [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | 4,875 | 未声明 | **纯 C++/ggml 音频推理**：支持 TTS、STT、VAD、语音转换、音乐生成 → 本地一体化音频后端候选 |
| [spotify/pedalboard](https://github.com/spotify/pedalboard) | 6,569 | GPL-3.0 | **Python 音频效果**：EQ、压缩、限制器、降噪等插件链 → 配乐/混音母带处理与闪避 |
| [bbc/audiowaveform](https://github.com/bbc/audiowaveform) | 2,181 | GPL-3.0 | **波形数据与图像**：音频波形 JSON/PNG → 配乐波形可视化、卡点对齐核对 |

### 19.6 配音

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 129,480 | AGPL-3.0 | **全本地 ElevenLabs 替代**：声音克隆、音色设计、视频配音、转写 → 全本地配音工作室（AGPL，注意分发） |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 46,342 | MPL-2.0 | **TTS 工具箱**：多模型、多语种、XTTS 类声音克隆 → 备用音色/研究 |
| [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | 38,452 | MIT | **即时声音克隆**（MIT / MyShell）→ 音色克隆候选 |
| [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | 18,526 | Apache-2.0 | **高质量声音克隆 TTS**：600+ 语言 → 多语配音、跨语种 |
| [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | 15,178 | Apache-2.0 | **Qwen3-TTS**：稳定、表现力强、流式语音合成 → 中文配音强候选 |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | 28,906 | MIT | **Chatterbox**：开源 TTS 强候选 → 多语配音候选（先实测中文效果） |
| [myshell-ai/MeloTTS](https://github.com/myshell-ai/MeloTTS) | 7,747 | MIT | **MeloTTS**：多语高质量 TTS（英/中/日/韩等）→ 轻量备选 |
| [SparkAudio/Spark-TTS](https://github.com/SparkAudio/Spark-TTS) | 10,968 | Apache-2.0 | **Spark-TTS**：LLM 驱动 TTS → 备用音色 |
| [OpenMOSS/MOSS-TTSD](https://github.com/OpenMOSS/MOSS-TTSD) | 1,436 | Apache-2.0 | **多说话人长对话 TTS**：长文本、多角色、零样本克隆 → 双人/对话型旁白 |
| [zai-org/GLM-TTS](https://github.com/zai-org/GLM-TTS) | 1,075 | Apache-2.0 | **GLM-TTS**：可控、情感表现力强的零样本 TTS → 带情绪旁白 |
| [netease-youdao/Confucius4-TTS](https://github.com/netease-youdao/Confucius4-TTS) | 875 | 未声明 | **Confucius4-TTS**：多语种、跨语种零样本 TTS → 中英混合旁白 |
| [rany2/edge-tts](https://github.com/rany2/edge-tts) | 12,853 | 未声明 | **Edge 在线神经语音**：Python 库/CLI，免 API Key，多语 + SRT → 快速占位/多语旁白（在线服务，核对条款） |
| [rhasspy/piper](https://github.com/rhasspy/piper) | 11,349 | MIT | **Piper**：快速本地神经 TTS → 低资源本地配音 |
| [abus-aikorea/voice-pro](https://github.com/abus-aikorea/voice-pro) | 13,558 | GPL-3.0 | **配音 WebUI**：Edge-TTS、Kokoro、零样本克隆（E2/F5-TTS/CosyVoice）等集成 → 一把梭试音/克隆 |
| [rsxdalv/TTS-WebUI](https://github.com/rsxdalv/TTS-WebUI) | 3,332 | MIT | **多 TTS 聚合 WebUI**：ACE-Step、OmniVoice、Piper、GPT-SoVITS、CosyVoice、XTTSv2、Kokoro 等 → 多引擎同台对比 |
| [DrewThomasson/ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) | 20,849 | Apache-2.0 | **长文转语音流水线**：e-book → 有声书，50+ TTS 引擎、声音克隆、多语 → 长旁白/批量生成参考 |

> 选配音仍以本机 **Frank-V1（IndexTTS 2.5）** 首选（已就绪）；上表为要换音色/开源备选时的候选池，先试听再定。

### 19.7 音效

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | 7,382 | MIT | **代码拟音（新）**：给编码 agent 的音效工具——自然语言描述→代码生成音效，仅 CPU、无音频模型 → 与代码合成拟音天然契合 |
| [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | 4,464 | Apache-2.0 | **语音/音效模型家族**：长语音、对话、音色设计、音效、实时流式 TTS → 音效+配音一体化参考 |
| [haoheliu/AudioLDM](https://github.com/haoheliu/AudioLDM) | 2,925 | 未声明 | **文本→语音/音效/音乐**（AudioLDM）→ 通用音效生成 |
| [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | 3,937 | MIT | **条件音频生成工具箱**（含音效/音乐）→ 训练/推理参考（配合 Stable Audio 3 Small-SFX） |
| [declare-lab/tango](https://github.com/declare-lab/tango) | 1,243 | 未声明 | **Tango 文本→音频扩散模型** → 音效/BGM 生成参考 |
| [kapishdima/soundcn](https://github.com/kapishdima/soundcn) | 990 | MIT | **UI 音效库**：700+ 精选 UI 音效（点击、通知、过渡）→ 界面/展示类拟音素材 |
| [romainsimon/uisfx](https://github.com/romainsimon/uisfx) | 994 | MIT | **UI 音效集合**：hover/click/notification 等 — 轻拟音备选 |
| [increpare/bfxr](https://github.com/increpare/bfxr) | 1,038 | 未声明 | **复古 8-bit 程序化音效生成器**（基于 Sfxr）→ 游戏感/8bit 风格片拟音参考 |
| [tidalcycles/strudel](https://github.com/tidalcycles/strudel) | 3,051 | AGPL-3.0 | **算法音乐/节奏 live coding**（Web，已迁 Codeberg）→ 节奏型/程序化音效灵感（注意迁移） |

### 19.8 动效

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 4,675 | MIT | **动效原则 Skill**：timing、easing、choreography、Disney 原则 → 动效方案评分与生成规则 |
| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 2,966 | MIT | **代码动效片**：coding agent 导演的电影感发布片与 motion design → 片头/开场参考 |
| [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | 1,750 | MIT | **动效设计/审片 skill**：双模式（构建有意图的动效 or 审查现有动画）→ 动效审片规则 |
| [guanmo-ai/awesome-ai-motion](https://github.com/guanmo-ai/awesome-ai-motion) | 761 | 未声明 | **动效灵感索引**：动效/创意视频/交互艺术案例 + 源码 + prompts + making-of → 方案参考 |
| [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) | 736 | 未声明 | **复用 skills 库**：creation / recreation / motion design / openers / QA → 流程模板 |
| [notivn/AIEVv2](https://github.com/notivn/AIEVv2) | 151 | MIT | **自动剪辑＋动效**：Claude 调 HyperFrames（HTML+GSAP）+ Remotion，卡拉OK字幕、动态字幕等 → 自动剪辑/动效联动（旧清单收录 AIEV） |
| [DanteAlighieri13210914/pv-tool](https://github.com/DanteAlighieri13210914/pv-tool) | 466 | 未声明 | **自动 kinetic typography** → 动态文字排版参考 |
| [codrops/KineticTypePageTransition](https://github.com/codrops/KineticTypePageTransition) | 134 | MIT | **动态文字转场概念** → 字体转场灵感 |
| [maxwellito/vivus](https://github.com/maxwellito/vivus) | 15,511 | MIT | **SVG 描边绘制动画** → 白板/手绘「画出来」效果（与 lazy-line-painter 互为备选） |

### 19.9 运镜

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | 2,465 | MIT | **three.js 相机控制**：类似 OrbitControls 但支持平滑过渡与更多运镜参数 → 代码虚拟摄影机主力参考 |
| [fujc683/seedance-2-5-flash-camera-movements](https://github.com/fujc683/seedance-2-5-flash-camera-movements) | 434 | 未声明 | **12 种 AI 视频运镜短语**：text-to-video 可复制运镜提示词 → 运镜词库/候选池 |
| [Carmenw1203/DanceCamera3D-Official](https://github.com/Carmenw1203/DanceCamera3D-Official) | 119 | MIT | **音乐+舞蹈驱动 3D 相机轨迹**（CVPR 2024）→ 按音乐节奏/动作排运镜轨迹的研究参考 |
| [gulucaptain/CameraNoise](https://github.com/gulucaptain/CameraNoise) | 221 | 未声明 | **AI 视频相机运动忠实控制**（ICML'26 研究）→ 生成视频运镜一致性参考 |
| [liyue-aigc/xianxia-cinematic-video-director](https://github.com/liyue-aigc/xianxia-cinematic-video-director) | 286 | 未声明 | **仙侠电影分镜+运镜+连续性 Codex Skill** → 古风/叙事运镜结构参考 |
| [pmndrs/drei](https://github.com/pmndrs/drei) | 10,291 | MIT | **react-three-fiber 辅助组件**（相机、环境、后期等）→ Three.js 3D 场景与相机动画实现参考 |

### 19.10 转场

| 项目 | 星标 | 许可 | 能力 → 怎么用 |
|---|---|---|---|
| [gl-transitions/gl-transitions](https://github.com/gl-transitions/gl-transitions) | 2,293 | 未声明（各 shader 见仓库） | **开源 GLSL 转场集合**：WebGL/视频转场的标准库 → 新 shader 转场来源（可与本机 14 shader 互补） |
| [gre/gl-transition-libs](https://github.com/gre/gl-transition-libs) | 776 | MIT | **运行 GL Transitions 的库+源码** → 接入渲染管线 |
| [transitive-bullshit/ffmpeg-concat](https://github.com/transitive-bullshit/ffmpeg-concat) | 996 | 未声明 | **ffmpeg + OpenGL 转场串接视频** → 代码片成片后加转场 |
| [alexiscn/MTTransitions](https://github.com/alexiscn/MTTransitions) | 258 | MIT | **iOS 端 GL Transitions 移植** → 移动端/原理参考 |
| [akella/webGLImageTransitions](https://github.com/akella/webGLImageTransitions) | 499 | 未声明 | **WebGL 图像转场集合** → 图片/贴图序列转场 |
| [scriptituk/xfade-easing](https://github.com/scriptituk/xfade-easing) | 128 | MIT | **FFmpeg xfade 缓动扩展**：自定义表达式、CSS easing、GLSL 转场移植 → 成片转场缓动细化 |
| [alnitak/shader_presets](https://github.com/alnitak/shader_presets) | 31 | Apache-2.0 | **现成 shader 预设**：gl-transitions 转场 + ShaderToy 特效 → 转场/滤镜扩展 |
| [seanghay/studio](https://github.com/seanghay/studio) | 26 | Apache-2.0 | **带 GL 转场的视频编辑器 studio** → 编辑器/转场实现参考 |
| [jdnichollsc/seam](https://github.com/jdnichollsc/seam) | 29 | MIT | **首尾帧 → AI 视频转场**（烟雾、水波、甩镜等），Web 端渲染 → 可选 AI 转场（需模型/接口） |
| [yaojie-shen/AutoTransition](https://github.com/yaojie-shen/AutoTransition) | 70 | 未声明 | **ECCV 2022 自动推荐视频转场** → 按内容选转场的模型参考 |

> 落地时仍以本机 `hyperframes-animation/transitions` 13 类 CSS + 14 个 shader 为默认（HyperFrames 原生、可控确定性）；上表为需要更多 shader/风格转场或成片后处理时的来源。

---

## 二十、各维度选型速查（2026-12-18 补充）

| 确认项 | 优先参考（本机/首选） | 备选池（新增项目见十九节） | 落到产物 |
|---|---|---|---|
| 风格 | 本机 frame-presets 13 套 + Vibe skill 44/47 套 + OpenMontage gallery 5 套 | mg-styles-15、reelmimic、awesome-opus-5-5-video-styles、vox-explainer-skill、explainroo、3b1b/videos | `visual_style.md`（色板/字体/母题/材质/构图） |
| 画幅 | HyperFrames/Remotion 16:9、9:16、1:1、4:3 模板 | lumreels、ShortDeck、heditor、RetargetVid、auto-vertical-reframe、smartcrop.js | `brief.md` 画幅 + 分镜排版 + 封面画幅 |
| 画质 | 1920×1080 / H.264 / 高码率 / 30fps（本机 ffmpeg 9.0.2） | FFmpeg、BtbN/FFmpeg-Builds、HandBrake、vmaf、ab-av1、Anime4K、SeedVR2、REAL-Video-Enhancer | `brief.md` 画质 + `metrics.json` + QA |
| 帧率 | 原生 30fps；代码动效优先 60fps 逐帧渲染 | video2x、RIFE、Practical-RIFE、FILM、rife-ncnn-vulkan、ComfyUI-Frame-Interpolation | `brief.md` 帧率 + 渲染参数 |
| 配乐 | 本机 HeyGen 曲库（有凭证）→ CC0 库（duru-ai-cc0-bgm、CC0-1.0-Music、soundkit） / ACE-Step 1.5、YuE2 | beat_this、BTrack、BEAST（节拍分析）、ace-step-ui、riffusion-hobby、suno-api、audio.cpp、pedalboard、audiowaveform | `beatgrid.json` + `bgm.wav` + 混音 |
| 配音 | 本机 Frank-V1（IndexTTS 2.5，已就绪）；不要配音优先 | VoiceStudio、Qwen3-TTS、CosyVoice、chatterbox、OmniVoice、MeloTTS、Spark-TTS、MOSS-TTSD、GLM-TTS、edge-tts、piper、voice-pro、TTS-WebUI、ebook2audiobook | `rewrite` 口播稿 / `vo.wav` / 对齐字幕 |
| 音效 | 本机内置 19 cue + Tone.js 代码合成 | earshot、MOSS-TTS、AudioLDM、stable-audio-tools、tango、soundcn、uisfx、bfxr、strudel | SFX 事件表 + `sfx.wav` |
| 动效 | HyperFrames animation 原子规则 + 15 blueprint + registry 块 | motion-design-skill、cinetic、design-motion-principles、awesome-ai-motion、video-production-skills、AIEVv2、pv-tool、vivus | `motion_verbs` / `motion_plan` |
| 运镜 | HyperFrames 镜头/空间类规则 + blueprints + registry 运镜块 + OpenMontage 知识包 | camera-controls、seedance camera movements、DanceCamera3D、CameraNoise、drei | `camera_move` / 分镜表 |
| 转场 | HyperFrames `transitions` 13 类 CSS + 14 shader | gl-transitions、gl-transition-libs、ffmpeg-concat、MTTransitions、xfade-easing、shader_presets、seam、AutoTransition | `transition_in` + 转场表 |
| 交付物 | 横竖 MP4 + **必含封面（由改写文案+成片生成，风格/画幅/画质匹配成片）** + 标题文案 + QA + 源码 | smartcrop.js（封面/配图多画幅裁切）、audiowaveform（波形核对） | `08_export/` 全套 |

> 选择规则不变：**先读爆款改写文案 → 遍历本机素材与能力 + 本清单全部条目 → 每题给 2–3 个带来源、理由、就绪/成本与五维评分的候选 → 明确最推荐哪个 → 选项末尾先「换一批」再「自定义」**。
