# needs.md 示例（阶段 4 组件需求）

- 项目：`<slug>`
- 输入摘要：narrative_arc.md + retention_curve.md + brief（8 项）+ visual_style + director_plan + rhythm_plan + storyboard + beatgrid/downbeats
- 目标：按 `narrative_arc.md` 的七拍弧线、记忆符号与 8 项需求，全量挖掘开源清单 306 仓 + 本机/registry/Look Kit，按电影感/立体感/记忆点六维评分选最优。

| need_id | 组件角色 | 用于 shot_id | 要制造的「视频感机制」 | 硬约束 | Look Kit 可复用组件 | 候选数目标 |
|---|---|---|---|---|---|---|
| N01 | hero visual 主视觉装置 | S01, S04 | 2.5D 空间层次 + 母题裂变/聚合（视觉峰值） | 无眉脚/可读/安全框/落重拍/确定性渲染/≤3 秒 | `lookkit/crystal-split` | ≥3 |
| N02 | 数据生长/图表 | S02 | 数据沿路径生长+数字滚动，峰值对齐重拍 | 可参数化；与主片字体/色板一致；不遮挡安全区 | `lookkit/data-grow` | ≥3 |
| N03 | 主转场 shader / match-cut | S01→S02, S04→S05 | 由晶体裂变形状匹配切入图表；转场中点落重拍 | 20–30s 主转场；同类型不连续；时长≤0.8s；配 whoosh/riser | `lookkit/crystal-to-grid` | ≥3 |
| N04 | 持续 ambient/粒子层 | 全程 | 让静态停留仍有持续运动层（每镜 ≥2 运动层） | 不影响文字对比度；不无限循环；可逐帧确定性 | `lookkit/particles-soft` | ≥3 |

> 每个 `need_id` 在 `candidates.json` 至少保留 3–5 个候选（不足如实注明）。候选须含 `source(local/opensource)`、`archive_id`、`subcomponent`、许可/许可状态、证据/Demo。
