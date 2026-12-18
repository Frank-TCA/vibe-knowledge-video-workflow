# 参与贡献

感谢你愿意改进这个工作流。我们尤其欢迎：真实制作踩坑、可复现的模板/校验脚本、**有明确许可和可验证能力**的新开源项目，以及能让视频更有视频感/更易传播的规则修订。

## 提交前

1. 先搜索已有 Issue，避免重复。
2. 大改动（新增阶段/改动 8 项确认/改变叙事评分权重或导演自动决策）请先开 Issue 讨论，写清：动机、影响范围、是否与现有硬规则冲突、如何验证。
3. 不要提交任何 API Key、Token、Cookie、`.env`、私密素材或未获授权的音视频/字体/图片。
4. 提交前请确保：
   - Markdown 为 UTF-8（无 BOM）、LF 换行；
   - 不引入本机绝对路径（用仓库相对路径或明确占位符）；
   - 示例 JSON 通过校验脚本。

## 本地检查

```bash
python scripts/check_beatgrid.py templates/beatgrid.example.json
python scripts/check_director_plan.py templates/director_plan.example.json --beatgrid templates/beatgrid.example.json
python scripts/check_toolchain_plan.py templates/toolchain_plan.example.json --storyboard templates/storyboard.example.json
python scripts/check_storyboard.py templates/storyboard.example.json --beatgrid templates/beatgrid.example.json
python scripts/export_storyboard_md.py templates/storyboard.example.json -o templates/storyboard.example.md
python scripts/check_selection.py templates/selection/scoring.example.json
python scripts/check_repo.py
```

`scripts/check_repo.py` 会检查：参考项目数、关键文档/模板/示例是否存在、可选文档同步哈希。

## 新增参考项目的准入标准

新增一个开源项目时，请在 PR 中提供：

- **可点击仓库 URL** 与项目当前名称；
- **License（以仓库 LICENSE 为准）**；看不清/未声明就写“未声明”，不要替项目假设；
- **它解决的具体制作问题**（动效/运镜/转场/配音/音频/字体/素材/渲染…），并给一条可验证的示例/Demo/README 证据；
- **新颖性**：与现有 306 条项目不重复；如属于同能力簇，请说明相对已有项目的增量；
- **采用边界**：本机可运行/需安装/需付费/需要 API Key/仅作灵感；是否与 HyperFrames/GSAP/Three/Canvas 等兼容；
- **不把整仓代码贴进本仓库**：只需更新清单条目与 `references/archive/` 中的元数据；若需要代码样例，另附来源出处并确认许可允许。

## 新增/修改规则

- 任何硬门槛改动都必须同步更新：`references/workflow.md`、`SKILL.md`、`CHANGELOG.md`（Unreleased 段落）。
- 新增 JSON 字段时，请同时更新对应 `schemas/*.json`、`templates/*.example.json` 和校验脚本（含 `director_plan` / `storyboard` / `beatgrid` / `selection`）。
- 任何改动不得削弱叙事弧线、8 项需求、双模式纪律、立体/电影感、记忆符号、重拍对齐与多引擎工具链证据（toolchain_plan + proof）等硬门槛；如需调整须先开 Issue 讨论。
- 引擎/工具相关 PR 须说明实际场景、本机探测、许可/授权、fallback 与 proof；不得要求用户默认安装 Blender 或默认使用需商业授权的 Remotion。
- 避免“只写结论、不给可验证口径”；新增指标必须写清定义、阈值、核验方式、例外。
- 明确区分 **建议**（SHOULD）与 **硬规则**（MUST/硬门槛）。

## 文档同步

`SKILL.md`、`references/workflow.md` 与运行期版本之间如果存在差异，请在 PR 中说明并尽量保持 `references/workflow.md` 与 `SKILL.md` 的规则一致。`scripts/check_repo.py` 会检查关键章节是否同时存在于两份文档中。

## 提交规范

建议 Conventional Commits 风格：

- `feat:` 新规则/新模板/新脚本
- `fix:` 修正口径、链接、校验器缺陷
- `docs:` 文档与参考清单
- `chore:` 仓库维护

## 许可

提交贡献即表示你同意以本仓库的 **MIT License** 授权你的贡献；同时确认你提交的第三方引用（链接、项目名、许可等）没有违反其原有条款，也没有把不属于你的代码/素材带入本仓库。
