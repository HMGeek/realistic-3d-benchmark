我先按调研流程读技能说明，再用 X、网页和 GitHub 检索核对 2026 年底到 2027 年初还在热的项目，避免凭印象列名单。

使用 agent-reach 的 GitHub（gh CLI）和 Twitter（twitter-cli），并同时用内置 X 搜索和网页搜索交叉核对。先拉近两个月的仓库、趋势和讨论。

仓库元数据已经对上。接下来核对 README 里的模型支持和近两周的热度证据，避免把过时项目或只支持自家模型的工具混进去。

截至 **2027-01-01 11:08 UTC**，GitHub API 的 `stargazers_count` 如下。检索用了 X 关键词搜索（2026-12-01 起）、网页搜索，以及 agent-reach 的 GitHub（`gh` CLI）。本次没有打开到 GitHub Trending 名次页，表里不写排名。

能跑 **GPT-6.3 / GPT-6** 的，是「技能或 MCP 不自带模型，挂到 Codex 上，由 Codex 选模型」。依据在 [openai/codex#67276](https://github.com/openai/codex/pull/67276)（提交 [219674a](https://github.com/openai/codex/commit/219674a394f68f29af6b2a10225c5bd176c9b74c)）：目录里的模型 id 是 `gpt-6.3-astra`。自定义 OpenAI 兼容接口写成 `model = "gpt-6.3-astra"` 加 `[model_providers.*]`，见 [issue #67431](https://github.com/openai/codex/issues/67431)。[issue #71427](https://github.com/openai/codex/issues/71427)（2026-12-28）记录有账号请求了 `gpt-6.3-astra`，响应侧仍是别的模型，配置成功和实际跑到该模型是两件事。

## 总表

| 项目 | Stars | 做什么 | GPT-6.3 / GPT-6 |
|---|---:|---|---|
| [openai/codex](https://github.com/openai/codex) | 140,923 | 终端编码代理，技能的宿主 | **原生。** 目录含 `gpt-6.3-astra`，也可用自定义 provider |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 19,856 | 82 个游戏技能，覆盖 Godot、Unity、Unreal、Bevy、Phaser、three.js、Roblox 等 | **可以。** README 写明 Claude Code、Codex、Cursor、Copilot、Gemini CLI。模型由宿主决定 |
| [MengTo/Skills](https://github.com/MengTo/Skills) | 14,891 | 设计/Three.js/游戏技能；Rain Hollow 含 Boss、视频转动画、程序地牢 | **可以。** README 写给 Codex、Claude Code、Cursor。作者写明 Rain Hollow 用 Astra 6.3 写代码，动作参考是 Meta Muse Video 2 |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 8,300 | 把本地编码代理接成小游戏工作台：模板、试玩、上架 | **可以（本地）。** README 点名 DeepSeek、Claude Code、Codex、Gemini，以及约 22 个本地代理。云端 OpenDesign 用哪一款模型，README 没有写成 GPT-6.3 |
| [htdt/godogen](https://github.com/htdt/godogen) | 7,995 | Godot、Bevy、Babylon.js、three.js、HTML 的做游戏技能 | **编码可以，出图是另一条线。** 技能给 Claude Code、Codex、Antigravity。`asset-gen` 的图走 **GPT-Image-2.6**（`OPENAI_API_KEY`）；3D/音效还可走本地 GPU、xAI、Gemini、Tripo |
| [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | 4,147 | 10 个 Three.js 游戏技能，导演技能再分到玩法、画面、特效、UI | **可以。** README 写明 Codex、Claude Code、Antigravity，并给出 `npx skills add ... -a codex` |
| [genex-games/genex-desktop](https://github.com/genex-games/genex-desktop) | 1,043 | 桌面游戏工场：Unity、Unreal、Godot、Roblox、Three.js，带视觉检查 | **写明 GPT-6.3。** [0.2.15 发布说明](https://github.com/genex-games/genex-desktop/releases)（2026-12-12）：新对话跟随 Codex 当前默认模型，例如 GPT-6.3；GPT-6.3 需要 Codex 0.177.1 或更新。同一应用也可接 Claude、Grok、OpenRouter 和本地模型 |
| [StarKnightt/world-taste](https://github.com/StarKnightt/world-taste) | 522 | Three.js 场景技能：美术方向、实景参考、浏览器截图检查 | **可以。** README：任何 Agent Skills 宿主，并点名 Claude Code、Codex、Cursor、Gemini CLI、OpenCode |
| [hyp3rclaw/crayon-humans](https://github.com/hyp3rclaw/crayon-humans) | 55 | 浏览器 3D 人体编辑器，2113+ 动作，导出 GLB/FBX/VRM | **编辑器无模型。** [AGENTS.md](https://github.com/hyp3rclaw/crayon-humans/blob/main/AGENTS.md) 让代理用浏览器 JS 改角色。配了 GPT-6.3 的 Codex 可以驱动它 |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 42,985 | MCP：用任意 LLM 操作正在运行的 Blender | **可以。** 仓库描述是任意 LLM。Codex 配 `gpt-6.3-astra` 后通过 MCP 驱动，插件自己不调用 GPT |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 136,078 | 前端网页技能：版式、文案、浏览器检查 | **可以。** README 有 Codex 插件命令 `codex plugin marketplace add Leonxlnx/taste-skill`，也有 Claude Code 插件 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 134,850 | 前端设计词汇和防「AI 味」检查，给编码代理用 | **可以。** README 点名 Codex CLI（命令 `$impeccable`），同时列出 Claude Code、Grok Build、Copilot、Gemini CLI 等 |
| [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 14,309 | 图生带纹理 3D | **自家 3D 生成模型。** 最近一次 push 是 2026-07-10 |
| [Tencent-Hunyuan/Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | 16,301 | 混元 3D：先形体再纹理 | **自家 3D 生成模型。** 最近一次 push 是 2025-10-28 |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 154,187 | 本地节点式扩散界面，做概念图、贴图、序列帧 | **加载你自己的扩散权重。** 它不是 Codex 那种 GPT-6.3 编码代理 |
| [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra) | 1,211 | GPT-6.3 Astra 作品索引（描述写 2,908 件）加一个供代理检索的 skill | **索引对象就是 GPT-6.3 作品**，本身不替代编码模型 |

同一次 API 里，运行时 [mrdoob/three.js](https://github.com/mrdoob/three.js) 是 **123,756** star，push 于 2027-01-01 10:54 UTC。它是上面多数网页 3D 游戏的渲染库，自己不选 GPT 或 Claude。

## 分项和热度

**小游戏 / 3D 场景技能（挂 Codex 即走 GPT-6.3）**

- [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)：3.0 的 Game Loop 从一句话做到可玩并按试玩改。push 于 2026-12-31。安装：`npx skills add gamedev-skills/awesome-gamedev-agent-skills -y`。
- [MengTo/Skills](https://github.com/MengTo/Skills)：Rain Hollow 三则技能在 [README](https://github.com/MengTo/Skills) 和 [RAIN-HOLLOW.md](https://github.com/MengTo/Skills/blob/main/RAIN-HOLLOW.md)。作者写「I made Rain Hollow with Astra 6.3」。2027-01-01 仍在被转发：[mugen](https://x.com/mugen_drift/status/2138866809675583619)（约 1,550 次浏览，帖内写约 14.1K star）、[denziideng](https://x.com/denziideng/status/2138894051684577504)、[XiaoyuWithAI](https://x.com/XiaoyuWithAI/status/2138899823881224560)。
- [threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills)：push 于 2026-12-10。导演技能名是 `threejs-game-director`。
- [godogen](https://github.com/htdt/godogen)：push 停在 2026-11-21。2026-12-24 的报道：[AlphaSignal](https://alphasignal.ai/repo/open-source-godogen-turns-a-text-description-into-a-playable-game)。编码代理可选 Codex；出图 README 写的是 GPT-Image-2.6，不是 GPT-6.3 文本模型。
- [world-taste](https://github.com/StarKnightt/world-taste)：push 于 2026-12-25。2026-12-31 的介绍：[Hermes 转 AlphaSignal](https://hermes-ai.net/news/world-taste-makes-coding-agents-inspect-and-fix-their-own-3d-scenes/)。这次 X 抽样里没有单条高互动原帖。
- [opengame](https://github.com/nexu-io/opengame)：push 于 **2027-01-01 06:48 UTC**。当天帖：[查无此人](https://x.com/5o2enj/status/2138948850073174258)（帖内写 8,278 star，API 随后是 8,300）、[阿卷卷](https://x.com/0qoexz/status/2138915926330532141)。
- [genex-desktop](https://github.com/genex-games/genex-desktop)：push 于 **2027-01-01 05:30 UTC**。GPT-6.3 的原话在 [v0.2.15 发布说明](https://github.com/genex-games/genex-desktop/releases)（2026-12-12）。2026-12-29 报道：[AlphaSignal](https://alphasignal.ai/repo/genex-desktop-gives-ai-game-building-agents-a-visual-judge-to-catch-bad-edits)。搜 “genex” 时撞上同名财富号，没有采用那些帖。

**3D 美术与角色**

- [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)：push 于 2026-12-29。当天帖：[奶蛙的 20 仓库串](https://x.com/naiwarun/status/2138907157789561155)（把 TRELLIS.2、Hunyuan3D-2、这个 MCP、three.js 放在一起）、[Sparsh Gaur](https://x.com/SparshGaur369/status/2138908267740852610)。更早的高互动串：[kanesy 2027-01-01](https://x.com/kanesy0x/status/2138949062137110642) 引用 [anstap 2026-12-22](https://x.com/anstapnever/status/2135393623558807913)（约 34.3 万以上浏览量级，工具抓到约 644,779 次浏览）。
- [crayon-humans](https://github.com/hyp3rclaw/crayon-humans)：2027-01-01 开源，push 于 07:36 UTC，所以 star 还只有 55。原帖：[Tushar](https://x.com/TusharXo/status/2138892823483310218)（抓取时约 203 赞、7,516 次浏览、298 次收藏）、[官方账号](https://x.com/usecrayon/status/2138904457132073185)。导出需署名 “Made with Crayon Humans by Crayon”。
- [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) 与 [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)：生成器是各自的 3D 模型。当天讨论见上面的 [奶蛙帖](https://x.com/naiwarun/status/2138907157789561155)。代码停更，热度在帖子里。
- [ComfyUI](https://github.com/Comfy-Org/ComfyUI)：push 于查询当时（11:07 UTC）。同一天的工具串把它和 Blender MCP、three.js 放在一起：[kanesy](https://x.com/kanesy0x/status/2138949062137110642)。

**前端网页**

- [taste-skill](https://github.com/Leonxlnx/taste-skill)：push 于 2026-12-28。Codex 与 Claude Code 都有插件入口。出现在 [kanesy / anstap](https://x.com/anstapnever/status/2135393623558807913) 那条高浏览串里。
- [impeccable](https://github.com/pbakaus/impeccable)：push 于 **2027-01-01 10:01 UTC**。同一条串里被当成「检查代理做出的界面」的技能。

**GPT-6.3 作品目录**

- [awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra)：push 于 2026-12-27。仓库描述写收录 2,908 件 GPT-6.3 Astra 作品，并附一个给代理搜索的 skill。12 月中旬的游戏向工具串（引擎和代理混列）：[seeconvm 2026-12-18](https://x.com/seeconvm/status/2133910290420969783)（约 518 赞、32,899 次浏览）、[0xnoonez 2026-12-14](https://x.com/0xnoonez/status/2132616963008471427)（约 518 赞、50,833 次浏览）。

## 怎么读「能不能用 GPT-6.3」

1. **Codex 技能 / MCP（上表前 12 项里除 Crayon 编辑器本体、以及 Godogen 的出图步骤）**  
   安装进项目后，在 Codex 里把模型设成 `gpt-6.3-astra`（或目录里的其他 GPT-6 id，例如讨论里出现过的 `gpt-6-astra`、`gpt-6.2-astra`）。技能文件不绑定 Claude。Genex 是其中把 GPT-6.3 写进发布说明的一个。

2. **Godogen 要拆开看**  
   写玩法、跑引擎：Codex 即可，因而可以是 GPT-6.3。生成图片：README 写的是 GPT-Image-2.6。立体角色、音效、语音：本地 `godogen_assets`，或 xAI / Gemini / Tripo 的 key。

3. **自家生成器**  
   TRELLIS.2、Hunyuan3D-2、ComfyUI 出的是模型或像素，不负责「用 GPT-6.3 写游戏循环」。常见接法是它们出资产，再由 Codex 上的 three.js / Blender MCP 技能放进场景。

4. **只支持 Claude 的热门游戏框架，这次没核到公开仓库**  
   网页上有 Higgsfield MCP 配 Claude Opus 5.6 做浏览器 3D 射击的转述（[vc.ru，2026-12-25](https://vc.ru/ai/3352499-3d-shuter-3-na-3-za-3-chasa-pryamo-v-brauzere-demo-higgsfield-i-claude-opus-56-posmotreli-bolshe-783-tys-raz)）。没有核对到对应的公开 GitHub 和原帖 id，所以没有放进表。

X 上那些「19/20 个仓库」帖把 Godot、Phaser、PixiJS、Babylon.js 和真正的 skill 混在一列。那些是引擎和库；选 GPT-6.3 还是 Claude，发生在 Codex 或 Claude Code，不发生在引擎里。

Agent Reach 有新版 v1.6.3，复制这句话给我即可更新：帮我更新 Agent Reach：https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md
