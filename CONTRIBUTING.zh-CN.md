<div align="center">

**简体中文** | [English](CONTRIBUTING.md)

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

# awesome-GameDev-tool 贡献指南

**发现遗漏的工具或失效链接？直接提交 Pull Request（PR）即可。**

[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](https://github.com/jameskitfu/awesome-GameDev-tool/pulls)
[![Link check](https://github.com/jameskitfu/awesome-GameDev-tool/actions/workflows/link-check.yml/badge.svg)](https://github.com/jameskitfu/awesome-GameDev-tool/actions/workflows/link-check.yml)

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

</div>

无需先开 Issue，也不必事先征求许可。只要了解工具并掌握其链接，就可以提交 PR。维护者会审阅内容、完善细节并合并。

## 两分钟快速提交

1. 打开 [英文清单](README.md)，点击 ✏️ 编辑图标（Edit this file）。如没有写入权限，GitHub 会提示 Fork。
2. 按 `Ctrl+F` 找到正确的子分类，按名称字母顺序添加一行；在 [中文清单](README.zh-CN.md) 的对应位置同步添加。
3. 点击 **Commit changes**，选择 **Create a new branch for this commit and start a pull request**。

CI 会自动检查链接，维护者将审阅 PR。如格式不够完美，我们会在审阅中协助调整，而不会仅因格式问题关闭 PR。

## 条目格式

每条工具占一行，在子分类内按英文工具名称字母顺序排列：

```markdown
- **[Name](https://example.com)** – 用一句话说明工具的用途及适用人群。 `TAG`
```

实际示例：

```markdown
- **[Aseprite](https://www.aseprite.org)** – 行业热门像素画工具，支持图层、洋葱皮、标签、瓦片集和强大的命令行接口。 `PAID` `OSS`
```

**推荐写法：**

```markdown
- **[LDtk](https://ldtk.io)** – 现代、易用的关卡编辑器，支持自动图层、实体及 JSON 格式。 `OSS` `FREE`
```

**不推荐写法：**

- `- [SuperTool](https://supertool.io) — 工具`：缺少加粗及标签，也没有有效介绍。
- `- **[SuperTool](https://supertool.io)** – 史上最强引擎！！`：营销夸张而非客观描述。
- `- **[SuperTool](https://supertool.io?ref=me)** – ...`：带有追踪参数。

名称与说明之间用短破折号 `–`（不是连字符）。说明应简短、客观，英文建议不超过约 120 字符；中文不机械照搬字数，以自然清晰为准。标签放在行末并使用反引号。

## 标签

| 标签 | 使用场景 |
| :-- | :-- |
| `OSS` | 源代码公开（如 GitHub、GitLab 或 SourceForge）且可自行构建 |
| `FREE` | 免费使用，但不开放源代码 |
| `FREEMIUM` | 有免费档位，更多功能可能需要付费套餐或支付授权分成 |
| `PAID` | 需要一次性购买或订阅 |
| `WEB` | 在浏览器运行，无需安装 |
| `AI` | 使用生成式人工智能 |

不确定时可以暂不填写标签，由维护者补充。错误的标签比没有标签更糟糕。请以工具当前的官方授权和定价为准。

## 应当放入哪个分类？

根据工具**本身的用途**分类，而不是它使用了什么技术：

| 工具用途 | 对应分类 |
| :-- | :-- |
| 带编辑器的完整引擎 | [1. 游戏引擎](README.zh-CN.md#1-game-engines) |
| 可作为开发基础的代码库 | [2. 框架与开发库](README.zh-CN.md#2-frameworks-and-libraries) |
| 像素画、绘画、UI 与矢量设计 | [3. 2D 美术与像素画](README.zh-CN.md#3-2d-art-and-pixel-art) |
| 3D 建模、纹理、绑定及体素 | [4. 3D 美术与建模](README.zh-CN.md#4-3d-art-and-modeling) |
| 着色器、粒子和视觉特效 | [5. 视觉特效、着色器与渲染](README.zh-CN.md#5-vfx-shaders-and-rendering) |
| 瓦片地图、地形、世界及地图制作 | [6. 关卡设计与世界构建](README.zh-CN.md#6-level-design-and-world-building) |
| 音乐、音效、配音及音频中间件 | [7. 音频与音乐](README.zh-CN.md#7-audio-and-music) |
| 免费或付费素材商店、图标与纹理 | [8. 素材、纹理与图标](README.zh-CN.md#8-assets-textures-and-icons) |
| 分镜、过场动画与视频剪辑 | [9. 动画、过场动画与视频](README.zh-CN.md#9-animation-cinematics-and-video) |
| 写作、设定及世界观构建 | [10. 叙事、对白与写作](README.zh-CN.md#10-narrative-dialogue-and-writing) |
| 策划文档、原型及桌游 | [11. 游戏设计与原型制作](README.zh-CN.md#11-game-design-and-prototyping) |
| PICO-8、复古主机及自制软件 | [12. 幻想游戏机与复古开发](README.zh-CN.md#12-fantasy-consoles-and-retro-dev) |
| 生成式 AI 与程序化生成 | [13. AI 与程序化生成](README.zh-CN.md#13-ai-and-procedural-generation) |
| 网络同步、大厅、后端与托管 | [14. 多人联机、网络与后端](README.zh-CN.md#14-multiplayer-networking-and-backend) |
| 分析、长线运营、广告与支付 | [15. 数据分析、长线运营与商业化](README.zh-CN.md#15-analytics-liveops-and-monetization) |
| 商店、宣传、公关及节展 | [16. 发行、商店与营销](README.zh-CN.md#16-publishing-stores-and-marketing) |
| 测试、性能分析与崩溃报告 | [17. 质量保证、调试与性能分析](README.zh-CN.md#17-qa-debugging-and-profiling) |
| 构建系统、CI 与版本控制 | [18. 构建、CI/CD 与版本控制](README.zh-CN.md#18-build-cicd-and-version-control) |
| 编辑器、IDE 和编程助手 | [19. 编程工具与 IDE](README.zh-CN.md#19-programming-tools-and-ides) |
| 物理、数学、序列化及 GPU API | [20. 核心库、物理与数学](README.zh-CN.md#20-core-libraries-physics-and-math) |
| 翻译与无障碍 | [21. 本地化与无障碍](README.zh-CN.md#21-localization-and-accessibility) |
| 课程、文档及其他 Awesome 清单 | [22. 学习资源与文档](README.zh-CN.md#22-learning-and-documentation) |
| 论坛、资讯及 Game Jam | [23. 社区、资讯与 Game Jam](README.zh-CN.md#23-communities-news-and-game-jams) |
| 通用开发实用工具 | [24. 日常实用工具](README.zh-CN.md#24-everyday-utilities) |

如果同时符合两个分类，请选读者最可能首先查找的那个，**只收录一次**。

## 收录范围

游戏开发者在**制作游戏过程中**实际可能用到的工具、服务、库、门户或资源均可收录，包括引擎、开发库、美术、音频与动画软件、素材商店、测试与 CI、后端及变现服务、学习资料与社区。

资源应对不止一个人有用、仍能正常使用，并且不需要仅限受邀人士的测试资格。

**请不要添加：** 只有宣传页、尚未发布的产品；介绍工具的文章而非工具本身；链接农场或「十大工具」类拼凑清单；冒充免费资源的付费课程；重复条目（先搜索名称与域名）；不适宜公开工作场合的内容、盗版或法律状态不明的素材。

> **提取自商业游戏的素材：** The Models Resource 等站点适合学习研究，但其素材通常没有游戏发行许可。收录时请在介绍中明确提醒读者。

## 链接规范

1. **HTTPS 与规范 URL**：例如 `https://godotengine.org`，避免仅适用于某个平台的下载子页或将会重定向的 HTTP 链接。
2. **链接指向工具本身**，而非介绍文章或搜索结果。
3. **官方网站优先**。开源项目也可链接至仓库，通常更加稳定。
4. **不得提交失效链接**。提交前请使用浏览器无痕窗口验证。
5. **禁止短链接及追踪参数**（`utm_*`、`?ref=`、`fbclid`、`gclid`、`bit.ly`）。
6. 若网站在线却拒绝自动访问（如 Cloudflare 或登录验证），可在同一 PR 中添加 [`.linksignore`](.linksignore) 规则并注明原因：

```
https://example.com/*    # Cloudflare blocks automated clients, verified by hand 2026-10
```

## 更喜欢使用终端？

```bash
gh repo fork jameskitfu/awesome-GameDev-tool --clone
cd awesome-GameDev-tool
git checkout -b add-my-tool
# 编辑 README.md 和 README.zh-CN.md
python3 scripts/check_links.py README.md README.zh-CN.md  # 可选，需要 Python 3.9+，无其他依赖
python3 scripts/check_localization.py
git add README.md README.zh-CN.md
git commit -m "Add LibreSprite to pixel art editors"
git push -u origin add-my-tool
gh pr create --fill
```

PR 标题可采用 `Add <Tool>` 或 `Fix <what>`，并用一两句话说明你为什么推荐这个工具。真实使用体验比功能罗列更有价值。

## 双语内容维护

- 两份 README 的分类顺序、工具名称、链接和标签保持一致；中文只翻译介绍、标题及说明，不改写工具名称、产品参数或授权事实。
- 新增、删除、移动工具或更新链接、标签时，在同一 PR 同步处理两份 README。中文贡献也欢迎，维护者可协助完善英文介绍。
- 使用 `python3 scripts/check_localization.py` 验证条目、分类和目录锚点一致性。它不替代人工语义校对或对价格、许可等事实的核查。
- 中文标题前的英文锚点用于维持稳定的目录链接。新增分类时同步为其添加同样的锚点。

## 想新增一个分类？

欢迎新增确有必要的分类：至少包含 **5–8 个** 优质条目，且无法合理归入现有分类。使用 `## N. Title` 和 `### N.M Subtitle` 格式，按开发流程排列（引擎 → 美术 → 音频 → 设计 → 技术 → 商业 → 学习），在 PR 中注明新增分类，我们会一起调整编号及目录。

## 审阅与合并

- 维护者通常每周审阅 PR，往往更快。
- 所有 PR 均运行 CI 链接检查（`link-check`），检查须通过。
- 内容集中、改动较小的 PR 更容易快速合并；涉及大量无关格式调整的 PR 可能会被要求拆分。
- 两周无进展？欢迎在 PR 下评论询问。
- 维护者可能优化描述、标签或条目位置。这属于正常编辑流程，并不意味着拒绝。

## 暂时不方便提交 PR？

没问题。也可以[在原项目创建 Issue](https://github.com/GameDev-Toolkit/awesome-GameDev-tool/issues/new/choose)，提供工具或失效链接，社区成员可以协助将其整理成 PR。不过，在 GitHub 上直接改一行通常比填写 Issue 更省事。

## 社区行为准则

善待彼此。我们不欢迎骚扰、排斥新人或「你先学会编程再说」式的冷嘲热讽。请阅读[中文版社区行为准则](CODE_OF_CONDUCT.zh-CN.md)。维护者可移除违反准则的评论、提交及贡献。

<div align="center">

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

**感谢你让这份清单变得更好。** 🎮

<sub>灵感源自 [Awesome](https://awesome.re) 宣言。</sub>

</div>
