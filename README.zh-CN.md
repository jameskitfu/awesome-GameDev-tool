<div align="center">

**简体中文** | [English](README.md)

<a href="https://github.com/GameDev-Toolkit/awesome-GameDev-tool">
  <img src="image/awesome-GameDev-tool.jpg" alt="Awesome GameDev Tools：覆盖游戏开发全流程的精选工具清单" width="100%">
</a>

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![欢迎贡献](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.zh-CN.md)
[![许可：CC0](https://img.shields.io/badge/license-CC0%201.0-lightgrey.svg?style=flat-square)](LICENSE)
[![链接检查](https://github.com/jameskitfu/awesome-GameDev-tool/actions/workflows/link-check.yml/badge.svg)](https://github.com/jameskitfu/awesome-GameDev-tool/actions/workflows/link-check.yml)

**从第一版游戏原型到商店正式发行，开发所需的工具尽在这里。**

<sub>由社区精选、持续检查链接的游戏开发资源索引：引擎、美术工具、音频软件、中间件及更多实用资源。</sub>

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

</div>

> **快速概览：** 24 大类、1,000 多项精选工具，链接由 CI 自动检查。发现遗漏或失效链接？欢迎按[贡献指南](CONTRIBUTING.zh-CN.md)提交 PR，只需两分钟。

<a name="contents"></a>
## 目录

- [从这里开始](#start-here)
- [标签说明](#legend)
- [1. 游戏引擎](#1-game-engines)
- [2. 框架与开发库](#2-frameworks-and-libraries)
- [3. 2D 美术与像素画](#3-2d-art-and-pixel-art)
- [4. 3D 美术与建模](#4-3d-art-and-modeling)
- [5. 视觉特效、着色器与渲染](#5-vfx-shaders-and-rendering)
- [6. 关卡设计与世界构建](#6-level-design-and-world-building)
- [7. 音频与音乐](#7-audio-and-music)
- [8. 素材、纹理与图标](#8-assets-textures-and-icons)
- [9. 动画、过场动画与视频](#9-animation-cinematics-and-video)
- [10. 叙事、对白与写作](#10-narrative-dialogue-and-writing)
- [11. 游戏设计与原型制作](#11-game-design-and-prototyping)
- [12. 幻想游戏机与复古开发](#12-fantasy-consoles-and-retro-dev)
- [13. AI 与程序化生成](#13-ai-and-procedural-generation)
- [14. 多人联机、网络与后端](#14-multiplayer-networking-and-backend)
- [15. 数据分析、长线运营与商业化](#15-analytics-liveops-and-monetization)
- [16. 发行、商店与营销](#16-publishing-stores-and-marketing)
- [17. 质量保证、调试与性能分析](#17-qa-debugging-and-profiling)
- [18. 构建、CI/CD 与版本控制](#18-build-cicd-and-version-control)
- [19. 编程工具与 IDE](#19-programming-tools-and-ides)
- [20. 核心库、物理与数学](#20-core-libraries-physics-and-math)
- [21. 本地化与无障碍](#21-localization-and-accessibility)
- [22. 学习资源与文档](#22-learning-and-documentation)
- [23. 社区、资讯与 Game Jam](#23-communities-news-and-game-jams)
- [24. 日常实用工具](#24-everyday-utilities)
- [贡献指南](#contributing)
- [链接健康检查](#link-health)
- [许可证](#license)

<a name="start-here"></a>
## 从这里开始

刚接触这份清单，或者刚入门游戏开发？按目标选择适合自己的路线，下方各分类中还有更多工具。

| 我想…… | 推荐从这些工具开始 |
| :-- | :-- |
| 制作第一款 2D 游戏 | [Godot](https://godotengine.org) · [GameMaker](https://gamemaker.io) · [LÖVE](https://love2d.org) |
| 制作 3D 游戏 | [Unreal Engine](https://www.unrealengine.com) · [Unity](https://unity.com) · [Godot](https://godotengine.org) |
| 发布网页游戏 | [Phaser](https://phaser.io) · [PixiJS](https://pixijs.com) · [PlayCanvas](https://playcanvas.com) |
| 绘制像素画 | [Aseprite](https://www.aseprite.org) · [LibreSprite](https://libresprite.github.io) · [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) |
| 寻找免费美术及音频素材 | [Kenney](https://kenney.nl) · [OpenGameArt](https://opengameart.org) · [Freesound](https://freesound.org) |
| 设计关卡 | [Tiled](https://www.mapeditor.org) · [LDtk](https://ldtk.io) · [TrenchBroom](https://trenchbroom.github.io) |
| 创作对白及剧情 | [Twine](https://twinery.org) · [Ink](https://www.inklestudios.com/ink/) · [Yarn Spinner](https://yarnspinner.dev) |
| 添加音效 | [jsfxr](https://sfxr.me) · [ChipTone](https://sfbgames.itch.io/chiptone) · [FMOD](https://www.fmod.com) |
| 排查 Bug 和卡顿 | [RenderDoc](https://renderdoc.org) · [Tracy](https://github.com/wolfpld/tracy) · [Sentry](https://sentry.io) |
| 发行并销售游戏 | [Steamworks](https://partner.steamgames.com) · [itch.io](https://itch.io) · [How To Market A Game](https://howtomarketagame.com) |

<a name="legend"></a>
## 标签说明

| 标签 | 含义 |
| :-- | :-- |
| `OSS` | 开源：源代码可获取，可自行构建 |
| `FREE` | 免费使用，源代码未公开 |
| `FREEMIUM` | 提供免费档位或版本，升级、授权分成或专业套餐可能收费 |
| `PAID` | 需付费，一次性购买或订阅 |
| `WEB` | 在浏览器内运行，无需安装 |
| `AI` | 使用生成式人工智能 |

> 价格及许可条款会变化。清单反映资源收录时的信息；如果有所变化，欢迎[提交 PR](CONTRIBUTING.zh-CN.md)。使用素材前请核对提供方当前许可、商业用途及署名要求。

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="1-game-engines"></a>
## 1. 游戏引擎

> 将创意变成可运行的游戏。选定一个引擎，深入掌握，做出真正的作品。

<a name="11-general-purpose"></a>
### 1.1 通用引擎

- **[Adventure Game Studio](https://www.adventuregamestudio.co.uk)** – 经典的点击式冒险游戏引擎，至今仍蓬勃发展。 `OSS` `FREE`
- **[AppGameKit](https://www.appgamekit.com)** – 支持 BASIC 和 C++ 的跨平台引擎，可快速部署到设备。 `PAID`
- **[Armory](https://armory3d.org)** – 与 Blender 深度集成，可直接通过 Blender 节点系统导出完整游戏。 `OSS` `FREE`
- **[Bevy](https://bevyengine.org)** – 基于 ECS 架构的数据驱动 Rust 引擎，社区十分活跃。 `OSS` `FREE`
- **[Buildbox](https://buildbox.com)** – 面向超休闲手游的拖拽式游戏引擎。 `PAID`
- **[Cerberus X](https://github.com/PhilMoe/cerberus)** – 开源跨平台类 BASIC 语言及 2D 引擎，是 Monkey X 的继任者。 `OSS` `FREE`
- **[Cocos Creator](https://www.cocos.com/en/creator)** – 专用于 2D/3D 移动游戏和小游戏的开源引擎。 `OSS` `FREE`
- **[Construct 3](https://www.construct.net)** – 全程在浏览器中运行，以事件表实现无代码开发。 `FREEMIUM` `WEB`
- **[CopperCube](https://www.ambiera.com/coppercube/)** – 轻量易用的 3D 引擎，无需编程即可快速制作漫游场景和小游戏。 `FREEMIUM`
- **[CryEngine](https://www.cryengine.com)** – 《孤岛危机》采用的引擎，为独立开发者提供自愿定价的授权方案。 `FREEMIUM`
- **[ct.js](https://ctjs.rocks)** – 免费 2D 引擎，配有易用的 IDE，支持 JavaScript 和 TypeScript 脚本。 `OSS` `FREE`
- **[Defold](https://defold.com)** – 源自 King 团队、小巧且久经实战的免费 2D/3D 引擎，使用 Lua。 `FREE`
- **[Flax Engine](https://flaxengine.com)** – 现代 C#/C++ 引擎，可访问源代码，编辑器易于使用。 `FREE`
- **[Fyrox](https://fyrox.rs)** – Rust 游戏引擎，提供完整场景编辑器，支持 3D 与 2D。 `OSS` `FREE`
- **[GameMaker](https://gamemaker.io)** – 高效的 2D 引擎，支持 GML 和拖拽编辑，深受像素游戏开发者青睐。 `FREEMIUM`
- **[GameSalad](https://gamesalad.com)** – 面向 2D 手游的可视化无代码引擎。 `PAID`
- **[GDevelop](https://gdevelop.io)** – 开源无代码引擎，内置大量现成行为组件。 `OSS` `FREE`
- **[Godot Engine](https://godotengine.org)** – 完全免费的 2D/3D 引擎，支持 GDScript、C# 和 C++ 绑定，体积小巧。 `OSS` `FREE`
- **[microStudio](https://microstudio.dev)** – 支持多种语言的浏览器游戏引擎，适合 Game Jam 和教学。 `FREEMIUM` `WEB`
- **[O3DE](https://o3de.org)** – Linux 基金会支持的开源 3D 引擎，延续自 Amazon Lumberyard。 `OSS` `FREE`
- **[Roblox Studio](https://create.roblox.com)** – 使用 Lua 制作多人 3D 体验，并发布到 Roblox 平台。 `FREE`
- **[RPG Maker](https://www.rpgmakerweb.com)** – 历史悠久的 2D 角色扮演游戏制作系列，插件生态丰富。 `PAID`
- **[Solar2D](https://solar2d.com)** – 基于 Lua 的 2D 引擎（原 Corona SDK），支持即时真机预览。 `OSS` `FREE`
- **[Stride](https://www.stride3d.net)** – 开源 C# 引擎，拥有现代渲染器，前身为 Xenko。 `OSS` `FREE`
- **[Torque3D](https://torque3d.org)** – 历史悠久的开源 3D 引擎，拥有规模不大但忠实的社区。 `OSS` `FREE`
- **[Unity](https://unity.com)** – 广泛用于独立游戏和手游的引擎，拥有庞大素材生态，支持 C# 脚本。 `FREEMIUM`
- **[Unreal Engine](https://www.unrealengine.com)** – 拥有 3A 级渲染器与蓝图可视化脚本，采用分成式授权。 `FREEMIUM`
- **[Urho3D](https://urho3d.github.io)** – 轻量 C++ 2D/3D 引擎，API 简洁，提供多语言绑定。 `OSS` `FREE`
- **[Visionaire Studio](https://www.visionaire-studio.net)** – 带有可视化脚本界面的冒险游戏引擎。 `FREEMIUM`
- **[Wick Editor](https://www.wickeditor.com)** – 免费浏览器工具套件，用于制作游戏、动画和交互媒体。 `OSS` `WEB`

<a name="12-web-and-html5"></a>
### 1.2 Web 与 HTML5

- **[A-Frame](https://aframe.io)** – 基于 HTML 的声明式框架，用于 WebXR 和 3D 场景。 `OSS` `FREE` `WEB`
- **[Babylon.js](https://www.babylonjs.com)** – 面向 Web 的完整 3D 引擎，配有编辑器，支持 PBR、物理系统和 XR。 `OSS` `FREE` `WEB`
- **[Excalibur](https://excaliburjs.com)** – TypeScript 2D 引擎，场景和角色对象模型清晰。 `OSS` `FREE` `WEB`
- **[Heaps](https://heaps.io)** – 高性能 Haxe 引擎，已用于多款商业网页及移动游戏。 `OSS` `FREE`
- **[Impact](https://impactjs.com)** – 经典商业 JavaScript 引擎，仍值得借鉴其架构设计。 `PAID`
- **[Kaplay](https://kaplayjs.com)** – 易用的 JavaScript 游戏库（Kaboom.js 的继任者），API 设计富有趣味。 `OSS` `FREE` `WEB`
- **[Kha](https://kha.tech)** – Haxe 框架，可编译至 WebGL、Vulkan、Metal、Direct3D 及游戏主机平台。 `OSS` `FREE`
- **[melonJS](https://melonjs.org)** – 内置 Tiled 地图加载器的轻量 2D 引擎。 `OSS` `FREE` `WEB`
- **[OpenFL](https://www.openfl.org)** – 采用类似 Flash 的 API，可编译为 HTML5、原生应用、iOS 和 Android 版本。 `OSS` `FREE`
- **[p5.js](https://p5js.org)** – 创意编程库，适合快速原型、Game Jam 和生成艺术创作。 `OSS` `FREE` `WEB`
- **[Phaser](https://phaser.io)** – 开箱即用的 2D HTML5 游戏框架，拥有大量教程。 `OSS` `FREE` `WEB`
- **[PixiJS](https://pixijs.com)** – 高性能 2D WebGL/Canvas 渲染器，适合用作底层基础而非完整引擎。 `OSS` `FREE` `WEB`
- **[PlayCanvas](https://playcanvas.com)** – 云端 3D 编辑器与运行时，适合团队在浏览器中协作。 `FREEMIUM` `WEB`
- **[react-three-fiber](https://github.com/pmndrs/react-three-fiber)** – Three.js 的 React 渲染器，适合界面交互丰富的 3D 游戏。 `OSS` `FREE` `WEB`
- **[Three.js](https://threejs.org)** – WebGL/WebGPU 3D 领域事实上的标准库，有数千个示例可供学习。 `OSS` `FREE` `WEB`
- **[ThreeNative](https://threenative.com)** – 面向 AI 编程智能体的 Three.js 与 TypeScript 游戏框架，提供 MCP 服务端及试玩测试功能。 `OSS` `FREE` `WEB`

<a name="13-text-interactive-fiction-and-visual-novels"></a>
### 1.3 文字冒险、互动小说与视觉小说

- **[Adventuron](https://adventuron.io)** – 基于浏览器的 8 位复古风格文字冒险游戏创作系统。 `FREEMIUM` `WEB`
- **[Arcweave](https://arcweave.com)** – 支持导出至游戏引擎的协作式叙事设计工具。 `FREEMIUM`
- **[articy:draft](https://www.articy.com)** – 行业常用的叙事创作套件，支持流程与实体管理。 `PAID`
- **[Chat Mapper](https://www.chatmapper.com)** – 带模拟器的对话数据库工具，支持多种导出格式。 `FREEMIUM`
- **[ChoiceScript](https://www.choiceofgames.com/make-your-own-games/choicescript-intro/)** – Choice of Games 推出的简易脚本语言，用于制作选项驱动的互动小说。 `FREE`
- **[Dialogic](https://github.com/dialogic-godot/dialogic)** – Godot 的可视化对话与时间线编辑器。 `OSS` `FREE`
- **[Fungus](https://github.com/snozbot/fungus)** – 免费成熟的 Unity 叙事工具包，采用流程图创作方式。 `OSS` `FREE`
- **[Inform 7](https://ganelson.github.io/inform-website/)** – 互动小说自然语言解析工具，积累了大量历史作品。 `FREE`
- **[Ink](https://www.inklestudios.com/ink/)** – Inkle 开发的叙事脚本语言，可导出到 Unity、Godot 和 Web。 `OSS` `FREE`
- **[Inky](https://github.com/inkle/inky)** – Ink 官方编辑器，支持故事实时预览。 `OSS` `FREE`
- **[Naninovel](https://naninovel.com)** – 功能完整的 Unity 视觉小说框架，编辑器精良。 `PAID`
- **[OpenFMV](https://github.com/Sheldon23357/OpenFMV)** – 用于制作分支式互动电影的可视化编辑器，可导出 Windows 和 HTML5 游戏。 `OSS`
- **[Quest](https://textadventures.co.uk/quest)** – 免费的文字冒险游戏创作工具，提供可视化编辑器与网页播放器。 `FREEMIUM` `WEB`
- **[Ren'Py](https://www.renpy.org)** – 流行的视觉小说引擎，底层支持 Python 脚本。 `OSS` `FREE`
- **[Twine](https://twinery.org)** – 开源的分支叙事和超文本故事创作工具，可在浏览器中运行。 `OSS` `FREE` `WEB`
- **[Yarn Spinner](https://yarnspinner.dev)** – 适用于 Unity（及 C#）的对话系统，语法对编剧友好。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="2-frameworks-and-libraries"></a>
## 2. 框架与开发库

> 不需要完整的编辑器？这些框架提供窗口、游戏循环和输入，剩下的由你实现。

<a name="21-c-and-c"></a>
### 2.1 C 与 C++

- **[Allegro](https://liballeg.org)** – 历史悠久的经典游戏编程库，提供简洁的 C API。 `OSS` `FREE`
- **[bgfx](https://bkaradzic.github.io/bgfx/)** – 支持多种图形后端及着色器编译器的跨平台渲染库。 `OSS` `FREE`
- **[Diligent Engine](https://github.com/DiligentGraphics/DiligentEngine)** – 跨平台底层图形框架，支持 D3D11/12、Vulkan、Metal 与 WebGPU。 `OSS` `FREE`
- **[EnTT](https://github.com/skypjack/entt)** – 纯头文件式实体组件系统（ECS）库，应用于多款商业引擎。 `OSS` `FREE`
- **[Filament](https://github.com/google/filament)** – Google 面向移动和桌面的实时物理渲染（PBR）渲染器。 `OSS` `FREE`
- **[flecs](https://github.com/SanderMertens/flecs)** – 快速、功能丰富的 ECS，支持预制体、实体关系和查询语言。 `OSS` `FREE`
- **[GLFW](https://www.glfw.org)** – 轻量库，用于创建窗口和 OpenGL 上下文并处理输入。 `OSS` `FREE`
- **[Irrlicht](https://irrlicht.sourceforge.io)** – 小巧的 3D 引擎，具有简洁的 C++ API，支持软件渲染及 OpenGL/D3D 驱动。 `OSS` `FREE`
- **[Magnum](https://magnum.graphics)** – 注重 API 简洁性的现代 C++11 图形引擎。 `OSS` `FREE`
- **[NanoVG](https://github.com/memononen/nanovg)** – 基于 OpenGL 的 2D 抗锯齿矢量绘图库。 `OSS` `FREE`
- **[Ogre3D](https://www.ogre3d.org)** – 历史悠久的开源 3D 渲染引擎，采用场景图 API。 `OSS` `FREE`
- **[openFrameworks](https://openframeworks.cc)** – 面向艺术创作的 C++ 创意编程工具包，社区友好。 `OSS` `FREE`
- **[raylib](https://www.raylib.com)** – 简洁易用的 C 库，适合学习和原型开发，提供 60 多种语言的绑定。 `OSS` `FREE`
- **[SDL3](https://github.com/libsdl-org/SDL)** – 为数千款游戏提供跨平台窗口、输入、音频及 GPU 访问的底层接口。 `OSS` `FREE`
- **[SFML](https://www.sfml-dev.org)** – 易用的 C++ 多媒体库，包含图形、音频、网络和窗口模块。 `OSS` `FREE`
- **[sokol](https://github.com/floooh/sokol)** – 由单头文件 C 库组成，覆盖图形、音频、应用和计时，适合小型原生游戏。 `OSS` `FREE`

<a name="22-c-and-net"></a>
### 2.2 C# 与 .NET

- **[FNA](https://fna-xna.github.io)** – 对 XNA4 的高精度重新实现，是多款商业游戏移植的基础。 `OSS` `FREE`
- **[Foster](https://github.com/FosterFramework/Foster)** – 基于 MonoGame 的小巧易用的 2D C# 框架。 `OSS` `FREE`
- **[MonoGame](https://www.monogame.net)** – XNA 的开源延续版本，可运行于桌面、移动端及游戏主机。 `OSS` `FREE`
- **[Nez](https://github.com/prime31/Nez)** – 面向 MonoGame 的功能丰富的 2D 框架，包含 ECS、物理和 UI。 `OSS` `FREE`
- **[OpenTK](https://opentk.net)** – .NET 的 OpenGL、OpenAL 和输入绑定，附带小型游戏窗口辅助组件。 `OSS` `FREE`
- **[Silk.NET](https://dotnet.github.io/Silk.NET/)** – 现代 .NET 绑定库，涵盖 OpenGL、Vulkan、OpenAL、SDL 等接口。 `OSS` `FREE`
- **[Veldrid](https://github.com/veldrid/veldrid)** – 底层、可移植的 .NET 图形 API 抽象层。 `OSS` `FREE`

<a name="23-rust"></a>
### 2.3 Rust

- **[bracket-lib](https://github.com/amethyst/bracket-lib)** – 专注 Roguelike 游戏的工具包，涵盖终端、寻路及各类实用功能。 `OSS` `FREE`
- **[ggez](https://ggez.rs)** – 受 LÖVE 启发的轻量 2D 游戏框架。 `OSS` `FREE`
- **[Macroquad](https://macroquad.rs)** – 简洁高效的 2D/3D 框架，编译迅速，支持 WASM。 `OSS` `FREE`
- **[Piston](https://www.piston.rs)** – 由小巧可组合的 Rust crate 构成的模块化游戏引擎生态。 `OSS` `FREE`

<a name="24-lua-python-and-haxe"></a>
### 2.4 Lua、Python 与 Haxe

- **[Arcade](https://api.arcade.academy)** – 现代 Python 2D 库，采用 OpenGL 渲染，API 对初学者友好。 `OSS` `FREE`
- **[HaxeFlixel](https://haxeflixel.com)** – 拥有丰富标准库的 2D 引擎，支持网页及原生平台。 `OSS` `FREE`
- **[Kivy](https://kivy.org)** – 面向桌面和移动端的跨平台 Python UI 与游戏框架。 `OSS` `FREE`
- **[KorGE](https://korge.org)** – 基于 Kotlin Multiplatform 的 2D 游戏引擎，采用现代协程 API。 `OSS` `FREE`
- **[LÖVE](https://love2d.org)** – 简明易用的 Lua 2D 框架，堪称 Game Jam 的经典利器。 `OSS` `FREE`
- **[Panda3D](https://www.panda3d.org)** – 拥有多年商业应用历史的 Python/C++ 完整 3D 引擎。 `OSS` `FREE`
- **[pygame-ce](https://pyga.me)** – Pygame 的社区版，包含性能修复并持续活跃维护。 `OSS` `FREE`
- **[Pygame](https://github.com/pygame/pygame)** – 经典 Python 游戏库，也是许多新手程序员的入门选择。 `OSS` `FREE`
- **[pyglet](https://pyglet.org)** – 纯 Python 窗口与多媒体库，无外部依赖。 `OSS` `FREE`

<a name="25-java-go-dart-and-friends"></a>
### 2.5 Java、Go、Dart 等

- **[Bonfire](https://bonfire-engine.github.io)** – 基于 Flame 的 RPG 游戏开发框架。 `OSS` `FREE`
- **[Ebitengine](https://ebitengine.org)** – 极简 Go 语言 2D 引擎，只需导入一个包即可使用。 `OSS` `FREE`
- **[Flame](https://flame-engine.org)** – Flutter 的游戏引擎，一次编写即可运行在移动端、Web 和桌面。 `OSS` `FREE`
- **[jMonkeyEngine](https://jmonkeyengine.org)** – 开源 Java 3D 引擎，提供场景图与 SDK。 `OSS` `FREE`
- **[libGDX](https://libgdx.com)** – 功能强大的 Java/Kotlin 框架，覆盖桌面、Android、iOS 和 Web。 `OSS` `FREE`
- **[LWJGL](https://www.lwjgl.org)** – Java 的 OpenGL、Vulkan、OpenAL 与 GLFW 底层绑定。 `OSS` `FREE`
- **[Oak](https://github.com/oakmound/oak)** – Go 游戏引擎，内置场景栈和事件系统。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="3-2d-art-and-pixel-art"></a>
## 3. 2D 美术与像素画

> 精灵、瓦片、角色立绘、UI：游戏开发的许多工作都离不开这些工具。

<a name="31-pixel-art-editors"></a>
### 3.1 像素画编辑器

- **[Arcade Image Converter](https://arcadeimageconverter.org/pixel-art-tools)** – 免费浏览器工具集，支持像素画缩放、精灵图集拆分与打包、提取调色板及导出 MakeCode Arcade 精灵。 `FREE` `WEB`
- **[Aseprite](https://www.aseprite.org)** – 行业热门像素画工具，支持图层、洋葱皮、标签、瓦片集和强大的命令行接口。 `PAID` `OSS`
- **[GrafX2](https://gitlab.com/GrafX2/grafx2)** – 受 Deluxe Paint 启发的免费像素绘画软件。 `OSS` `FREE`
- **[GraphicsGale](https://graphicsgale.com/us/)** – 历史悠久的像素画与动画编辑器，现已免费。 `FREE`
- **[Gridwright](https://gridwright.dev/)** – 提供 41 款浏览器工具，处理瓦片集、自动瓦片、精灵图集、调色板、地图和位图字体，并附有 148 个素材包。 `PAID` `WEB`
- **[Hexels](https://marmoset.co/hexels/)** – 基于网格的矢量绘图工具，适合等距视角和六边形像素风格。 `PAID`
- **[LibreSprite](https://libresprite.github.io)** – 源于 Aseprite 最后一个开源版本的免费分支，仍在活跃维护。 `OSS` `FREE`
- **[MotifSmith](https://motifsmith.com/pixel-art-dithering-tool)** – 完全在浏览器本地运行的像素画编辑器，支持 Bayer/Atkinson 抖色及无损整数倍、Scale2x 精灵放大。 `FREE` `WEB`
- **[Piskel](https://www.piskelapp.com)** – 极简在线像素编辑器和精灵动画制作工具。 `OSS` `FREE` `WEB`
- **[Pixel Composer](https://github.com/Ttanasart-pt/Pixel-Composer)** – 基于节点的程序化工具，用于生成像素画和像素动画。 `OSS` `FREE`
- **[PixelArtHive](https://pixelarthive.com/)** – 将图片转换成网格可控的像素画，无模糊缩放精灵，全部处理在浏览器内完成。 `FREE` `WEB`
- **[Pixelorama](https://github.com/Orama-Interactive/Pixelorama)** – 免费的跨平台像素画编辑器，支持动画和无限画布。 `OSS` `FREE`
- **[PixelOver](https://pixelover.io)** – 将 3D 渲染图、视频和高分辨率美术图转成动态像素画。 `PAID`
- **[Pro Motion NG](https://www.cosmigo.com/)** – 功能深入的像素画工具，提供高级抖色、明暗处理和瓦片功能。 `PAID`
- **[Pyxel Edit](https://pyxeledit.com)** – 像素画编辑器，瓦片制作与动画工作流尤为出色。 `PAID`
- **[Sprite Fusion](https://www.spritefusion.com)** – 免费在线瓦片地图及精灵图集编辑器，支持导出 Tiled 格式。 `FREEMIUM` `WEB`
- **[Tilesetter](https://www.tilesetter.org)** – 用少量手绘素材生成完整瓦片集和自动拼接瓦片。 `PAID`
- **[Spritemo](https://spritemo.com/)** – AI 像素画与 2D 动态精灵图集生成器，可为独立游戏引擎导出角色一致的多帧动画。 `FREEMIUM` `WEB`

<a name="32-digital-painting-and-illustration"></a>
### 3.2 数字绘画与插画

- **[Adobe Photoshop](https://www.adobe.com/products/photoshop.html)** – 位图编辑、概念设计及纹理制作的行业标准工具。 `PAID`
- **[Affinity Photo](https://affinity.serif.com/photo/)** – 一次性付费的专业照片编辑软件。 `PAID`
- **[Clip Studio Paint](https://www.clipstudio.net)** – 深受插画师和漫画家喜爱的创作软件，线条及网点工具出色。 `PAID`
- **[FireAlpaca](https://firealpaca.com)** – 轻量免费绘画软件，常用于漫画与精灵素材创作。 `FREE`
- **[GIMP](https://www.gimp.org)** – 经典开源图像编辑与修图软件。 `OSS` `FREE`
- **[Krita](https://krita.org)** – 免费专业数字绘画软件，拥有出色的笔刷引擎和动画功能。 `OSS` `FREE`
- **[MediBang Paint](https://medibangpaint.com)** – 免费的云端绘画应用，支持跨设备同步。 `FREE`
- **[MyPaint](https://mypaint.app)** – 无干扰绘画软件，提供无限画布。 `OSS` `FREE`
- **[Paint.NET](https://www.getpaint.net)** – 功能超出预期的免费 Windows 图像编辑器，适合快速处理纹理。 `FREE`
- **[Photopea](https://www.photopea.com)** – 兼容 PSD 的免费图像编辑器，完全在浏览器中运行。 `FREEMIUM` `WEB`
- **[Procreate](https://procreate.com)** – 深受概念设计师喜爱的 iPad 绘画应用。 `PAID`
- **[Rebelle](https://www.escapemotions.com/products/rebelle/)** – 模拟真实水彩及墨水物理效果的绘画软件。 `PAID`

<a name="33-vector-ui-and-icon-design"></a>
### 3.3 矢量图、UI 与图标设计

- **[Adobe Illustrator](https://www.adobe.com/products/illustrator.html)** – 矢量美术、标志及 UI 素材制作的行业标准工具。 `PAID`
- **[Affinity Designer](https://affinity.serif.com/designer/)** – 集专业矢量与位图设计于一身，无需订阅。 `PAID`
- **[Boxy SVG](https://boxy-svg.com)** – 界面简洁的 SVG 编辑器，可在浏览器或桌面运行。 `FREEMIUM` `WEB`
- **[Figma](https://www.figma.com)** – 协作式 UI/UX 设计工具，适合制作 HUD、菜单和设计文档。 `FREEMIUM` `WEB`
- **[Graphite](https://graphite.rs)** – 采用 Rust 开发的开源 2D 矢量与位图编辑器。 `OSS` `FREE` `WEB`
- **[Inkscape](https://inkscape.org)** – 功能完备的开源 SVG 编辑器。 `OSS` `FREE`
- **[Penpot](https://penpot.app)** – 可自主部署的开源设计与原型制作平台。 `OSS` `FREE` `WEB`
- **[SVG-Edit](https://github.com/SVG-Edit/svgedit)** – 快速、无依赖的在线 SVG 编辑器，可嵌入其他工具。 `OSS` `FREE` `WEB`
- **[Vectr](https://vectr.com)** – 免费简易矢量编辑器，适合快速制作图标和 UI 元素。 `FREE` `WEB`

<a name="34-sprite-animation-and-skeletal-tools"></a>
### 3.4 精灵动画与骨骼工具

- **[Adobe Animate](https://www.adobe.com/products/animate.html)** – Flash 的后继软件，用于交互式 2D 动画和游戏。 `PAID`
- **[Animate4Me](https://animate4me.com)** – 将文字提示或图像转为可直接用于游戏图标、物体及角色的 Spine 4.2 动画。 `PAID` `WEB` `AI`
- **[Cartoon Animator](https://www.reallusion.com/cartoon-animator/)** – 借助动作库快速制作 2D 角色动画。 `PAID`
- **[Creature](https://creature.kestrelmoon.com)** – 支持程序化变形和网格变形的动画工具。 `PAID`
- **[DragonBones](https://dragonbones.github.io)** – 免费的 2D 骨骼动画工具，包含编辑器及开放的运行时。 `OSS` `FREE`
- **[Live2D Cubism](https://www.live2d.com/en/cubism/)** – 基于分层图像的 2D 角色动画，常用于视觉小说及虚拟主播建模。 `FREEMIUM`
- **[LoopWeave](https://loopweave.wisedove512.chatgpt.site/)** – 按整数像素速度驱动 PNG 图层滚动，并导出循环精灵图集。 `FREE` `WEB`
- **[Moho](https://moho.lostmarble.com)** – 2D 绑定及动画制作套件，拥有强大的骨骼与物理工具。 `PAID`
- **[OpenToonz](https://opentoonz.github.io)** – 吉卜力工作室曾采用的专业 2D 动画套件。 `OSS` `FREE`
- **[Pencil2D](https://www.pencil2d.org)** – 简洁的手绘动画工具，适合逐帧创作。 `OSS` `FREE`
- **[PerchPins](https://perchpins.mythic-emu-4290.chatgpt.site/en)** – 为 Godot 4 的 AnimatedSprite2D 添加特定姿态的挂接点，使道具随翻转和帧顺序调整。 `FREEMIUM`
- **[Rive](https://rive.app)** – 面向游戏和应用的交互式矢量动画工具，由状态机驱动。 `FREEMIUM` `WEB`
- **[Spine](https://esotericsoftware.com)** – 2D 骨骼动画行业标准工具，为各类引擎提供运行时。 `PAID`
- **[Spriter](https://brashmonkey.com)** – 价格亲民、易于上手的剪切式动画制作工具。 `PAID`
- **[SpriteStudio](https://www.webtech.co.jp/eng/spritestudio/)** – 2D 动画工具，支持骨骼、网格、粒子及多种引擎运行时。 `FREEMIUM`
- **[Synfig Studio](https://www.synfig.org)** – 基于矢量的 2D 动画工具，支持补间动画工作流。 `OSS` `FREE`
- **[Toon Boom Harmony](https://www.toonboom.com/products/harmony)** – 面向专业动画工作室的 2D 动画制作流程套件。 `PAID`

<a name="35-sprite-sheets-and-texture-atlases"></a>
### 3.5 精灵图集与纹理图集

- **[FrameSprite](https://www.framesprite.com/)** – 在线精灵图集切分和打包、瓦片地图制作及 AI 2D 精灵图集生成工具。 `FREEMIUM` `WEB` `AI`
- **[Free Texture Packer](https://free-tex-packer.com)** – 免费开源的纹理图集打包工具，提供网页应用与命令行接口。 `OSS` `FREE` `WEB`
- **[Image Splitter Sprite Sheet Splitter](https://www.image-splitter.com/sprite-sheet-splitter/)** – 在线工具，可依瓦片尺寸、偏移量和间距将规则精灵图集切成透明 PNG 帧。 `FREE` `WEB`
- **[Leshy SpriteSheet Tool](https://www.leshylabs.com/apps/sstool/)** – 用于打包和切分精灵图集的在线工具。 `FREE` `WEB`
- **[LibGDX TexturePacker](https://libgdx.com/wiki/tools/texture-packer)** – 内置纹理图集打包工具，支持九宫格切片和去除空白。 `OSS` `FREE`
- **[ShoeBox](https://renderhjs.net/shoebox/)** – 基于 Adobe AIR 的精灵提取、打包和切分工具。 `FREE`
- **[SpriteAI Sprite Sheet Maker](https://spriteai.io/sprite-sheet-maker)** – 浏览器本地 PNG 帧打包工具，支持数字顺序排序、可见内容底部对齐及纹理图集 JSON 导出。 `FREE` `WEB`
- **[SpriteIlluminator](https://www.codeandweb.com/spriteilluminator)** – 为 2D 精灵生成法线贴图，实现动态光照。 `PAID`
- **[spritesmith](https://github.com/twolfson/spritesmith)** – 用于构建流程的 Node.js 精灵图集生成器。 `OSS` `FREE`
- **[TexturePacker](https://www.codeandweb.com/texturepacker)** – 标杆级精灵图集工具，为各类引擎提供导出功能。 `PAID`

<a name="36-palettes-colour-and-contrast"></a>
### 3.6 调色板、色彩与对比度

- **[Adobe Color](https://color.adobe.com)** – 基于色轮的调色板工具，同时提供色彩趋势及无障碍检查功能。 `FREE` `WEB`
- **[Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/)** – 模拟色觉障碍，检查画面可读性。 `FREE` `WEB`
- **[ColorBox](https://colorbox.io)** – 根据曲线生成色阶和无障碍友好的渐变。 `FREE` `WEB`
- **[Color Hunt](https://colorhunt.co)** – 精选四色调色板，适用于 UI 和美术设计。 `FREE` `WEB`
- **[Colormind](http://colormind.io)** – 利用机器学习生成调色板，可锁定喜欢的颜色。 `FREE` `WEB`
- **[Coolors](https://coolors.co)** – 快速调色板生成器，附带对比度和无障碍检查。 `FREEMIUM` `WEB`
- **[Image Color Picker](https://imagecolorpicker.com)** – 直接从参考图片提取十六进制色值。 `FREE` `WEB`
- **[Lospec](https://lospec.com)** – 像素艺术资源中心，包含数千套调色板、教程及调色板编辑器。 `FREE` `WEB`
- **[Paletton](https://paletton.com)** – 围绕色彩理论设计的经典配色方案工具。 `FREE` `WEB`
- **[Picular](https://picular.co)** – 按关键词搜索色彩，快速制作氛围调色板。 `FREE` `WEB`
- **[WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)** – 依据 WCAG 检验文本及 UI 的对比度。 `FREE` `WEB`

<a name="37-image-optimisation-and-conversion"></a>
### 3.7 图像优化与格式转换

- **[Basis Universal](https://github.com/BinomialLLC/basis_universal)** – 高压缩率 GPU 纹理格式，可在运行时转码。 `OSS` `FREE`
- **[CloudConvert](https://cloudconvert.com)** – 几乎支持任何素材格式的转换服务，提供自动化 API。 `FREEMIUM` `WEB`
- **[Compressonator](https://gpuopen.com/compressonator/)** – AMD 的纹理压缩和分析套件，支持 BCn、ASTC 及 ETC。 `OSS` `FREE`
- **[crunch](https://github.com/richgel999/crunch)** – 面向 DXT/ETC 的高级有损纹理压缩工具。 `OSS` `FREE`
- **[DDS Tools](https://ddstools.com/)** – 免费 DDS 查看器，支持检查 mipmap 和通道，以及本地纹理转换。 `FREEMIUM` `WEB`
- **[ezgif](https://ezgif.com)** – 支持 GIF、APNG 和 WebP 转换及裁剪的在线工具箱。 `FREE` `WEB`
- **[gifsicle](https://www.lcdf.org/gifsicle/)** – 命令行 GIF 优化与处理工具。 `OSS` `FREE`
- **[GraphicsMagick](http://www.graphicsmagick.org)** – 更轻量、更快速的 ImageMagick 分支，尤其适合批量任务。 `OSS` `FREE`
- **[ImageMagick](https://imagemagick.org)** – 批量格式转换、缩放及合成的全能图像处理工具。 `OSS` `FREE`
- **[ImageOptim](https://imageoptim.com)** – 拖拽即可使用的 Mac 应用，自动调用多种无损优化器。 `OSS` `FREE`
- **[KTX-Software](https://github.com/KhronosGroup/KTX-Software)** – Khronos 为 KTX2 纹理容器提供的工具及库。 `OSS` `FREE`
- **[libvips](https://www.libvips.org)** – 速度极快的按需图像处理库。 `OSS` `FREE`
- **[oxipng](https://github.com/shssoichiro/oxipng)** – 面向 CI 流程的高速多线程无损 PNG 优化器。 `OSS` `FREE`
- **[Photo Tool Shed WebP to PNG](https://phototoolshed.com/webp-to-png/)** – 在浏览器中将 WebP 转为 PNG，无需上传。 `FREE` `WEB`
- **[pngquant](https://pngquant.org)** – 保留透明通道的有损 PNG 压缩器，精灵图集压缩效果显著。 `OSS` `FREE`
- **[sharp](https://sharp.pixelplumbing.com)** – 基于 libvips 的 Node.js 图像处理库，适合素材流水线。 `OSS` `FREE`
- **[Squoosh](https://squoosh.app)** – Google 的在线图像压缩工具，支持并排预览效果。 `OSS` `FREE` `WEB`
- **[SVGO](https://github.com/svg/svgo)** – 用于构建流程的 Node.js SVG 优化器。 `OSS` `FREE`
- **[SVGOMG](https://jakearchibald.github.io/svgomg/)** – 基于 SVGO 的易用在线界面，支持实时预览。 `OSS` `FREE` `WEB`
- **[TinyPNG](https://tinypng.com)** – 利用智能量化缩小 PNG 和 JPEG 文件的在线服务。 `FREEMIUM` `WEB`
- **[UMD SVG to PNG Converter](https://umd.designoasisco.com/tools/svg-to-png)** – 在浏览器中将 SVG 转为 PNG，文件仅在本地处理，无需上传或注册。 `FREE` `WEB`

<a name="38-fonts-and-typography"></a>
### 3.8 字体与排版

- **[Birdfont](https://birdfont.org)** – 易用的字体编辑器，可创建和编辑字形。 `OSS` `FREE`
- **[BMFont](https://www.angelcode.com/products/bmfont/)** – 游戏开发常用的经典位图字体生成器。 `FREE`
- **[Calligraphr](https://www.calligraphr.com)** – 将你的手写字转化为可用字体。 `FREEMIUM` `WEB`
- **[DaFont](https://www.dafont.com)** – 大型免费及共享字体档案库。 `FREE` `WEB`
- **[FontForge](https://fontforge.org)** – 功能完备的开源字体编辑器及格式转换工具。 `OSS` `FREE`
- **[Fontsource](https://fontsource.org)** – 可自行托管的开源字体包，适用于 Web 和应用构建。 `OSS` `FREE` `WEB`
- **[Font Squirrel](https://www.fontsquirrel.com)** – 精选免费字体库，附带网页字体生成器。 `FREE` `WEB`
- **[Fontstruct](https://fontstruct.com)** – 在浏览器中用几何模块搭建字体。 `FREE` `WEB`
- **[Glyphr Studio](https://www.glyphrstudio.com)** – 面向初学者的免费在线字体设计器。 `OSS` `FREE` `WEB`
- **[Google Fonts](https://fonts.google.com)** – 提供 1500 多个开放许可字体家族，均可免费用于商业游戏。 `FREE` `WEB`
- **[SnowB](https://www.snowb.org)** – 现代位图字体制作工具，支持特效、阴影及描边。 `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="4-3d-art-and-modeling"></a>
## 4. 3D 美术与建模

> 网格、雕刻、纹理、绑定、导出，涵盖引擎之外的 3D 制作流程。

<a name="41-modeling-and-sculpting"></a>
### 4.1 建模与雕刻

- **[Autodesk 3ds Max](https://www.autodesk.com/products/3ds-max/)** – 环境建模与关卡美术制作的常用软件。 `PAID`
- **[Autodesk Maya](https://www.autodesk.com/products/maya/)** – 在 3A 游戏制作流程中用于动画和角色绑定的强大工具。 `PAID`
- **[Blender](https://www.blender.org)** – 免费的完整 3D 创作套件，涵盖建模、雕刻、动画、特效及视频剪辑。 `OSS` `FREE`
- **[Cinema 4D](https://www.maxon.net/en/cinema-4d)** – 深受动态图形设计师喜爱，建模流程易于上手。 `PAID`
- **[Dust3D](https://dust3d.org)** – 开源工具，可快速为简单 3D 模型进行骨骼绑定与纹理制作。 `OSS` `FREE`
- **[Houdini](https://www.sidefx.com)** – 程序化建模、模拟与特效工具，并提供免费的 Apprentice 版本。 `FREEMIUM`
- **[MeshSprout](https://meshsprout.com/)** – 在线 AI 3D 游戏素材工作室，将概念图转为已绑定的角色、道具及可用于 Unity 的资源包。 `FREEMIUM` `WEB`
- **[Modo](https://www.foundry.com/products/modo)** – 以建模为核心的 3D 软件，提供强大的细分曲面与 UV 工具。 `PAID`
- **[Plasticity](https://www.plasticity.xyz)** – 类似 CAD 的建模体验，并提供适合游戏美术的导出流程。 `PAID`
- **[SketchUp](https://www.sketchup.com)** – 容易上手的建筑建模与场景白盒制作工具。 `FREEMIUM`
- **[Wings 3D](http://www.wings3d.com)** – 轻量、操作舒适的盒式建模工具，适合快速塑形。 `OSS` `FREE`
- **[Womp](https://womp.com)** – 浏览器中的软体与团块建模工具，适合创作风格化道具。 `FREEMIUM` `WEB`
- **[ZBrush](https://www.maxon.net/en/zbrush)** – 角色及高面数细节雕刻的行业标准软件。 `PAID`

<a name="42-texturing-and-materials"></a>
### 4.2 纹理与材质

- **[3D-Coat](https://3dcoat.com)** – 集体素雕刻、重拓扑和手绘纹理于一体。 `PAID`
- **[ArmorLab](https://armorlab.org)** – 开源 AI 纹理生成和材质转换工具。 `OSS` `FREE`
- **[ArmorPaint](https://armorpaint.org)** – 开源、GPU 加速的 PBR 纹理绘制工具。 `OSS` `FREE`
- **[AwesomeBump](https://github.com/kmkolasinski/AwesomeBump)** – 免费工具，从单张图像生成法线、高光和环境光遮蔽（AO）贴图。 `OSS` `FREE`
- **[Filter Forge](https://www.filterforge.com)** – 基于节点的纹理与滤镜生成器，拥有庞大的资源库。 `PAID`
- **[Knald](https://knaldtech.com)** – 高质量的 GPU 加速贴图烘焙工具。 `PAID`
- **[Laigter](https://azagaya.itch.io/laigter)** – 专为 2D 精灵打造的免费法线贴图生成器。 `OSS` `FREE`
- **[Mari](https://www.foundry.com/products/mari)** – 面向电影和 3A 游戏的高分辨率纹理绘制软件。 `PAID`
- **[Marmoset Toolbag](https://marmoset.co/toolbag/)** – 支持烘焙、纹理制作以及高品质实时模型展示。 `PAID`
- **[Materialize](https://boundingboxsoftware.com/materialize/)** – 免费工具，可从一张照片生成完整的 PBR 材质贴图组。 `FREE`
- **[Material Maker](https://www.materialmaker.org)** – 免费的节点式程序化纹理生成器，与 Godot 生态联系紧密。 `OSS` `FREE`
- **[NormalMap-Online](https://cpetry.github.io/NormalMap-Online/)** – 无需安装即可在浏览器中生成法线贴图。 `OSS` `FREE` `WEB`
- **[Quixel Mixer](https://quixel.com/mixer)** – 免费材质混合及制作工具，集成 Megascans。 `FREE`
- **[ShaderMap](https://shadermap.com)** – 从图片程序化生成贴图，提供免费版本。 `FREEMIUM`
- **[Substance 3D Designer](https://www.adobe.com/products/substance3d-designer.html)** – 基于节点的程序化材质创作工具。 `PAID`
- **[Substance 3D Painter](https://www.adobe.com/products/substance3d-painter.html)** – PBR 纹理绘制的行业标准软件。 `PAID`
- **[Substance 3D Sampler](https://www.adobe.com/products/substance3d-sampler.html)** – 快速将照片和扫描素材转化为材质。 `PAID`
- **[xNormal](https://xnormal.net)** – 久经实战的免费法线及环境光遮蔽（AO）贴图烘焙工具。 `FREE`

<a name="43-voxel-and-blocky-art"></a>
### 4.3 体素与方块艺术

- **[Crocotile 3D](https://crocotile3d.com)** – 利用平面的 2D 瓦片搭建 3D 场景，实现复古 2.5D 观感。 `PAID`
- **[Goxel](https://goxel.xyz)** – 开源体素编辑器，支持导出多种格式。 `OSS` `FREE`
- **[MagicaVoxel](https://ephtracy.github.io)** – 广受欢迎的免费体素编辑器，配有路径追踪渲染器。 `FREE`
- **[Qubicle](https://www.minddesk.com)** – 商业体素制作工具，拥有清晰的游戏素材工作流。 `PAID`
- **[Sprytile](https://github.com/Sprytile/Sprytile)** – Blender 插件，用于绘制基于瓦片的 3D 关卡。 `OSS` `FREE`
- **[vengi](https://vengi-voxel.github.io/vengi/)** – 开源体素编辑器及文件格式工具箱。 `OSS` `FREE`
- **[VoxelShop](https://github.com/simlu/voxelshop)** – 免费的体素编辑器，支持骨骼绑定与动画。 `FREE`

<a name="44-rigging-character-animation-and-mocap"></a>
### 4.4 骨骼绑定、角色动画与动作捕捉

- **[AccuRIG](https://actorcore.reallusion.com/auto-rig)** – 针对类人网格模型的免费自动骨骼绑定工具。 `FREE`
- **[ActorCore](https://actorcore.reallusion.com)** – 大型动捕与角色素材商店，提供免费样例。 `FREEMIUM`
- **[Auto-Rig Pro](https://blendermarket.com/products/auto-rig-pro)** – 广受欢迎的 Blender 插件，可快速制作适用于游戏的角色绑定。 `PAID`
- **[Cascadeur](https://cascadeur.com)** – AI 辅助关键帧动画工具，可生成符合物理规律的自然姿势。 `FREEMIUM`
- **[Character Creator](https://www.reallusion.com/character-creator/)** – 完整的角色创作流程，支持骨骼绑定和混合形状（Blendshape）。 `PAID`
- **[Daz Studio](https://www.daz3d.com)** – 免费的角色摆姿与渲染工作室，附带付费素材商店。 `FREEMIUM`
- **[DeepMotion](https://www.deepmotion.com)** – 通过视频实现 AI 动作捕捉和人体追踪。 `FREEMIUM`
- **[MakeHuman](http://www.makehumancommunity.org)** – 开源参数化人体角色生成器。 `OSS` `FREE`
- **[MB-Lab](https://github.com/animate1978/MB-Lab)** – Blender 插件，用于创建写实人体角色。 `OSS` `FREE`
- **[MetaHuman](https://metahuman.unrealengine.com)** – Unreal 提供的免费高精度数字人制作工具。 `FREE`
- **[Mixamo](https://www.mixamo.com)** – 免费自动骨骼绑定工具，附带可直接使用的类人角色动画库。 `FREE` `WEB`
- **[Move.ai](https://www.move.ai)** – 利用多部手机摄像头进行无标记动作捕捉。 `PAID`
- **[Plask](https://plask.ai)** – 在浏览器中通过单段视频实现动捕，并导出到游戏引擎。 `FREEMIUM` `WEB`
- **[Rokoko](https://www.rokoko.com)** – 价格亲民的动捕服及基于视频的 AI 动作捕捉工具。 `PAID`
- **[VRM / UniVRM](https://vrm.dev)** – 开放的虚拟形象格式以及 Unity 配套工具，适合虚拟主播风格角色。 `OSS` `FREE`
- **[Xsens](https://www.movella.com)** – 专业惯性动作捕捉硬件与软件。 `PAID`

<a name="45-3d-utilities-and-converters"></a>
### 4.5 3D 实用工具与格式转换

- **[Assimp](https://github.com/assimp/assimp)** – 用于加载和转换 40 多种 3D 文件格式的库。 `OSS` `FREE`
- **[BlenderKit](https://www.blenderkit.com)** – 在 Blender 中直接搜索并拖入素材。 `FREEMIUM`
- **[Draco](https://github.com/google/draco)** – Google 的 3D 网格几何数据压缩库。 `OSS` `FREE`
- **[FBX2glTF](https://github.com/facebookincubator/FBX2glTF)** – Facebook 推出的 FBX 转 glTF 命令行工具。 `OSS` `FREE`
- **[glTF-Transform](https://github.com/donmccurdy/glTF-Transform)** – 强大的 glTF 编辑、优化与检查命令行工具。 `OSS` `FREE`
- **[glTF Validator](https://github.com/KhronosGroup/glTF-Validator)** – 在导入引擎前发现格式错误的 glTF 素材。 `OSS` `FREE`
- **[glTF Viewer](https://gltf-viewer.donmccurdy.com)** – 支持拖拽加载的 glTF 文件 PBR 预览器。 `FREE` `WEB`
- **[Instant Meshes](https://github.com/wjakob/instant-meshes)** – 为扫描或雕刻得到的网格快速执行自动重拓扑。 `OSS` `FREE`
- **[Kit glTF Extension Checker](https://kit.chcbz.net/tools/gltf-required-extension-receiver-check/)** – 模型导入前，比较其依赖的 glTF 扩展与目标引擎所支持的扩展。 `OSS` `WEB`
- **[MeshLab](https://www.meshlab.net)** – 开源网格处理工具，支持清理、重新网格化和简化。 `OSS` `FREE`
- **[meshoptimizer](https://github.com/zeux/meshoptimizer)** – 网格简化、顶点缓存优化，以及 `gltfpack` 压缩命令行工具。 `OSS` `FREE`
- **[obj2gltf](https://github.com/CesiumGS/obj2gltf)** – 在命令行中将 OBJ 模型转换成 glTF/GLB。 `OSS` `FREE`
- **[Online 3D Viewer](https://3dviewer.net)** – 无需安装即可预览 STL、OBJ、glTF 等格式。 `OSS` `FREE` `WEB`
- **[OpenUSD](https://openusd.org)** – 开放的通用场景描述（USD）格式，用于数字内容创作工具间的数据交换。 `OSS` `FREE`
- **[three.js editor](https://threejs.org/editor/)** – 浏览器 3D 场景编辑器，支持 glTF 导出。 `OSS` `FREE` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="5-vfx-shaders-and-rendering"></a>
## 5. 视觉特效、着色器与渲染

> 火花、烟雾、水流、辉光，游戏的视觉表现力从这里开始。

<a name="51-shader-playgrounds-and-editors"></a>
### 5.1 着色器实验场与编辑器

- **[Bonzomatic](https://github.com/Gargaj/Bonzomatic)** – Demoscene 竞赛中使用的实时着色器编程工具。 `OSS` `FREE`
- **[glsl-sandbox](http://glslsandbox.com)** – 浏览器内极简经典的 GLSL 实验场。 `FREE` `WEB`
- **[glslViewer](https://github.com/patriciogonzalezvivo/glslViewer)** – 命令行 GLSL 查看器，便于快速迭代着色器。 `OSS` `FREE`
- **[Godot Shaders](https://godotshaders.com)** – 由社区维护的 Godot 着色器库，可直接复制使用。 `FREE` `WEB`
- **[ISF](https://isf.video)** – 交互式着色器格式，用于 VJ 软件的现场视觉效果。 `OSS` `FREE`
- **[KodeLife](https://hexler.net/kodelife)** – 实时着色器编辑器，支持实时 MIDI 与音频输入。 `PAID`
- **[LYGIA](https://lygia.xyz)** – 跨语言着色器函数库，提供 GLSL、WGSL、Metal 和 HLSL 的可复用函数。 `OSS` `FREE` `WEB`
- **[SHADERed](https://shadered.org)** – 完整的着色器 IDE，支持调试、缓冲区和插件。 `OSS` `FREE`
- **[shaderLABS](https://shaderlabs.org)** – 面向 Minecraft 着色器开发者的 Wiki 和 Discord 社区，技术文档优秀。 `FREE` `WEB`
- **[Shader Park](https://shaderpark.com)** – 使用 JavaScript 编写 3D 着色器，API 易于上手。 `OSS` `FREE` `WEB`
- **[Shadertoy](https://www.shadertoy.com)** – 大型在线着色器社区，拥有数千个可直接运行的 GLSL 示例。 `FREE` `WEB`
- **[The Book of Shaders](https://thebookofshaders.com)** – 循序渐进的片元着色器入门指南。 `FREE` `WEB`

<a name="52-particle-systems-and-vfx-authoring"></a>
### 5.2 粒子系统与特效制作

- **[After Effects](https://www.adobe.com/products/aftereffects.html)** – 用于宣传片和过场动画的动态图形及 2D 视觉特效合成工具。 `PAID`
- **[Effekseer](https://effekseer.github.io/en/)** – 免费的开源粒子特效编辑器，为多种游戏引擎提供运行时。 `OSS` `FREE`
- **[EmberGen](https://jangafx.com/software/embergen/)** – 实时模拟流体、烟雾和火焰，并烘焙成序列帧图集。 `PAID`
- **[Godot GPUParticles](https://docs.godotengine.org/en/stable/tutorials/3d/particles/index.html)** – 内置 GPU 粒子系统，带有可视化过程材质编辑器。 `OSS` `FREE`
- **[Niagara](https://dev.epicgames.com/documentation/en-us/unreal-engine/niagara-visual-effects-system-in-unreal-engine)** – Unreal 基于节点的视觉特效系统，用于粒子及模拟效果。 `FREE`
- **[Notch](https://www.notch.one)** – 面向现场表演和交互内容的实时动态图形及视觉特效工具。 `PAID`
- **[OpenVFX](https://openvfx.ai/)** – 面向 Canvas 和 WebGL 上的 JavaScript/TypeScript 游戏，提供可自定义的爆炸、法术和天气效果。 `OSS`
- **[Particle Designer](https://www.71squared.com/particledesigner)** – macOS 粒子特效编辑器，可导出 plist 和精灵图集。 `PAID`
- **[Pipflare](https://pipflare-studio.bloomy-jam-0752.chatgpt.site/)** – 面向 2D 游戏的在线工具，可导出像素风精灵图集和配套 WAV 音效。 `FREEMIUM` `WEB`
- **[PixelFx Studio](https://pixelfx.io)** – 在线工作室，提供 245 套 MIT 许可的像素特效图集、274 个 CC0 复古音效及 108 个 WebGL2 着色器。 `FREE` `WEB`
- **[PopcornFX](https://www.popcornfx.com)** – 用于 3A 级项目制作的高性能粒子特效中间件。 `FREEMIUM`
- **[SpriteMancer](https://spritemancer.com)** – 为 2D 精灵制作粒子、流体和拖影特效，支持节点图和精灵图集导出。 `PAID`
- **[TimelineFX](https://www.rigzsoft.co.uk)** – 带有丰富预设库的粒子编辑器，提供引擎导出功能。 `PAID`
- **[TouchDesigner](https://derivative.ca)** – 基于节点的实时视觉编程工具，适用于交互装置。 `FREEMIUM`
- **[Unity VFX Graph](https://unity.com/visual-effect-graph)** – Unity 基于节点的 GPU 粒子系统。 `FREE`
- **[vvvv](https://vvvv.org)** – 面向实时图形的混合式可视化及文本编程环境。 `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="6-level-design-and-world-building"></a>
## 6. 关卡设计与世界构建

> 从 16×16 像素的瓦片网格，到 64 平方公里的开放世界。

<a name="61-2d-tilemap-and-level-editors"></a>
### 6.1 2D 瓦片地图与关卡编辑器

- **[Border Kit for Tiled](https://frenkitchio.itch.io/border-kit-for-tiled)** – Python 命令行工具，可扩展 PNG 瓦片边缘并更新外部 TSX 文件，同时保留瓦片 ID 和元数据。 `PAID`
- **[Dungeon Scrawl](https://www.dungeonscrawl.com)** – 快速绘制地牢地图并导出图片的在线工具。 `FREE` `WEB`
- **[LDtk](https://ldtk.io)** – 现代、易用的关卡编辑器，支持自动图层、实体及 JSON 格式。 `OSS` `FREE`
- **[OGMO Editor 3](https://ogmo-editor-3.github.io)** – 轻量且高度可定制的关卡编辑器，支持自定义实体导出。 `OSS` `FREE`
- **[Tiled](https://www.mapeditor.org)** – 通用瓦片地图编辑器，可导出至各类游戏引擎。 `OSS` `FREE`

<a name="62-3d-level-design-and-csg"></a>
### 6.2 3D 关卡设计与构造实体几何（CSG）

- **[Godot CSG](https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html)** – Godot 内置构造实体几何（CSG）节点，用于快速搭建关卡白盒。 `OSS` `FREE`
- **[Gunkata](https://github.com/GunkataMod/gunkata)** – 面向《Pistol Whip》的 AI 辅助自定义关卡制作及 Mod 工具包。 `OSS` `AI`
- **[NetRadiant](https://netradiant.gitlab.io)** – GtkRadiant 的社区分支，适用于 Quake 和 id Tech 地图。 `OSS` `FREE`
- **[ProBuilder](https://unity.com/features/probuilder)** – 在 Unity 编辑器中直接制作关卡原型并编辑 UV。 `FREE`
- **[RealtimeCSG](https://github.com/LogicalError/realtime-CSG-for-unity)** – Unity 内部免费的构造实体几何建模工具。 `OSS` `FREE`
- **[SabreCSG](https://github.com/sabresaurus/SabreCSG)** – 另一款可靠的 Unity CSG 关卡设计扩展。 `OSS` `FREE`
- **[TrenchBroom](https://trenchbroom.github.io)** – 出色的笔刷式关卡编辑器，适合 Quake 风格的几何场景。 `OSS` `FREE`

<a name="63-terrain-and-world-generation"></a>
### 6.3 地形与世界生成

- **[Gaea](https://www.quadspinner.com)** – 基于节点的地形生成工具，侵蚀模拟效果出色。 `PAID`
- **[Gaia](https://www.procedural-worlds.com)** – Unity 地形、生物群系及地形印章制作工具包。 `PAID`
- **[LRD Living World Bundle](https://lost-rabbit-digital.itch.io/lrd-living-world-bundle)** – 面向 Godot 4 的流式开放世界地形与野生动物资源，含 11 种生物群系和 54 种动物。 `PAID`
- **[MapMagic](https://gitlab.com/denispahunov/mapmagic)** – Unity 的节点式无限地形生成工具。 `PAID`
- **[Terragen](https://planetside.co.uk)** – 用于过场动画和背景的照片级真实地形及大气效果工具。 `PAID`
- **[Voxel Plugin](https://voxelplugin.com)** – Unreal Engine 的体素地形及破坏效果插件。 `FREEMIUM`
- **[World Creator](https://www.world-creator.com)** – GPU 加速的实时地形与景观生成器。 `PAID`
- **[World Machine](https://www.world-machine.com)** – 经典程序化地形创作工具，内置强大的侵蚀滤镜。 `FREEMIUM`

<a name="64-tabletop-rpg-and-world-maps"></a>
### 6.4 桌游、RPG 与世界地图

- **[Azgaar's Fantasy Map Generator](https://azgaar.github.io/Fantasy-Map-Generator/)** – 免费的程序化世界地图生成器，可生成文化、政体与河流。 `OSS` `FREE` `WEB`
- **[Campaign Cartographer](https://www.profantasy.com)** – 历史悠久的桌游战役地图制作软件。 `PAID`
- **[Dungeondraft](https://dungeondraft.net)** – 桌游战斗地图制作工具，支持自动生成墙体和光照。 `PAID`
- **[Flowscape](https://www.flowscape.se)** – 快速搭建并渲染风格化 3D 景观。 `PAID`
- **[Inkarnate](https://inkarnate.com)** – 带有大量素材的在线奇幻地图制作工具。 `FREEMIUM` `WEB`
- **[VTTSmith](https://vttsmith.com/)** – 在线虚拟桌游角色标记制作器，包含 85 款透明边框、WebM 动态状态光环、Foundry ZIP 包及 300 DPI 可打印立绘。 `FREEMIUM` `WEB`
- **[Watabou's Procgen Mansion](https://watabou.itch.io/procgen-mansion)** – 为 RPG 生成精细的豪宅平面布局。 `FREE` `WEB`
- **[Wonderdraft](https://www.wonderdraft.net)** – 漂亮的奇幻地图制作工具，支持笔刷和海岸线生成。 `PAID`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="7-audio-and-music"></a>
## 7. 音频与音乐

> 声音占游戏体验的重要一半，这些工具就是为这部分制作而准备的。

<a name="71-daws-and-music-production"></a>
### 7.1 数字音频工作站与音乐制作

- **[Ableton Live](https://www.ableton.com)** – 电子音乐和游戏作曲者喜爱的 Session 视图工作流。 `PAID`
- **[Ardour](https://ardour.org)** – 用于录音和混音的开源数字音频工作站（DAW）。 `OSS` `FREE`
- **[Audiotool](https://www.audiotool.com)** – 完全在浏览器中运行的音乐制作工作室。 `FREEMIUM` `WEB`
- **[Bespoke](https://www.bespokesynth.com)** – 倡导自由接线、即插即玩的模块化数字音频工作站。 `OSS` `FREE`
- **[Bitwig Studio](https://www.bitwig.com)** – 采用模块化设计、强调调制功能的现代 DAW。 `PAID`
- **[Cakewalk](https://www.bandlab.com/products/cakewalk)** – BandLab 提供的完全免费专业 Windows DAW。 `FREE`
- **[ChucK](https://chuck.stanford.edu)** – 用于实时声音合成、严格控制时序的编程语言。 `OSS` `FREE`
- **[Cubase](https://www.steinberg.net/cubase/)** – 历史悠久的专业 DAW，具有强大的 MIDI 工具。 `PAID`
- **[FL Studio](https://www.image-line.com)** – 以 Pattern 为核心的音乐制作套件，提供终身免费更新。 `PAID`
- **[LilyPond](https://lilypond.org)** – 基于文本的乐谱排版工具，输出适合出版的精美乐谱。 `OSS` `FREE`
- **[LMMS](https://lmms.io)** – 免费且对初学者友好的 DAW，内置合成器及采样。 `OSS` `FREE`
- **[Logic Pro](https://www.apple.com/logic-pro/)** – Apple 的完整作曲与混音环境。 `PAID`
- **[MuseScore](https://musescore.org)** – 免费的乐谱编辑软件，支持作曲和乐谱打印。 `OSS` `FREE`
- **[Pure Data](https://puredata.info)** – 用于音频处理和合成的可视化编程工具。 `OSS` `FREE`
- **[Reaper](https://www.reaper.fm)** – 轻量、可编写脚本的 DAW，提供无时间限制的试用许可。 `PAID`
- **[Sonic Pi](https://sonic-pi.net)** – 面向现场演出及教学的代码式音乐创作环境。 `OSS` `FREE`
- **[SuperCollider](https://supercollider.github.io)** – 用于算法声音创作的编程语言及运行环境。 `OSS` `FREE`
- **[VCV Rack](https://vcvrack.com)** – Eurorack 风格的模块化合成器，适合声音设计实验。 `FREEMIUM`

<a name="72-chiptune-trackers-and-retro-sound"></a>
### 7.2 芯片音乐、Tracker 与复古音色

- **[BeepBox](https://www.beepbox.co)** – 在线芯片音乐草稿工具，可即时生成分享链接。 `OSS` `FREE` `WEB`
- **[Bosca Ceoil](https://boscaceoil.net)** – Terry Cavanagh 创作的极简易用循环乐段制作器。 `OSS` `FREE`
- **[DefleMask](https://www.deflemask.com)** – 多音源芯片 Tracker，可为真实复古硬件导出音乐。 `FREEMIUM`
- **[FamiTracker](http://famitracker.com)** – 经典 NES/红白机音乐 Tracker。 `FREE`
- **[Furnace](https://github.com/tildearrow/furnace)** – 大型多系统芯片音乐 Tracker，支持数十种音源芯片。 `OSS` `FREE`
- **[hUGETracker](https://github.com/SuperDisk/hUGETracker)** – Game Boy 音乐 Tracker，提供便捷的导出流程。 `OSS` `FREE`
- **[JummBox](https://jummb.us)** – BeepBox 的分支，提供更多乐器及高级功能。 `OSS` `FREE` `WEB`
- **[MilkyTracker](https://milkytracker.org)** – FastTracker II 的忠实跨平台复刻。 `OSS` `FREE`
- **[Musagi](http://www.drpetter.se/project_musagi.html)** – 由 sfxr 作者制作的免费模块化合成器及音序器。 `FREE`
- **[OpenMPT](https://openmpt.org)** – 现代编辑功能完善的模块音乐 Tracker。 `OSS` `FREE`
- **[Orca](https://hundredrabbits.itch.io/orca)** – 独特的实时编程音序器，适合探索涌现式音乐。 `FREEMIUM`
- **[Renoise](https://www.renoise.com)** – 工作流精良的现代商业 Tracker。 `PAID`
- **[Strudel](https://strudel.cc)** – 在浏览器中实时编程音乐模式（TidalCycles 的移植版）。 `OSS` `FREE` `WEB`
- **[SunVox](https://warmplace.ru/soft/sunvox/)** – 小巧的模块化 Tracker/合成器，可在包括掌机在内的多种设备上运行。 `FREEMIUM`

<a name="73-sound-effect-generators"></a>
### 7.3 音效生成器

- **[as3sfxr](https://www.superflashbros.net/as3sfxr/)** – Flash 时代的 sfxr 移植版，仍适合快速制作短促电子音效。 `FREE` `WEB`
- **[Bfxr](https://www.bfxr.net)** – sfxr 增强版，包含更多参数、预设及导出方式。 `FREE` `WEB`
- **[ChipTone](https://sfbgames.itch.io/chiptone)** – 易用的程序化音效生成器，提供丰富预设库。 `FREE` `WEB`
- **[jfxr](https://jfxr.frozenfractal.com)** – 基于 JavaScript 的 sfxr 分支，界面清晰，支持可复现的随机种子。 `OSS` `FREE` `WEB`
- **[jsfxr](https://sfxr.me)** – 在浏览器中使用经典 sfxr，适合快速获得复古音效。 `OSS` `FREE` `WEB`
- **[LabChirp](https://www.labchirp.com)** – Windows 工具，用于设计多层次的复古音效。 `FREE`
- **[rFXGen](https://github.com/raysan5/rfxgen)** – raylib 作者制作的小型跨平台音效生成器。 `OSS` `FREE`
- **[sfxr](http://www.drpetter.se/project_sfxr.html)** – DrPetter 创作的原版工具，开创了这一类程序化复古音效生成器。 `FREE`
- **[SoundFXGen](https://soundfxgen.com/)** – 根据文字生成短脚步声、UI 点击声及环境声，仅供个人和非商业游戏原型使用。 `FREEMIUM` `AI` `WEB`

<a name="74-free-sound-and-music-libraries"></a>
### 7.4 免费音效与音乐素材库

- **[99Sounds](https://99sounds.org)** – 为声音设计师精选的免费采样包。 `FREE`
- **[BBC Sound Effects](https://sound-effects.bbcrewind.co.uk)** – 数千条 BBC 档案录音，可免费用于个人和教育用途。 `FREE` `WEB`
- **[Cozy Arcade SFX](https://github.com/engincanklmci/cozy-arcade-sfx)** – 24 个 CC0 街机及 UI 音效，采用单个 NumPy 脚本生成，AI 辅助制作，以 16 位 WAV 提供。 `OSS` `FREE`
- **[DailySounds](https://dailysounds.org/sounds)** – 免费游戏及视频音效库，覆盖 UI 点击、脚步与环境声，提供 MP3、WAV 或 OGG，无需注册。 `FREE` `WEB`
- **[Freesound](https://freesound.org)** – 庞大的社区录音素材库，采用知识共享（CC）许可。 `FREE` `WEB`
- **[Kenney Audio](https://kenney.nl/assets/category:Audio)** – 经典 Kenney 风格的现成游戏音效和短音乐。 `FREE`
- **[Looperman](https://www.looperman.com)** – 来自音乐制作人社区的免费循环片段及清唱素材。 `FREE` `WEB`
- **[Mixkit](https://mixkit.co/free-sound-effects/)** – 适用于游戏和视频的免费音效及音乐片段。 `FREE` `WEB`
- **[No Kings Music](https://nokingsmusic.com/)** – 免版税的游戏宣传片与过场配乐，其中 40 首免费曲目需注册并署名。 `FREEMIUM` `WEB`
- **[Pixabay Sound Effects](https://pixabay.com/sound-effects/)** – 提供宽松许可的免费音效及音乐。 `FREE` `WEB`
- **[Sonniss GDC Game Audio Bundle](https://sonniss.com/gameaudiogdc)** – 每届 GDC 发布数 GB 免版税专业音效素材。 `FREE`
- **[SoundBible](https://soundbible.com)** – 简易分类的免费音效合集。 `FREE` `WEB`
- **[ZapSplat](https://www.zapsplat.com)** – 大型免费音效与音乐素材库，授权等级清晰。 `FREEMIUM` `WEB`

<a name="75-audio-middleware-and-engines"></a>
### 7.5 音频中间件与引擎

- **[CRI ADX2](https://www.criware.com/en/products/adx2.html)** – 广泛用于日本主机游戏的音频中间件。 `PAID`
- **[FMOD](https://www.fmod.com)** – 流行的游戏音频中间件，支持事件、混音和数字信号处理（DSP）。 `FREEMIUM`
- **[Godot Audio](https://docs.godotengine.org/en/stable/tutorials/audio/index.html)** – Godot 内置音频总线、效果器及定位音频。 `OSS` `FREE`
- **[libsoundio](http://libsound.io)** – 用于实时软件的跨平台音频输入输出库。 `OSS` `FREE`
- **[miniaudio](https://miniaud.io)** – 单文件 C 语言音频播放及录制库。 `OSS` `FREE`
- **[OpenAL Soft](https://openal-soft.org)** – 跨平台 3D 音频 API 实现，供多种引擎使用。 `OSS` `FREE`
- **[PortAudio](https://www.portaudio.com)** – 可移植的音频输入输出库，是众多音频工具的基础。 `OSS` `FREE`
- **[Resonance Audio](https://resonance-audio.github.io/resonance-audio/)** – Google 面向 VR 和 3D 声音的空间音频 SDK。 `OSS` `FREE`
- **[SoLoud](https://solhsa.com/soloud/)** – 小巧易用的 C++ 音频引擎，支持多个后端。 `OSS` `FREE`
- **[Steam Audio](https://valvesoftware.github.io/steam-audio/)** – 免费游戏空间音频工具，支持 HRTF 和声音遮挡。 `OSS` `FREE`
- **[Superpowered](https://superpowered.com)** – 面向移动游戏的低延迟音频 SDK。 `FREEMIUM`
- **[Wwise](https://www.audiokinetic.com)** – 3A 级音频中间件，与各大游戏引擎深度集成。 `FREEMIUM`

<a name="76-voice-dialogue-and-speech"></a>
### 7.6 人声、对白与语音

- **[Adobe Podcast Enhance](https://podcast.adobe.com/enhance)** – 一键净化语音，改善噪声较重的录音。 `FREEMIUM` `WEB`
- **[Altered Studio](https://www.altered.ai)** – 角色配音用的变声及语音到语音转换工具。 `FREEMIUM` `AI`
- **[Auphonic](https://auphonic.com)** – 自动音量平衡、降噪和响度归一化。 `FREEMIUM`
- **[Bark](https://github.com/suno-ai/bark)** – 用于语音、音乐及音效的开放式生成音频模型。 `OSS` `FREE` `AI`
- **[Coqui TTS](https://github.com/coqui-ai/TTS)** – 开源文字转语音及声音克隆工具包。 `OSS` `FREE` `AI`
- **[ElevenLabs](https://elevenlabs.io)** – 支持声音克隆和多语言输出的高质量 AI 语音生成工具。 `FREEMIUM` `AI`
- **[iZotope RX](https://www.izotope.com/en/products/rx.html)** – 音频修复及对白净化的行业标准工具。 `PAID`
- **[Kits.ai](https://www.kits.ai)** – 面向音乐和角色声音创作的语音模型及转换工具。 `FREEMIUM` `AI`
- **[NPC Voice Kit for Godot](https://zxiikyo.itch.io/npc-voice-kit-for-godot)** – 将对话 CSV 生成合成语音 WAV，供 Godot 原型使用，提供免费演示版。 `PAID` `AI`
- **[Piper TTS](https://github.com/rhasspy/piper)** – 快速、离线的神经网络文字转语音工具，对硬件要求不高。 `OSS` `FREE` `AI`
- **[Respeecher](https://www.respeecher.com)** – 用于影视和游戏的语音转换工具，以匹配表演。 `PAID` `AI`
- **[RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)** – 流行的开源语音转换界面。 `OSS` `FREE` `AI`

<a name="77-audio-editing-analysis-and-utilities"></a>
### 7.7 音频编辑、分析及实用工具

- **[A Sound Effect](https://www.asoundeffect.com)** – 面向游戏声音设计师的博客、播客和交易市场。 `FREE` `WEB`
- **[Audacity](https://www.audacityteam.org)** – 快速编辑音效时常用的免费音频编辑器。 `OSS` `FREE`
- **[FFmpeg](https://ffmpeg.org)** – 在命令行转换、裁剪、编码各种音视频格式。 `OSS` `FREE`
- **[MiConvert WEM Converter](https://miconvert.com/en/wem-to-mp3)** – 通过 vgmstream 在线将 Wwise 的 .wem 游戏音频转换为 MP3、WAV、OGG 或 FLAC。 `FREEMIUM` `WEB`
- **[Ocenaudio](https://www.ocenaudio.com)** – 快速易用的音频编辑器，支持效果实时预览。 `FREE`
- **[Sonic Visualiser](https://github.com/sonic-visualiser/sonic-visualiser)** – 可视化及分析音频，排查时序和频率问题。 `OSS` `FREE`
- **[SoX](https://sox.sourceforge.net)** – 命令行音频处理工具箱，适合批量转换及应用效果。 `OSS` `FREE`
- **[Spek](https://www.spek.cc)** – 快速查看频谱图，检查音频质量。 `OSS` `FREE`
- **[TwistedWave](https://twistedwave.com)** – 用于批量加工音频的 Mac 及浏览器编辑器，处理速度快。 `FREEMIUM`
- **[Wavosaur](https://www.wavosaur.com)** – 小巧免费的 Windows 音频编辑器，支持 VST。 `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="8-assets-textures-and-icons"></a>
## 8. 素材、纹理与图标

> 寻找免费及付费的美术、模型、材质和图标素材，发布前请确认授权适用于你的项目。

<a name="81-general-game-asset-libraries"></a>
### 8.1 通用游戏素材库

- **[CraftPix](https://craftpix.net)** – 专业制作的 2D 游戏素材，其中许多免费提供。 `FREEMIUM` `WEB`
- **[CSAF Core Systems Asset Factory](https://csassetfactory.com/)** – 工作室素材目录，涵盖瓦片集、精灵包、音效、音乐、UI 套件及 PSX 风格低多边形 3D 素材，提供免费样包。 `FREEMIUM` `AI`
- **[Fab](https://fab.com)** – Epic 旗下统一素材交易市场，涵盖 Unreal、Unity 和 UEFN 资源。 `FREEMIUM` `WEB`
- **[GameArt2D](https://www.gameart2d.com)** – 价格亲民的付费及免费 2D 美术包，包括瓦片集、精灵和背景。 `FREEMIUM`
- **[GameDev Market](https://www.gamedevmarket.net)** – 2D、3D、音频及 GUI 素材的交易市场。 `PAID` `WEB`
- **[Godot Asset Library](https://godotengine.org/asset-library/asset)** – Godot 插件、模板及工具的官方资源库。 `FREE` `WEB`
- **[itch.io Game Assets](https://itch.io/game-assets)** – 大型素材交易市场，拥有丰富的免费及随意定价资源。 `FREEMIUM` `WEB`
- **[Kenney](https://kenney.nl)** – 数千套免费且风格统一的 2D/3D 游戏素材及音频包。 `FREE` `WEB`
- **[OpenGameArt](https://opengameart.org)** – 大型社区自由授权游戏美术和音频素材档案库。 `FREE` `WEB`
- **[Synty Store](https://syntystore.com)** – 风格统一的低多边形美术包，广泛用于独立 3D 游戏。 `PAID`
- **[Unity Asset Store](https://assetstore.unity.com)** – Unity 庞大的素材、工具和扩展交易市场。 `FREEMIUM` `WEB`

<a name="82-3d-model-libraries"></a>
### 8.2 3D 模型库

- **[3D Warehouse](https://3dwarehouse.sketchup.com)** – SketchUp 规模庞大的用户贡献模型库。 `FREE` `WEB`
- **[Blend Swap](https://blendswap.com)** – 社区贡献的 Blender 场景及模型库。 `FREE` `WEB`
- **[CGTrader](https://www.cgtrader.com)** – 模型交易市场，拥有丰富的可直接用于游戏的免费模型。 `FREEMIUM` `WEB`
- **[Free3D](https://free3d.com)** – 免费 3D 模型库，覆盖多种格式和类别。 `FREEMIUM` `WEB`
- **[Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets)** – 用于测试渲染器及导入器的参考模型。 `OSS` `FREE`
- **[Poly Haven](https://polyhaven.com)** – 高质量 CC0 HDRI 环境贴图、纹理及模型。 `FREE` `WEB`
- **[Poly Pizza](https://poly.pizza)** – 搜索数千个免费低多边形模型，并直接导出到引擎。 `FREE` `WEB`
- **[Quaternius](https://quaternius.com)** – 精美免费的低多边形模型及动画包，采用 CC0 许可。 `FREE` `WEB`
- **[Sketchfab](https://sketchfab.com)** – 大型 3D 模型库，拥有丰富的免费及知识共享许可素材。 `FREEMIUM` `WEB`
- **[The Models Resource](https://www.models-resource.com)** – 从游戏中提取的模型，适合学习研究；务必仔细核查授权。 `FREE` `WEB`
- **[ThreeDee](https://www.threedee.design/)** – 适用于 Blender 的风格化已绑定 3D 角色及模块化素材包。 `PAID` `WEB`
- **[TurboSquid](https://www.turbosquid.com)** – 大型专业 3D 模型市场，附有免费精选资源。 `FREEMIUM` `WEB`

<a name="83-textures-materials-and-hdris"></a>
### 8.3 纹理、材质与 HDRI

- **[3DTextures.me](https://3dtextures.me)** – 定期更新的免费无缝 PBR 材质。 `FREE` `WEB`
- **[ambientCG](https://ambientcg.com)** – 数千套 CC0 PBR 材质、HDRI 环境贴图及贴花。 `FREE` `WEB`
- **[cgbookcase](https://cgbookcase.com)** – 精选 CC0 PBR 纹理合集。 `FREE` `WEB`
- **[FreePBR](https://freepbr.com)** – 面向个人爱好及商业项目的免费 PBR 材质下载。 `FREEMIUM` `WEB`
- **[Poliigon](https://www.poliigon.com)** – 高品质 PBR 纹理、模型与 HDRI，提供免费样例。 `PAID`
- **[ShareTextures](https://www.sharetextures.com)** – 免费的 CC0 PBR 材质与模型。 `FREE` `WEB`
- **[Texture Ninja](https://texture.ninja)** – 数千张 CC0 摄影纹理，无需注册。 `FREE` `WEB`
- **[textures.com](https://www.textures.com)** – 庞大的摄影纹理库，提供每日免费额度。 `FREEMIUM` `WEB`

<a name="84-icons-ui-kits-and-interface-assets"></a>
### 8.4 图标、UI 套件及界面素材

- **[Flaticon](https://www.flaticon.com)** – 大型图标库，署名即可按相应许可免费使用。 `FREEMIUM` `WEB`
- **[Font Awesome](https://fontawesome.com)** – 经典图标字体与 SVG 集合，提供免费档位。 `FREEMIUM` `WEB`
- **[Game-icons.net](https://game-icons.net)** – 4000 多个专为游戏设计的免费统一风格 SVG 图标。 `OSS` `FREE` `WEB`
- **[Heroicons](https://heroicons.com)** – Tailwind 团队绘制的 SVG 图标。 `OSS` `FREE` `WEB`
- **[IconKitchen](https://icon.kitchen)** – 为各平台生成启动器图标和自适应图标。 `FREE` `WEB`
- **[Icons8](https://icons8.com)** – 大型图标、插画及 UI 音效资源库，提供免费档位。 `FREEMIUM` `WEB`
- **[Lucide](https://lucide.dev)** – 简洁统一的开源图标集，提供各框架对应的软件包。 `OSS` `FREE` `WEB`
- **[Material Symbols](https://fonts.google.com/icons)** – Google 的可变图标字体，可免费用于各种用途。 `FREE` `WEB`
- **[SVG Repo](https://www.svgrepo.com)** – 超过 30 万个开放许可 SVG 素材，附带内置编辑器。 `FREE` `WEB`
- **[The Noun Project](https://thenounproject.com)** – 社区图标库，适用于 UI 和世界观示意图。 `FREEMIUM` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="9-animation-cinematics-and-video"></a>
## 9. 动画、过场动画与视频

> 分镜、过场动画、宣传片，这些都是玩家留下深刻印象的地方。

<a name="91-storyboarding-and-previsualisation"></a>
### 9.1 分镜与预演

- **[Boords](https://boords.com)** – 面向团队的在线协作分镜制作工具。 `FREEMIUM` `WEB`
- **[Shot Designer](https://www.hollywoodcamerawork.com/shot-designer.html)** – 规划机位调度与灯光布置示意图。 `FREEMIUM`
- **[Storyboarder](https://wonderunit.com/storyboarder/)** – 免费分镜应用，支持镜头时长设置与动态分镜播放。 `OSS` `FREE`

<a name="92-in-engine-cinematics"></a>
### 9.2 引擎内过场动画

- **[GDrama](https://github.com/moraguma/GDrama)** – Godot 的过场动画编排工具，采用时间线式编辑器。 `OSS` `FREE`
- **[Godot AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)** – 通过状态机进行动画混合、过渡及驱动。 `OSS` `FREE`
- **[Unity Timeline](https://docs.unity3d.com/Manual/com.unity.timeline.html)** – 在 Unity 中直接编排动画、音频与摄像机。 `FREE`
- **[Unreal Sequencer](https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematics-and-movie-making-in-unreal-engine)** – 影视化过场编辑器，支持摄像机、轨道及视频渲染。 `FREE`

<a name="93-video-editing-trailers-and-motion-graphics"></a>
### 9.3 视频剪辑、宣传片及动态图形

- **[Adobe Premiere Pro](https://www.adobe.com/products/premiere.html)** – 用于宣传片和开发日志的行业标准非线性剪辑软件。 `PAID`
- **[Aegisub](https://aegisub.org)** – 高级字幕与卡拉 OK 时间轴编辑器。 `OSS` `FREE`
- **[Artlist](https://artlist.io)** – 面向创作者的音乐及音效授权服务。 `PAID`
- **[CapCut](https://www.capcut.com)** – 快速免费的剪辑工具，适合制作短视频社交营销素材。 `FREEMIUM` `WEB`
- **[Cavalry](https://cavalry.scenegroup.co)** – 程序化动态图形设计工具，提供免费档位。 `FREEMIUM`
- **[DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve)** – 免费专业视频剪辑软件，集成 Fusion 合成和 Fairlight 音频制作。 `FREEMIUM`
- **[Epidemic Sound](https://www.epidemicsound.com)** – 订阅制音乐与音效服务，授权范围覆盖可变现的游戏宣传片。 `PAID`
- **[Formatide Motion Sequence to PNG](https://formatide.com/motion-sequence-to-png)** – 将选定视频帧合并为单张 PNG，便于查看试玩录像中的动作变化，全程在浏览器内运行。 `FREE` `WEB`
- **[Jitter](https://www.jitter.video)** – 简洁高效的在线动态图形设计工具。 `FREEMIUM` `WEB`
- **[Kdenlive](https://kdenlive.org)** – 成熟的开源视频编辑器，支持 Linux、Windows 及 macOS。 `OSS` `FREE`
- **[Motion Canvas](https://motioncanvas.io)** – 使用 TypeScript 创建程序化动画，适合技术讲解视频。 `OSS` `FREE`
- **[OBS Studio](https://obsproject.com)** – 免费的录屏与直播工具，适合制作开发日志、演示和试玩录像。 `OSS` `FREE`
- **[Remotion](https://www.remotion.dev)** – 利用 React 创建视频，适合自动生成更新日志视频和宣传素材。 `FREEMIUM`
- **[Shotcut](https://shotcut.org)** – 免费跨平台视频编辑器，支持大量文件格式。 `OSS` `FREE`
- **[Spline](https://spline.design)** – 在线 3D 设计与动画工具，适合网页和 UI 动效。 `FREEMIUM` `WEB`
- **[Subtitle Edit](https://www.nikse.dk/subtitleedit)** – 免费字幕编辑器，支持同步、翻译及 OCR。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="10-narrative-dialogue-and-writing"></a>
## 10. 叙事、对白与写作

> 世界、角色、设定，以及玩家真正读到的每一句文字。

> 寻找叙事引擎（Twine、Ink、Ren'Py）？参见 [1.3 文字冒险、互动小说与视觉小说](#13-text-interactive-fiction-and-visual-novels)。

<a name="101-world-building-and-story-planning"></a>
### 10.1 世界观构建与故事规划

- **[Aeon Timeline](https://www.aeontimeline.com)** – 用于管理复杂时间线连续性的时间轴软件。 `PAID`
- **[Bibisco](https://bibisco.com)** – 小说写作应用，提供结构化的角色及场景管理。 `FREEMIUM`
- **[Campfire Writing](https://www.campfirewriting.com)** – 模块化创作套件，用于规划角色、时间线与魔法体系。 `FREEMIUM`
- **[Fantasy Name Generators](https://www.fantasynamegenerators.com)** – 源源不断地提供角色、地点与物品的命名灵感。 `FREE` `WEB`
- **[Kanka](https://kanka.io)** – 开源 RPG 战役及虚构世界管理工具。 `OSS` `FREE` `WEB`
- **[LegendKeeper](https://legendkeeper.com)** – 精美高效的 Wiki 式团队世界观构建设计工具。 `FREEMIUM`
- **[Manuskript](https://www.theologeek.ch/manuskript/)** – 开源写作工具，支持大纲及雪花写作法。 `OSS` `FREE`
- **[Notebook.ai](https://www.notebook.ai)** – 用于追踪角色、物品及地点的智能笔记本。 `FREEMIUM` `WEB`
- **[Notion](https://www.notion.so)** – 在同一工作空间中灵活管理文档、数据库和路线图。 `FREEMIUM` `WEB`
- **[Obsidian](https://obsidian.md)** – 本地优先的 Markdown 知识库，支持关系图谱，适合整理世界观设定集。 `FREEMIUM`
- **[Plottr](https://plottr.com)** – 可视化时间线与情节规划工具，适合故事及分支叙事。 `PAID`
- **[Scrivener](https://www.literatureandlatte.com/scrivener/overview)** – 长篇写作环境，提供软木板视图及快照。 `PAID`
- **[Story Loom](https://hannes-software.com/story-loom/)** – 为过场动画剧本选配本地声音，在正式请配音演员录制前试听对白。 `FREEMIUM`
- **[World Anvil](https://www.worldanvil.com)** – 百科全书式世界构建工具，支持时间线、地图及家族树。 `FREEMIUM` `WEB`
- **[yWriter](https://www.spacejock.com/yWriter7.html)** – 免费小说创作软件，侧重场景与章节管理。 `FREE`

<a name="102-writing-assistants-and-language-tools"></a>
### 10.2 写作助手与语言工具

- **[DeepL](https://www.deepl.com)** – 高质量机器翻译工具，适合制作本地化初稿。 `FREEMIUM` `WEB`
- **[ImagineYourBook](https://www.imagineyourbook.com)** – AI 根据简报起草 5000 至 12 万词的书稿，提供系列故事设定集，适合世界观书籍及衍生小说。 `PAID` `AI` `WEB`
- **[LanguageTool](https://languagetool.org)** – 开源语法及文风检查工具，支持离线使用。 `FREEMIUM` `WEB`
- **[Logseq](https://logseq.com)** – 开源大纲编辑器及个人知识库。 `OSS` `FREE`
- **[MarkText](https://github.com/marktext/marktext)** – 免费、无干扰的 Markdown 编辑器。 `OSS` `FREE`
- **[NovelAI](https://novelai.net)** – 订阅制 AI 故事及图像生成工具，侧重叙事创作。 `PAID` `AI`
- **[Sudowrite](https://www.sudowrite.com)** – 面向小说创作和描写的 AI 写作助手。 `PAID` `AI`
- **[Typora](https://typora.io)** – 极简 Markdown 编辑器，支持实时渲染。 `PAID`
- **[Zettlr](https://www.zettlr.com)** – 适合研究者和长篇作者的 Markdown 编辑器。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="11-game-design-and-prototyping"></a>
## 11. 游戏设计与原型制作

> 先验证玩法是否有趣，再投入完整开发。

<a name="111-rapid-prototyping-and-jam-tools"></a>
### 11.1 快速原型与 Game Jam 工具

- **[Bitsy](https://bitsy.org)** – 小巧的编辑器，用于制作探索微小世界的小游戏。 `OSS` `FREE` `WEB`
- **[Decker](https://github.com/JohnEarnest/Decker)** – 受 HyperCard 启发的创作工具，适合富有趣味和触感的交互项目。 `OSS` `FREE`
- **[Downpour](https://downpour.games)** – 在手机上制作小游戏，并以链接形式分享。 `FREEMIUM` `WEB`
- **[Flickgame](https://www.flickgame.org)** – 只用闪烁彩色画面即可在五分钟内制作游戏。 `FREE` `WEB`
- **[Google Sheets](https://sheets.google.com)** – 仍是快速制作数值平衡表及经济系统原型的实用工具。 `FREE` `WEB`
- **[LibreOffice Calc](https://www.libreoffice.org)** – 免费的离线电子表格工具，适合调校数值和曲线。 `OSS` `FREE`
- **[PuzzleScript](https://www.puzzlescript.net)** – 只需几十行代码即可制作、分享基于瓦片的解谜游戏。 `OSS` `FREE` `WEB`

<a name="112-design-documents-planning-and-tracking"></a>
### 11.2 设计文档、规划与进度跟踪

- **[ClickUp](https://clickup.com)** – 集文档、任务和目标管理于一体。 `FREEMIUM` `WEB`
- **[Codecks](https://www.codecks.io)** – 带有游戏开发特色的卡片式任务管理工具。 `FREEMIUM` `WEB`
- **[draw.io](https://www.drawio.com)** – 免费绘图工具，可绘制系统图、流程图和 UI 结构。 `FREEMIUM` `WEB`
- **[Excalidraw](https://excalidraw.com)** – 支持即时共享的手绘风格图表工具。 `OSS` `FREE` `WEB`
- **[FigJam](https://www.figma.com/figjam/)** – 与 Figma 深度集成的协作式白板。 `FREEMIUM` `WEB`
- **[HacknPlan](https://hacknplan.com)** – 专为游戏开发打造的项目管理工具。 `FREEMIUM` `WEB`
- **[Jira](https://www.atlassian.com/software/jira)** – 许多工作室采用的重量级问题跟踪工具。 `FREEMIUM`
- **[Kanbanq](https://www.kanbanq.app)** – 面向游戏开发团队的看板，支持迭代周期、置顶设计文档以及卡片中的 3D 模型和音频预览。 `FREEMIUM` `WEB` `AI`
- **[Linear](https://linear.app)** – 快速、具有明确工作流取向的问题跟踪工具，键盘操作支持出色。 `FREEMIUM` `WEB`
- **[Machinations](https://machinations.io)** – 在编码前可视化模拟经济系统、玩法循环和成长进度。 `FREEMIUM` `WEB`
- **[Mermaid](https://mermaid.js.org)** – 以代码编写图表，可嵌入 Markdown 与文档。 `OSS` `FREE`
- **[Milanote](https://milanote.com)** – 可视化策划板，适合整理氛围、参考资料及设计笔记。 `FREEMIUM` `WEB`
- **[Miro](https://miro.com)** – 用于设计工作坊及绘制流程图的无限白板。 `FREEMIUM` `WEB`
- **[PlantUML](https://plantuml.com)** – 通过文本生成架构图及状态机图。 `OSS` `FREE`
- **[tldraw](https://tldraw.com)** – 易用的无限画布绘图工具，适合快速绘制草图。 `FREEMIUM` `WEB`
- **[Trello](https://trello.com)** – 简单的看板工具，适合小团队和 Game Jam。 `FREEMIUM` `WEB`

<a name="113-tabletop-and-paper-prototyping"></a>
### 11.3 桌游与纸面原型

- **[Board Game Arena](https://boardgamearena.com)** – 拥有大量正版授权数字桌游的平台。 `FREEMIUM` `WEB`
- **[BoardGameGeek Game Design](https://boardgamegeek.com/forums/board/41/game-design)** – 优秀的免费桌游设计反馈论坛。 `FREE` `WEB`
- **[Component Studio](https://component.studio)** – 数据驱动的原型卡牌及组件设计工具。 `PAID` `WEB`
- **[Game Piece Studio](https://gamepiece.studio)** – 在线工具，可根据电子表格设计桌游卡牌和棋盘，并导出可打印版面。 `FREEMIUM` `WEB`
- **[NanDECK](https://nandeck.com)** – 脚本驱动的卡牌及组件生成器。 `FREE`
- **[PlayingCards.io](https://playingcards.io)** – 可自定义的卡牌桌面环境，适合远程试玩测试。 `FREEMIUM` `WEB`
- **[Screentop.gg](https://screentop.gg)** – 免费的在线桌游原型制作及试玩平台。 `FREEMIUM` `WEB`
- **[Tabletopia](https://tabletopia.com)** – 在 3D 环境中游玩和测试桌游。 `FREEMIUM` `WEB`
- **[Tabletop Simulator](https://store.steampowered.com/app/286160/Tabletop_Simulator/)** – 用于在线试玩测试桌游及卡牌游戏创意的沙盒。 `PAID`
- **[The Game Crafter](https://www.thegamecrafter.com)** – 面向桌游的按需打印原型及小批量印制服务。 `PAID` `WEB`
- **[VASSAL](https://vassalengine.org)** – 免费的桌游模块制作及游玩引擎。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="12-fantasy-consoles-and-retro-dev"></a>
## 12. 幻想游戏机与复古开发

> 严苛的限制、微小的分辨率，却有无限的创意空间。

<a name="121-fantasy-consoles"></a>
### 12.1 幻想游戏机

- **[BASIC Engine](https://basicengine.org)** – 可自行组装的 DIY 开源游戏机，使用 BASIC 编程。 `OSS` `FREE`
- **[Commander X16](https://www.commanderx16.com)** – 现代 8 位风格计算机，拥有模拟器和活跃的自制软件社区。 `FREEMIUM`
- **[LIKO-12](https://github.com/LIKO-12/LIKO-12)** – 受 PICO-8 启发的开源幻想游戏机，使用 LÖVE 开发。 `OSS` `FREE`
- **[MEGA65](https://mega65.org)** – 兼容 C64 的开源计算机，适合复古开发。 `FREEMIUM`
- **[PICO-8](https://www.lexaloffle.com/pico-8.php)** – 开创性的幻想游戏机，将代码、精灵、地图和音乐统一在 128×128 沙盒中。 `PAID`
- **[Pyxel](https://github.com/kitao/pyxel)** – 面向 Python 的复古游戏引擎，内置 16 色调色板及编辑器。 `OSS` `FREE`
- **[TIC-80](https://tic80.com)** – 免费开源幻想游戏机，支持多种编程语言。 `OSS` `FREE`

<a name="122-retro-console-development-kits"></a>
### 12.2 复古游戏机开发套件

- **[8bitworkshop](https://8bitworkshop.com)** – 用于 Atari、NES、Genesis、C64 及街机开发的在线 IDE。 `OSS` `FREE` `WEB`
- **[ACME](https://sourceforge.net/projects/acme-crossass/)** – 面向 6502 系列的交叉汇编器，在 C64 社区广受欢迎。 `OSS` `FREE`
- **[batari Basic](https://github.com/batari-Basic/batari-Basic)** – 用于 Atari 2600 游戏开发的类 BASIC 语言。 `OSS` `FREE`
- **[Boriel ZX Basic](https://zxbasic.readthedocs.io)** – 面向 ZX Spectrum 的 BASIC 编译器。 `OSS` `FREE`
- **[CBM prg Studio](https://www.ajordison.co.uk)** – Windows IDE，适用于 C64 和 VIC-20 的 BASIC 及汇编开发。 `FREE`
- **[cc65](https://cc65.github.io)** – 面向包括 NES 和 Atari 在内的 6502 系统的 C 编译器及工具链。 `OSS` `FREE`
- **[DASM](https://github.com/dasm-assembler/dasm)** – 经典 Atari 2600 汇编器。 `OSS` `FREE`
- **[GB Studio](https://www.gbstudio.dev)** – 拖拽式 Game Boy 游戏制作器，可输出真正的 ROM 文件。 `OSS` `FREE`
- **[KickAssembler](http://theweb.dk/KickAssembler/)** – 强大的 6502 汇编器，支持宏及脚本。 `FREE`
- **[MSXgl](https://github.com/aoineko-fr/MSXgl)** – 面向 MSX 计算机的现代 C 语言游戏库。 `OSS` `FREE`
- **[NESFab](https://pubby.games/nesfab.html)** – 用于 NES 开发的高级编程语言。 `FREEMIUM`
- **[NESmaker](https://www.thenew8bitheroes.com)** – 无代码 NES 游戏制作工具包，提供完整开发流程。 `PAID`
- **[PVSnesLib](https://github.com/alekmaul/pvsneslib)** – 用于 SNES 自制游戏的 C 语言库和工具链。 `OSS` `FREE`
- **[SDCC](https://sdcc.sourceforge.net)** – 用于众多 8 位目标平台的小型设备 C 编译器。 `OSS` `FREE`
- **[SGDK](https://github.com/Stephane-D/SGDK)** – 完整的 Sega Mega Drive/Genesis 开发工具包。 `OSS` `FREE`
- **[WLA-DX](https://github.com/vhelin/wla-dx)** – 支持 65816、Z80、6502 等处理器的多平台汇编器。 `OSS` `FREE`
- **[z88dk](https://z88dk.org)** – 面向包括 ZX Spectrum 在内的 Z80 系统的 C 开发工具包。 `OSS` `FREE`

<a name="123-emulators-and-debuggers"></a>
### 12.3 模拟器与调试器

- **[Ares](https://ares-emu.net)** – 侧重模拟精确性及数字保存的多系统模拟器。 `OSS` `FREE`
- **[BizHawk](https://tasvideos.org/BizHawk)** – 面向工具辅助速通（TAS）和调试的多系统模拟器。 `OSS` `FREE`
- **[DOSBox-X](https://dosbox-x.com)** – 扩展功能丰富的 DOS 模拟器，适合开发及运行老游戏。 `OSS` `FREE`
- **[FCEUX](https://fceux.com)** – 内置十六进制编辑器、调试器及 Lua 脚本支持的 NES 模拟器。 `OSS` `FREE`
- **[Mesen](https://www.mesen.ca)** – 精确的 NES/SNES/Game Boy 模拟器，附带调试工具。 `OSS` `FREE`
- **[openMSX](https://openmsx.org)** – MSX 模拟器，配有可编写脚本的调试器。 `OSS` `FREE`
- **[RetroArch](https://www.retroarch.com)** – 统一的模拟器前端，集成数十个核心、着色器及网络联机功能。 `OSS` `FREE`
- **[SameBoy](https://sameboy.github.io)** – 高精度 Game Boy 和 Game Boy Color 模拟器，提供调试功能。 `OSS` `FREE`
- **[ScummVM](https://www.scummvm.org)** – 既能运行经典冒险游戏，也可作为新作品的引擎运行目标。 `OSS` `FREE`
- **[VICE](https://vice-emu.sourceforge.io)** – Commodore 64/128/VIC-20 模拟器套件。 `OSS` `FREE`

<a name="124-retro-references-and-documentation"></a>
### 12.4 复古开发参考与文档

- **[AtariAge Forums](https://atariage.com/forums/)** – 涵盖各类 Atari 平台的自制游戏开发者社区。 `FREE` `WEB`
- **[C64 Wiki](https://www.c64-wiki.com)** – 关于 Commodore 64 的百科知识库，包括编程笔记。 `FREE` `WEB`
- **[GBdev](https://gbdev.io)** – Game Boy 开发的社区中心、工具及链接资源。 `FREE` `WEB`
- **[NESdev Wiki](https://www.nesdev.org/wiki/)** – 权威 NES 硬件及编程参考资料。 `FREE` `WEB`
- **[Pan Docs](https://gbdev.io/pandocs/)** – 完整的 Game Boy 硬件规范。 `FREE` `WEB`
- **[SMS Power!](https://www.smspower.org)** – Sega Master System、Game Gear 和 SG-1000 开发资源。 `FREE` `WEB`
- **[Spectrum Computing](https://spectrumcomputing.co.uk)** – ZX Spectrum 数据库、工具及开发者资源。 `FREE` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="13-ai-and-procedural-generation"></a>
## 13. AI 与程序化生成

> 让算法（或模型）辅助填补创作空白，同时保持谨慎与审美判断。

<a name="131-image-and-texture-generation"></a>
### 13.1 图像与纹理生成

- **[Civitai](https://civitai.com)** – 汇聚模型、LoRA 和各类风格的社区平台。 `FREE` `AI` `WEB`
- **[Cleanup.pictures](https://cleanup.pictures)** – 在线图像物体移除工具，适合处理参考图及 UI 美术。 `FREEMIUM` `AI` `WEB`
- **[ComfyUI](https://www.comfy.org)** – 基于节点的 Stable Diffusion 界面，可全面掌控生成流程。 `OSS` `FREE` `AI`
- **[Fooocus](https://github.com/lllyasviel/Fooocus)** – 简化的本地图像生成工具，以提示词为核心，开箱即用。 `OSS` `FREE` `AI`
- **[Hugging Face](https://huggingface.co)** – 覆盖各类模态的开放模型、数据集及演示平台。 `FREEMIUM` `AI` `WEB`
- **[InvokeAI](https://invoke-ai.github.io/InvokeAI/)** – 功能精良的本地生成工作室，提供画布及图层。 `OSS` `FREE` `AI`
- **[Krea](https://www.krea.ai)** – 用于快速创意探索的实时 AI 画布及图像放大工具。 `FREEMIUM` `AI` `WEB`
- **[Layer AI](https://www.layer.ai)** – 面向持续运营游戏的风格一致素材生成工具。 `FREEMIUM` `AI` `WEB`
- **[Leonardo AI](https://leonardo.ai)** – 面向游戏美术的生成工具，提供模型训练及素材预设。 `FREEMIUM` `AI` `WEB`
- **[Midjourney](https://www.midjourney.com)** – 具有较强审美表现力的概念图生成工具，适合氛围设计和创意探索。 `PAID` `AI` `WEB`
- **[Nano Banana 3](https://nanobanana-3ai.com/)** – 免费在线文生图工具，可生成 1K 分辨率素材、编辑细节并下载透明 PNG。 `FREE` `AI` `WEB`
- **[Photoroom](https://www.photoroom.com)** – 快速移除背景及生成样机展示图。 `FREEMIUM` `AI` `WEB`
- **[RBXGFX](https://rbxgfx.com)** – 面向 Roblox 游戏的 AI 封面及图标生成器，可按每条提示生成 5 种不同构图，支持 1920×1080 缩略图和 512×512 图标，附免费在线规格检查及裁剪工具。 `FREEMIUM` `AI` `WEB`
- **[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)** – 实用的图像修复与放大模型。 `OSS` `FREE` `AI`
- **[rembg](https://github.com/danielgatis/rembg)** – 一条命令即可移除图像背景的库。 `OSS` `FREE` `AI`
- **[Retro Diffusion](https://retrodiffusion.ai)** – 专为像素美术设计的图像生成与动画模型。 `PAID` `AI` `WEB`
- **[Scenario](https://www.scenario.com)** – 专为游戏工作室打造的 AI 素材生成工具。 `FREEMIUM` `AI` `WEB`
- **[Scenloop](https://scenloop.com/)** – AI 辅助制作 2D 视差背景的在线工具，提供交互预览及可下载的 Godot 示例。 `FREEMIUM` `AI` `WEB`
- **[Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui)** – 广受欢迎的本地图像生成综合性界面，功能丰富。 `OSS` `FREE` `AI`
- **[Topaz Photo AI](https://www.topazlabs.com)** – 商业级图像放大及降噪套件。 `PAID` `AI`
- **[Upscayl](https://upscayl.org)** – 免费的离线 AI 图像放大工具，适合纹理与主视觉图。 `OSS` `FREE` `AI`

<a name="132-3d-and-skybox-generation"></a>
### 13.2 3D 模型与天空盒生成

- **[Blockade Labs Skybox](https://www.blockadelabs.com)** – 根据提示词生成 360° 天空盒和 HDRI。 `FREEMIUM` `AI` `WEB`
- **[Kaedim](https://www.kaedim3d.com)** – AI 辅助 3D 素材制作，质量审核由人工参与。 `PAID` `AI` `WEB`
- **[Luma AI](https://lumalabs.ai)** – 基于 NeRF 和高斯泼溅的采集工具，用于参考及素材制作。 `FREEMIUM` `AI`
- **[Meshy](https://www.meshy.ai)** – 可根据文字或图片生成 3D 模型，并导出适合游戏使用的格式。 `FREEMIUM` `AI` `WEB`
- **[Mint](https://mint.gg)** – 根据文本或参考图生成并修改静态 3D 模型，支持下载 GLB。 `FREEMIUM` `AI` `WEB`
- **[Polycam](https://poly.cam)** – 利用手机拍摄实现摄影测量及高斯泼溅。 `FREEMIUM` `AI`
- **[Rodin](https://hyper3d.ai)** – 基于图片和提示词的高精度 3D 生成工具。 `FREEMIUM` `AI` `WEB`
- **[Sloyd](https://www.sloyd.ai)** – 针对实时渲染素材优化的参数化 AI 3D 生成工具。 `FREEMIUM` `AI` `WEB`
- **[Tripo](https://www.tripo3d.ai)** – 快速文生/图生 3D，提供角色绑定选项。 `FREEMIUM` `AI` `WEB`

<a name="133-audio-and-music-generation"></a>
### 13.3 音频与音乐生成

- **[AIVA](https://www.aiva.ai)** – 具备管弦乐及电影配乐风格的作曲辅助工具。 `FREEMIUM` `AI` `WEB`
- **[AudioCraft / MusicGen](https://github.com/facebookresearch/audiocraft)** – Meta 的开放音乐及声音生成模型。 `OSS` `FREE` `AI`
- **[Beatoven](https://www.beatoven.ai)** – 按情绪生成背景音乐的授权服务。 `FREEMIUM` `AI` `WEB`
- **[Mubert](https://mubert.com)** – 为直播及游戏提供免版税的生成式音乐。 `FREEMIUM` `AI` `WEB`
- **[Riffusion](https://www.riffusion.com)** – 可本地运行的频谱图音乐生成工具。 `FREE` `AI` `WEB`
- **[Soundraw](https://soundraw.io)** – 按流派与情绪生成和编辑免版税曲目。 `FREEMIUM` `AI` `WEB`
- **[Stable Audio](https://www.stableaudio.com)** – 用于音乐和音效的文字转音频工具。 `FREEMIUM` `AI` `WEB`
- **[Suno](https://suno.com)** – 根据文字提示生成完整歌曲，包括人声演唱。 `FREEMIUM` `AI` `WEB`
- **[Udio](https://www.udio.com)** – 高质量 AI 音乐生成工具，支持精细控制。 `FREEMIUM` `AI` `WEB`

<a name="134-dialogue-npcs-and-coding-assistants"></a>
### 13.4 对白、NPC 与编程助手

- **[AI Game Makers](https://aigamemakers.com)** – 将一句提示词变成可玩的 Roblox 游戏，约 35 分钟导出 .rbxlx 文件。 `FREEMIUM` `AI` `WEB`
- **[CAUSAL FABRIC](https://www.agensi.io/bundles/causal-fabric-npc-simulation-emergent-narrative-design)** – Agensi 智能体技能，用于制作 NPC 关系和分支事件原型，并进行模拟与验证。 `PAID` `AI`
- **[Charisma.ai](https://charisma.ai)** – 面向游戏 AI 角色的创作工具。 `FREEMIUM` `AI`
- **[Convai](https://convai.com)** – 对话型 NPC 平台，提供 Unity 和 Unreal 插件。 `FREEMIUM` `AI`
- **[Free LLM API Hub](https://freellmapihub.com)** – 按日期维护的 LLM API 清单，列明免费档位或试用额度及是否需要绑定银行卡。 `FREE` `WEB`
- **[Inworld AI](https://inworld.ai)** – 面向 AI 驱动 NPC 的角色引擎，支持目标与记忆。 `FREEMIUM` `AI`
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** – 高效的 C/C++ 大语言模型推理框架，可适配多种硬件。 `OSS` `FREE` `AI`
- **[LM Studio](https://lmstudio.ai)** – 用于运行本地模型的桌面应用，提供聊天界面。 `FREE` `AI`
- **[LRD NPC Bundle](https://lost-rabbit-digital.itch.io/lrd-npc-bundle)** – Godot 4 的 NPC 导航及动作 AI，内含 50 多种动作和 21 个演示场景。 `PAID`
- **[NVIDIA ACE](https://developer.nvidia.com/ace)** – AI 驱动的数字形象、语音及动画工具套件。 `FREEMIUM` `AI`
- **[Ollama](https://ollama.com)** – 一条命令即可在本地运行开放大语言模型。 `OSS` `FREE` `AI`
- **[OpenRouter](https://openrouter.ai)** – 通过统一 API 访问数十种托管模型。 `FREEMIUM` `AI` `WEB`
- **[ThreeNative Studio](https://threenative.com/studio/)** – 与 AI 智能体对话构建 Three.js 3D 游戏，实时预览并导出 TypeScript。 `AI` `WEB`
- **[Unity Muse](https://unity.com/products/muse)** – Unity 内部的 AI 助手及素材生成工具。 `PAID` `AI`
- **[Unity Sentis](https://unity.com/products/sentis)** – 在 Unity 运行时执行神经网络。 `FREE` `AI`

<a name="135-video-and-animation-ai"></a>
### 13.5 AI 视频与动画

- **[EbSynth](https://ebsynth.com)** – 将手绘帧的风格传播至视频其他帧，实现风格化动画。 `FREEMIUM` `AI`
- **[Luma Dream Machine](https://lumalabs.ai/dream-machine)** – 支持文生视频及图生视频，运动表现力较强。 `FREEMIUM` `AI` `WEB`
- **[Magic Hour](https://magichour.ai)** – 在线 AI 视频、图像及动画平台，支持文生视频、图生视频和口型同步。 `FREEMIUM` `AI` `WEB`
- **[Pika](https://pika.art)** – 短视频 AI 生成工具，提供趣味特效。 `FREEMIUM` `AI` `WEB`
- **[Runway](https://runwayml.com)** – 用于概念设计和预演的视频生成及编辑工具。 `FREEMIUM` `AI` `WEB`
- **[SpokesX](https://www.spokesx.com)** – 在线工作空间，支持 AI 数字代言人及提示词生成宣传片，并提供品牌工作区。 `PAID` `AI` `WEB`
- **[Wonder Studio](https://wonderdynamics.com)** – 利用实拍影像自动驱动 CG 角色动画。 `PAID` `AI` `WEB`

<a name="136-procedural-generation"></a>
### 13.6 程序化生成

- **[DeBroglie](https://github.com/BorisTheBrave/DeBroglie)** – 可用于生产环境的 C#/.NET 波函数坍缩（WFC）算法库。 `OSS` `FREE`
- **[FastNoise2](https://github.com/Auburn/FastNoise2)** – SIMD 加速的噪声生成库，适合构建大规模世界。 `OSS` `FREE`
- **[FastNoiseLite](https://github.com/Auburn/FastNoiseLite)** – 小巧高效的噪声库，已移植到几乎所有主流语言。 `OSS` `FREE`
- **[libnoise](http://libnoise.sourceforge.net)** – 用于地形和纹理的经典 C++ 噪声库。 `OSS` `FREE`
- **[mapgen4](https://www.redblobgames.com/maps/mapgen4/)** – 实时程序化地形及气候模拟工具。 `FREE` `WEB`
- **[noise-rs](https://github.com/Razaekel/noise-rs)** – 面向 Rust 的程序化噪声生成库。 `OSS` `FREE`
- **[OpenSimplex2](https://github.com/KdotJPG/OpenSimplex2)** – 改良的噪声算法，减少方向性伪影。 `OSS` `FREE`
- **[PCG Wiki](https://pcg.wikidot.com)** – 关于程序化内容生成技术的社区知识库。 `FREE` `WEB`
- **[Pixel Sprite Generator](https://github.com/zfedoran/pixel-sprite-generator)** – 生成对称的像素风飞船、怪物及物品。 `OSS` `FREE`
- **[SpaceshipGenerator](https://github.com/a1studmuffin/SpaceshipGenerator)** – 可程序化生成飞船的 Blender 插件。 `OSS` `FREE`
- **[Universal LPC Spritesheet Generator](https://sanderfrenken.github.io/Universal-LPC-Spritesheet-Character-Generator/)** – 在浏览器中组合分层 RPG 角色精灵素材。 `OSS` `FREE` `WEB`
- **[WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse)** – 让基于约束的瓦片生成技术广为人知的算法。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="14-multiplayer-networking-and-backend"></a>
## 14. 多人联机、网络与后端

> 大厅、回滚机制、排行榜、存档，涵盖从单人游戏走向多人和在线服务的一切。

<a name="141-realtime-networking-libraries"></a>
### 14.1 实时网络库

- **[Colyseus](https://colyseus.io)** – 采用服务器权威架构的 Node.js 多人游戏框架，支持房间状态同步。 `OSS` `FREE`
- **[ENet](http://enet.bespin.org)** – 轻量可靠的 UDP 网络库。 `OSS` `FREE`
- **[FishNet](https://fish-networking.gitbook.io/docs/)** – 现代高性能 Unity 联机方案，内置服务器权威机制。 `OSS` `FREE`
- **[GameNetworkingSockets](https://github.com/ValveSoftware/GameNetworkingSockets)** – Valve 的可靠 UDP 传输库，为 Steam 所使用。 `OSS` `FREE`
- **[GGPO](https://github.com/pond3r/ggpo)** – 面向格斗游戏的回滚网络代码 SDK。 `OSS` `FREE`
- **[Godot Multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/index.html)** – Godot 内置高级多人联机 API，包含远程过程调用（RPC）和实体生成。 `OSS` `FREE`
- **[LiteNetLib](https://github.com/RevenantX/LiteNetLib)** – 快速可靠的 .NET UDP 网络库。 `OSS` `FREE`
- **[Mirror](https://mirror-networking.com)** – 流行的 Unity 社区联机解决方案。 `OSS` `FREE`
- **[Netcode for GameObjects](https://docs-multiplayer.unity3d.com)** – Unity 官方高级网络层。 `OSS` `FREE`
- **[Photon Engine](https://www.photonengine.com)** – 托管式实时及房间制多人联机服务。 `FREEMIUM`
- **[Photon Fusion](https://www.photonengine.com/fusion)** – 基于 Tick 的状态同步，用于竞技多人游戏。 `FREEMIUM`
- **[Photon Quantum](https://www.photonengine.com/quantum)** – 具有回滚预测能力的确定性 ECS，适用于快节奏游戏。 `FREEMIUM`
- **[Socket.IO](https://socket.io)** – 面向网页和移动游戏的实时事件驱动通信。 `OSS` `FREE`
- **[WebRTC](https://webrtc.org)** – 浏览器中的点对点数据与媒体通道。 `OSS` `FREE`

<a name="142-backend-and-live-services"></a>
### 14.2 后端与在线服务

- **[AccelByte](https://accelbyte.io)** – 面向 3A 游戏和长线服务型游戏的可扩展后端平台。 `FREEMIUM`
- **[Beamable](https://beamable.com)** – 与 Unity 集成的开源游戏后端。 `FREEMIUM`
- **[brainCloud](https://getbraincloud.com)** – 全功能后端服务，提供较充裕的免费额度。 `FREEMIUM`
- **[Epic Online Services](https://dev.epicgames.com/en-US/services)** – 免费的跨平台账号、好友、成就及匹配服务。 `FREE`
- **[Firebase](https://firebase.google.com)** – 快速构建后端的身份验证、Firestore、存储和云函数服务。 `FREEMIUM`
- **[Metaplay](https://metaplay.io)** – 手游后端及长线运营（LiveOps）框架。 `FREEMIUM`
- **[Nakama Cloud](https://heroiclabs.com)** – Nakama 游戏服务器的托管服务。 `FREEMIUM`
- **[Nakama](https://heroiclabs.com/nakama/)** – 开源游戏服务器，提供账号、聊天、组队及匹配功能。 `OSS` `FREE`
- **[PlayFab](https://playfab.com)** – Microsoft 完整游戏后端，提供账号、经济系统、排行榜和匹配。 `FREEMIUM`
- **[SpacetimeDB](https://spacetimedb.com)** – 可直接在数据库内部运行游戏逻辑的数据库系统。 `OSS` `FREE`
- **[Steamworks Networking](https://partner.steamgames.com/doc/features/multiplayer)** – Steam 的匹配、大厅、点对点联机及中继服务器。 `FREE`
- **[Supabase](https://supabase.com)** – 开源 Postgres 后端，支持身份验证、存储及实时功能。 `FREEMIUM`
- **[Talo](https://trytalo.com)** – 开源游戏后端，支持排行榜、统计数据及游戏存档。 `OSS` `FREE`

<a name="143-dedicated-server-hosting-and-orchestration"></a>
### 14.3 专用服务器托管与编排

- **[Agones](https://agones.dev)** – 基于 Kubernetes 的开源游戏服务器托管方案。 `OSS` `FREE`
- **[Amazon GameLift](https://aws.amazon.com/gamelift/)** – 托管式专用游戏服务器集群，支持自动扩缩容及匹配。 `PAID`
- **[Edgegap](https://edgegap.com)** – 即时部署全球服务器的编排平台，按分钟计费。 `FREEMIUM`
- **[Hathora](https://hathora.dev)** – 专注多人联机游戏的托管容器服务。 `FREEMIUM`
- **[Pragma](https://www.pragma.gg)** – 面向长线服务型游戏的后端平台。 `FREEMIUM`
- **[Rivet](https://rivet.gg)** – 适合规模化部署专用游戏服务器的开源平台。 `OSS` `FREE`

<a name="144-voice-chat-and-social"></a>
### 14.4 语音聊天与社交

- **[Discord Game SDK](https://discord.com/developers/docs/developer-tools/game-sdk)** – 集成丰富的在线状态、邀请和游戏内叠加界面。 `FREE`
- **[Dissonance](https://placeholder-software.co.uk/dissonance/)** – 适用于 Unity 的语音聊天工具，支持空间定位音频。 `PAID`
- **[Photon Voice](https://www.photonengine.com/voice)** – 与 Photon 房间集成的语音聊天。 `FREEMIUM`
- **[Vivox](https://unity.com/products/vivox)** – 跨平台空间定位语音及文字聊天服务。 `FREEMIUM`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="15-analytics-liveops-and-monetization"></a>
## 15. 数据分析、长线运营与商业化

> 理解玩家，调校游戏经济，让项目持续运营。

<a name="151-player-analytics"></a>
### 15.1 玩家数据分析

- **[Amplitude](https://amplitude.com)** – 侧重留存及实验的用户行为分析工具。 `FREEMIUM`
- **[AppMagic](https://appmagic.rocks)** – 移动应用市场数据服务，为独立开发者提供免费档位。 `FREEMIUM` `WEB`
- **[Firebase Analytics](https://firebase.google.com/products/analytics)** – 免费且不限量的事件记录，支持受众分群。 `FREE`
- **[Gamalytic](https://gamalytic.com)** – 面向独立游戏的市场数据与预测工具。 `FREEMIUM` `WEB`
- **[GameAnalytics](https://gameanalytics.com)** – 专为游戏打造的免费分析平台，支持漏斗、留存及自定义事件。 `FREEMIUM`
- **[Mixpanel](https://mixpanel.com)** – 具备强大漏斗与同期群分析功能的产品分析平台。 `FREEMIUM`
- **[PostHog](https://posthog.com)** – 开源产品分析平台，支持会话回放和功能开关。 `FREEMIUM`
- **[Sensor Tower](https://sensortower.com)** – 移动市场情报服务，提供下载量及收入估算。 `PAID` `WEB`
- **[SteamDB](https://steamdb.info)** – 深入整理 Steam 上线、定价及玩家人数等公开数据。 `FREEMIUM` `WEB`
- **[SteamSpy](https://steamspy.com)** – 免费提供粗略拥有量估算和标签分析。 `FREE` `WEB`
- **[Steamworks Statistics](https://partner.steamgames.com/doc/features/leaderboards)** – Steam 内置统计数据、成就及排行榜功能。 `FREE`
- **[Unity Analytics](https://docs.unity.com/en-us/analytics)** – Unity 内置的遥测与数据看板。 `FREE`
- **[VG Insights](https://vginsights.com)** – 提供 Steam 游戏销量及收入估算。 `FREEMIUM` `WEB`

<a name="152-liveops-and-remote-configuration"></a>
### 15.2 长线运营与远程配置

- **[Balancy](https://balancy.co)** – 长线运营及游戏数值平衡平台，采用电子表格驱动配置。 `FREEMIUM`
- **[Firebase Remote Config](https://firebase.google.com/products/remote-config)** – 无需发布新版本即可修改数值及功能配置。 `FREE`
- **[Unity Remote Config](https://docs.unity.com/ugs/en-us/manual/remote-config/manual)** – Unity 的托管远程配置服务。 `FREEMIUM`

<a name="153-crash-reporting-and-error-tracking"></a>
### 15.3 崩溃报告与错误追踪

- **[Backtrace](https://backtrace.io)** – 面向游戏与主机平台的崩溃及错误汇总工具。 `FREEMIUM`
- **[Bugsnag](https://www.bugsnag.com)** – 提供版本健康度及稳定性评分的错误监控工具。 `FREEMIUM`
- **[BugSplat](https://www.bugsplat.com)** – 专用于桌面游戏的崩溃报告工具。 `FREEMIUM`
- **[Firebase Crashlytics](https://firebase.google.com/products/crashlytics)** – 免费移动游戏崩溃报告服务。 `FREE`
- **[Sentry](https://sentry.io)** – 错误追踪工具，支持堆栈跟踪、版本发布及性能监控。 `FREEMIUM`
- **[Unity Cloud Diagnostics](https://docs.unity.com/ugs/en-us/manual/cloud-diagnostics/manual)** – Unity 内置的崩溃及异常收集功能。 `FREEMIUM`

<a name="154-monetization-ads-and-payments"></a>
### 15.4 变现、广告与支付

- **[AppLovin MAX](https://www.applovin.com/max/)** – 广告聚合平台，侧重优化千次展示有效收益（eCPM）。 `FREEMIUM`
- **[Appodeal](https://appodeal.com)** – 广告聚合与变现分析工具。 `FREEMIUM`
- **[Google AdMob](https://admob.google.com)** – 手游常用的广告网络。 `FREEMIUM`
- **[Google Play Billing](https://developer.android.com/google/play/billing)** – Android 原生应用内购买与订阅服务。 `FREE`
- **[Paddle](https://www.paddle.com)** – 以交易名义商户（MoR）身份处理数字商品销售税务及合规的平台。 `PAID`
- **[RevenueCat](https://www.revenuecat.com)** – 跨平台应用内购买与订阅管理工具。 `FREEMIUM`
- **[StoreKit](https://developer.apple.com/storekit/)** – Apple 的应用内购买及订阅框架。 `FREE`
- **[Stripe](https://stripe.com)** – 面向网页商店及直销的支付基础设施。 `PAID`
- **[Unity LevelPlay](https://unity.com/products/levelplay)** – 基于 ironSource、面向 Unity 的广告聚合及变现方案。 `FREEMIUM`
- **[Xsolla](https://xsolla.com)** – 面向全球游戏的支付、商城及款项结算服务。 `PAID`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="16-publishing-stores-and-marketing"></a>
## 16. 发行、商店与营销

> 游戏已经做出来了，现在得让玩家找到它。

<a name="161-stores-and-distribution-platforms"></a>
### 16.1 商店与分发平台

- **[Amazon Appstore](https://developer.amazon.com/apps-and-games)** – 面向 Fire 设备和 Amazon 平板的 Android 应用分发平台。 `FREE`
- **[App Store](https://www.apple.com/app-store/)** – 通过 App Store Connect 分发 iOS、iPadOS 和 macOS 应用。 `FREE`
- **[Armor Games](https://armorgames.com)** – 历史悠久的网页游戏平台，提供赞助合作机会。 `FREE`
- **[CrazyGames](https://developer.crazygames.com)** – 网页游戏平台，提供 SDK 与开发者后台。 `FREEMIUM`
- **[Epic Games Store](https://store.epicgames.com)** – 定期推出独占合作与免费游戏活动的数字商店。 `FREE`
- **[GameDistribution](https://gamedistribution.com)** – 面向 HTML5 游戏的分发网络。 `FREEMIUM`
- **[GameJolt](https://gamejolt.com)** – 社区驱动的数字商店，在恐怖及实验性游戏中颇受欢迎。 `FREE`
- **[GameMonetize](https://gamemonetize.com)** – HTML5 游戏分发与变现网络。 `FREEMIUM`
- **[GOG](https://www.gog.com)** – 无数字版权管理（DRM）的游戏商店，采用筛选式提交审核流程。 `FREE`
- **[Google Play Console](https://play.google.com/console)** – Android 应用发布、测试轨道及商店页面管理后台。 `FREE`
- **[ID@Xbox](https://www.xbox.com/en-US/developers)** – 面向独立开发者的 Xbox 计划，提供开发套件及支持。 `FREE`
- **[itch.io](https://itch.io)** – 对独立开发者友好的商店，支持随意定价与即时上传。 `FREE`
- **[Kongregate](https://www.kongregate.com)** – 网页游戏平台及社区。 `FREE`
- **[Microsoft Store](https://apps.microsoft.com)** – Windows 和 Xbox PC 的分发渠道。 `FREE`
- **[Newgrounds](https://www.newgrounds.com)** – 历史悠久、拥有热情受众的网页游戏门户。 `FREE`
- **[neme.world](https://neme.world)** – 发布静态网页游戏，支持版本化 URL、回滚及试玩报告。 `FREE` `WEB`
- **[Nintendo Developer Portal](https://developer.nintendo.com)** – Switch 游戏开发及发行的官方申请入口。 `FREE`
- **[PlayStation Partners](https://partners.playstation.net)** – PlayStation 开发与认证门户。 `FREE`
- **[Poki](https://developers.poki.com)** – 大型网页游戏平台，提供收入分成及 SDK。 `FREEMIUM`
- **[Steam](https://store.steampowered.com)** – 大型 PC 游戏商店，愿望单数据可作为销量预测的参考指标。 `FREE`
- **[Steamworks](https://partner.steamgames.com)** – Steam 开发者门户，管理构建版本、成就、创意工坊及定价。 `FREE`
- **[Y8](https://www.y8.com)** – 高流量休闲网页游戏门户。 `FREE`

<a name="162-marketing-pr-and-launch"></a>
### 16.2 营销、公关与首发

- **[Canva](https://www.canva.com)** – 快速制作不同版本的商店宣传封面、横幅和社交媒体贴文。 `FREEMIUM` `WEB`
- **[Day of the Devs](https://www.dayofthedevs.com)** – 具有全球曝光机会的精选游戏展示活动。 `FREE` `WEB`
- **[How To Market A Game](https://howtomarketagame.com)** – Chris Zukowski 的博客，非常值得参考的免费 Steam 营销资源。 `FREE` `WEB`
- **[IGF](https://igf.com)** – 独立游戏节（IGF），是极具声望的独立游戏奖项参评渠道。 `PAID` `WEB`
- **[Indie MEGABOOTH](https://indiemegabooth.com)** – 在大型展会中以联合展位方式展示游戏。 `PAID` `WEB`
- **[Indiely](https://getindiely.com/)** – 面向独立开发者的 Steam 页面分析、宣传封面制作工具及发行检查清单。 `FREE` `WEB`
- **[Keymailer](https://www.keymailer.co)** – 向经核验的内容创作者分发游戏 Key。 `FREEMIUM` `WEB`
- **[Level Ad Studio](https://level-ad-studio.anasm87.chatgpt.site)** – 根据瓦片解谜棋盘制作 HTML 可试玩广告，适用于 Unity Ads 和 AppLovin。 `PAID` `WEB`
- **[Ora Playables](https://lyp1314.github.io/playable-ads-portfolio/)** – 提供三种 HTML5 可试玩广告模板（约 25 KB），通过 BNB Chain 支付 USDT 后可获得已配置商店链接的文件。 `PAID` `WEB`
- **[presskit()](https://dopresskit.com)** – 免费且经过实践验证的媒体资料包结构，符合记者实际使用习惯。 `FREE` `WEB`
- **[Steam Korea Launch Price Check](https://agents.reseorch-ai.com/steam-korea-price)** – 比较韩国韩元定价，查看哪些游戏在首发折扣后仍低于指定价格。 `FREE` `WEB`
- **[Steam Next Fest](https://store.steampowered.com/sale/nextfest)** – Valve 的游戏试玩节，是独立游戏获取愿望单的重要渠道。 `FREE` `WEB`
- **[Steam Page Auditor](https://steampageaudit.com)** – 免费 Steam 商店页面审核；付费报告还提供与 846 个页面对比的百分位、愿望单估计范围及竞品。 `FREEMIUM` `WEB`
- **[WHETHER](https://www.whether.games/)** – 获取游戏路演材料反馈，并寻找适合你的游戏发行商。 `FREEMIUM` `WEB`
- **[WHETHER Steam Revenue Calculator](https://www.whether.games/tools/steam-revenue-calculator)** – 估算游戏需要售出多少份才能盈亏平衡，可比较有无发行商的情况。 `FREE` `WEB`
- **[Wholesome Games](https://www.wholesomegames.com)** – 面向温馨、治愈类游戏的展示活动及社区。 `FREE` `WEB`
- **[Woovit](https://woovit.com)** – 对接游戏主播和 YouTube 创作者，争取内容报道。 `FREEMIUM` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="17-qa-debugging-and-profiling"></a>
## 17. 质量保证、调试与性能分析

> 找到崩溃的原因，找出帧时间尖峰，放心发行。

<a name="171-testing-and-qa-automation"></a>
### 17.1 测试与自动化质检

- **[agent-qa](https://github.com/vostride/agent-qa)** – 以自然语言驱动的 Web、Android 及 iOS AI 界面测试，提供截图证据和持久化应用记忆。 `OSS` `AI`
- **[AltTester](https://alttester.com)** – 开源 Unity 游戏 UI 自动化测试工具。 `FREEMIUM`
- **[AWS Device Farm](https://aws.amazon.com/device-farm/)** – 面向移动及网页应用测试的云端真机设备库。 `PAID`
- **[BrowserStack](https://www.browserstack.com)** – 网页游戏跨浏览器、跨设备测试平台。 `PAID`
- **[Firebase Test Lab](https://firebase.google.com/docs/test-lab)** – 在 Google 数据中心的真实设备上运行你的游戏版本。 `FREEMIUM`
- **[fivem-fxmanifest-lint](https://github.com/rpScripts/fivem-fxmanifest-lint)** – 零依赖 Python 命令行工具，以文本方式检查 FiveM 的 fxmanifest.lua 文件，适合服务器开发及 CI。 `OSS` `FREE`
- **[GameBench](https://www.gamebench.net)** – 在真实设备上测量帧率、电池消耗及稳定性。 `FREEMIUM`
- **[GameDriver](https://gamedriver.io)** – 针对 Unity 和 Unreal 的自动化功能测试。 `PAID`
- **[Godot Sync Check](https://github.com/Aktenfein/godot-sync-check)** – 定位 Godot 多人联机端之间首次状态不一致的 Tick 及具体字段。 `OSS`
- **[PadCheck](https://padcheck.io)** – 在线手柄测试工具，在质检时检查按键、摇杆漂移、死区、震动和轮询频率。 `FREE` `WEB`
- **[PlaytestCloud](https://www.playtestcloud.com)** – 远程真人试玩测试服务，提供游戏过程录像。 `PAID`
- **[TestFlight](https://developer.apple.com/testflight/)** – Apple 面向 iOS 和 macOS 构建版本的测试版分发服务。 `FREE`
- **[Unity Test Framework](https://docs.unity3d.com/Packages/com.unity.test-framework@latest)** – 直接在 Unity 内执行编辑模式和运行模式测试。 `FREE`
- **[Unreal Automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine)** – Unreal 内置的自动化测试及功能测试框架。 `FREE`

<a name="172-graphics-and-gpu-debuggers"></a>
### 17.2 图形及 GPU 调试器

- **[apitrace](https://apitrace.github.io)** – 跟踪并重放 OpenGL、Vulkan 和 Direct3D API 调用。 `OSS` `FREE`
- **[Arm Performance Studio](https://developer.arm.com/Tools%20and%20Software/Arm%20Performance%20Studio)** – 面向移动 GPU 的性能分析工具套件。 `FREE`
- **[Chrome DevTools](https://developer.chrome.com/docs/devtools/)** – 在浏览器内进行性能、内存及 WebGL 调试。 `FREE` `WEB`
- **[NVIDIA Nsight Graphics](https://developer.nvidia.com/nsight-graphics)** – 深入调试 GPU 和分析帧性能的工具。 `FREE`
- **[NVIDIA Nsight Systems](https://developer.nvidia.com/nsight-systems)** – 系统级 CPU/GPU 时间线性能分析工具。 `FREE`
- **[PIX](https://devblogs.microsoft.com/pix/)** – Microsoft 的 DirectX 12 捕获及分析工具。 `FREE`
- **[Radeon GPU Profiler](https://gpuopen.com/rgp/)** – AMD 的底层 GPU 性能分析工具。 `FREE`
- **[Radeon Memory Visualizer](https://gpuopen.com/rmv/)** – 检查并理解 GPU 内存使用情况。 `FREE`
- **[RenderDoc](https://renderdoc.org)** – 免费帧捕获调试器，是图形程序员常用的工具。 `OSS` `FREE`
- **[Snapdragon Profiler](https://developer.qualcomm.com/software/snapdragon-profiler)** – 分析 Adreno 设备 CPU、GPU 性能及功耗。 `FREE`
- **[Spector.js](https://spector.babylonjs.com)** – 面向 WebGL 游戏的帧捕获及检查工具。 `OSS` `FREE` `WEB`

<a name="173-cpu-memory-and-general-profilers"></a>
### 17.3 CPU、内存及通用性能分析

- **[AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html)** – 基于编译器的内存错误检测器。 `OSS` `FREE`
- **[Clang-Tidy](https://clang.llvm.org/extra/clang-tidy/)** – 用于 C++ 的静态分析及现代化代码检查。 `OSS` `FREE`
- **[Clumsy](https://jagt.github.io/clumsy/)** – 在多人联机测试中模拟延迟、丢包及连接中断。 `OSS` `FREE`
- **[Cppcheck](https://cppcheck.sourceforge.io)** – 面向 C 和 C++ 的低误报率静态分析工具。 `OSS` `FREE`
- **[Godot Profiler](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html)** – 分析脚本、物理及渲染模块的性能开销。 `OSS` `FREE`
- **[Intel VTune](https://www.intel.com/content/www/us/en/developer/tools/oneapi/vtune-profiler.html)** – 深入分析 CPU 和线程性能。 `FREEMIUM`
- **[Optick](https://github.com/bombomby/optick)** – 轻量 C++ 性能分析工具，提供游戏内叠加界面。 `OSS` `FREE`
- **[Perfetto](https://perfetto.dev)** – 适用于 Android、Linux 和 Chrome 的系统追踪工具。 `OSS` `FREE`
- **[PVS-Studio](https://pvs-studio.com)** – 商业静态分析工具，擅长检测游戏代码问题。 `FREEMIUM`
- **[Superluminal](https://superluminal.eu)** – 优秀的采样式性能分析器，适用于 Windows 和游戏主机。 `PAID`
- **[Tracy](https://github.com/wolfpld/tracy)** – 实时、纳秒级精度的帧性能分析器，界面精良。 `OSS` `FREE`
- **[Unity Profiler](https://docs.unity3d.com/Manual/Profiler.html)** – Unity 内置 CPU、内存、渲染及音频性能分析工具。 `FREE`
- **[Unreal Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine)** – Unreal 的追踪与分析套件。 `FREE`
- **[Valgrind](https://valgrind.org)** – Linux 原生代码检测工具，包含 Memcheck、Cachegrind 等。 `OSS` `FREE`
- **[Very Sleepy](https://github.com/VerySleepy/verysleepy)** – 免费的简易 Windows 采样式性能分析器。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="18-build-cicd-and-version-control"></a>
## 18. 构建、CI/CD 与版本控制

> 美术和代码会不断膨胀，这些工具让开发流程始终有序。

<a name="181-version-control"></a>
### 18.1 版本控制

- **[DVC](https://dvc.org)** – 基于 Git 的数据及模型版本管理工具。 `OSS` `FREE`
- **[Fork](https://git-fork.com)** – 快速简洁的 Windows 和 macOS Git 客户端。 `FREEMIUM`
- **[Git](https://git-scm.com)** – 通用分布式版本控制系统。 `OSS` `FREE`
- **[GitHub Desktop](https://desktop.github.com)** – 适合不想使用终端的用户的简易 Git 客户端。 `FREE`
- **[GitKraken](https://www.gitkraken.com)** – 精良的跨平台 Git 图形客户端，带有合并工具。 `FREEMIUM`
- **[Git LFS](https://git-lfs.com)** – 在主仓库历史之外存储大型二进制素材。 `OSS` `FREE`
- **[lazygit](https://github.com/jesseduffield/lazygit)** – Git 的终端图形界面，让暂存变更更加轻松。 `OSS` `FREE`
- **[Mercurial](https://www.mercurial-scm.org)** – 高效的分布式版本控制系统，受到一些大型工作室青睐。 `OSS` `FREE`
- **[Perforce Helix Core](https://www.perforce.com/products/helix-core)** – 面向大型二进制资源仓库的 3A 行业标准版本控制系统。 `FREEMIUM`
- **[Sourcetree](https://www.sourcetreeapp.com)** – Atlassian 提供的免费 Git 与 Mercurial 客户端。 `FREE`
- **[Subversion](https://subversion.apache.org)** – 集中式版本控制系统，在大型素材目录工作室中仍较常见。 `OSS` `FREE`
- **[Tower](https://www.git-tower.com)** – 成熟的 Git 客户端，提供出色的差异比较及冲突解决工具。 `PAID`
- **[Unity Version Control](https://unity.com/solutions/version-control)** – 企业级版本控制系统（原 Plastic SCM），支持大型文件。 `FREEMIUM`

<a name="182-cicd-and-build-automation"></a>
### 18.2 CI/CD 与构建自动化

- **[Buildkite](https://buildkite.com)** – 可使用自有硬件执行任务的混合式 CI 平台。 `FREEMIUM`
- **[CircleCI](https://circleci.com)** – 快速云端 CI，提供 Docker 及 macOS 执行环境。 `FREEMIUM`
- **[Docker](https://www.docker.com)** – 为开发工具链构建可复现的构建环境。 `FREEMIUM`
- **[Fastlane](https://fastlane.tools)** – 自动化移动应用截图、签名及商店上传流程。 `OSS` `FREE`
- **[GameCI](https://game.ci)** – 用于在 CI 中构建 Unity 和 Unreal 的现成 Docker 镜像及 Actions。 `OSS` `FREE`
- **[GitHub Actions](https://github.com/features/actions)** – 托管式 CI/CD 服务，拥有庞大的 Action 市场。 `FREEMIUM`
- **[GitLab CI](https://about.gitlab.com/stages-devops-lifecycle/continuous-integration/)** – 集成式流水线，支持自托管 Runner。 `FREEMIUM`
- **[Jenkins](https://www.jenkins.io)** – 灵活、可自主部署的自动化服务器。 `OSS` `FREE`
- **[TeamCity](https://www.jetbrains.com/teamcity/)** – JetBrains 的 CI 服务，提供强大的构建链支持。 `FREEMIUM`
- **[Unity Build Automation](https://docs.unity.com/en-us/build-automation)** – 覆盖 Unity 支持的各平台的云构建及 CI 服务。 `FREEMIUM`
- **[Unreal Horde](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-in-unreal-engine)** – Epic 的开放式构建及测试编排系统。 `OSS` `FREE`

<a name="183-build-systems-and-package-managers"></a>
### 18.3 构建系统与包管理器

- **[Bazel](https://bazel.build)** – 支持超大单一仓库（Monorepo）的隔离式、可扩展构建工具。 `OSS` `FREE`
- **[CMake](https://cmake.org)** – 事实上的 C/C++ 构建配置标准工具。 `OSS` `FREE`
- **[Conan](https://conan.io)** – 适合复杂原生依赖图的 C/C++ 包管理器。 `OSS` `FREE`
- **[Meson](https://mesonbuild.com)** – 快速易用的构建系统，与 Ninja 集成。 `OSS` `FREE`
- **[Ninja](https://ninja-build.org)** – 速度极快的构建执行器。 `OSS` `FREE`
- **[Premake](https://premake.github.io)** – 基于 Lua 的 C/C++ 构建项目生成器。 `OSS` `FREE`
- **[SCons](https://scons.org)** – 基于 Python 的构建系统，常用于引擎及 Mod 开发。 `OSS` `FREE`
- **[vcpkg](https://vcpkg.io)** – Microsoft 的 C/C++ 包管理器，对 Windows 支持出色。 `OSS` `FREE`
- **[xmake](https://xmake.io)** – 现代化 Lua 脚本构建工具，内置包管理。 `OSS` `FREE`

<a name="184-packaging-and-store-delivery"></a>
### 18.4 打包与商店交付

- **[butler](https://itchio.itch.io/butler)** – itch.io 命令行上传工具，支持增量补丁。 `OSS` `FREE`
- **[electron-builder](https://www.electron.build)** – 将 Electron 游戏和工具打包为各桌面操作系统的应用。 `OSS` `FREE`
- **[Electron](https://www.electronjs.org)** – 基于 Chromium 的桌面应用外壳，为众多网页游戏所使用。 `OSS` `FREE`
- **[Facepunch.Steamworks](https://github.com/Facepunch/Facepunch.Steamworks)** – 现代且维护良好的 C# Steamworks 封装库。 `OSS` `FREE`
- **[GodotSteam](https://godotsteam.com)** – Godot 的 Steamworks 集成工具。 `OSS` `FREE`
- **[Inno Setup](https://jrsoftware.org/isinfo.php)** – 免费的可脚本化 Windows 安装程序制作工具。 `OSS` `FREE`
- **[NSIS](https://nsis.sourceforge.io)** – 经典小巧的 Windows 安装程序系统。 `OSS` `FREE`
- **[NW.js](https://nwjs.io)** – 结合 Chromium 和 Node.js，将网页游戏发布为桌面应用。 `OSS` `FREE`
- **[SteamCMD](https://developer.valvesoftware.com/wiki/SteamCMD)** – 命令行 Steam 客户端，用于上传游戏版本及部署专用服务器。 `FREE`
- **[steamworks.js](https://github.com/ceifa/steamworks.js)** – 面向 Node.js 与 Electron 游戏的 Steamworks 绑定。 `OSS` `FREE`
- **[Steamworks.NET](https://steamworks.github.io)** – Steamworks API 的 C# 封装。 `OSS` `FREE`
- **[Tauri](https://tauri.app)** – 为 Web 技术构建的桌面游戏及启动器提供轻量原生外壳。 `OSS` `FREE`
- **[WiX Toolset](https://wixtoolset.org)** – Windows MSI 和 MSIX 安装程序创作工具集。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="19-programming-tools-and-ides"></a>
## 19. 编程工具与 IDE

> 开发者一天大半时间都在键盘前，让这段时间更顺手。

<a name="191-editors-and-ides"></a>
### 19.1 编辑器与 IDE

- **[Android Studio](https://developer.android.com/studio)** – 官方 Android IDE，内置性能分析工具和模拟器。 `FREE`
- **[Cursor](https://cursor.com)** – 围绕 AI 结对编程打造的 VS Code 分支。 `FREEMIUM` `AI`
- **[GNU Emacs](https://www.gnu.org/software/emacs/)** – 高度可定制的编辑器及开发环境。 `OSS` `FREE`
- **[JetBrains CLion](https://www.jetbrains.com/clion/)** – 支持 CMake 和单元测试集成的 C/C++ IDE。 `FREEMIUM`
- **[JetBrains Rider](https://www.jetbrains.com/rider/)** – 出色的 C#/Unity IDE，对 Unity 及 Unreal 开发提供深度支持。 `FREEMIUM`
- **[Neovim](https://neovim.io)** – 高度可扩展的终端编辑器，广受引擎程序员青睐。 `OSS` `FREE`
- **[ReSharper](https://www.jetbrains.com/resharper/)** – Visual Studio 的代码重构及分析扩展。 `PAID`
- **[Sublime Text](https://www.sublimetext.com)** – 轻量高效的编辑器，命令面板体验出色。 `PAID`
- **[Vim](https://www.vim.org)** – 经典始祖级模态编辑器，至今广泛使用。 `OSS` `FREE`
- **[Visual Studio Code](https://code.visualstudio.com)** – 免费的可扩展编辑器，对 C#、Lua 和 Web 开发支持出色。 `FREE`
- **[Visual Studio](https://visualstudio.microsoft.com)** – 完整 Windows IDE，具备强大的 C++ 和 C# 调试能力。 `FREEMIUM`
- **[Windsurf](https://windsurf.com)** – 具备代码库感知工作流的智能体式 AI 编辑器。 `FREEMIUM` `AI`
- **[Xcode](https://developer.apple.com/xcode/)** – Apple 的 IDE，用于 iOS、macOS 和 Metal 开发。 `FREE`
- **[Zed](https://zed.dev)** – 使用 Rust 编写的高速协作编辑器。 `FREEMIUM`

<a name="192-ai-coding-assistants"></a>
### 19.2 AI 编程助手

- **[Aider](https://aider.chat)** – 终端中的 AI 结对编程工具，支持自动 Git 提交。 `OSS` `FREE` `AI`
- **[Claude Code](https://www.anthropic.com/claude-code)** – 基于终端的智能体，可编辑、运行和测试代码。 `PAID` `AI`
- **[Cline](https://cline.bot)** – 智能体式编程助手，提供明确的工具操作批准机制。 `OSS` `FREE` `AI`
- **[Continue](https://www.continue.dev)** – 开源编程助手，可接入任意模型。 `OSS` `FREE` `AI`
- **[GitHub Copilot](https://github.com/features/copilot)** – 在主流 IDE 中提供行内代码补全及聊天功能。 `PAID` `AI`
- **[Tabnine](https://www.tabnine.com)** – 注重隐私的代码补全工具，支持本地部署。 `FREEMIUM` `AI`

<a name="193-developer-utilities"></a>
### 19.3 开发实用工具

- **[bat](https://github.com/sharkdp/bat)** – 支持语法高亮及 Git 集成的 `cat` 增强工具。 `OSS` `FREE`
- **[Bruno](https://www.usebruno.com)** – 离线优先、适合 Git 管理的 API 客户端。 `OSS` `FREE`
- **[Compiler Explorer](https://godbolt.org)** – 直观查看 C++ 代码实际编译得到的汇编。 `OSS` `FREE` `WEB`
- **[CyberChef](https://gchq.github.io/CyberChef/)** – 用于编码及数据转换的网络安全多功能工具箱。 `OSS` `FREE` `WEB`
- **[DB Browser for SQLite](https://sqlitebrowser.org)** – 检查和编辑本地 SQLite 游戏存档。 `OSS` `FREE`
- **[DBeaver](https://dbeaver.io)** – 通用数据库图形界面，适合后端及存档数据调试。 `FREEMIUM`
- **[delta](https://github.com/dandavison/delta)** – 提升代码审查可读性的 Git 差异查看器。 `OSS` `FREE`
- **[DevDocs](https://devdocs.io)** – 以一个快速统一的界面浏览数百种 API 文档。 `OSS` `FREE` `WEB`
- **[fd](https://github.com/sharkdp/fd)** – 简洁高效的 `find` 替代工具。 `OSS` `FREE`
- **[fzf](https://github.com/junegunn/fzf)** – 适用于文件、历史记录等内容的模糊查找工具。 `OSS` `FREE`
- **[GitHub CLI](https://cli.github.com)** – 在终端管理 Issue、PR 及 Release。 `OSS` `FREE`
- **[HTTPie](https://httpie.io)** – 对用户友好的命令行 HTTP 客户端。 `FREEMIUM`
- **[Insomnia](https://insomnia.rest)** – 简洁的 REST/GraphQL 客户端，适用于服务测试。 `FREEMIUM`
- **[jq](https://jqlang.github.io/jq/)** – 在 Shell 中切片、筛选及转换 JSON。 `OSS` `FREE`
- **[JSON Crack](https://jsoncrack.com)** – 将 JSON 可视化为互动图形。 `OSS` `FREE` `WEB`
- **[Manage User Data](https://github.com/Lost-Rabbit-Digital/lrd_user_data)** – Godot 编辑器插件：通过工具栏按钮打开对话框，浏览并选择性删除 `user://` 存档和日志文件。 `OSS` `FREE`
- **[Postman](https://www.postman.com)** – 用于游戏后端的 API 测试与文档工具。 `FREEMIUM`
- **[Rabbit Developer Console](https://github.com/Lost-Rabbit-Digital/lrd_developer_console)** – Godot 4 的游戏内开发控制台，支持自动补全、别名和实时监视叠加层。 `OSS` `FREE`
- **[regex101](https://regex101.com)** – 构建、调试正则表达式，并提供解释。 `FREE` `WEB`
- **[RegExr](https://regexr.com)** – 易用的正则表达式测试工具，附带丰富的社区表达式库。 `FREE` `WEB`
- **[ripgrep](https://github.com/BurntSushi/ripgrep)** – 极快速的递归搜索工具，适用于大型代码库。 `OSS` `FREE`
- **[Wireshark](https://www.wireshark.org)** – 数据包分析工具，用于调试多人联机协议。 `OSS` `FREE`
- **[yq](https://github.com/mikefarah/yq)** – 类似 jq 的工具，用于处理 YAML、XML 和 INI。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="20-core-libraries-physics-and-math"></a>
## 20. 核心库、物理与数学

> 无需从头自行编写，直接链接使用的底层构建模块。

<a name="201-physics-engines"></a>
### 20.1 物理引擎

- **[ammo.js](https://github.com/kripken/ammo.js)** – 将 Bullet 物理引擎编译为 WebAssembly 的版本。 `OSS` `FREE` `WEB`
- **[Box2D](https://box2d.org)** – 被无数游戏采用的标杆级 2D 物理引擎。 `OSS` `FREE`
- **[Bullet Physics](https://github.com/bulletphysics/bullet3)** – 游戏及电影常用的 3D 碰撞、刚体及软体物理引擎。 `OSS` `FREE`
- **[cannon-es](https://github.com/pmndrs/cannon-es)** – 适用于 Three.js 及其他网页引擎的 3D 物理库。 `OSS` `FREE` `WEB`
- **[Chipmunk2D](https://github.com/slembcke/Chipmunk2D)** – 快速轻量的 2D 物理库，提供简洁 C API。 `OSS` `FREE`
- **[Havok](https://www.havok.com)** – 3A 游戏使用的物理及破坏效果中间件。 `PAID`
- **[Jolt Physics](https://github.com/jrouwe/JoltPhysics)** – 现代多线程 3D 物理引擎，应用于《地平线：西之绝境》。 `OSS` `FREE`
- **[Matter.js](https://brm.io/matter-js/)** – 网页 2D 物理引擎，提供出色的在线演示页。 `OSS` `FREE` `WEB`
- **[Newton Dynamics](https://github.com/MADEAPPS/newton-dynamics)** – 以稳定性著称的确定性物理引擎。 `OSS` `FREE`
- **[NVIDIA PhysX](https://github.com/NVIDIA-Omniverse/PhysX)** – 久经生产环境验证的开源 3D 物理引擎。 `OSS` `FREE`
- **[Open Dynamics Engine](https://www.ode.org)** – 历史悠久的开源刚体动力学库。 `OSS` `FREE`
- **[PathFinding.js](https://qiao.github.io/PathFinding.js/visual/)** – 用于网格寻路算法的可视化实验场。 `OSS` `FREE` `WEB`
- **[PixelRope](https://github.com/Lost-Rabbit-Digital/lrd_pixel_rope_physics)** – Godot 4 像素级精准的 2D Verlet 绳索物理插件，采用纯 GDScript。 `OSS` `FREE`
- **[Planck.js](https://piqnt.com/planck.js/)** – 面向浏览器游戏的 Box2D JavaScript 移植版。 `OSS` `FREE` `WEB`
- **[Rapier](https://rapier.rs)** – 高效 Rust 物理引擎，提供 JavaScript 及 Python 绑定。 `OSS` `FREE`
- **[Recast Navigation](https://github.com/recastnavigation/recastnavigation)** – 导航网格生成和寻路的行业标准库。 `OSS` `FREE`

<a name="202-math-libraries"></a>
### 20.2 数学库

- **[cglm](https://github.com/recp/cglm)** – 高度优化的 C 数学库，支持 SIMD。 `OSS` `FREE`
- **[cgmath](https://github.com/rustgd/cgmath)** – 符合 Rust 惯用编程风格的线性代数及几何类型库。 `OSS` `FREE`
- **[DirectXMath](https://github.com/microsoft/DirectXMath)** – Microsoft 的游戏用 SIMD 数学库。 `OSS` `FREE`
- **[Eigen](https://eigen.tuxfamily.org)** – 功能强大的 C++ 线性代数库，适用于模拟及渲染研究。 `OSS` `FREE`
- **[GLM](https://github.com/g-truc/glm)** – 纯头文件 C++ 数学库，API 设计贴近 GLSL。 `OSS` `FREE`
- **[Handmade Math](https://github.com/HandmadeMath/HandmadeMath)** – Handmade 风格的单头文件 C 数学库。 `OSS` `FREE`

<a name="203-serialization-and-data-formats"></a>
### 20.3 序列化与数据格式

- **[cereal](https://uscilab.github.io/cereal/)** – 纯头文件 C++ 序列化库，支持 JSON、XML 及二进制格式。 `OSS` `FREE`
- **[cgltf](https://github.com/jkuhlmann/cgltf)** – 使用 C 编写的单头文件 glTF 加载器。 `OSS` `FREE`
- **[FlatBuffers](https://flatbuffers.dev)** – 零拷贝序列化库，适合快速加载游戏数据。 `OSS` `FREE`
- **[MessagePack](https://msgpack.org)** – 紧凑二进制格式，拥有多种编程语言的实现。 `OSS` `FREE`
- **[nlohmann/json](https://github.com/nlohmann/json)** – 现代 C++ 易用的 JSON 库。 `OSS` `FREE`
- **[Protocol Buffers](https://protobuf.dev)** – 不依赖特定编程语言、基于模式定义的序列化工具，适用于游戏服务。 `OSS` `FREE`
- **[RapidJSON](https://rapidjson.org)** – 速度极快的 C++ SAX/DOM JSON 解析器。 `OSS` `FREE`
- **[stb](https://github.com/nothings/stb)** – 涵盖图像、字体、音频等功能的单文件库集合。 `OSS` `FREE`
- **[tinyobjloader](https://github.com/tinyobjloader/tinyobjloader)** – 小巧快速的 C++ OBJ 加载器。 `OSS` `FREE`
- **[toml++](https://github.com/marzer/tomlplusplus)** – 具有现代 C++ 风格的纯头文件 TOML 解析器。 `OSS` `FREE`
- **[yaml-cpp](https://github.com/jbeder/yaml-cpp)** – C++ YAML 解析及输出库。 `OSS` `FREE`

<a name="204-graphics-apis-and-shader-tooling"></a>
### 20.4 图形 API 与着色器工具

- **[Dawn](https://dawn.googlesource.com/dawn)** – Google 的 WebGPU 实现，应用于 Chrome。 `OSS` `FREE`
- **[DirectX](https://devblogs.microsoft.com/directx/)** – Microsoft 用于 Windows 和 Xbox 的图形及音频 API 系列。 `FREE`
- **[glslang](https://github.com/KhronosGroup/glslang)** – Khronos GLSL/HLSL 编译前端及 SPIR-V 生成器。 `OSS` `FREE`
- **[Metal](https://developer.apple.com/metal/)** – Apple 面向 iOS 和 macOS 的底层 GPU API。 `FREE`
- **[OpenGL](https://www.opengl.org)** – 经典跨平台图形 API。 `FREE`
- **[SPIRV-Cross](https://github.com/KhronosGroup/SPIRV-Cross)** – 将 SPIR-V 着色器转换成其他着色语言。 `OSS` `FREE`
- **[Vulkan](https://www.vulkan.org)** – 低开销、高性能图形及计算 API。 `FREE`
- **[WebGPU](https://www.w3.org/TR/webgpu/)** – 面向 Web 的现代 GPU API。 `FREE` `WEB`
- **[wgpu](https://wgpu.rs)** – WebGPU 的 Rust 实现，适用于原生平台及 Web。 `OSS` `FREE`

<a name="205-text-ui-and-font-libraries"></a>
### 20.5 文本、UI 与字体库

- **[FreeType](https://freetype.org)** – 字体光栅化的标准库。 `OSS` `FREE`
- **[HarfBuzz](https://harfbuzz.github.io)** – 面向复杂文字系统的专业文本塑形库。 `OSS` `FREE`
- **[Nuklear](https://github.com/Immediate-Mode-UI/Nuklear)** – 纯 C 编写的单头文件即时模式 GUI。 `OSS` `FREE`
- **[RmlUi](https://mikke89.github.io/RmlUiDoc/)** – 基于 HTML/CSS 的 C++ 游戏 UI 库。 `OSS` `FREE`
- **[Slint](https://slint.dev)** – 面向 Rust、C++ 和 JavaScript 的声明式 UI 工具包。 `FREEMIUM`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="21-localization-and-accessibility"></a>
## 21. 本地化与无障碍

> 能让更多人真正玩到的游戏，才是更好的游戏。

<a name="211-localization-platforms-and-workflows"></a>
### 21.1 本地化平台与工作流

- **[Crowdin](https://crowdin.com)** – 协作式翻译平台，提供游戏引擎集成。 `FREEMIUM`
- **[Godot Internationalization](https://docs.godotengine.org/en/stable/tutorials/i18n/internationalizing_games.html)** – Godot 内置国际化功能，支持翻译键、CSV 导入及从右至左（RTL）文字。 `OSS` `FREE`
- **[I2 Localization](https://inter-illusion.com/assets/I2LocalizationManual/I2LocalizationManual.html)** – 久经实践检验的 Unity 本地化系统，支持 Google Sheets 同步。 `PAID`
- **[Localization Release Check for Godot](https://stojanovication.itch.io/localization-release-check-for-godot)** – 在线质检工具，用于检查 Godot 项目中已注册的翻译、CSV 占位符以及导出排除项。 `FREEMIUM` `WEB`
- **[Lokalise](https://lokalise.com)** – 带自动化和质检功能的翻译管理平台。 `PAID`
- **[POEditor](https://poeditor.com)** – 简单、价格亲民的字符串管理工具，提供 API。 `FREEMIUM`
- **[Ren'Py Translation](https://www.renpy.org/doc/html/translation.html)** – 视觉小说翻译的内置工具。 `OSS` `FREE`
- **[Smartling](https://www.smartling.com)** – 提供可视化语境的企业级翻译管理工具。 `PAID`
- **[Transifex](https://www.transifex.com)** – 支持持续交付工作流的本地化平台。 `FREEMIUM`
- **[Unity Localization](https://docs.unity3d.com/Packages/com.unity.localization@latest)** – Unity 官方本地化包，支持本地化字符串、素材及智能格式化。 `FREE`
- **[Weblate](https://weblate.org)** – 与 Git 紧密集成的开源翻译平台。 `OSS` `FREE`

<a name="212-accessibility"></a>
### 21.2 无障碍

- **[AbleGamers](https://ablegamers.org)** – 通过玩家顾问小组及无障碍咨询提供支持的慈善机构。 `FREE` `WEB`
- **[Accessibility Insights](https://accessibilityinsights.io)** – Microsoft 免费 UI 无障碍测试工具。 `OSS` `FREE`
- **[Can I Play That?](https://caniplaythat.com)** – 来自残障玩家的无障碍评测及资讯。 `FREE` `WEB`
- **[Color Oracle](https://colororacle.org)** – 适用于整个桌面的免费色觉障碍模拟器。 `OSS` `FREE`
- **[Game Accessibility Guidelines](https://gameaccessibilityguidelines.com)** – 实用且按优先级排列的游戏无障碍功能检查清单。 `FREE` `WEB`
- **[Inclusive Design Toolkit](https://inclusive.microsoft.design)** – Microsoft 面向更广泛用户的包容性设计方法论工具包。 `FREE` `WEB`
- **[NVDA](https://www.nvaccess.org)** – 用于测试语音及 UI 导航的免费屏幕阅读器。 `OSS` `FREE`
- **[SpecialEffect](https://www.specialeffect.org.uk)** – 定制游戏手柄及无障碍资源。 `FREE` `WEB`
- **[Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines)** – Microsoft 发布的详尽、具有研究依据的无障碍要求指南。 `FREE` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="22-learning-and-documentation"></a>
## 22. 学习资源与文档

> 真正能让人学会的教程，以及让你的文档更易读的工具。

<a name="221-courses-tutorials-and-books"></a>
### 22.1 课程、教程与书籍

- **[Acerola](https://www.youtube.com/@Acerola_t)** – 图形编程及渲染技术拆解。 `FREE` `WEB`
- **[Brackeys](https://www.youtube.com/@Brackeys)** – 经典且对初学者友好的游戏开发教程。 `FREE` `WEB`
- **[Catlike Coding](https://catlikecoding.com)** – 深入讲解 Unity 渲染、数学及程序化网格的教程。 `FREE` `WEB`
- **[Coursera](https://www.coursera.org)** – 大学水平的在线课程，许多可免费旁听。 `FREEMIUM` `WEB`
- **[CS50 Introduction to Game Development](https://cs50.harvard.edu/games/)** – Harvard 免费游戏开发课程，使用 Lua 和 Unity 制作游戏。 `FREE` `WEB`
- **[edX](https://www.edx.org)** – 学术级计算机科学及图形学课程。 `FREEMIUM` `WEB`
- **[Freya Holmér](https://www.youtube.com/@Acegikmo)** – 深入浅出地讲解游戏数学与着色器概念。 `FREE` `WEB`
- **[GameDev Academy](https://gamedevacademy.org)** – 涵盖多种引擎及编程语言的大型教程库。 `FREEMIUM` `WEB`
- **[GameDev.tv](https://www.gamedev.tv)** – 广受欢迎的 Unity、Unreal 及 Godot 付费课程。 `PAID`
- **[Game Engine Architecture](https://www.gameenginebook.com)** – Jason Gregory 编写的游戏引擎构建权威著作。 `PAID`
- **[Game Maker's Toolkit](https://www.youtube.com/@GMTK)** – YouTube 上优秀的游戏设计分析频道。 `FREE` `WEB`
- **[Game Programming Patterns](https://gameprogrammingpatterns.com)** – 免费且优秀的游戏代码设计模式著作。 `FREE` `WEB`
- **[GDC Vault](https://gdcvault.com)** – 数千场一线开发者演讲，许多可以免费观看。 `FREEMIUM` `WEB`
- **[GDC YouTube](https://www.youtube.com/channel/UC0JB7TSe49lg56u6qH8y_MQ)** – GDC 演讲免费录像，每年新增内容。 `FREE` `WEB`
- **[GDQuest](https://www.gdquest.com)** – 制作水准较高的 Godot 教程及免费课程。 `FREEMIUM`
- **[Godot Documentation](https://docs.godotengine.org)** – 内容全面、文笔清晰且附有示例的 Godot 引擎官方文档。 `FREE` `WEB`
- **[Godot Recipes](https://kidscancode.org/godot_recipes/4.x/)** – 解决 Godot 常见任务的简短实用教程。 `FREE` `WEB`
- **[Handmade Hero](https://handmadehero.org)** – 不借助外部库，使用 C 语言从零搭建完整游戏的系列教程。 `FREE` `WEB`
- **[Learn OpenGL](https://learnopengl.com)** – 现代 OpenGL 的优秀系统化入门教程。 `FREE` `WEB`
- **[MDN Games](https://developer.mozilla.org/en-US/docs/Games)** – 全面扎实的入门资料，帮助学习浏览器游戏开发。 `FREE` `WEB`
- **[MIT OpenCourseWare](https://ocw.mit.edu)** – MIT 免费课程资料，包含图形学及算法。 `FREE` `WEB`
- **[Physically Based Rendering](https://pbr-book.org)** – 经典渲染教材的免费在线版本。 `FREE` `WEB`
- **[PlayDrop Sliding Ice Puzzle](https://www.playdrop.ai/create/learn/build-a-sliding-ice-puzzle)** – 制作滑行解谜关卡，测试最短路径及可能使玩家陷入死局的移动序列。 `FREE` `WEB`
- **[Ray Tracing in One Weekend](https://raytracing.github.io)** – 利用一个周末从零构建路径追踪渲染器。 `FREE` `WEB`
- **[Real-Time Rendering](https://www.realtimerendering.com)** – 现代实时图形学的权威参考教材。 `PAID`
- **[Red Blob Games](https://www.redblobgames.com)** – 有关寻路、六边形网格及程序化地图的交互式文章。 `FREE` `WEB`
- **[Sebastian Lague](https://www.youtube.com/@SebastianLague)** – 精彩讲解程序化生成及模拟技术的创作者。 `FREE` `WEB`
- **[The Cherno](https://www.youtube.com/@TheCherno)** – 从底层视角讲解 C++、引擎架构及图形学。 `FREE` `WEB`
- **[The Coding Train](https://thecodingtrain.com)** – 富有趣味的 JavaScript 创意编程挑战。 `FREE` `WEB`
- **[Unity Learn](https://learn.unity.com)** – 官方课程、项目及学习路径。 `FREE` `WEB`
- **[Unreal Engine Learning](https://dev.epicgames.com/community/unreal-engine/learning)** – Unreal 官方学习门户，提供样例及课程。 `FREE` `WEB`
- **[Vulkan Tutorial](https://vulkan-tutorial.com)** – 从创建第一个窗口到实现光照的循序渐进 Vulkan 教程。 `FREE` `WEB`
- **[Zenva Academy](https://academy.zenva.com)** – 系统化的游戏开发及编程课程。 `PAID`

<a name="222-documentation-tooling"></a>
### 22.2 文档工具

- **[Docusaurus](https://docusaurus.io)** – 支持版本管理和搜索的文档站点框架。 `OSS` `FREE`
- **[Doxygen](https://www.doxygen.nl)** – 根据 C++ 代码注释生成 API 文档。 `OSS` `FREE`
- **[GitBook](https://www.gitbook.com)** – 协作文档平台，提供易用编辑器及 Git 同步。 `FREEMIUM`
- **[mdBook](https://rust-lang.github.io/mdBook/)** – 以 Rust Book 风格制作 Markdown 书籍。 `OSS` `FREE`
- **[MkDocs](https://www.mkdocs.org)** – 基于 Markdown 的静态文档站点生成工具。 `OSS` `FREE`
- **[MkDocs Material](https://squidfunk.github.io/mkdocs-material/)** – 精美且功能丰富的 MkDocs 主题。 `OSS` `FREE`
- **[Read the Docs](https://readthedocs.org)** – 为文档提供免费托管及按版本构建服务。 `FREEMIUM`
- **[Sphinx](https://www.sphinx-doc.org)** – Python 文档生成器，拥有庞大的扩展生态。 `OSS` `FREE`
- **[VitePress](https://vitepress.dev)** – 基于 Vite 和 Vue 的高速 Markdown 文档站点工具。 `OSS` `FREE`

<a name="223-awesome-lists-and-reference-indexes"></a>
### 22.3 Awesome 清单及参考索引

- **[awesome-creative-coding](https://github.com/terkelg/awesome-creative-coding)** – 生成艺术及创意编程资源。 `OSS` `FREE`
- **[awesome-gamedev](https://github.com/Calinou/awesome-gamedev)** – 精选免费游戏开发软件及资源合集。 `OSS` `FREE`
- **[awesome-game-engine-dev](https://github.com/stevinz/awesome-game-engine-dev)** – 大型游戏引擎开发库及学习资料索引。 `OSS` `FREE`
- **[awesome-gamemaker](https://github.com/bytecauldron/awesome-gamemaker)** – GameMaker 库、扩展及项目合集。 `OSS` `FREE`
- **[awesome-godot](https://github.com/godotengine/awesome-godot)** – Godot 插件、项目及工具合集。 `OSS` `FREE`
- **[awesome-unity](https://github.com/RyanNielson/awesome-unity)** – 精选 Unity 素材、库及工具。 `OSS` `FREE`
- **[awesome-unreal](https://github.com/insthync/awesome-unreal)** – Unreal Engine 插件、样例及资源。 `OSS` `FREE`
- **[Game Data JSON sample](https://luzivaltic.itch.io/game-data-free-sample)** – 记录五种无需密钥的游戏数据 API 的实测状态、延迟及 JSON 字段。 `FREE` `AI`
- **[magictools](https://github.com/ellisonleao/magictools)** – 经典游戏开发资源清单。 `OSS` `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="23-communities-news-and-game-jams"></a>
## 23. 社区、资讯与 Game Jam

> 在这里提出问题、展示作品，并获得有时尖锐却有价值的反馈。

<a name="231-communities-and-forums"></a>
### 23.1 社区与论坛

- **[ArtStation](https://www.artstation.com)** – 面向游戏美术师的作品集平台及灵感来源。 `FREE` `WEB`
- **[GameDev.net](https://www.gamedev.net)** – 一线开发者贡献的文章、论坛及博客。 `FREE` `WEB`
- **[Godot Forum](https://forum.godotengine.org)** – Godot 官方社区问答论坛。 `FREE` `WEB`
- **[PixelJoint](https://pixeljoint.com)** – 像素画图库及论坛，每周举办挑战。 `FREE` `WEB`
- **[Polycount](https://polycount.com)** – 专注 3D 美术点评及技术交流的社区。 `FREE` `WEB`
- **[r/gamedev](https://www.reddit.com/r/gamedev/)** – 大型综合游戏开发社区。 `FREE` `WEB`
- **[r/godot](https://www.reddit.com/r/godot/)** – 活跃的 Godot 社区，每天设有求助讨论。 `FREE` `WEB`
- **[r/GraphicsProgramming](https://www.reddit.com/r/GraphicsProgramming/)** – 深入交流渲染器及 GPU 编程的社区。 `FREE` `WEB`
- **[r/IndieDev](https://www.reddit.com/r/IndieDev/)** – 侧重独立游戏的讨论、作品展示及开发复盘。 `FREE` `WEB`
- **[r/pixelart](https://www.reddit.com/r/pixelart/)** – 关于像素画及动画的作品反馈社区。 `FREE` `WEB`
- **[r/roguelikedev](https://www.reddit.com/r/roguelikedev/)** – Roguelike 开发社区，每年举办系列教程活动。 `FREE` `WEB`
- **[r/Unity3D](https://www.reddit.com/r/Unity3D/)** – Unity 求助、作品分享及技术讨论社区。 `FREE` `WEB`
- **[r/unrealengine](https://www.reddit.com/r/unrealengine/)** – Unreal 问答、素材市场资讯及作品展示社区。 `FREE` `WEB`
- **[TIGSource](https://www.tigsource.com)** – 历史悠久的独立游戏开发博客和论坛，拥有大量开发日志。 `FREE` `WEB`
- **[Unity Discussions](https://discussions.unity.com)** – Unity 官方社区问答及公告。 `FREE` `WEB`
- **[Unreal Engine Forums](https://forums.unrealengine.com)** – Unreal 官方社区论坛。 `FREE` `WEB`
- **[Way of the Pixel](https://wayofthepixel.net)** – 像素画作品点评与技术讨论社区。 `FREE` `WEB`

<a name="232-news-and-portals"></a>
### 23.2 资讯与门户

- **[80.lv](https://80.lv)** – 每日美术制作拆解、工具介绍及行业访谈。 `FREE` `WEB`
- **[Game Developer](https://www.gamedeveloper.com)** – 原 Gamasutra，提供开发复盘、游戏商业及设计文章。 `FREE` `WEB`
- **[GamesIndustry.biz](https://www.gamesindustry.biz)** – 游戏行业资讯、市场数据及商业分析。 `FREE` `WEB`
- **[IndieDB](https://www.indiedb.com)** – 独立游戏简介、开发日志及发布动态追踪平台。 `FREE` `WEB`
- **[Indie Games Plus](https://indiegamesplus.com)** – 报道小众、奇特而美丽的独立游戏。 `FREE` `WEB`

<a name="233-game-jams"></a>
### 23.3 Game Jam 活动

- **[7DRL Challenge](https://7drl.com)** – 用七天时间制作一款完整的 Roguelike 游戏。 `FREE` `WEB`
- **[Alakajam](https://alakajam.com)** – 气氛友好的社区 Game Jam，设有作品反馈环节。 `FREE` `WEB`
- **[GitHub Game Off](https://itch.io/jam/game-off-2024)** – GitHub 每年举办的为期一个月的 Game Jam。 `FREE` `WEB`
- **[Global Game Jam](https://globalgamejam.org)** – 每年一月在全球各地举办的线下游戏开发活动。 `FREE` `WEB`
- **[GMTK Game Jam](https://itch.io/jam/gmtk-jam)** – Game Maker's Toolkit 主办的大型年度 Game Jam。 `FREE` `WEB`
- **[itch.io Jams](https://itch.io/jams)** – 涵盖各类规模 Game Jam 的大型活动日历。 `FREE` `WEB`
- **[js13kGames](https://js13kgames.com)** – 在 13 KB 的体积限制内制作一款 JavaScript 游戏。 `FREE` `WEB`
- **[Ludum Dare](https://ldjam.com)** – 自 2002 年持续举办的经典 48 小时 Game Jam。 `FREE` `WEB`
- **[Nordic Game Jam](https://nordicgamejam.com)** – 全球规模最大的 Game Jam 活动之一。 `FREE` `WEB`
- **[ProcJam](https://procjam.com)** – 以生成世界、音乐、生物等内容为主题的 Game Jam。 `FREE` `WEB`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="24-everyday-utilities"></a>
## 24. 日常实用工具

> 虽然并非游戏开发专用，但你很可能每天都会用到。

<a name="241-files-archives-and-sync"></a>
### 24.1 文件、压缩与同步

- **[7-Zip](https://www.7-zip.org)** – 高压缩比的免费文件归档压缩工具。 `OSS` `FREE`
- **[Advanced Renamer](https://www.advancedrenamer.com)** – 功能强大、易于使用且支持预览的批量文件重命名工具。 `FREEMIUM`
- **[Bulk Rename Utility](https://www.bulkrenameutility.co.uk)** – 使用正则表达式和编号规则批量重命名文件。 `FREE`
- **[croc](https://github.com/schollz/croc)** – 一条命令即可在两台计算机之间传输文件。 `OSS` `FREE`
- **[Everything](https://www.voidtools.com)** – 在所有磁盘中即时搜索文件名。 `FREE`
- **[ExifTool](https://exiftool.org)** – 读取和写入各种媒体文件的元数据。 `OSS` `FREE`
- **[IrfanView](https://www.irfanview.com)** – 轻量且速度极快的图像查看器。 `FREE`
- **[LocalSend](https://localsend.org)** – 通过本地网络实现跨设备文件共享。 `OSS` `FREE`
- **[PeaZip](https://peazip.github.io)** – 支持超过 200 种格式的开源压缩软件。 `OSS` `FREE`
- **[rclone](https://rclone.org)** – 从命令行同步及挂载 70 多家云存储服务。 `OSS` `FREE`
- **[Syncthing](https://syncthing.net)** – 无需云账号的点对点文件夹同步工具。 `OSS` `FREE`
- **[XnConvert](https://www.xnview.com/en/xnconvert/)** – 批量图像格式转换、缩放及水印添加。 `FREE`

<a name="242-capture-recording-and-media"></a>
### 24.2 截图、录屏及媒体处理

- **[Beyond Compare](https://www.scootersoftware.com)** – 适用于大型素材目录的专业差异比较工具。 `PAID`
- **[Flameshot](https://flameshot.org)** – 适用于 Linux 和 Windows、注释功能丰富的截图工具。 `OSS` `FREE`
- **[GifCam](https://blog.bahraniapps.com/gifcam/)** – 简单的 GIF 录制器，支持逐帧编辑。 `FREE`
- **[HandBrake](https://handbrake.fr)** – 用于宣传片和开发日志的视频格式转换及压缩工具。 `OSS` `FREE`
- **[LICEcap](https://www.cockos.com/licecap/)** – 体积小巧、历史悠久且实用的 GIF 屏幕录制器。 `OSS` `FREE`
- **[ScreenToGif](https://www.screentogif.com)** – 录制屏幕区域，并在导出前逐帧编辑。 `OSS` `FREE`
- **[ShareX](https://getsharex.com)** – Windows 截图、GIF 录制及自动上传工具。 `OSS` `FREE`
- **[Snipaste](https://www.snipaste.com)** – 将截图置顶在屏幕上，便于参考和对比。 `FREE`
- **[VLC](https://www.videolan.org/vlc/)** – 几乎可以播放各种媒体格式，包括不常见的引擎录制文件。 `OSS` `FREE`
- **[WinMerge](https://winmerge.org)** – 脚本和配置文件的文件夹可视化差异比较工具。 `OSS` `FREE`

<a name="243-environment-and-package-management"></a>
### 24.3 环境与包管理

- **[AutoHotkey](https://www.autohotkey.com)** – 通过脚本自动化各种 Windows 操作，常用于构建快捷操作。 `OSS` `FREE`
- **[Bun](https://bun.sh)** – 集 JavaScript 运行时、打包器及包管理器于一体。 `OSS` `FREE`
- **[Chocolatey](https://chocolatey.org)** – Windows 软件包管理器。 `OSS` `FREE`
- **[Ghostty](https://ghostty.org)** – 快速的原生终端，默认配置合理。 `OSS` `FREE`
- **[Homebrew](https://brew.sh)** – 适用于 macOS 和 Linux 的包管理器。 `OSS` `FREE`
- **[iTerm2](https://iterm2.com)** – 面向 macOS 高级用户的终端工具。 `OSS` `FREE`
- **[mise](https://mise.jdx.dev)** – 用一个工具管理运行时、环境及任务。 `OSS` `FREE`
- **[Notepad++](https://notepad-plus-plus.org)** – 可靠的 Windows 文本编辑器，适合快速编辑文件。 `OSS` `FREE`
- **[nvm](https://github.com/nvm-sh/nvm)** – 经典 Node.js 版本管理器。 `OSS` `FREE`
- **[pnpm](https://pnpm.io)** – 快速且节省磁盘空间的 Node.js 包管理器。 `OSS` `FREE`
- **[PowerToys](https://learn.microsoft.com/en-us/windows/powertoys/)** – Microsoft 为高级用户提供的工具箱，包括 FancyZones、PowerRename 和 ColorPicker。 `OSS` `FREE`
- **[Scoop](https://scoop.sh)** – 面向 Windows 开发工具的命令行安装器。 `OSS` `FREE`
- **[uv](https://docs.astral.sh/uv/)** – 速度极快的 Python 包和项目管理器。 `OSS` `FREE`
- **[Volta](https://volta.sh)** – 按项目轻松管理 Node.js 版本。 `OSS` `FREE`
- **[WezTerm](https://wezterm.org)** – GPU 加速、高度可定制的终端。 `OSS` `FREE`
- **[Windows Terminal](https://github.com/microsoft/terminal)** – 适用于 Windows 的现代多标签终端。 `OSS` `FREE`
- **[winget](https://learn.microsoft.com/en-us/windows/package-manager/)** – Microsoft 官方 Windows 包管理器。 `FREE`
- **[WSL](https://learn.microsoft.com/en-us/windows/wsl/)** – 在 Windows 上原生运行 Linux 工具链。 `FREE`

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

<a name="contributing"></a>
## 贡献指南

这份清单因社区的参与而不断完善。发现遗漏的工具、更好的替代方案，或者失效的链接？

**无需先开 Issue，直接提交 Pull Request（PR）即可。** 一行介绍就够了，CI 会自动检查链接。

1. 打开 [README.md](README.md)，点击 ✏️ 编辑图标；如无写入权限，GitHub 会提示 Fork 仓库。
2. 在相应子分类内按**工具名称字母顺序**添加条目，并同步更新中文版。
3. 保持条目格式：工具名加链接、一句用途介绍、英文标签。以下是清单中的现有条目示例：`` - **[Bevy](https://bevyengine.org)** – 基于 ECS 架构的数据驱动 Rust 引擎，社区十分活跃。 `OSS` `FREE` ``。
4. 提交更改并发起 PR。若格式略有偏差，维护者会在审阅时协助调整。

更多细节见 **[中文版贡献指南](CONTRIBUTING.zh-CN.md)**。

> 请勿添加推广返佣链接、短链接，或尚未亲自使用或验证的工具。

<a name="link-health"></a>
## 链接健康检查

仓库中的链接通过自动化流程进行检查：

- 每次推送及 PR 时运行（`.github/workflows/link-check.yml`）
- 每周定时运行，及时发现悄然失效的网站

在本地运行相同的检查：

```bash
python3 scripts/check_links.py                # 检查所有 Markdown 文件
python3 scripts/check_links.py README.md      # 检查单个文件
python3 scripts/check_links.py --report report.md --json report.json
python3 scripts/check_links.py --fail-on-blocked   # 更严格的 CI 检查
```

结果分为 **broken（失效）**：404、410、DNS 故障或 TLS 证书错误；**blocked（受限）**：站点在线但拒绝自动访问；**unverified（未验证）**：两次尝试均未响应，通常是服务器较慢或网络暂时波动。异常会在报告前再次检查，避免单次网络波动造成误报。

脚本仅需 **Python 3.9+**，无需安装额外依赖。对于正常访问却无法由自动程序验证的链接，使用 [`.linksignore`](.linksignore) 规则跳过，并为每条例外注明简短理由。

<a name="license"></a>
## 许可证

[![CC0](https://img.shields.io/badge/license-CC0%201.0-lightgrey.svg?style=flat-square)](LICENSE)

清单以 [CC0 1.0 Universal](LICENSE) 发布，属于公共领域贡献。可以自由使用、Fork 或二次创作，无需署名。所收录的第三方工具和素材仍遵循各自的许可。

<div align="center">

<img src="image/line-svg-3D444D-alg.svg" alt="" width="100%">

**凝聚社区智慧，汇集实用工具。**

<sub>原项目由 [GameDev-Toolkit](https://github.com/GameDev-Toolkit) 和[贡献者](https://github.com/GameDev-Toolkit/awesome-GameDev-tool/graphs/contributors)维护。</sub>

</div>
