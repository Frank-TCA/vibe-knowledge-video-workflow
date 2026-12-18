# Vibe知识大赏视频创作开源项目参考清单 · 分类归档（数据审计版 v2.0）
> 归档对象：[reference-projects.md](reference-projects.md)（v2.0，340 个规范仓库，VK-001–VK-340）
>
> 归档日期：2026-12-18 ｜ 机器可读：[projects.json](archive/projects.json) · [projects.csv](archive/projects.csv) ｜ [分析报告](project-analysis.md)
>
> 本归档为审计视图：按 VK 编号保留来源/许可/摘要，另附许可风险清单；分类以 `projects.json` 的 `category` 为准（P00–P15）。

## 1. 分类计数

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
| 合计 | — | 340 |

## 2. 许可桶统计

| license_bucket | 数量 |
|---|---:|
| 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | 210 |
| 未标注/未声明 | 70 |
| 自定义/非OSI | 17 |
| GPL 系列 | 11 |
| CC0 | 10 |
| AGPL-3.0 | 9 |
| 未声明/需核对 | 4 |
| LGPL | 3 |
| CC-BY | 2 |
| OFL（字体） | 2 |
| MPL-2.0 | 1 |
| Zlib | 1 |

> 其中「未标注/未声明 + 未声明/需核对 + 自定义/非OSI」= **91** 个；GPL/AGPL/LGPL 等 copyleft 及 CC-BY/OFL 义务见参考清单附录 A。

## 3. 许可风险明细（需先核 LICENSE / 未授权不得入生产）

| 编号 | 项目 | 分类 | 许可 | 许可桶 | 采用提示 |
|---|---|---|---|---|---|
| VK-003 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-004 | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-005 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-007 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-010 | [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-017 | [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-020 | [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-023 | [mini-yifan/open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-025 | [liangdabiao/stem-explainer-video](https://github.com/liangdabiao/stem-explainer-video) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-026 | [worlds3/vibe-knowledge](https://github.com/worlds3/vibe-knowledge) | P00 | — | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-027 | [Jogzh/concept-reel](https://github.com/Jogzh/concept-reel) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-030 | [YT-smart/vibe-knowledge-video](https://github.com/YT-smart/vibe-knowledge-video) | P00 | — | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-033 | [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-034 | [Anlon-27/vibe-video-studio](https://github.com/Anlon-27/vibe-video-studio) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-035 | [xxjj2024/Vibe-Knowledge-Awards-Video-Production](https://github.com/xxjj2024/Vibe-Knowledge-Awards-Video-Production) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-038 | [AlbertPine/vibe-knowledge-video-director](https://github.com/AlbertPine/vibe-knowledge-video-director) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-039 | [steseven/vibe-make](https://github.com/steseven/vibe-make) | P00 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-042 | [S-Fan-ZJU/vibe-knowledge-video](https://github.com/S-Fan-ZJU/vibe-knowledge-video) | P00 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-046 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | P01 | 源码可用（非 OSI，>3 人公司需商业授权） | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-051 | [itsjwill/vanta](https://github.com/itsjwill/vanta) | P01 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-054 | [animate-css/animate.css](https://github.com/animate-css/animate.css) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-060 | [greensock/GSAP](https://github.com/greensock/GSAP) | P02 | 自定义（多数免费，部分插件收费） | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-065 | [Popmotion/popmotion](https://github.com/Popmotion/popmotion) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-085 | [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-087 | [av/remotion-bits](https://github.com/av/remotion-bits) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-088 | [DanteAlighieri13210914/pv-tool](https://github.com/DanteAlighieri13210914/pv-tool) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-089 | [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-091 | [remotion-dev/template-audiogram](https://github.com/remotion-dev/template-audiogram) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-092 | [remotion-dev/template-code-hike](https://github.com/remotion-dev/template-code-hike) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-096 | [ali-abassi/remotion-templates](https://github.com/ali-abassi/remotion-templates) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-102 | [remotion-dev/template-music-visualization](https://github.com/remotion-dev/template-music-visualization) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-103 | [shreefentsar/remotion-video-toolkit](https://github.com/shreefentsar/remotion-video-toolkit) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-107 | [3b1b/videos](https://github.com/3b1b/videos) | P03 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-113 | [guanmo-ai/awesome-ai-motion](https://github.com/guanmo-ai/awesome-ai-motion) | P03 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-114 | [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | P03 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-119 | [YouMind-OpenLab/awesome-seedance-2-prompts](https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts) | P04 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-121 | [Anil-matcha/awesome-seedance-2.5-api-prompts](https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts) | P04 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-123 | [ZeroLu/seedance2.0-how-to](https://github.com/ZeroLu/seedance2.0-how-to) | P04 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-124 | [cliprise/awesome-image-to-video-prompts](https://github.com/cliprise/awesome-image-to-video-prompts) | P04 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-126 | [cliprise/awesome-seedance-2-prompts](https://github.com/cliprise/awesome-seedance-2-prompts) | P04 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-130 | [fujc683/seedance-2-5-flash-camera-movements](https://github.com/fujc683/seedance-2-5-flash-camera-movements) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-131 | [liyue-aigc/xianxia-cinematic-video-director](https://github.com/liyue-aigc/xianxia-cinematic-video-director) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-133 | [gulucaptain/CameraNoise](https://github.com/gulucaptain/CameraNoise) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-136 | [yinxiaowai/awesome-ai-video-camera-movement-prompts](https://github.com/yinxiaowai/awesome-ai-video-camera-movement-prompts) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-137 | [patipanpealt/alt-cinematography-reference](https://github.com/patipanpealt/alt-cinematography-reference) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-138 | [haimian01/ai-video-director](https://github.com/haimian01/ai-video-director) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-139 | [quanluo/awesome-gemini-omni-prompts](https://github.com/quanluo/awesome-gemini-omni-prompts) | P05 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-140 | [gl-transitions/gl-transitions](https://github.com/gl-transitions/gl-transitions) | P06 | 未声明（各 shader 见仓库） | 未声明/需核对 | 先核许可（候选/灵感） |
| VK-143 | [transitive-bullshit/ffmpeg-concat](https://github.com/transitive-bullshit/ffmpeg-concat) | P06 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-146 | [transitive-bullshit/ffmpeg-gl-transition](https://github.com/transitive-bullshit/ffmpeg-gl-transition) | P06 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-147 | [akella/webGLImageTransitions](https://github.com/akella/webGLImageTransitions) | P06 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-151 | [yaojie-shen/AutoTransition](https://github.com/yaojie-shen/AutoTransition) | P06 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-156 | [zalramadhan/clipframes](https://github.com/zalramadhan/clipframes) | P06 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-160 | [pycodebr/heditor](https://github.com/pycodebr/heditor) | P07 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-169 | [Netflix/vmaf](https://github.com/Netflix/vmaf) | P08 | 未声明（BSD 系） | 未声明/需核对 | 先核许可（候选/灵感） |
| VK-175 | [VQAssessment/DOVER](https://github.com/VQAssessment/DOVER) | P08 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-177 | [AaronFeng753/Waifu2x-Extension-GUI](https://github.com/AaronFeng753/Waifu2x-Extension-GUI) | P09 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-191 | [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | P10 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-192 | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | P10 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-198 | [CPJKU/madmom](https://github.com/CPJKU/madmom) | P10 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-213 | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | P11 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-215 | [index-tts/index-tts](https://github.com/index-tts/index-tts) | P11 | 自定义（B 站模型协议，商用需核对） | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-222 | [rany2/edge-tts](https://github.com/rany2/edge-tts) | P11 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-226 | [jianchang512/clone-voice](https://github.com/jianchang512/clone-voice) | P11 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-231 | [resemble-ai/resemble-enhance](https://github.com/resemble-ai/resemble-enhance) | P11 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-234 | [netease-youdao/Confucius4-TTS](https://github.com/netease-youdao/Confucius4-TTS) | P11 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-240 | [haoheliu/AudioLDM](https://github.com/haoheliu/AudioLDM) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-242 | [declare-lab/tango](https://github.com/declare-lab/tango) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-243 | [increpare/bfxr](https://github.com/increpare/bfxr) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-248 | [pwilkin/thinksound.cpp](https://github.com/pwilkin/thinksound.cpp) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-253 | [novincode/atomcut-library](https://github.com/novincode/atomcut-library) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-254 | [moyuwanq-ai/moyutv-sound-library](https://github.com/moyuwanq-ai/moyutv-sound-library) | P12 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-261 | [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | P13 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-269 | [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | P14 | NOASSERTION | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-271 | [google/fonts](https://github.com/google/fonts) | P14 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-272 | [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | P14 | NOASSERTION | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-276 | [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) | P14 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-283 | [ToxSam/open-source-3D-assets](https://github.com/ToxSam/open-source-3D-assets) | P14 | 未声明（内容多为 CC0） | 未声明/需核对 | 先核许可（候选/灵感） |
| VK-284 | [ToxSam/os3a-gallery](https://github.com/ToxSam/os3a-gallery) | P14 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-285 | [shorepine/kenney](https://github.com/shorepine/kenney) | P14 | 未声明（Kenney 资产为 CC0） | 未声明/需核对 | 先核许可（候选/灵感） |
| VK-286 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | P15 | 自定义（fair-code，非 MIT） | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-294 | [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) | P15 | 自定义 | 自定义/非OSI | 先核许可（候选/灵感） |
| VK-295 | [LuoGen-AI/LuoGen-agent](https://github.com/LuoGen-AI/LuoGen-agent) | P15 | — | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-296 | [yuxuant2025/vision-video-in-a-weekend](https://github.com/yuxuant2025/vision-video-in-a-weekend) | P15 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-299 | [Tencent/WeVisCut](https://github.com/Tencent/WeVisCut) | P15 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-302 | [mfahsold/montage-ai](https://github.com/mfahsold/montage-ai) | P15 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-303 | [DarkPancakes/clipforge](https://github.com/DarkPancakes/clipforge) | P15 | — | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-304 | [AbdullahNaveed/ai-shorts-generator](https://github.com/AbdullahNaveed/ai-shorts-generator) | P15 | — | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-315 | [wshuyi/remotion-video-skill](https://github.com/wshuyi/remotion-video-skill) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-316 | [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | P02 | 未声明 | 未标注/未声明 | 先核许可（候选/灵感） |
| VK-320 | [dacnay816y62-hub/cinema-dna-21x9x3](https://github.com/dacnay816y62-hub/cinema-dna-21x9x3) | P03 | 未声明 | 未标注/未声明 | 先核许可（风格/分镜灵感） |

## 4. 全量归档（按 VK 编号）

| 编号 | 项目 | 分类 | ★ | 许可 | 许可桶 | 原出处 | 采用提示 | 摘要 |
|---|---|---|---:|---|---|---|---|---|
| VK-001 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | P00 | 27,432 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 主力候选 | 124 张分镜配方卡、150 个动效预览、卡点、音效设计、剪映导出 |
| VK-002 | [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | P00 | 7,104 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | three.js + Remotion 的 2D 角色 3D 世界动画短片 |
| VK-003 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | P00 | 4,130 | 自定义 | 自定义/非OSI | §3 | 先核许可（候选/灵感） | 主题 → 旁白讲解视频，纯代码逐帧 |
| VK-004 | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | P00 | 3,921 | 自定义 | 自定义/非OSI | §3 | 先核许可（候选/灵感） | 180 个 Agent 视频 skill 的分类索引，按类型分级 |
| VK-005 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | P00 | 3,631 | 自定义 | 自定义/非OSI | §3 | 先核许可（候选/灵感） | 15 个剪辑 skill、406 张动效卡、HyperFrames 模板 |
| VK-006 | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | P00 | 2,969 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | 16 种动画风格（PS2/Sims/Vox/Kurzgesagt 等） |
| VK-007 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | P00 | 2,859 | 自定义 | 自定义/非OSI | §3 | 先核许可（候选/灵感） | 旁白驱动的解说动画，逐词同步、109 张动效卡 |
| VK-008 | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | P00 | 2,524 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | 复刻 100+ 爆款频道视觉风格（Vox / Kurzgesagt / 3B1B 等），Three.js + Canvas |
| VK-009 | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | P00 | 2,273 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | 动效品味提升 skill |
| VK-010 | [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) | P00 | 2,004 | 自定义 | 自定义/非OSI | §1 | 先核许可（候选/灵感） | 拆解爆款视频，导演分镜表，自动配音效，一键出片 |
| VK-011 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | P00 | 1,850 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | Remotion 全流程（剪辑、B-roll、字幕、音效设计） |
| VK-012 | [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) | P00 | 1,200 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 按需候选 | 知识点 → 有旁白、每句有出处的短片；44 套风格；代码逐帧成片 |
| VK-013 | [feicaiclub/video-spec-builder](https://github.com/feicaiclub/video-spec-builder) | P00 | 1,103 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | 把想法逼成精确到秒的 video-spec.md，交 HyperFrames 渲染 |
| VK-014 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | P00 | 1,042 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 按需候选 | 13 个发布级动效 skill，每帧都是代码 |
| VK-015 | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | P00 | 964 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 小样验证 | HTML + Playwright + ffmpeg 纯代码动效设计，不用 AE / Remotion 授权 |
| VK-016 | [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | P00 | 862 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 小样验证 | 长视频 → 短视频，动效字幕、音频感知切点 |
| VK-017 | [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) | P00 | 647 | 自定义 | 自定义/非OSI | §1 | 先核许可（候选/灵感） | 手绘白板 MG 动画（rough.js 逐笔绘制），零生图 API 成本，本地 Chrome 秒级重渲 |
| VK-018 | [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | P00 | 491 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 小样验证 | 先给三个方案和预览，确认后逐帧渲染（Canvas/WebGL/Three/Remotion/HyperFrames） |
| VK-019 | [geekjourneyx/hyperframes-motion-director](https://github.com/geekjourneyx/hyperframes-motion-director) | P00 | 489 | AGPL-3.0 | AGPL-3.0 | §3 | 小样验证 | 中文优先的 HyperFrames 动效视频生产 skill |
| VK-020 | [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video) | P00 | 271 | 自定义 | 自定义/非OSI | §1 | 先核许可（候选/灵感） | 逆向 8 条爆款原片（1091 帧分析）；讲解设计、结构圣经、画面语法、质量门、渲染手册全套 reference |
| VK-021 | [LuZhong-Li/vibe-knowledge-video-skill](https://github.com/LuZhong-Li/vibe-knowledge-video-skill) | P00 | 75 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | 全流程 Skill（文案→分镜→HTML 动画→渲染→音效→发布），带可复现验收脚本与成片样例 |
| VK-022 | [wchhywizd/vibe-knowledge-interactive](https://github.com/wchhywizd/vibe-knowledge-interactive) | P00 | 53 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | Canvas 逐帧 + Playwright + ffmpeg；互动反常识开场模板、100 条爆款样本、25 个选题 |
| VK-023 | [mini-yifan/open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) | P00 | 49 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | Vibe Video：一句话想法→成片；MiniMax H3 + AutoDL GPU，10 个技能组成的 AI 剧组（编剧/美术/导演/配乐/配音） |
| VK-024 | [itwanger/chao-remotion](https://github.com/itwanger/chao-remotion) | P00 | 39 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | Markdown 知识稿 → 小超风格 Remotion 动效视频，本地合成提示音 |
| VK-025 | [liangdabiao/stem-explainer-video](https://github.com/liangdabiao/stem-explainer-video) | P00 | 36 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | 面向 Vibe知识大赏 与老师课件的严格科学作图 STEM 讲解视频 skill |
| VK-026 | [worlds3/vibe-knowledge](https://github.com/worlds3/vibe-knowledge) | P00 | 33 | — | 未标注/未声明 | §1 | 先核许可（候选/灵感） | 纯前端 Canvas 科普动画 + 制作流程 Skill |
| VK-027 | [Jogzh/concept-reel](https://github.com/Jogzh/concept-reel) | P00 | 31 | 自定义 | 自定义/非OSI | §1 | 先核许可（候选/灵感） | Canvas 动画 + 字幕 + 确定性渲染 + 事件音效 |
| VK-028 | [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) | P00 | 26 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | HyperFrames 卡点成片；查证→文案→卡点→音效→逐帧审片→多平台封面文案 |
| VK-029 | [syydaniel/juzu](https://github.com/syydaniel/juzu) | P00 | 25 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §3 | 专项参考 | 一人剧组：文案到 4K 成片的 B 站知识视频 skill |
| VK-030 | [YT-smart/vibe-knowledge-video](https://github.com/YT-smart/vibe-knowledge-video) | P00 | 21 | — | 未标注/未声明 | §1 | 先核许可（候选/灵感） | vibe知识大赏 skill |
| VK-031 | [imjszhang/awesome-code-video](https://github.com/imjszhang/awesome-code-video) | P00 | 19 | CC0-1.0 | CC0 | §3 | 专项参考 | 267 个 code-video 模板/食谱/风格索引（Remotion、HyperFrames、Manim、GSAP、Three.js） |
| VK-032 | [mixailab-team/handdraw-video-skill](https://github.com/mixailab-team/handdraw-video-skill) | P00 | 15 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §18 | 专项参考 | 手绘风知识视频：把中文文章交给 Agent 自动成片 |
| VK-033 | [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video) | P00 | 10 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | Claude Code skill：输入主题自动生成 Remotion 卡点动画 + 拟音的中文知识短片 |
| VK-034 | [Anlon-27/vibe-video-studio](https://github.com/Anlon-27/vibe-video-studio) | P00 | 10 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | 电影级 AI 知识视频引擎 + 抖音爆款流水线：六阶叙事剧本、Canvas 物理动力学、胶囊字幕、BGM/SFX 轨、D3D11+NVENC 导出 |
| VK-035 | [xxjj2024/Vibe-Knowledge-Awards-Video-Production](https://github.com/xxjj2024/Vibe-Knowledge-Awards-Video-Production) | P00 | 10 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | Vibe知识大赏 视频生产 skill |
| VK-036 | [GuanLi22/vibe-knowledge-video-skill](https://github.com/GuanLi22/vibe-knowledge-video-skill) | P00 | 8 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | Remotion 卡点科普，自动 BPM/downbeat 检测、代码合成拟音 |
| VK-037 | [wangshuosss34/vibe-knowledge-director](https://github.com/wangshuosss34/vibe-knowledge-director) | P00 | 7 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §1 | 专项参考 | 47 款风格，Remotion，横屏主片 + 竖屏衍生 |
| VK-038 | [AlbertPine/vibe-knowledge-video-director](https://github.com/AlbertPine/vibe-knowledge-video-director) | P00 | 5 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | Codex skill：先查证、故事优先的中文知识视频，连续动效 + 语义屏上文字 + 渲染级 QA |
| VK-039 | [steseven/vibe-make](https://github.com/steseven/vibe-make) | P00 | 5 | 自定义 | 自定义/非OSI | §1 | 先核许可（候选/灵感） | 选题到成片，配 HyperFrames |
| VK-040 | [huihui20020206-gif/vibe-motion-director](https://github.com/huihui20020206-gif/vibe-motion-director) | P00 | 1 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §18 | 专项参考 | 无旁白中文字幕知识视频：选题查证→导演构思→逐镜计划→Remotion 合成→审片返工 |
| VK-041 | [createsomethingq3k/vibe-knowledge-film](https://github.com/createsomethingq3k/vibe-knowledge-film) | P00 | 0 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §18 | 专项参考 | 无旁白代码渲染知识短片 skill |
| VK-042 | [S-Fan-ZJU/vibe-knowledge-video](https://github.com/S-Fan-ZJU/vibe-knowledge-video) | P00 | 0 | 未声明 | 未标注/未声明 | §18 | 先核许可（候选/灵感） | 中文优先的 Agent skill，覆盖科学/历史/数学知识视频 |
| VK-043 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | P01 | 108,205 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 主力候选 | 写 HTML，渲 MP4；Agent 友好；本机已装 hyperframes 技能 |
| VK-044 | [3b1b/manim](https://github.com/3b1b/manim) | P01 | 97,822 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 主力候选 | 数学讲解动画引擎（3Blue1Brown） |
| VK-045 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | P01 | 88,980 | AGPL-3.0 | AGPL-3.0 | §2 | 主力候选 | 自然语言 → 完整视频的 AI agent 生产系统；本机有知识库 |
| VK-046 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | P01 | 79,839 | 源码可用（非 OSI，>3 人公司需商业授权） | 自定义/非OSI | §2 | 先核许可（候选/灵感） | React 写视频；本机已装 remotion-* 技能 |
| VK-047 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | P01 | 44,267 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 主力候选 | Manim 社区维护版，文档更友好 |
| VK-048 | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | P01 | 21,206 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 主力候选 | 矢量讲解动画 + 实时编辑器 |
| VK-049 | [nexu-io/html-video](https://github.com/nexu-io/html-video) | P01 | 5,030 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 按需候选 | 本地 HTML→MP4，21 模板，AI soundtrack |
| VK-050 | [midrender/revideo](https://github.com/midrender/revideo) | P01 | 4,278 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2 | 按需候选 | TypeScript 生成器 + 无头渲染 API，适合批量服务端渲染 |
| VK-051 | [itsjwill/vanta](https://github.com/itsjwill/vanta) | P01 | 191 | 自定义 | 自定义/非OSI | §13 | 先核许可（候选/灵感） | 流水线：基于 Remotion 的开源 AI 视频引擎（声音克隆、数字人、动画） |
| VK-052 | [mrdoob/three.js](https://github.com/mrdoob/three.js) | P02 | 121,389 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | 3D / WebGL 场景 |
| VK-053 | [d3/d3](https://github.com/d3/d3) | P02 | 114,143 | ISC | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面：数据可视化（动态图表、比例尺、过渡） |
| VK-054 | [animate-css/animate.css](https://github.com/animate-css/animate.css) | P02 | 83,140 | 未声明 | 未标注/未声明 | §14 | 先核许可（候选/灵感） | 动效：CSS 动画预设，做即时入场/强调效果 |
| VK-055 | [juliangarnier/anime](https://github.com/juliangarnier/anime) | P02 | 75,964 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | JS 动画引擎（CSS/SVG/Canvas/WebGL） |
| VK-056 | [pixijs/pixijs](https://github.com/pixijs/pixijs) | P02 | 49,149 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面/动效：2D WebGL/WebGPU 渲染引擎，做粒子、滤镜、大图层动效 |
| VK-057 | [motiondivision/motion](https://github.com/motiondivision/motion) | P02 | 36,863 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | Framer Motion，React 动画 |
| VK-058 | [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | P02 | 34,479 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面/3D：React 写 Three.js，做 3D 知识场景与运镜 |
| VK-059 | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | P02 | 33,060 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | AE 导出的 Lottie 播放 |
| VK-060 | [greensock/GSAP](https://github.com/greensock/GSAP) | P02 | 32,385 | 自定义（多数免费，部分插件收费） | 自定义/非OSI | §5 | 先核许可（候选/灵感） | 时间线动画 |
| VK-061 | [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | P02 | 31,589 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面：Canvas 图形库，做对象变换与交互式图形 |
| VK-062 | [processing/p5.js](https://github.com/processing/p5.js) | P02 | 24,545 | LGPL-2.1 | LGPL | §14 | 主力候选 | 画面/动效：创意编程，生成艺术、粒子、程序动画 |
| VK-063 | [rough-stuff/rough](https://github.com/rough-stuff/rough) | P02 | 21,629 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | 手绘草图风格图形 |
| VK-064 | [KaTeX/KaTeX](https://github.com/KaTeX/KaTeX) | P02 | 20,614 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面/公式：更快的公式渲染，适合实时逐帧渲染 |
| VK-065 | [Popmotion/popmotion](https://github.com/Popmotion/popmotion) | P02 | 20,173 | 未声明 | 未标注/未声明 | §14 | 先核许可（候选/灵感） | 动效：轻量动画/物理缓动库 |
| VK-066 | [plotly/plotly.js](https://github.com/plotly/plotly.js) | P02 | 18,407 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面：交互图表，可导出动画帧 |
| VK-067 | [maxwellito/vivus](https://github.com/maxwellito/vivus) | P02 | 15,511 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 主力候选 | SVG 描边绘制动画 → 白板/手绘「画出来」效果（与 lazy-line-painter 互为备选） |
| VK-068 | [konvajs/konva](https://github.com/konvajs/konva) | P02 | 15,292 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面：Canvas 2D 场景图，适合做可编辑的图形动画 |
| VK-069 | [theatre-js/theatre](https://github.com/theatre-js/theatre) | P02 | 13,327 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 主力候选 | Web 动效编辑器（注意 2024 后更新放缓） |
| VK-070 | [mathjax/MathJax](https://github.com/mathjax/MathJax) | P02 | 10,959 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 主力候选 | 画面/公式：网页数学公式渲染，配 GSAP 做公式推演 |
| VK-071 | [mattdesl/canvas-sketch](https://github.com/mattdesl/canvas-sketch) | P02 | 5,346 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 按需候选 | Canvas 生成艺术框架 |
| VK-072 | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | P02 | 4,675 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 按需候选 | 动效原则 Skill：timing、easing、choreography、Disney 原则 → 动效方案评分与生成规则 |
| VK-073 | [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | P02 | 3,799 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 按需候选 | 动效：Agent skill，片头/宣传/栏目包装/动态文字（kinetic typography） |
| VK-074 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | P02 | 3,217 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 按需候选 | 动效：56 个开源 skill 教编码 Agent 做动效图形 |
| VK-075 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | P02 | 2,966 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 按需候选 | 代码动效片：coding agent 导演的电影感发布片与 motion design → 片头/开场参考 |
| VK-076 | [daybrush/scenejs](https://github.com/daybrush/scenejs) | P02 | 2,797 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 动效：JS/CSS 时间线动画库 |
| VK-077 | [Remocn/remocn](https://github.com/Remocn/remocn) | P02 | 2,209 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 按需候选 | 组件/风格：Remotion 用的动效、转场、背景、场景，复制即用，适合做系列视觉签名 |
| VK-078 | [merri-ment/lazy-line-painter](https://github.com/merri-ment/lazy-line-painter) | P02 | 1,977 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 动效：SVG 路径描边动画库，做“画出来”的白板/线稿效果 |
| VK-079 | [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | P02 | 1,750 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 按需候选 | 动效设计/审片 skill：双模式（构建有意图的动效 or 审查现有动画）→ 动效审片规则 |
| VK-080 | [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | P02 | 1,280 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 按需候选 | Rive 2D 绑定动画运行时 |
| VK-081 | [pixijs/filters](https://github.com/pixijs/filters) | P02 | 1,168 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 特效：PixiJS 显示滤镜集（发光、模糊、位移） |
| VK-082 | [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | P02 | 1,157 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 按需候选 | 动效：编码 Agent 用的动效工具箱 |
| VK-083 | [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | P02 | 981 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 小样验证 | 新一代 dotLottie 播放器（Rust/WASM） |
| VK-084 | [pixijs-userland/particle-emitter](https://github.com/pixijs-userland/particle-emitter) | P02 | 857 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 小样验证 | 动效：PixiJS 粒子系统（星野、火花、尘埃） |
| VK-085 | [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) | P02 | 736 | 未声明 | 未标注/未声明 | §19.8 | 先核许可（候选/灵感） | 复用 skills 库：creation / recreation / motion design / openers / QA → 流程模板 |
| VK-086 | [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | P02 | 624 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 小样验证 | 动效：用代码做产品发布级动效视频 |
| VK-087 | [av/remotion-bits](https://github.com/av/remotion-bits) | P02 | 529 | 未声明 | 未标注/未声明 | §12 | 先核许可（候选/灵感） | 组件：现成动画组件——图表、转场、文字揭示 |
| VK-088 | [DanteAlighieri13210914/pv-tool](https://github.com/DanteAlighieri13210914/pv-tool) | P02 | 466 | 未声明 | 未标注/未声明 | §19.8 | 先核许可（候选/灵感） | 自动 kinetic typography → 动态文字排版参考 |
| VK-089 | [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | P02 | 319 | 未声明 | 未标注/未声明 | §2·模板 | 先核许可（候选/灵感） | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） |
| VK-090 | [aykutucesai/motionforge](https://github.com/aykutucesai/motionforge) | P02 | 318 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 小样验证 | 动效：开源 AI 动效设计工具链 |
| VK-091 | [remotion-dev/template-audiogram](https://github.com/remotion-dev/template-audiogram) | P02 | 283 | 未声明 | 未标注/未声明 | §2·模板 | 先核许可（候选/灵感） | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） |
| VK-092 | [remotion-dev/template-code-hike](https://github.com/remotion-dev/template-code-hike) | P02 | 227 | 未声明 | 未标注/未声明 | §2·模板 | 先核许可（候选/灵感） | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） |
| VK-093 | [DojoCodingLabs/remotion-superpowers](https://github.com/DojoCodingLabs/remotion-superpowers) | P02 | 220 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 小样验证 | 工作流：给 Remotion 的完整视频制作工作室，支持 Claude Code/Codex/Gemini |
| VK-094 | [codrops/KineticTypePageTransition](https://github.com/codrops/KineticTypePageTransition) | P02 | 134 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 小样验证 | 动态文字转场概念 → 字体转场灵感 |
| VK-095 | [remotion-dev/template-three](https://github.com/remotion-dev/template-three) | P02 | 130 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2·模板 | 小样验证 | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） |
| VK-096 | [ali-abassi/remotion-templates](https://github.com/ali-abassi/remotion-templates) | P02 | 72 | 未声明 | 未标注/未声明 | §2·模板 | 先核许可（候选/灵感） | ali-abassi/remotion-templates — 72★，100 个模板族 / 1000 个模板，附 Agent 配方 |
| VK-097 | [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | P02 | 57 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 专项参考 | 动效：卡点动态字体 skill，文字随拍点入场 |
| VK-098 | [svgdotjs/svg.pathmorphing.js](https://github.com/svgdotjs/svg.pathmorphing.js) | P02 | 57 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 专项参考 | 动效：SVG 路径形变，做形态渐变/概念变形 |
| VK-099 | [degueba/onda](https://github.com/degueba/onda) | P02 | 34 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2·模板 | 专项参考 | degueba/onda — 34★，MIT，可复制粘贴的 Remotion 动效组件 |
| VK-100 | [VisualxIntelligence/motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) | P02 | 34 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 专项参考 | 动效：AI 辅助动效设计的 skill 与工具（发布片、开场等） |
| VK-101 | [RenderComp/free-remotion-templates](https://github.com/RenderComp/free-remotion-templates) | P02 | 29 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §2·模板 | 专项参考 | RenderComp/free-remotion-templates — 29★，50 个 MIT 模板 |
| VK-102 | [remotion-dev/template-music-visualization](https://github.com/remotion-dev/template-music-visualization) | P02 | 28 | 未声明 | 未标注/未声明 | §2·模板 | 先核许可（候选/灵感） | 官方模板：template-tiktok（逐词字幕）、template-music-visualization（音乐可视化）、template-audiogram、template-code-hike（代码动画）、template-three（3D） |
| VK-103 | [shreefentsar/remotion-video-toolkit](https://github.com/shreefentsar/remotion-video-toolkit) | P02 | 25 | 未声明 | 未标注/未声明 | §12 | 先核许可（候选/灵感） | 工作流/组件：本机 remotion-video-toolkit 技能的上游仓库 |
| VK-104 | [POUND0423/claude-animated-text](https://github.com/POUND0423/claude-animated-text) | P02 | 17 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 专项参考 | 动效/中文字幕：64 种中文文字动态展示页，附 AI 指令与 MP4 输出脚本 |
| VK-105 | [beast-ofcourse/awesome-motion-graphics](https://github.com/beast-ofcourse/awesome-motion-graphics) | P02 | 15 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §5 | 专项参考 | 免费动效资源索引（字体、效果、着色器、粒子、转场） |
| VK-106 | [vargHQ/code2video-templates](https://github.com/vargHQ/code2video-templates) | P02 | 8 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §12 | 专项参考 | 组件：给 AI Agent 的 code2video 模板 |
| VK-107 | [3b1b/videos](https://github.com/3b1b/videos) | P03 | 11,621 | 未声明 | 未标注/未声明 | §19.1 | 先核许可（候选/灵感） | 数学/物理解说风：3Blue1Brown 官方 Manim 场景源码 → 公式、动画节奏与分镜风格参考 |
| VK-108 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | P03 | 4,953 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 按需候选 | 风格/动效：15 种 motion design 风格，每种由 Opus 5.5 用一个 prompt 写成代码成片；可看片、抄 prompt、读源码 → 直接做改写方案/风格选项的参考池 |
| VK-109 | [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) | P03 | 2,077 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 按需候选 | 风格复刻：AI video style cloning（2D 动画）——给参考视频/YouTube 链接，Claude Code/Codex 重建其节奏与风格 → 「参考片风格拆解」能力 |
| VK-110 | [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) | P03 | 1,754 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 按需候选 | 口播讲解风：topic → narrated explainer video 的 Agent skill → 有口播路线参考 |
| VK-111 | [vincentsch/explainroo](https://github.com/vincentsch/explainroo) | P03 | 1,683 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 按需候选 | 讲解视频流水线：本地 Kokoro 声音 + Whisper 词级时间 + Canvas 渲染；topic → explainer/product demo → 带字幕同步的风格方案 |
| VK-112 | [petergyang/video-explainer](https://github.com/petergyang/video-explainer) | P03 | 886 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 小样验证 | 多风格解释片：topic/doc/codebase/URL → 1 分钟 explainer，Motion / Illustrated / 3D 三种风格 → 风格切换与选型对照 |
| VK-113 | [guanmo-ai/awesome-ai-motion](https://github.com/guanmo-ai/awesome-ai-motion) | P03 | 761 | 未声明 | 未标注/未声明 | §19.8 | 先核许可（候选/灵感） | 动效灵感索引：动效/创意视频/交互艺术案例 + 源码 + prompts + making-of → 方案参考 |
| VK-114 | [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | P03 | 649 | 未声明 | 未标注/未声明 | §19.1 | 先核许可（候选/灵感） | 风格 Skill：Claude Code 视频制作 skills，一种风格一个 skill（含手绘动画），每帧与音符代码生成 → 多风格方案候选 |
| VK-115 | [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) | P03 | 475 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.1 | 小样验证 | Vox 风讲解：一个 topic prompt → Vox-style explainer（脚本、关键帧、动画、配音、音乐）→ Vox 风改写方案参考 |
| VK-116 | [HiAPIAI/awesome-opus-5-5-video-styles](https://github.com/HiAPIAI/awesome-opus-5-5-video-styles) | P03 | 88 | CC-BY-4.0 | CC-BY | §19.1 | 专项参考 | 风格词库：425 条视频提示词按 12 种视觉风格归档，带可复制风格配方 → 风格候选池、匹配理由词表 |
| VK-117 | [vawe-hq/awesome-motion-design](https://github.com/vawe-hq/awesome-motion-design) | P03 | 0 | CC0-1.0 | CC0 | §12 | 专项参考 | 动效/风格：动效设计资源索引（灵感、缓动与时间、视频资源） |
| VK-118 | [ZeroLu/awesome-seedance](https://github.com/ZeroLu/awesome-seedance) | P04 | 2,923 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §4 | 按需候选 | Seedance 2.0 高保真提示词合集（电影级过渡、角色一致性、动作序列） |
| VK-119 | [YouMind-OpenLab/awesome-seedance-2-prompts](https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts) | P04 | 2,297 | 自定义 | 自定义/非OSI | §11 | 先核许可（候选/灵感） | 提示词：2000+ 条 Seedance 2.0 生成提示词（电影感/动漫/UGC 等），找风格参考句式 |
| VK-120 | [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude) | P04 | 533 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §4 | 小样验证 | 10 个 Claude skill 生成 Seedance 2.0 提示词 |
| VK-121 | [Anil-matcha/awesome-seedance-2.5-api-prompts](https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts) | P04 | 340 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 提示词：Seedance 2.5 提示词与 API 用法（注意版本兼容） |
| VK-122 | [geekjourneyx/awesome-ai-video-prompts](https://github.com/geekjourneyx/awesome-ai-video-prompts) | P04 | 94 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §4 | 专项参考 | Veo / Sora / Runway / Pika / Kling 官方指南与提示词模板 |
| VK-123 | [ZeroLu/seedance2.0-how-to](https://github.com/ZeroLu/seedance2.0-how-to) | P04 | 61 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 工作流：Seedance 2.0 在即梦等平台的接入/使用教程 |
| VK-124 | [cliprise/awesome-image-to-video-prompts](https://github.com/cliprise/awesome-image-to-video-prompts) | P04 | 9 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 提示词/运镜：图生视频提示词与工作流示例 |
| VK-125 | [ofoxai/awesome-ai-video-prompts](https://github.com/ofoxai/awesome-ai-video-prompts) | P04 | 7 | CC0-1.0 | CC0 | §4 | 专项参考 | 276 个已验证案例（Seedance 2.5、Hailuo 3、Wan 3.0），含参数与可播放输出 |
| VK-126 | [cliprise/awesome-seedance-2-prompts](https://github.com/cliprise/awesome-seedance-2-prompts) | P04 | 4 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 提示词：Seedance 2.0 提示词、多模态工作流、图生视频示例 |
| VK-127 | [pmndrs/drei](https://github.com/pmndrs/drei) | P05 | 10,291 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.9 | 主力候选 | react-three-fiber 辅助组件（相机、环境、后期等）→ Three.js 3D 场景与相机动画实现参考 |
| VK-128 | [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | P05 | 2,465 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.9 | 按需候选 | three.js 相机控制：类似 OrbitControls 但支持平滑过渡与更多运镜参数 → 代码虚拟摄影机主力参考 |
| VK-129 | [sirioberati/ai-filmmaking-camera-control-seedance-2-5](https://github.com/sirioberati/ai-filmmaking-camera-control-seedance-2-5) | P05 | 765 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §11 | 小样验证 | 运镜：用 Seedance 2.5 + Three.js 做镜头控制，从参考片反推相机运动，可迁移到代码虚拟摄影机 |
| VK-130 | [fujc683/seedance-2-5-flash-camera-movements](https://github.com/fujc683/seedance-2-5-flash-camera-movements) | P05 | 434 | 未声明 | 未标注/未声明 | §19.9 | 先核许可（候选/灵感） | 12 种 AI 视频运镜短语：text-to-video 可复制运镜提示词 → 运镜词库/候选池 |
| VK-131 | [liyue-aigc/xianxia-cinematic-video-director](https://github.com/liyue-aigc/xianxia-cinematic-video-director) | P05 | 286 | 未声明 | 未标注/未声明 | §19.9 | 先核许可（候选/灵感） | 仙侠电影分镜+运镜+连续性 Codex Skill → 古风/叙事运镜结构参考 |
| VK-132 | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | P05 | 246 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §11 | 小样验证 | 运镜：电影摄影提示词速查 + Agent Skill，镜头角度、运镜词、光线配方 |
| VK-133 | [gulucaptain/CameraNoise](https://github.com/gulucaptain/CameraNoise) | P05 | 221 | 未声明 | 未标注/未声明 | §19.9 | 先核许可（候选/灵感） | AI 视频相机运动忠实控制（ICML'26 研究）→ 生成视频运镜一致性参考 |
| VK-134 | [Carmenw1203/DanceCamera3D-Official](https://github.com/Carmenw1203/DanceCamera3D-Official) | P05 | 119 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.9 | 小样验证 | 音乐+舞蹈驱动 3D 相机轨迹（CVPR 2024）→ 按音乐节奏/动作排运镜轨迹的研究参考 |
| VK-135 | [nikolasfaria/video-sharingan](https://github.com/nikolasfaria/video-sharingan) | P05 | 37 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §11 | 专项参考 | 运镜：从参考视频反推相机运动（「复制任意运镜」），可迁移到代码虚拟摄影机 |
| VK-136 | [yinxiaowai/awesome-ai-video-camera-movement-prompts](https://github.com/yinxiaowai/awesome-ai-video-camera-movement-prompts) | P05 | 4 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 运镜：镜头运动提示词图库，带可播放示例 |
| VK-137 | [patipanpealt/alt-cinematography-reference](https://github.com/patipanpealt/alt-cinematography-reference) | P05 | 3 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 运镜/镜头语言：单页参考——景别、机位角度、运动、光线术语 |
| VK-138 | [haimian01/ai-video-director](https://github.com/haimian01/ai-video-director) | P05 | 1 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 分镜/运镜：AI 视频导演与提示词工程 skill，含 storyboard 与运镜 |
| VK-139 | [quanluo/awesome-gemini-omni-prompts](https://github.com/quanluo/awesome-gemini-omni-prompts) | P05 | 1 | 未声明 | 未标注/未声明 | §11 | 先核许可（候选/灵感） | 运镜：Gemini Omni 视频提示词，含运镜控制公式与关键帧导演 |
| VK-140 | [gl-transitions/gl-transitions](https://github.com/gl-transitions/gl-transitions) | P06 | 2,293 | 未声明（各 shader 见仓库） | 未声明/需核对 | §19.10 | 先核许可（候选/灵感） | 开源 GLSL 转场集合：WebGL/视频转场的标准库 → 新 shader 转场来源（可与本机 14 shader 互补） |
| VK-141 | [0beqz/realism-effects](https://github.com/0beqz/realism-effects) | P06 | 1,765 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §13 | 按需候选 | 画面/3D：three.js 的 SSGI、运动模糊、TAA 后处理 |
| VK-142 | [f0e/blur](https://github.com/f0e/blur) | P06 | 1,001 | GPL-3.0 | GPL 系列 | §13 | 按需候选 | 后期/动效：给视频加运动模糊，让代码动画更有速度感 |
| VK-143 | [transitive-bullshit/ffmpeg-concat](https://github.com/transitive-bullshit/ffmpeg-concat) | P06 | 996 | 未声明 | 未标注/未声明 | §19.10 | 先核许可（候选/灵感） | ffmpeg + OpenGL 转场串接视频 → 代码片成片后加转场 |
| VK-144 | [gre/diaporama](https://github.com/gre/diaporama) | P06 | 781 | ISC | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §13 | 小样验证 | 转场：图片/视频内容幻灯片引擎，高质量过渡效果 |
| VK-145 | [gre/gl-transition-libs](https://github.com/gre/gl-transition-libs) | P06 | 776 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 小样验证 | 运行 GL Transitions 的库+源码 → 接入渲染管线 |
| VK-146 | [transitive-bullshit/ffmpeg-gl-transition](https://github.com/transitive-bullshit/ffmpeg-gl-transition) | P06 | 720 | 未声明 | 未标注/未声明 | §13 | 先核许可（候选/灵感） | 转场：FFmpeg + GLSL 在视频流间做 GPU 转场，适合代码片成片后加转场 |
| VK-147 | [akella/webGLImageTransitions](https://github.com/akella/webGLImageTransitions) | P06 | 499 | 未声明 | 未标注/未声明 | §19.10 | 先核许可（候选/灵感） | WebGL 图像转场集合 → 图片/贴图序列转场 |
| VK-148 | [alexiscn/MTTransitions](https://github.com/alexiscn/MTTransitions) | P06 | 258 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 小样验证 | iOS 端 GL Transitions 移植 → 移动端/原理参考 |
| VK-149 | [dmitrykurash/vhs-productions](https://github.com/dmitrykurash/vhs-productions) | P06 | 168 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §13 | 小样验证 | 风格/特效：69 种浏览器端复古 VHS/CRT/视频合成滤镜 |
| VK-150 | [scriptituk/xfade-easing](https://github.com/scriptituk/xfade-easing) | P06 | 128 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 小样验证 | FFmpeg xfade 缓动扩展：自定义表达式、CSS easing、GLSL 转场移植 → 成片转场缓动细化 |
| VK-151 | [yaojie-shen/AutoTransition](https://github.com/yaojie-shen/AutoTransition) | P06 | 70 | 未声明 | 未标注/未声明 | §19.10 | 先核许可（候选/灵感） | ECCV 2022 自动推荐视频转场 → 按内容选转场的模型参考 |
| VK-152 | [alnitak/shader_presets](https://github.com/alnitak/shader_presets) | P06 | 31 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 专项参考 | 现成 shader 预设：gl-transitions 转场 + ShaderToy 特效 → 转场/滤镜扩展 |
| VK-153 | [jdnichollsc/seam](https://github.com/jdnichollsc/seam) | P06 | 29 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 专项参考 | 首尾帧 → AI 视频转场（烟雾、水波、甩镜等），Web 端渲染 → 可选 AI 转场（需模型/接口） |
| VK-154 | [seanghay/studio](https://github.com/seanghay/studio) | P06 | 26 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.10 | 专项参考 | 带 GL 转场的视频编辑器 studio → 编辑器/转场实现参考 |
| VK-155 | [Rhitottam/transition-studio](https://github.com/Rhitottam/transition-studio) | P06 | 2 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §13 | 专项参考 | 转场：WebGL shader + Web Worker 视频转场效果 |
| VK-156 | [zalramadhan/clipframes](https://github.com/zalramadhan/clipframes) | P06 | 0 | 未声明 | 未标注/未声明 | §13 | 先核许可（候选/灵感） | 转场：React 里可逐帧 scrub 的 25 种 WebGL 视频转场 |
| VK-157 | [jwagner/smartcrop.js](https://github.com/jwagner/smartcrop.js) | P07 | 12,963 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 主力候选 | 内容感知裁剪：图片 smart crop → 封面、配图按成片画幅（16:9 / 9:16 / 1:1）智能裁切 |
| VK-158 | [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) | P07 | 902 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 小样验证 | 9:16 生成+风格：文本 → 160+ 风格竖屏视频；每场 HTML/SVG/WebGL 代码、渲 9:16 MP4（配乐 + 英文/越南语配音）→ 竖屏画幅与风格候选 |
| VK-159 | [chenwr727/ShortDeck](https://github.com/chenwr727/ShortDeck) | P07 | 260 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 小样验证 | 1080×1920 竖屏口播：文章 URL → 1080×1920 竖屏口播视频（AI 写稿、Edge TTS、自动素材、剧本/素材/版式两处确认）→ 竖屏整链参考 |
| VK-160 | [pycodebr/heditor](https://github.com/pycodebr/heditor) | P07 | 126 | 未声明 | 未标注/未声明 | §19.2 | 先核许可（候选/灵感） | 竖屏代码剪辑 skill：创作者向 vertical video editing skill（named styles、HyperFrames）→ 竖屏动效/剪辑方案 |
| VK-161 | [GrepCut/OpenClipper](https://github.com/GrepCut/OpenClipper) | P07 | 81 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 专项参考 | 长转短 + auto-reframe：本地 Opus Clip 替代，长视频/播客→Shorts/Reels/TikToks（高光、自动重构图）→ 画幅重构流水线 |
| VK-162 | [KazKozDev/auto-vertical-reframe](https://github.com/KazKozDev/auto-vertical-reframe) | P07 | 31 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 专项参考 | 自动竖屏重构 CLI：YOLO 主体跟踪、9:16 保主体在框 → 横改竖工具参考 |
| VK-163 | [bmezaris/RetargetVid](https://github.com/bmezaris/RetargetVid) | P07 | 30 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.2 | 专项参考 | 视频画幅重定向：快速 smart-cropping 方法与数据集 → 16:9→9:16 时保护主体的裁切/重排算法参考 |
| VK-164 | [opencv/opencv](https://github.com/opencv/opencv) | P08 | 92,064 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 主力候选 | 后期：帧检测/画面分析，做自动化 QA（黑帧、模糊帧、跳帧） |
| VK-165 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | P08 | 69,741 | 未声明（LGPL/GPL 混合） | LGPL | §19.3 | 主力候选 | 画幅/画质/帧率总控：缩放、裁剪、fps、x264/x265 编码、CRF/码率、色彩空间 → 最终封装的底座（本机已装 ffmpeg 9.0.2） |
| VK-166 | [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | P08 | 25,426 | 未声明（GPL 系列） | GPL 系列 | §19.3 | 主力候选 | 转码质量参考：开源转码器，4K/编码预设/滤镜 → 画质与体积平衡的参数参考 |
| VK-167 | [bloc97/Anime4K](https://github.com/bloc97/Anime4K) | P08 | 21,786 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 主力候选 | 实时超分：面向动漫/插画风视频的高质量实时放大（GLSL shader）→ 2D 动画风成片画质提升 |
| VK-168 | [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds) | P08 | 12,183 | MIT（构建脚本） | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 主力候选 | 各平台 FFmpeg 最新构建：含 libx264/x265 等编码器 → 本机/服务器安装与升级来源 |
| VK-169 | [Netflix/vmaf](https://github.com/Netflix/vmaf) | P08 | 5,691 | 未声明（BSD 系） | 未声明/需核对 | §19.3 | 先核许可（候选/灵感） | 感知画质评测：VMAF 客观分数 → 画质 QA、编码参数对比（不只看码率） |
| VK-170 | [Djdefrag/QualityScaler](https://github.com/Djdefrag/QualityScaler) | P08 | 3,269 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 按需候选 | AI 放大应用：图像/视频超分（Real-ESRGAN）→ 素材放大参考 |
| VK-171 | [staxrip/staxrip](https://github.com/staxrip/staxrip) | P08 | 3,061 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 按需候选 | 批量编码 GUI：Windows 视频编码（x264/x265/SVT-AV1 等）→ 参数参考与批量转码 |
| VK-172 | [numz/ComfyUI-SeedVR2_VideoUpscaler](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) | P08 | 3,035 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 按需候选 | SeedVR2 官方 ComfyUI 节点：视频超分修复 → ComfyUI 画质增强工作流 |
| VK-173 | [TNTwise/REAL-Video-Enhancer](https://github.com/TNTwise/REAL-Video-Enhancer) | P08 | 2,517 | AGPL-3.0 | AGPL-3.0 | §19.3 | 按需候选 | 本地画质修复：插帧、超分、解压、降噪一体 → 低清素材增强 |
| VK-174 | [alexheretic/ab-av1](https://github.com/alexheretic/ab-av1) | P08 | 1,073 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.3 | 按需候选 | AV1 自动寻优：ffmpeg + SVT-AV1 + VMAF 自动选画质/体积折中点 → 高画质小体积成片 |
| VK-175 | [VQAssessment/DOVER](https://github.com/VQAssessment/DOVER) | P08 | 543 | 未声明 | 未标注/未声明 | §19.3 | 先核许可（候选/灵感） | UGC 画质评估：ICCV 2023 美学+技术质量评估 → 画质 QA 参考 |
| VK-176 | [k4yt3x/video2x](https://github.com/k4yt3x/video2x) | P09 | 23,150 | AGPL-3.0 | AGPL-3.0 | §19.4 | 主力候选 | 超分+插帧框架：ML 视频超分与帧插值 → 30fps→60fps / 放大到 4K |
| VK-177 | [AaronFeng753/Waifu2x-Extension-GUI](https://github.com/AaronFeng753/Waifu2x-Extension-GUI) | P09 | 17,374 | 未声明 | 未标注/未声明 | §19.4 | 先核许可（候选/灵感） | 超分+插帧 GUI：Waifu2x/Real-ESRGAN/Real-CUGAN 等集成、视频/GIF 插帧 → 一体化工具 |
| VK-178 | [baowenbo/DAIN](https://github.com/baowenbo/DAIN) | P09 | 8,305 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | DAIN 深度感知插帧（CVPR 2019 老牌）→ 对比/学术参考 |
| VK-179 | [hzwer/ECCV2022-RIFE](https://github.com/hzwer/ECCV2022-RIFE) | P09 | 5,781 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | RIFE 帧插值：实时中间流估计（ECCV 2022）→ 30→60fps 主力方案 |
| VK-180 | [google-research/frame-interpolation](https://github.com/google-research/frame-interpolation) | P09 | 3,156 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | FILM：大运动场景帧插值 → 复杂运动镜头的 60fps 参考 |
| VK-181 | [nihui/rife-ncnn-vulkan](https://github.com/nihui/rife-ncnn-vulkan) | P09 | 1,159 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | RIFE ncnn Vulkan 实现：轻量本地推理 → 无 CUDA 环境插帧 |
| VK-182 | [Fannovel16/ComfyUI-Frame-Interpolation](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) | P09 | 1,106 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | ComfyUI 插帧节点集 → 工作流接入 |
| VK-183 | [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | P09 | 1,077 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.4 | 按需候选 | 实用版 RIFE：更实用的插帧训练/推理 → 成片插帧备选 |
| VK-184 | [deezer/spleeter](https://github.com/deezer/spleeter) | P10 | 28,570 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 主力候选 | 音频处理：分轨（人声/鼓/贝斯等），做音轨分析或再混音 |
| VK-185 | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | P10 | 24,036 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 主力候选 | MusicGen / AudioGen 等基础模型 |
| VK-186 | [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | P10 | 16,107 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 主力候选 | 本地音乐生成，<4GB 显存，A100 上 2 秒一首歌，可 LoRA 个性化 |
| VK-187 | [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | P10 | 14,052 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 主力候选 | YuE2 歌曲生成，带旋律和和弦规划、翻唱与编辑 |
| VK-188 | [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | P10 | 10,452 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 主力候选 | 音频处理：人声/伴奏分离，做闪避混音或提取纯伴奏 |
| VK-189 | [librosa/librosa](https://github.com/librosa/librosa) | P10 | 10,155 | ISC | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 主力候选 | 卡点/音频分析：BPM、拍点、onset、节拍网格提取（做 beatgrid.json 的首选） |
| VK-190 | [spotify/pedalboard](https://github.com/spotify/pedalboard) | P10 | 6,569 | GPL-3.0 | GPL 系列 | §19.5 | 按需候选 | Python 音频效果：EQ、压缩、限制器、降噪等插件链 → 配乐/混音母带处理与闪避 |
| VK-191 | [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | P10 | 5,360 | 未声明 | 未标注/未声明 | §19.5 | 先核许可（候选/灵感） | ACE-Step 1.5 专业 UI：本地音乐生成工作台（底层 ACE-Step 1.5 见旧清单六节）→ 批量生成/替换配乐 |
| VK-192 | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | P10 | 4,875 | 未声明 | 未标注/未声明 | §19.5 | 先核许可（候选/灵感） | 纯 C++/ggml 音频推理：支持 TTS、STT、VAD、语音转换、音乐生成 → 本地一体化音频后端候选 |
| VK-193 | [riffusion/riffusion-hobby](https://github.com/riffusion/riffusion-hobby) | P10 | 3,909 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.5 | 按需候选 | 实时音乐生成：Stable Diffusion for audio → 短循环/氛围 BGM 实验 |
| VK-194 | [aubio/aubio](https://github.com/aubio/aubio) | P10 | 3,803 | GPL-3.0 | GPL 系列 | §15 | 按需候选 | 卡点：实时节拍与音高检测 |
| VK-195 | [gcui-art/suno-api](https://github.com/gcui-art/suno-api) | P10 | 3,334 | LGPL-3.0 | LGPL | §19.5 | 按需候选 | Suno API 封装：用 API 调 Suno 音乐生成并接到 agent → 仅作可选外部路径（需额度、核对合规） |
| VK-196 | [lucidrains/musiclm-pytorch](https://github.com/lucidrains/musiclm-pytorch) | P10 | 3,291 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.5 | 按需候选 | MusicLM PyTorch 实现（研究）→ 文本→音乐生成参考 |
| VK-197 | [bbc/audiowaveform](https://github.com/bbc/audiowaveform) | P10 | 2,181 | GPL-3.0 | GPL 系列 | §19.5 | 按需候选 | 波形数据与图像：音频波形 JSON/PNG → 配乐波形可视化、卡点对齐核对 |
| VK-198 | [CPJKU/madmom](https://github.com/CPJKU/madmom) | P10 | 1,752 | 未声明 | 未标注/未声明 | §15 | 先核许可（候选/灵感） | 卡点：音乐信号处理，节拍/downbeat 检测更专业 |
| VK-199 | [Stability-AI/stable-audio-3](https://github.com/Stability-AI/stable-audio-3) | P10 | 941 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 小样验证 | Stable Audio 3，含 Small-SFX（CPU 可跑音效模型） |
| VK-200 | [CPJKU/beat_this](https://github.com/CPJKU/beat_this) | P10 | 526 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.5 | 小样验证 | 节拍/重拍跟踪：精准 beat tracker → 生成 beatgrid.json 的高精度替代/补充 |
| VK-201 | [adamstark/BTrack](https://github.com/adamstark/BTrack) | P10 | 432 | GPL-3.0 | GPL 系列 | §19.5 | 小样验证 | 实时节拍跟踪（C++）→ 本地节拍分析 |
| VK-202 | [inikolax/remiqora](https://github.com/inikolax/remiqora) | P10 | 395 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 小样验证 | 音乐：本地 AI 音乐工作室，封装 ACE-Step 1.5 / YuE2，文字生成配乐 |
| VK-203 | [SoundSafari/CC0-1.0-Music](https://github.com/SoundSafari/CC0-1.0-Music) | P10 | 88 | CC0-1.0 | CC0 | §6 | 专项参考 | 约 7,000 首 CC0 音乐（约 40GB） |
| VK-204 | [WildHoneyPie/BEAST](https://github.com/WildHoneyPie/BEAST) | P10 | 49 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.5 | 专项参考 | 联合 beat/downbeat 跟踪（ICASSP 2024）→ 小节重拍检测 |
| VK-205 | [uncle-sheepsky/duru-ai-cc0-bgm](https://github.com/uncle-sheepsky/duru-ai-cc0-bgm) | P10 | 0 | CC0-1.0 | CC0 | §6 | 专项参考 | 纯代码合成 BGM，无版权风险 |
| VK-206 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | P11 | 129,480 | AGPL-3.0 | AGPL-3.0 | §19.6 | 主力候选 | 全本地 ElevenLabs 替代：声音克隆、音色设计、视频配音、转写 → 全本地配音工作室（AGPL，注意分发） |
| VK-207 | [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | P11 | 64,646 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 音色：1 分钟数据 few-shot 声音克隆；适合做专属播客音色 |
| VK-208 | [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) | P11 | 57,851 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 旁白/音色：前沿长语音与多说话人语音 AI |
| VK-209 | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | P11 | 46,342 | MPL-2.0 | MPL-2.0 | §19.6 | 主力候选 | TTS 工具箱：多模型、多语种、XTTS 类声音克隆 → 备用音色/研究 |
| VK-210 | [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | P11 | 40,066 | AGPL-3.0 | AGPL-3.0 | §16 | 主力候选 | 旁白：对话感强的 TTS，适合口语化知识旁白（注意 AGPL） |
| VK-211 | [RVC-Project/Retrieval-based-Voice-Conversion-WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | P11 | 39,668 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 音色：≤10 分钟语料训练变声模型，把已合成旁白换成本人音色 |
| VK-212 | [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | P11 | 38,452 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | 即时声音克隆（MIT / MyShell）→ 音色克隆候选 |
| VK-213 | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | P11 | 34,192 | 自定义 | 自定义/非OSI | §7 | 先核许可（候选/灵感） | SOTA 开源 TTS |
| VK-214 | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | P11 | 28,906 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | Chatterbox：开源 TTS 强候选 → 多语配音候选（先实测中文效果） |
| VK-215 | [index-tts/index-tts](https://github.com/index-tts/index-tts) | P11 | 25,580 | 自定义（B 站模型协议，商用需核对） | 自定义/非OSI | §7 | 先核许可（候选/灵感） | 工业级零样本 TTS（本机已有 Frank-V1 音色链路） |
| VK-216 | [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | P11 | 24,767 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 多语言声音克隆 + 情感控制 |
| VK-217 | [DrewThomasson/ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) | P11 | 20,849 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | 长文转语音流水线：e-book → 有声书，50+ TTS 引擎、声音克隆、多语 → 长旁白/批量生成参考 |
| VK-218 | [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | P11 | 18,526 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | 高质量声音克隆 TTS：600+ 语言 → 多语配音、跨语种 |
| VK-219 | [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | P11 | 15,768 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 流匹配 TTS，声音克隆 |
| VK-220 | [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | P11 | 15,178 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | Qwen3-TTS：稳定、表现力强、流式语音合成 → 中文配音强候选 |
| VK-221 | [abus-aikorea/voice-pro](https://github.com/abus-aikorea/voice-pro) | P11 | 13,558 | GPL-3.0 | GPL 系列 | §19.6 | 主力候选 | 配音 WebUI：Edge-TTS、Kokoro、零样本克隆（E2/F5-TTS/CosyVoice）等集成 → 一把梭试音/克隆 |
| VK-222 | [rany2/edge-tts](https://github.com/rany2/edge-tts) | P11 | 12,853 | 未声明 | 未标注/未声明 | §19.6 | 先核许可（候选/灵感） | Edge 在线神经语音：Python 库/CLI，免 API Key，多语 + SRT → 快速占位/多语旁白（在线服务，核对条款） |
| VK-223 | [rhasspy/piper](https://github.com/rhasspy/piper) | P11 | 11,349 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | Piper：快速本地神经 TTS → 低资源本地配音 |
| VK-224 | [SparkAudio/Spark-TTS](https://github.com/SparkAudio/Spark-TTS) | P11 | 10,968 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 主力候选 | Spark-TTS：LLM 驱动 TTS → 备用音色 |
| VK-225 | [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | P11 | 10,843 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 82M 参数轻量 TTS，快且可本地部署 |
| VK-226 | [jianchang512/clone-voice](https://github.com/jianchang512/clone-voice) | P11 | 8,954 | 未声明 | 未标注/未声明 | §16 | 先核许可（候选/灵感） | 音色：带 Web 界面的声音克隆工具 |
| VK-227 | [myshell-ai/MeloTTS](https://github.com/myshell-ai/MeloTTS) | P11 | 7,747 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 按需候选 | MeloTTS：多语高质量 TTS（英/中/日/韩等）→ 轻量备选 |
| VK-228 | [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | P11 | 5,238 | MIT/Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 按需候选 | 旁白后处理：实时语音降噪增强 |
| VK-229 | [WhisperSpeech/WhisperSpeech](https://github.com/WhisperSpeech/WhisperSpeech) | P11 | 4,661 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 按需候选 | 旁白：以 Whisper 反演构建的开源 TTS |
| VK-230 | [rsxdalv/TTS-WebUI](https://github.com/rsxdalv/TTS-WebUI) | P11 | 3,332 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 按需候选 | 多 TTS 聚合 WebUI：ACE-Step、OmniVoice、Piper、GPT-SoVITS、CosyVoice、XTTSv2、Kokoro 等 → 多引擎同台对比 |
| VK-231 | [resemble-ai/resemble-enhance](https://github.com/resemble-ai/resemble-enhance) | P11 | 2,531 | 未声明 | 未标注/未声明 | §15 | 先核许可（候选/灵感） | 旁白后处理：语音增强/降噪，提升真人或克隆旁白清晰度 |
| VK-232 | [OpenMOSS/MOSS-TTSD](https://github.com/OpenMOSS/MOSS-TTSD) | P11 | 1,436 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 按需候选 | 多说话人长对话 TTS：长文本、多角色、零样本克隆 → 双人/对话型旁白 |
| VK-233 | [zai-org/GLM-TTS](https://github.com/zai-org/GLM-TTS) | P11 | 1,075 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.6 | 按需候选 | GLM-TTS：可控、情感表现力强的零样本 TTS → 带情绪旁白 |
| VK-234 | [netease-youdao/Confucius4-TTS](https://github.com/netease-youdao/Confucius4-TTS) | P11 | 875 | 未声明 | 未标注/未声明 | §19.6 | 先核许可（候选/灵感） | Confucius4-TTS：多语种、跨语种零样本 TTS → 中英混合旁白 |
| VK-235 | [Tonejs/Tone.js](https://github.com/Tonejs/Tone.js) | P12 | 15,065 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 主力候选 | 浏览器内 Web Audio 合成器，代码合成卡点音效（Vibe 片标志做法） |
| VK-236 | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | P12 | 7,382 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.7 | 按需候选 | 代码拟音（新）：给编码 agent 的音效工具——自然语言描述→代码生成音效，仅 CPU、无音频模型 → 与代码合成拟音天然契合 |
| VK-237 | [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | P12 | 4,464 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.7 | 按需候选 | 语音/音效模型家族：长语音、对话、音色设计、音效、实时流式 TTS → 音效+配音一体化参考 |
| VK-238 | [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | P12 | 3,937 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.7 | 按需候选 | 条件音频生成工具箱（含音效/音乐）→ 训练/推理参考（配合 Stable Audio 3 Small-SFX） |
| VK-239 | [tidalcycles/strudel](https://github.com/tidalcycles/strudel) | P12 | 3,051 | AGPL-3.0 | AGPL-3.0 | §19.7 | 按需候选 | 算法音乐/节奏 live coding（Web，已迁 Codeberg）→ 节奏型/程序化音效灵感（注意迁移） |
| VK-240 | [haoheliu/AudioLDM](https://github.com/haoheliu/AudioLDM) | P12 | 2,925 | 未声明 | 未标注/未声明 | §19.7 | 先核许可（候选/灵感） | 文本→语音/音效/音乐（AudioLDM）→ 通用音效生成 |
| VK-241 | [hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio) | P12 | 2,323 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §6 | 按需候选 | 视频/文本 → 同步音效（CVPR 2025） |
| VK-242 | [declare-lab/tango](https://github.com/declare-lab/tango) | P12 | 1,243 | 未声明 | 未标注/未声明 | §19.7 | 先核许可（候选/灵感） | Tango 文本→音频扩散模型 → 音效/BGM 生成参考 |
| VK-243 | [increpare/bfxr](https://github.com/increpare/bfxr) | P12 | 1,038 | 未声明 | 未标注/未声明 | §19.7 | 先核许可（候选/灵感） | 复古 8-bit 程序化音效生成器（基于 Sfxr）→ 游戏感/8bit 风格片拟音参考 |
| VK-244 | [romainsimon/uisfx](https://github.com/romainsimon/uisfx) | P12 | 994 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.7 | 小样验证 | UI 音效集合：hover/click/notification 等 — 轻拟音备选 |
| VK-245 | [kapishdima/soundcn](https://github.com/kapishdima/soundcn) | P12 | 990 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.7 | 小样验证 | UI 音效库：700+ 精选 UI 音效（点击、通知、过渡）→ 界面/展示类拟音素材 |
| VK-246 | [wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit) | P12 | 468 | CC0-1.0 | CC0 | §6 | 小样验证 | 320 个原创音效，带 AI 可用的元数据（何时用、长度、同步点、电平） |
| VK-247 | [mirli-ai/soundbox](https://github.com/mirli-ai/soundbox) | P12 | 354 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 小样验证 | 音效/旁白：开源替代 ElevenLabs/Suno 的本地声音效果与语音生成 |
| VK-248 | [pwilkin/thinksound.cpp](https://github.com/pwilkin/thinksound.cpp) | P12 | 45 | 未声明 | 未标注/未声明 | §15 | 先核许可（候选/灵感） | 音效：ThinkSound 文字→音效本地推理 |
| VK-249 | [soundza/soundkit](https://github.com/soundza/soundkit) | P12 | 28 | MIT（音频 CC0） | CC0 | §6 | 专项参考 | 250 个音效 + 25 条音乐垫底，适配 Remotion，可 shadcn 安装 |
| VK-250 | [Robj1925/free-sfx-library](https://github.com/Robj1925/free-sfx-library) | P12 | 5 | CC0-1.0 | CC0 | §6 | 专项参考 | 7,863 个 CC0 音效聚合（约 2GB） |
| VK-251 | [code4fukui/sound-cc0](https://github.com/code4fukui/sound-cc0) | P12 | 1 | CC0-1.0 | CC0 | §15 | 专项参考 | 音效：少量 CC0 音效（铃、礼花、开关、笑声等） |
| VK-252 | [hazelpe/foleydiff](https://github.com/hazelpe/foleydiff) | P12 | 1 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §15 | 专项参考 | 音效：紧凑的潜扩散音效工具包（文本→音频） |
| VK-253 | [novincode/atomcut-library](https://github.com/novincode/atomcut-library) | P12 | 1 | 未声明 | 未标注/未声明 | §15 | 先核许可（候选/灵感） | 音效/素材：700 个公有领域音效 + 公有领域内容 |
| VK-254 | [moyuwanq-ai/moyutv-sound-library](https://github.com/moyuwanq-ai/moyutv-sound-library) | P12 | 0 | 未声明 | 未标注/未声明 | §15 | 先核许可（候选/灵感） | 音效/素材：MoyuTV CC0 音效与来源清单 |
| VK-255 | [openai/whisper](https://github.com/openai/whisper) | P13 | 114,904 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 语音识别 + 词级时间戳 |
| VK-256 | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | P13 | 56,169 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 字幕对齐：whisper 的 C/C++ 移植，CPU 也能跑词级时间戳 |
| VK-257 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | P13 | 27,558 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | Whisper 加速版，字幕对齐首选 |
| VK-258 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | P13 | 26,872 | BSD-2-Clause | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 词级时间戳 + 说话人分离，70x 实时 |
| VK-259 | [modelscope/FunASR](https://github.com/modelscope/FunASR) | P13 | 21,325 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 字幕对齐：开源语音识别工具包，中文词级时间戳 |
| VK-260 | [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | P13 | 16,664 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 主力候选 | 端侧 ASR/TTS/VAD 全家桶 |
| VK-261 | [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | P13 | 14,252 | 未声明 | 未标注/未声明 | §16 | 先核许可（候选/灵感） | 口型（可选）：静态图/数字人张口播报 |
| VK-262 | [QwenAudio/SenseVoice](https://github.com/QwenAudio/SenseVoice) | P13 | 9,935 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 按需候选 | 字幕对齐：多语种语音识别/情感，做旁白转写 |
| VK-263 | [OpenTalker/video-retalking](https://github.com/OpenTalker/video-retalking) | P13 | 7,306 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 按需候选 | 口型（可选）：已有视频重配音并对口型 |
| VK-264 | [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | P13 | 7,251 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 按需候选 | 实时高质量唇形同步 |
| VK-265 | [bytedance/LatentSync](https://github.com/bytedance/LatentSync) | P13 | 6,409 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §7 | 按需候选 | 扩散口型同步 |
| VK-266 | [buxuku/SmartSub](https://github.com/buxuku/SmartSub) | P13 | 6,353 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 按需候选 | 字幕/配音：视频转字幕、翻译、AI 配音、字幕烧录一站式桌面工具 |
| VK-267 | [readbeyond/aeneas](https://github.com/readbeyond/aeneas) | P13 | 2,884 | AGPL-3.0 | AGPL-3.0 | §16 | 按需候选 | 字幕对齐：给已有文本与音频做强制对齐，输出逐句/逐词时间 |
| VK-268 | [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | P14 | 27,548 | OFL-1.1 | OFL（字体） | §14 | 主力候选 | 素材/字体：霞鹜文楷，中文人文/历史知识片的高辨识度正文字体 |
| VK-269 | [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | P14 | 26,582 | NOASSERTION | 未标注/未声明 | §9 | 先核许可（候选/灵感） | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji |
| VK-270 | [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | P14 | 23,059 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §9 | 主力候选 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji |
| VK-271 | [google/fonts](https://github.com/google/fonts) | P14 | 20,907 | 未声明 | 未标注/未声明 | §9 | 先核许可（候选/灵感） | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans |
| VK-272 | [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | P14 | 17,593 | NOASSERTION | 未标注/未声明 | §9 | 先核许可（候选/灵感） | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans |
| VK-273 | [iconify/iconify](https://github.com/iconify/iconify) | P14 | 6,452 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §9 | 按需候选 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji |
| VK-274 | [iconoir-icons/iconoir](https://github.com/iconoir-icons/iconoir) | P14 | 4,748 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 素材/图标：1,383 个 SVG 图标，统一线性风格 |
| VK-275 | [hfg-gmuend/openmoji](https://github.com/hfg-gmuend/openmoji) | P14 | 4,602 | CC-BY-SA-4.0 | CC-BY | §9 | 按需候选 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji |
| VK-276 | [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) | P14 | 4,218 | 未声明 | 未标注/未声明 | §9 | 先核许可（候选/灵感） | 字体：google/fonts（20,904★），中文可用 notofonts/noto-cjk、adobe-fonts/source-han-sans |
| VK-277 | [glincker/thesvg](https://github.com/glincker/thesvg) | P14 | 3,265 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 素材/图标：8000+ 品牌与云图标 |
| VK-278 | [jdecked/twemoji](https://github.com/jdecked/twemoji) | P14 | 1,961 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §9 | 按需候选 | 图标：lucide-icons/lucide、tabler/tabler-icons、iconify/iconify、jdecked/twemoji（Twemoji）、openmoji/openmoji |
| VK-279 | [basmilius/meteocons](https://github.com/basmilius/meteocons) | P14 | 1,711 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 素材/动效图标：手绘动画天气图标 |
| VK-280 | [lxgw/LxgwWenkaiGB](https://github.com/lxgw/LxgwWenkaiGB) | P14 | 1,646 | OFL-1.1 | OFL（字体） | §14 | 按需候选 | 素材/字体：霞鹜文楷 GB（简体优化） |
| VK-281 | [meodai/poline](https://github.com/meodai/poline) | P14 | 1,278 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 按需候选 | 风格/配色：生成协调色板的小库，快速给系列定色板 |
| VK-282 | [ozwaldorf/lutgen-rs](https://github.com/ozwaldorf/lutgen-rs) | P14 | 616 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §14 | 小样验证 | 风格/调色：程序化生成 LUT 并应用，统一画面色调 |
| VK-283 | [ToxSam/open-source-3D-assets](https://github.com/ToxSam/open-source-3D-assets) | P14 | 183 | 未声明（内容多为 CC0） | 未声明/需核对 | §14 | 先核许可（候选/灵感） | 素材/3D：991+ 个 GLB 模型注册表，3D 场景素材 |
| VK-284 | [ToxSam/os3a-gallery](https://github.com/ToxSam/os3a-gallery) | P14 | 54 | 未声明 | 未标注/未声明 | §14 | 先核许可（候选/灵感） | 素材/3D：3D 资产发现站 |
| VK-285 | [shorepine/kenney](https://github.com/shorepine/kenney) | P14 | 20 | 未声明（Kenney 资产为 CC0） | 未声明/需核对 | §14 | 先核许可（候选/灵感） | 素材/3D：Kenney CC0 游戏/场景资产组织版 |
| VK-286 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | P15 | 214,345 | 自定义（fair-code，非 MIT） | 自定义/非OSI | §17 | 先核许可（候选/灵感） | 工作流自动化：可视化编排「文案→配音→生图→渲片→发布」的流水线（延时/排程） |
| VK-287 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | P15 | 151,594 | GPL-3.0 | GPL 系列 | §17 | 主力候选 | 工作流：节点式生成流水线（图/视频/音频模型都接），与 Pixelle-Video 配套 |
| VK-288 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | P15 | 149,403 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §8 | 主力候选 | 主题/关键词 → 脚本+素材+配音+字幕+BGM+成片；WebUI/API/CLI |
| VK-289 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) | P15 | 30,943 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §8 | 主力候选 | 基于 ComfyUI 工作流的全自动短视频引擎，支持 Wan/Kling/Seedance 等 |
| VK-290 | [Zulko/moviepy](https://github.com/Zulko/moviepy) | P15 | 15,322 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §16 | 主力候选 | 字幕/合成：Python 剪辑，做字幕叠加、音频混流、成片封装（HyperFrames 的主要替代/补充） |
| VK-291 | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | P15 | 8,100 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §8 | 按需候选 | 短视频自动化框架，含多语言配音/翻译（更新放缓） |
| VK-292 | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | P15 | 6,465 | Unlicense | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 按需候选 | 剪辑：按静音/运动自动粗剪，长素材先粗剪再进入精编 |
| VK-293 | [darkzOGx/youtube-automation-agent](https://github.com/darkzOGx/youtube-automation-agent) | P15 | 5,655 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 按需候选 | 工作流：端到端运营 YouTube 频道的自托管 AI Agent |
| VK-294 | [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) | P15 | 4,331 | 自定义 | 自定义/非OSI | §8 | 先核许可（候选/灵感） | LTX-2.5 ComfyUI 视频+音频工作流示例 |
| VK-295 | [LuoGen-AI/LuoGen-agent](https://github.com/LuoGen-AI/LuoGen-agent) | P15 | 909 | — | 未标注/未声明 | §8 | 先核许可（候选/灵感） | 对标文案提取 → 仿写 → 声音克隆 → 数字人口播 → 多平台发布 |
| VK-296 | [yuxuant2025/vision-video-in-a-weekend](https://github.com/yuxuant2025/vision-video-in-a-weekend) | P15 | 246 | 未声明 | 未标注/未声明 | §17 | 先核许可（候选/灵感） | 工作流：只用 AI 工具一个周末做出 2–3 分钟产品愿景视频 |
| VK-297 | [notivn/AIEV](https://github.com/notivn/AIEV) | P15 | 169 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 小样验证 | 工作流/动效：Claude 调度 HyperFrames（HTML + GSAP 动效图形）的自动视频剪辑 |
| VK-298 | [notivn/AIEVv2](https://github.com/notivn/AIEVv2) | P15 | 151 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §19.8 | 小样验证 | 自动剪辑＋动效：Claude 调 HyperFrames（HTML+GSAP）+ Remotion，卡拉OK字幕、动态字幕等 → 自动剪辑/动效联动（旧清单收录 AIEV） |
| VK-299 | [Tencent/WeVisCut](https://github.com/Tencent/WeVisCut) | P15 | 129 | 未声明 | 未标注/未声明 | §17 | 先核许可（候选/灵感） | 工作流：把知识文章/旁白转成知识视频的工具型 Agent（9B） |
| VK-300 | [chanlyccc/VibeFilming](https://github.com/chanlyccc/VibeFilming) | P15 | 125 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 小样验证 | 卡点/歌曲模式：AI 音乐视频导演，节拍同步剪辑与逐字歌词字幕 |
| VK-301 | [guigulaoshi/music-video-director-skill](https://github.com/guigulaoshi/music-video-director-skill) | P15 | 83 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 专项参考 | 卡点：音乐 + 素材 → 按拍点剪辑 MV 的 skill |
| VK-302 | [mfahsold/montage-ai](https://github.com/mfahsold/montage-ai) | P15 | 76 | 未声明 | 未标注/未声明 | §17 | 先核许可（候选/灵感） | 工作流：本地优先的 AI 视频剪辑器，基于转写剪辑并同步节拍 |
| VK-303 | [DarkPancakes/clipforge](https://github.com/DarkPancakes/clipforge) | P15 | 29 | — | 未标注/未声明 | §8 | 先核许可（候选/灵感） | 命令行短视频生成，11 种内容风格 + 25 个爆款 hook 模板 |
| VK-304 | [AbdullahNaveed/ai-shorts-generator](https://github.com/AbdullahNaveed/ai-shorts-generator) | P15 | 23 | — | 未标注/未声明 | §8 | 先核许可（候选/灵感） | 主题 → 带卡拉 OK 字幕的竖屏成片，AI 素材或免费库存素材 |
| VK-305 | [vrgamegirl19/StemSyncVideoEditor](https://github.com/vrgamegirl19/StemSyncVideoEditor) | P15 | 18 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 专项参考 | 卡点：多轨分轨同步的音乐视频自动剪辑 |
| VK-306 | [ZiadAbdelkarim/beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | P15 | 16 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | §17 | 专项参考 | 卡点：喂一首歌 + 原始素材，自动分析节拍并做卡点剪辑 |
| VK-307 | [SAOS-3624/dsh-video-storyboard](https://github.com/SAOS-3624/dsh-video-storyboard) | P00 | 657 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 流程参考 | DSH 视频分镜插件：把视频压成带时间码文本的分镜图（9–16 格 + transcript + 音频包络），让模型真正“看过”视频；适合做样片/竞品拆解与分镜审片辅助 |
| VK-308 | [runesleo/claude-video-kit](https://github.com/runesleo/claude-video-kit) | P00 | 131 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 按需候选 | Agent Skill + Remotion 流水线：brief/脚本 → 审查回执（review receipt）→ 带旁白 9:16 讲解片；含本地 Remotion fallback 与验证工具，可参考“先审后渲”的交付门 |
| VK-309 | [OYYH-Apple/video-storyboard-generator](https://github.com/OYYH-Apple/video-storyboard-generator) | P00 | 81 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 按需候选 | 中文 Claude Skill：专业视频分镜脚本、多镜头序列设计、多格式导出；可用于“多镜头分镜表/导出”参考 |
| VK-310 | [ChangWenC/understanding-ladder](https://github.com/ChangWenC/understanding-ladder) | P00 | 128 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 选题/表达形式参考 | “理解阶梯”Agent skills：按主题自动选文本/图表/交互 HTML/视频分镜；适合阶段 0–1 判断该用哪种表达形态，而不是一律做视频 |
| VK-311 | [blender/blender](https://github.com/blender/blender) | P01 | 23,948 | GPL-2.0-or-later | GPL 系列 | DEEP-2026-12-18 | 可选重装备（安装前确认） | Blender 官方仓库（GitHub 镜像）：离线 3D modeling/灯光/体积/合成/渲染与 bpy 自动化；按 v1.2 作为 hero 镜头预渲资产来源，安装/版本/成本先确认 |
| VK-312 | [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) | P01 | 7,303 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 备选引擎（先 proof） | Rust 程序化视频渲染框架（crates.io 发布）：面向“vibe coding”的快速渲染/预览；可作为 HyperFrames/Remotion 之外的高性能备选引擎评估 |
| VK-313 | [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) | P01 | 584 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 备选引擎（先 proof） | 面向 Agent 的快速程序化视频引擎（npm 包）：覆盖 3D/isometric/shader/canvas/glass 等镜头；适合做 hero/图表类组件运行时或预渲实验 |
| VK-314 | [ybouane/VideoFlow](https://github.com/ybouane/VideoFlow) | P01 | 174 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 备选引擎（Web/React 友好） | Web 程序化视频 TypeScript API：一次定义编译成便携 JSON，可浏览器/服务端渲染 MP4；内置 25+ 进出场、WebGL 特效管线（bloom/色差/调色）与可嵌入编辑器 |
| VK-315 | [wshuyi/remotion-video-skill](https://github.com/wshuyi/remotion-video-skill) | P02 | 498 | 未声明 | 未标注/未声明 | DEEP-2026-12-18 | 先核许可（候选/灵感） | Claude Code 的 Remotion 程序化视频 Skill；适合参考“Agent 驱动 Remotion 工程”的任务拆解/Skill 结构。许可证未声明：仅候选/灵感，先核许可 |
| VK-316 | [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | P02 | 95 | 未声明 | 未标注/未声明 | DEEP-2026-12-18 | 先核许可（候选/灵感） | AI Agent 动态图形 skills（创意方向+制作），由 HyperFrames 驱动：品牌片、kinetic type、2D/3D、全代码成片；与当前 HyperFrames 路线高度一致，但许可未声明，仅参考 |
| VK-317 | [GovinduSasanka/opus-motion-library](https://github.com/GovinduSasanka/opus-motion-library) | P02 | 86 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 组件池主力候选（先 proof） | 面向 Remotion/React/Web 的 Opus Motion Library：600+ 参数化动效、97 转场、148 风格、33 配方，支持 16:9/1:1/9:16；可做标题/图表/HUD/3D 峰值组件池 |
| VK-318 | [kekkorider/threejs-audio-reactive-visual](https://github.com/kekkorider/threejs-audio-reactive-visual) | P02 | 183 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 小样参考（Three.js 音频响应） | Three.js 音频响应动态视觉示例：用声音频谱驱动 3D 空间/粒子/光效；可借鉴到无口播路线的“音乐/音效驱动镜头”，做样片 proof 参考 |
| VK-319 | [tgcnzn/Interactive-Particles-Music-Visualizer](https://github.com/tgcnzn/Interactive-Particles-Music-Visualizer) | P02 | 94 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 小样参考（粒子/音乐可视化） | Three.js 交互式粒子音乐可视化教程/工程（同步音频+动态 3D 视觉）；可作粒子持续层/音乐段落视觉峰值的实现参考 |
| VK-320 | [dacnay816y62-hub/cinema-dna-21x9x3](https://github.com/dacnay816y62-hub/cinema-dna-21x9x3) | P03 | 1,742 | 未声明 | 未标注/未声明 | DEEP-2026-12-18 | 先核许可（风格/分镜灵感） | CINEMA DNA 梵想美学 Skill：给一句故事/人物/场景/参考图生成电影感静帧、三联/九镜分镜和视频提示词，覆盖机位/光线/色彩/胶片质感；许可未声明，仅作风格与分镜创新参考 |
| VK-321 | [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | P03 | 360 | CC0-1.0 | CC0 | DEEP-2026-12-18 | 灵感/技能参考（CC0） | 精选动态设计 Agent Skills：GSAP/Motion/Remotion/Lottie/Rive、Web 动画、程序化视频与 motion QA；适合补齐动效编排/动作评审的技能池 |
| VK-322 | [X-RayLuan/awesome-opus-5-5-video-prompts](https://github.com/X-RayLuan/awesome-opus-5-5-video-prompts) | P03 | 30 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 风格/提示词参考 | Claude Opus 5.5 视频 Demo 与原作者 verbatim prompts（EN+中文）：含 code-drawn films、Blender、MV、explainer、AI directing；作为风格/镜头/制作路径参考词库 |
| VK-323 | [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | P04 | 20,233 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 可选 AI 补充镜头（重算力） | Wan2.2 开源大规模视频生成模型：支持文生/图生视频等；仅作经用户同意的 AI 补充镜头候选，重算力/下载与部署成本须先评估批准 |
| VK-324 | [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) | P04 | 10,710 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 可选 AI 补充镜头（重算力） | LTX-2 官方 Python 推理与 LoRA 训练包：原生多镜头生成、音视频同步（LTX-2.5 为最新）；仅作经批准的可选 AI 补充镜头/生成式素材参考 |
| VK-325 | [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) | P06 | 3,111 | Zlib | Zlib | DEEP-2026-12-18 | Three.js 后期主力候选 | Three.js 的后处理库（pass/effect 管线）：Bloom、景深、SSAO、色差、噪声、调色等；用于真正做出电影质感/光影层次，而非平面滤镜；配合 Three.js 路线 proof |
| VK-326 | [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | P08 | 5,847 | BSD-3-Clause | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | QA 主力候选（场景切换） | Python + OpenCV 场景切/转场检测工具与库；用于把成片拆镜头、统计镜头长度/变化点、核对重拍对齐/反幻灯片指标 |
| VK-327 | [soCzech/TransNetV2](https://github.com/soCzech/TransNetV2) | P08 | 1,097 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | QA 备选（镜头边界） | TransNet V2 镜头边界检测神经网络；可作 PySceneDetect 之外的精确切镜检测/对照基线 |
| VK-328 | [UVA-Computer-Vision-Lab/OmniShotCut](https://github.com/UVA-Computer-Vision-Lab/OmniShotCut) | P08 | 365 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | QA 备选（镜头边界） | OmniShotCut（NeurIPS 2026）高灵敏/信息量更丰富的镜头边界检测 SoTA；可用于审片阶段提取真实切点、校验 1.5–3s 变化节奏 |
| VK-329 | [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) | P08 | 77,969 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | QA 文本可读性（轻量） | 开源 OCR 引擎：抽取成片/抽帧中的字幕文本，检查缺字、遮挡、可读性/覆盖问题；适合轻量本地 QA |
| VK-330 | [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | P08 | 94,660 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | QA 主选 OCR | 支持 100+ 语言的 OCR 工具包：从画面/PDF 抽取文字、版式与坐标；用于字幕/图表可读性、安全区、文字溢出/错位与信息点覆盖的 QA 辅助 |
| VK-331 | [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) | P11 | 44,284 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 口播音色备选（先评估部署） | VoxCPM2：Tokenizer-Free TTS，多语种语音生成、创意音色设计与逼真零样本克隆；可评估为口播音色/克隆的又一开源选项（模型部署与权重许可先核对） |
| VK-332 | [ysharma3501/LuxTTS](https://github.com/ysharma3501/LuxTTS) | P11 | 5,609 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 按需候选（快速音色克隆） | LuxTTS 快速高质量 TTS 音色克隆（实测速度可达 150x realtime），参考 8s 级；适合样片快速试配音色、短口播句补配 |
| VK-333 | [samuel-vitorino/sopro](https://github.com/samuel-vitorino/sopro) | P11 | 989 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 小样候选（轻量 TTS） | Sopro 轻量级 TTS + 零样本音色克隆模型；适合本机快速试听/小样，与 Frank-V1 对比旁白气质 |
| VK-334 | [Zyphra/ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini) | P11 | 465 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 按需候选（端侧音色克隆） | ZONOS3-Mini 紧凑零样本音色克隆 TTS：端侧实时、音色控制领先；可作低资源备选，先试小样再决定是否替换 Frank-V1 |
| VK-335 | [leemysw/yovoice](https://github.com/leemysw/yovoice) | P11 | 2,595 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 按需候选（本地声音/音乐工坊） | 本地 AI 音频/音乐工作站（macOS/Windows）：TTS、声音克隆、歌词歌曲、多轨配乐，100% 离线；可用于后段音乐/口播/声音叠加实验（先确认平台与权重许可） |
| VK-336 | [gokayfem/gaussian-splat-to-blender-nodes](https://github.com/gokayfem/gaussian-splat-to-blender-nodes) | P14 | 94 | MIT | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 专项参考（3DGS→Blender） | Agent skill + 工具：将 Gaussian Splat 重建为可编辑 Blender Geometry Nodes 网格/Shader Node 材质；可探索高质感 3D hero 镜头与真实感场景资产 |
| VK-337 | [cgvirus/blender-geometry-nodes-collection](https://github.com/cgvirus/blender-geometry-nodes-collection) | P14 | 63 | GPL-3.0 | GPL 系列 | DEEP-2026-12-18 | 专项参考（Blender 程序化几何） | CGVIRUS 程序化 Geometry Nodes 工具集：抽象几何/生长/重复纹理等；用于 Blender 预渲记忆符号/3D hero 资产（GPL，工程/使用前核对义务） |
| VK-338 | [FireRedTeam/FireRed-OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline) | P15 | 3,836 | Apache-2.0 | 宽松许可（MIT/Apache/BSD/ISC/Unlicense） | DEEP-2026-12-18 | 流程架构参考（Agent 剪辑） | AI 视频剪辑 Agent：自然语言意图 → LLM 规划 → 工具编排 → 人机协同；核心是“reusable Style Skills for consistent storytelling”，对阶段3/8/9 的导演/剪辑自动化与风格技能库很有参考价值 |
| VK-339 | [yogendra-yatnalkar/storyboard-ai](https://github.com/yogendra-yatnalkar/storyboard-ai) | P15 | 188 | GPL-3.0 | GPL 系列 | DEEP-2026-12-18 | 白板动画备选（GPL） | Agentic 白板动画生成流水线：topic → 调研 → 脚本 → 视觉分镜 → 白板/旁白成片；可作“手绘白板/讲解”路线和完整 agent 流水线参考（GPL 注意） |
| VK-340 | [receptron/mulmocast-cli](https://github.com/receptron/mulmocast-cli) | P15 | 483 | AGPL-3.0 | AGPL-3.0 | DEEP-2026-12-18 | 播客视频流水线参考（AGPL） | AI 播客 & 视频生成 CLI：脚本/音频/素材生成与合成一体；适合有口播/播客式知识视频的流水线对照（AGPL 注意，商用先核对） |

> 生成：`开源项目归档/export_reference.py`（数据源 `projects.json`）。新增/修改项目后重新运行，不要手改本归档或副本。
