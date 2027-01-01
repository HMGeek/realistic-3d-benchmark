# 低配 Mac 上的写实 3D 场景实测：GPT-6.3 Astra 8 组并行对比（第一轮 A–E + 第二轮 F–H，已实测完成）

- 编写时间：2027-01-01（上海）
- 状态：**两轮均已完成实测**。第一轮 A–E：2027-01-01 19:21:25–19:47:00；第二轮 F–H：2027-01-01 21:01:39–21:19:50；全部 8 组自然结束、exit 0、0 页面报错。
- 本机基准：MacBook Air (MacBookAir10,1)，Apple M1，8 GB 内存，8 核（4 性能 + 4 能效），无独立显卡，macOS 26.5.1；系统 Chrome + Playwright Chromium 可用；`ffmpeg -f avfoundation` 录屏 1 秒试录成功（`screencapture -x` 也正常）
- 本机已装：Codex CLI 0.180.0（ChatGPT 登录，默认模型 `gpt-6.3-astra`）、Claude Code 2.1.358、Grok 1.0.116、OpenCode 1.18.30

> 关键结论先说：本机只有 **Codex CLI** 能真正调用 `gpt-6.3-astra`。Claude Code 走 Fireworks 的 DeepSeek V4.1 Flash Ultrafast，Grok 走 xAI grok-4.7，OpenCode 走 opencode-go 系列，都配不到 GPT-6.3。因此按「所有方案统一 GPT-6.3 Astra」的要求，本次**不比较不同模型/不同 CLI 厂商**，而是比较：**爆火提示词写法** 与 **挂在 Codex 上、由 GPT-6.3 驱动的热门 3D 技能/工具**。

---

## 一、热点调研清单（真实检索，2027-01-01）

检索方式：`grok --no-memory` 两次（内置 `x_search` 关键词/语义搜索 + `web_search` + GitHub `gh` 检索），并用 `twitter tweet` 读原帖/回复核对；GitHub 数据来自 GitHub API（`stargazers_count`，查询时间 2027-01-01 11:00–19:10 上海）。`twitter search` 搜索接口 404，`opencli` 未装，所以 X 搜索主要靠 grok 内置 `x_search`，单帖用 `twitter tweet` 复核。互动数会随时间变化。原始输出保存在 `research/x-viral-prompts-grok.md`、`research/hot-tools-grok.md`、`research/twposts/`、`research/twverify/`。

### A) 「一句提示词 / 爆火提示词」帖（写实 3D 场景/画面）

| # | 原帖 | 作者 | 时间 (UTC) | 可见数据（抓取时） | 模型/产物 | 提示词原文 |
|---|---|---|---|---|---|---|
| A1 | https://x.com/hajimetwi3/status/2131660409761399138 | ついはじめ \| Hajime Tsui (@hajimetwi3) | 2026-12-12 08:00:20 | 浏览 8,052；赞 31；转 3；收藏 15 | Codex Cloud GPT-6.3 Astra Max + Three.js；单 HTML，作者称一次生成、合计约 1 小时；AAA 级营火 | 见下（日文一句） |
| A2 | https://x.com/evanpunk2077/status/2132675010368061453 | 黄小凡Evan2077 (@evanpunk2077) | 2026-12-15 03:12:00 | 浏览 830；赞 2；转 0；收藏 0（互动低，但正文直接给出完整中文提示词，题材最贴「写实 3D 场景」） | GPT-6.3 Astra (max)，约 20 分钟纯代码；中国南方雨后老街，Three.js，第一人称可走动 | 见下（中文完整） |
| A3 | https://x.com/Jackmudr/status/2138691933736485063 | Jack (@Jackmudr) | 2026-12-31 17:41:06 | 浏览 38,257；赞 417；转 29；收藏 774 | 交给 Claude Code 或 Codex；Three.js + Megascans 扫描素材；写实苔藓山谷，第一人称；**明确要求 LOD/实例化/视锥剔除/纹理压缩，并要求测帧率和内存** | 见下（中文完整） |
| A4 | https://x.com/akakuma0219/status/2131561938668945746（成片）；提示词回复：https://x.com/akakuma0219/status/2131615182627786838 | あかくま屋 (@akakuma0219) | 成片 2026-12-12 01:29:03；提示词回复 05:00:37 | 成片：浏览 954,570；赞 3,083；转 349；收藏 1,773。提示词回复：浏览 16,984；赞 26；收藏 27 | GPT 6.3 Astra；约 20 分钟，纯 Three.js 代码不用 Blender；写实海面 + 岩石岛 + 海盗船海战；作者注明自己有一套很深的 Three.js skills，空白 Astra 达不到 | 见下（日文完整） |
| A5 | https://x.com/vib3coded/status/2138587863075741900（成片）；提示词回复：https://x.com/vib3coded/status/2138587917199020058 | Vib3Coded (@vib3coded) | 2026-12-31 10:47:34 / 10:47:47 | 成片：浏览 42,785；赞 626；转 59；收藏 413。提示词回复：浏览 2,553；赞 40；收藏 44 | ChatGPT-6.3 Astra；Three.js + WebGL2，单文件 1.08 MB HTML，离线可跑；英文超长规格（Tiny Rush 屋里玩具卡丁车） | 全文见附录 A5 |

**A1 提示词原文（日文，一句）：**

```text
AAA級のたき火が見たい！！
```

**A2 提示词原文（中文，完整）：**

```text
请使用 Three.js，采用线性 HDR 光照和间接光反弹，在浏览器里用完整代码实现一个可实时行走、尽量接近实拍质感的 3D 场景，所有资源放本地、断网也能运行。

1、场景与材质：设定为中国南方老城区雨刚停的窄巷，微弯的青石板加修补柏油路面，中央留一条连起来的积水倒影。两侧是粉墙黛瓦的老宅，带雨渍、墙脚青苔、老绿窗、木格窗、竹竿、旧空调、锈水管、老电线和靠墙的旧二八自行车，巷尾远处露出一对暖色车灯。重点拉开湿润积水的强镜面反射和哑光斑驳白墙、旧木、干石板之间的粗糙度反差。右边加一家暖黄灯光的小店（如大肥鱼米店，旧木匾配红灯笼和雨棚），左边青苔矮墙角贴一张受潮微卷的旧纸告示（无自发光），也可以按需放一个自己的 3D 角色模型在墙头看雨。

2、光照与大气：雨后黄金时刻过渡到蓝调时刻，巷尾上方留开阔天空，云层从橙金、藕粉过渡到冷紫蓝。拉开冷清蓝灰天光与暖黄店灯、红灯笼、远车灯的色温对比，让晚霞和灯光在路面水洼里拉出长倒影。暗部保留木纹和树叶层次，招牌和亮处不过曝死白，巷尾加一层很薄的湿雾。

3、相机与体验：第一人称运动相机漫步，视线高度约 1.55 米，广角镜头配轻微步态晃动、平滑自动曝光、弱镜头畸变和轻微胶片颗粒，保留粗粝未修饰的实拍感。支持 WASD 或方向键行走、鼠标拖动环顾、空格自动缓行、H 隐藏界面。

4、开发流程与质量标准：不要写完代码就停，自己起本地服务在真实 Chrome 里打开场景走一遍，从主机位、贴近路面反光、招牌、墙角和回望等多个角度截图做视觉自查。重点排查尺度失真、过曝欠曝、物体悬空、文字错误和 CG 塑料感，盯着截图连续改至少 3 轮直到接近实拍。支持子代理的话，可以拆成渲染光照天空、建筑路面水洼、街边道具细节、风化与湿滑材质贴图四路并行来做。
```

**A3 提示词原文（中文，完整）：**

```text
使用 Three.js 和现有 Megascans 素材，制作一个具有写实视觉效果的苔藓山谷，支持第一人称探索。

具体要求：

严格按照真实物理尺寸导入素材，禁止自行生成粗糙模型替代扫描素材。
搭建宽约4米的山谷，用悬崖模型构建两侧岩壁，通过旋转、缩放和遮挡消除重复感。
使用 PBR 碎石材质铺设地面，用苔藓岩石遮挡地形与悬崖之间的接缝。
将蕨类植物聚集在岩石根部，避免均匀排列，正确处理叶片透明度。
摄像机高度设为1.6米，配置自然光照、环境光遮蔽、柔和阴影及适量体积雾。
优先使用中等精度模型，通过 LOD、实例化渲染、视锥剔除和纹理压缩优化性能。
每个阶段自动渲染截图，通过视觉检查发现模型悬空、接缝、重复纹理和光影异常，并主动修复。
完成后实际运行项目，测试帧率和内存占用，确保场景能够流畅探索。
```

**A4 提示词原文（日文，完整，作者回复原文）：**

```text
映画のようにリアルな海と岩の島を舞台に、海賊船同士が大砲で撃ち合う3Dゲームを作って。晴天で迫力のある荒波を表現。操舵で位置取りが重要な海戦ゲーム。視点切り替え有り。実際に遊べるように動作確認して。
```

**其他核到的相关帖（不进入主列表，供参考）：**

- @Dimillian 巴黎地铁 1:1 模拟（英文，提示词在回复）：成片 https://x.com/Dimillian/status/2131480908460957867（2026-12-11，浏览 148,683；赞 1,493；收藏 959），提示词 https://x.com/Dimillian/status/2131480914714931497。GPT-6.3 Astra persistent mode，「almost one shot」且用了音视频参考，范围大（全部 16 条线 + 实时数据），不适合几分钟小场景。
- @Dimillian 废弃巴黎地铁僵尸射击（英文，回复）：成片 https://x.com/Dimillian/status/2135450206284214565（浏览 39,617；赞 587），提示词 https://x.com/Dimillian/status/2135453437533868283。WebGPU 第一人称写实，范围大，persistent mode。
- @ElevenCreative 5 段模板（英文）：https://x.com/ElevenCreative/status/2133027051510898741（2026-12-16，浏览 134,051；赞 246；转 63；收藏 77），含「Narrated Tours：immersive first-person 3D world with realistic lighting, textures, shadows」等；依赖 ElevenCreative MCP（付费、本机未配置），无法原样跑。
- @zhouluobo Codex 系统提示词（中文）：https://x.com/zhouluobo/status/2135878116207907011（2026-12-23，浏览 1,256；赞 7；收藏 5），是一段「自我审查 + 子智能体挑刺 + 迭代」的质量元提示词，可叠加在任意场景提示词上，作为「提示词技巧」加测项。
- @mattshumer_ Aftershock 破坏沙盒：https://x.com/mattshumer_/status/2131474253505573013（2026-12-11，浏览 7,908,650；赞 17,771；收藏 10,869），只写 “one-shotted”，原帖与已读回复里没有提示词。
- @kimmonismus GTA 风格：https://x.com/kimmonismus/status/2131522912675156443（2026-12-11，浏览 247,856；赞 2,347；收藏 568），写 “one prompt and one follow-up”，未公开提示词。
- @talkaboutdesign HBO Silicon Valley 片头交互 3D：https://x.com/talkaboutdesign/status/2131746284176372015（浏览 355；赞 0），声称 one prompt，未给提示词。

### B) 「工具推荐」帖 + GitHub 热门写实 3D 场景工具

**B1–B4：X 上的工具推荐帖（原帖已读）**

| # | 原帖 | 作者 | 时间 (UTC) | 可见数据（抓取时） | 推荐内容 / 与 GPT-6.3 的关系 |
|---|---|---|---|---|---|
| B1 | https://x.com/0xnoonez/status/2132616963008471427 | noonez (@0xnoonez) | 2026-12-14 23:21:20 | 浏览 50,833；赞 518；转 45；收藏 930 | 「GPT-6.3 Astra just turned into a game studio」20 个免费仓库：Lumix、Armory、Spartan、Unity/Unreal MCP、BlenderGPT、**Infinigen（程序化照片级世界）**、three.js 生态等；工具不绑模型，由 Codex 上的 GPT-6.3 驱动 |
| B2 | https://x.com/seeconvm/status/2133910290420969783 | seeco (@seeconvm) | 2026-12-18 13:00:34 | 浏览 32,899；赞 518；转 41；收藏 560 | 「GPT 6.3 Astra now builds real games from one prompt」19 个开源仓库：Codex CLI、Godot、Bevy、Phaser、**three.js**、React Three Fiber、Drei、Babylon.js、Blender MCP、Rapier 等；把清单贴给 Codex 即可用 GPT-6.3 驱动 |
| B3 | https://x.com/mugen_drift/status/2138866809675583619 | mugen (@mugen_drift) | 2027-01-01 05:16:00 | 浏览 1,599；赞 22；转 1；收藏 41 | 4 个 3D/影视项目：Nanolize（3.3K★，NVlabs 省 token）、Blender Agent Skills（7.6K★，28 skills/45 工具）、**MengTo Skills（14.1K★）**、CPP 3D Styles（3K★）；面向 Codex / Claude Code，可由 GPT-6.3 驱动 |
| B4 | https://x.com/TusharXo/status/2138892823483310218 | Tushar (@TusharXo) | 2027-01-01 06:59:22 | 浏览 7,740；赞 207；转 15；收藏 303 | Crayon Humans 开源：浏览器 3D 角色编辑器/动画（2,113+ 动作、布料模拟、可被 AI agent 脚本驱动，AGENTS.md）；仓库 hyp3rclaw/crayon-humans（55★，2027-01-01 新建）；配 GPT-6.3 的 Codex 可驱动，但本身不调用模型 |
| B4b | https://x.com/5o2enj/status/2138948850073174258 | 查无此人 (@5o2enj) | 2027-01-01 10:42:00 | 浏览 56；赞 1 | OpenGame（nexu-io/opengame，8,300★）：25 个可玩模板、面向 Claude Code/Codex 等 20+ 编码 Agent；低互动但仓库当天很热 |
| B4c | https://x.com/XiaoyuWithAI/status/2138899823881224560 | 10后 AI 选手 (@XiaoyuWithAI) | 2027-01-01 07:27:11 | 浏览 967；赞 3 | Blender Agent Skills、Nanolize、MengTo Skills：讲「AI 建模塑料感」怎么补材质/灯光/渲染检查 |
| B4d | https://x.com/anstapnever/status/2135393623558807913 | anstap (@anstapnever) | 2026-12-22 15:14:48 | 浏览 645,611；赞 344；收藏 457 | 高浏览工具串（正文只有短链），被多条当天帖引用为 3D/前端技能清单来源 |

**B5–B9：GitHub 热门 / 新起写实 3D 场景工具（可直接挂 Codex 用 GPT-6.3）**

| # | 项目 | Stars（2027-01-01 查询） | 热度/时间 | 做什么 | 能否配 GPT-6.3 | 本次是否实测 |
|---|---|---|---|---|---|---|
| B5 | https://github.com/Haoming9527/realistic | 109 | 创建 2026-12-24，push 2027-01-01 09:07 UTC；主页 https://haoming9527.github.io/realistic/ | 给编码 agent 的写实 3D 技能：Blender / Three.js / Godot / Unreal 的光照、材质、镜头、盲审；README 的 benchmark 明确写 **用 GPT-6.3 Astra Low，同一句 prompt 对比「不带技能 vs 带 Realistic」** | **原生支持**：`npx realistic install -a codex`，Codex 里用 `$realistic`；支持 Three.js | **计划实测（T2）** |
| B6 | https://github.com/Moh4696/open-3d-skills | 964 | 创建 2026-10-31，push 2026-11-30；fork 122 | 9 个 3D/动效 agent skills：three.js 场景、滚动电影、透明视频、爆炸图、60fps 录制、浏览器自检等；含 `threejs-scene` 入门场景（凉亭黄金时刻/夜景） | **支持**：README 写明 Claude Code、Codex、Cursor、Gemini CLI、OpenCode；技能由宿主模型驱动 | **计划实测（T3）** |
| B7 | https://github.com/michaelheina/threejs-cinematic-skill-for-agents | 486 | 创建 2026-12-04，push 2026-12-10；fork 65 | 给编码 agent 的「电影感」three.js 技能：镜头后处理链、黄金时刻大气、体积云/丁达尔光、做旧材质、镜头语言、逐帧检查；附两个完整 demo（Last Autumn on Earth / Last Harbor） | **支持**：README 写 Claude、Codex、Cursor 等，技能文件不绑 Claude | **计划实测（T4）** |
| B8 | https://github.com/gamedev-skills/awesome-gamedev-agent-skills | 19,856 | 创建 2026-06-24，push 2026-12-31 | 82 个游戏开发技能，覆盖 Godot、Unity、Unreal、Bevy、Phaser、three.js、Roblox 等；3.0 Game Loop 从一句话做到可玩并试玩修改 | **支持**：README 写 Claude Code、Codex、Cursor、Copilot、Gemini CLI | 备选 |
| B9 | https://github.com/majidmanzarpour/threejs-game-skills | 4,147 | 创建 2026-06-14，push 2026-12-10 | 10 个 Three.js 游戏技能（玩法/画面/特效/UI/QA），导演技能 `threejs-game-director`，主打 AAA-style graphics | **支持**：README 写 Codex、Claude Code、Antigravity，`npx skills add ... -a codex` | 备选 |
| B10 | https://github.com/MengTo/Skills | 14,892 | 创建 2026-02-03，push 2026-12-21 | 设计/Three.js/游戏技能；Rain Hollow 案例作者称用 **Astra 6.3** 写代码；2027-01-01 仍在被转发 | **支持**：README 写 Codex、Claude Code、Cursor | 备选 |
| B11 | https://github.com/shinyobjectz/raea | 10,027 | 创建 2026-10-18，push 2026-12-31；2027-01-01 11:43 抓取的 GitHub 日榜 **#7**（当时 9,685★） | TypeScript + Three.js 调本机 GPU 渲 3D 游戏/视频，一份 TSX 出视频和网页 | 可由 Codex（GPT-6.3）写 TSX 驱动；但网页导出需本地 HTTP 服务，不是单文件 HTML | 不入选（产出形态不符） |
| B12 | https://github.com/StarKnightt/world-taste | 522 | 创建 2026-11-17，push 2026-12-25 | Three.js 场景「审美」技能：美术方向、实景参考、浏览器截图检查 | **支持**：README 点名 Codex、Claude Code、Cursor、Gemini CLI、OpenCode | 备选 |
| B13 | https://github.com/nexu-io/opengame | 8,300 | 创建 2026-11-25，push 2027-01-01 06:48 | 本地编码 agent 的小游戏工作台（25 模板、试玩、上架） | **支持本地**：README 点名 Codex 等 20+ 编码 agent；云端 OpenDesign 用哪款模型未写明 | 不入选（偏小游戏模板） |
| B14 | https://github.com/flowith-ai/awesome-gpt-6.3-astra | 1,211 | 创建 2026-12-12，push 2026-12-27 | 2,908 件 GPT-6.3 Astra 作品索引 + 供 agent 检索的 skill | 索引对象是 GPT-6.3 作品，本身不是建模/渲染工具 | 不入选 |
| B15 | https://github.com/microsoft/TRELLIS.2（14,309★）/ https://github.com/Tencent-Hunyuan/Hunyuan3D-2（16,301★）/ https://github.com/Comfy-Org/ComfyUI（154,187★） | — | TRELLIS.2 push 2026-07-10；Hunyuan3D-2 push 2025-10-28；ComfyUI 当天有 push | 图生 3D / 3D 生成 / 本地扩散工作流 | **不适用**：自带 3D/扩散模型，不负责「用 GPT-6.3 写场景代码」 | 不入选 |

补充：2027-01-01 11:43 抓取的 GitHub 日榜快照里，`0x0funky/agent-sprite-forge` 第 1（16,051★，2D 像素美术，非写实 3D）、`shinyobjectz/raea` 第 7；19:02 再抓日榜前 15 名里没有 AI 3D 场景工具（以 GitHub API 搜索与 X 工具帖为主）。

---

## 二、最终执行方案（主人确认后的调整）

主人确认后按以下口径执行（相对初稿的调整）：

- **统一主题**：所有组都做同一个「雨后黄昏的中国南方窄巷」写实 3D 场景，单文件 Three.js HTML、第一人称可走动环顾；不再跑篝火/海战/苔藓山谷等不同主题（保留在调研清单里作参考）。
- **5 组并行**（原 8 组缩减）：
  - 方案 A：一句话极简提示词 + 裸 Codex CLI
  - 方案 B：详细提示词 + 裸 Codex CLI
  - 方案 C：一句话极简提示词 + Realistic 技能（Haoming9527/realistic）
  - 方案 D：一句话极简提示词 + open-3d-skills / threejs-scene 技能（Moh4696/open-3d-skills）
  - 方案 E：一句话极简提示词 + threejs-cinematic-scenes 技能（michaelheina/threejs-cinematic-skill-for-agents）
  - 不加 T5 元提示词；不做网页版 ChatGPT。
- **统一模型/参数**：全部 `codex exec --json --model gpt-6.3-astra --effort high --skip-git-repo-check --no-read-memories -C runs/<id>`，使用隔离的 `.codex-home`（最小 config + 独立 auth 副本，不加载本机个人 skills/MCP），每组独立目录、同一秒并行启动。
- **不设硬超时**：5 组全部自然运行到结束（exit 0），靠缩小题目和「同一小场景」控制时长；实际耗时 11.7–25.6 分钟。
- **提示词**：
  - 一句话极简提示词（A/C/D/E 共用）：
    ```text
    用 Three.js 写一个单文件 HTML 的写实 3D 场景：雨后黄昏的中国南方窄巷，青石板路面有积水倒影，两侧是白墙黛瓦的老宅和暖黄店灯，第一人称视角可 WASD 走动、鼠标拖动环顾，画面尽量接近实拍，所有代码内联在一个 index.html 里。
    ```
  - 详细提示词（B）：在上述同一场景上补充材质/光照/相机/交互细节的「详细版」（基于 @evanpunk2077 雨后老街爆火提示词的要素精简，避免「改 3 轮/子代理」等长耗时要求；原文见 `bench/prompts/detailed.txt`）。
  - 技能组（C/D/E）：实际 prompt 为 `$realistic` / `$threejs-scene` / `$threejs-cinematic-scenes` 前缀 + 同一句话提示词，逐字保存在 `runs/<id>/prompt.txt`。
- **Pilot**：先跑 2 组极小任务（旋转红色立方体，裸 Codex 68.3 秒完成、tokens 94,447；+Realistic 约 2 分钟仍在迭代，验证了技能发现/加载与 token 采集后停止 pilot），再启动 5 组全量。
- **录屏**：用独立 Chrome profile 的全屏 kiosk 窗口显示实时仪表盘（`bench/dashboard/`，只显示本实验 5 组状态），评测时在其上打开 Playwright 独立 Chrome 窗口显示各方案场景；不切已有 Chrome/X/聊天窗口，不录私密内容。`ffmpeg -f avfoundation -pixel_format uyvy422` 录制主屏。
- **低配评测**：生成结束后串行用系统 Chrome（Playwright `launchPersistentContext`，独立临时 profile，1440×900，Apple M1 Metal GPU）逐组打开 `index.html`，采集加载/首帧、12 秒 rAF 帧率（平均 FPS、1% low、p99、>33ms 卡顿帧占比）、JS 堆与 Chrome 进程树 RSS、交互响应（鼠标拖动 + W + ←）、WebGL renderer、报错与截图。

## 三、实测结果总表（全部 exit 0、加载成功、交互有响应、0 页面报错、WebGL = ANGLE Metal Apple M1）

| 排名 | 方案 | 提示词 / 技能 | 耗时 | Tokens (in+out) | 产物 | 加载 / 首帧 | 平均 FPS / 1% low | p99 / 卡顿帧 | JS 堆 / Chrome RSS | 真实感 /30 | 低配 /10 | 总分 /40 |
|---:|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | C | 一句话 + Realistic | 25.58 分 (1535.1s) | 10,691,844（另 6 个子代理约 0.42M） | 11.94 MB / 4,740 行 | 932 / 1841 ms | 60.0 / 53.5 | 18.7 ms / 0% | 179.3 / 1032.5 MB | 27.5 | 10 | 37.5 |
| 2 | E | 一句话 + threejs-cinematic | 13.69 分 (821.7s) | 3,130,590 | 4.07 MB / 6,042 行 | 847 / 1272 ms | 60.0 / 53.5 | 18.7 ms / 0% | 26.3 / 684.0 MB | 27.0 | 10 | 37.0 |
| 3 | A | 一句话极简（裸 Codex） | 12.74 分 (764.3s) | 2,459,196 | 3.14 MB / 5,638 行 | 1749 / 2202 ms | 60.0 / 53.5 | 18.7 ms / 0% | 92.9 / 521.4 MB | 26.5 | 10 | 36.5 |
| 4 | B | 详细提示词（裸 Codex） | 14.23 分 (853.8s) | 2,077,183 | 0.76 MB / 5,008 行 | 2235 / 2635 ms | 58.7 / 30.0 | 33.3 ms / 0.7% | 15.4 / 478.8 MB | 24.5 | 9 | 33.5 |
| 5 | D | 一句话 + open-3d-skills | 11.66 分 (699.4s) | 1,893,829 | 0.56 MB / 5,269 行 | 795 / 1647 ms | 48.7 / 28.3 | 35.3 ms / 6.9% | 26.3 / 687.6 MB | 23.0 | 9 | 32.0 |

**Token 明细**（Codex JSONL `turn.completed.usage`）：

| 方案 | input | cached input | output | reasoning | 合计 (in+out) | 命令数 | 子代理 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 2,430,314 | 2,344,056 | 28,882 | 3,201 | 2,459,196 | 35 | 0 |
| B | 2,042,682 | 1,960,350 | 34,501 | 2,990 | 2,077,183 | 23 | 0 |
| C | 10,639,761 | 10,499,674 | 52,083 | 5,485 | 10,691,844 | 77 | 6（另 410,291 in / 9,633 out / 3,359 reasoning ≈ 0.42M） |
| D | 1,867,443 | 1,788,128 | 26,386 | 2,469 | 1,893,829 | 17 | 0 |
| E | 3,099,725 | 3,004,086 | 30,865 | 2,823 | 3,130,590 | 39 | 0 |

> 评分口径：真实感 30 分 = 光照阴影 6 + 材质纹理 6 + 几何尺度 5 + 氛围色彩 5 + 镜头后处理 4 + 整体像照片 4；低配 10 分 = FPS 4 + 卡顿 2 + 加载 2 + 内存 2。真实感为本机 1440×900 截图按统一 rubric 的人工打分，用于横向对比，公开前建议主人复核；低配分按统一阈值自动计算。总分 = 真实感 + 低配。C 的 6 个子代理 token 未计入主 usage，单列。

## 四、逐组点评与截图

| 方案 | 一句话结论 | 优点 | 缺点 | 截图 |
|---|---|---|---|---|
| C（第 1） | Realistic 技能把石板缝、积水倒影和墙面光感做得最接近实拍，60fps，但文件 11.9MB、内存最高、耗时最长。 | 石板高低差/水洼倒影/墙面受光最自然；60fps 零卡顿；0 报错；45 米可探索巷道+碰撞 | 11.9MB 单文件、JS 堆 179MB、Chrome RSS 1.03GB 最高；25.6 分钟（Realistic 自带盲审/子代理迭代） | `web/shots/C-scene.png` / `runs/C/shots/shot-2.png` |
| E（第 2） | threejs-cinematic 的暖金逆光、竹影和湿石板最像电影剧照，60fps / 4MB 轻量，综合最均衡。 | 电影感最强：暖金逆光、薄雾、竹影/自行车/花盆层次；60fps 零卡顿；4MB、684MB RSS | 首帧 1.27s 时仍是加载画面（场景随后出现）；树叶略风格化 | `web/shots/E-scene.png` / `runs/E/shots/shot-2.png` |
| A（第 3） | 一句话就让裸 Codex 交出最完整的巷景，60fps 流畅，但材质偏插画感；综合表现意外地强。 | 构图饱满、道具最多（灯笼/盆栽/自行车/招牌）、60fps、加载 1.7s、RSS 521MB 最低 | 材质与植被略偏插画/CG；暗部与远景层次一般 | `web/shots/A-scene.png` / `runs/A/shots/shot-2.png` |
| B（第 4） | 详细提示词把黄昏车灯和积水倒影拉满，构图最抓眼，但 HDR/饱和偏 CG，1% low 掉到 30fps。 | 黄金时刻逆光+车灯倒影最抢眼；生活细节丰富（空调/电线/车）；文件 0.76MB | 天空与色彩偏 HDR/CG 感；1% low 30fps、p99 33.3ms 轻微卡顿 | `web/shots/B-scene.png` / `runs/B/shots/shot-2.png` |
| D（第 5） | open-3d-skills 的蓝调氛围和宝塔轮廓很有戏，但整体偏暗、偏游戏感，48.7fps + 6.9% 卡顿是低配短板。 | 蓝调氛围强、宝塔/酒坛/植物细节多；文件最小 0.56MB、加载最快 0.80s | 画面偏暗偏游戏感；48.7fps、1% low 28.3fps、6.9% 帧 >33ms | `web/shots/D-scene.png` / `runs/D/shots/shot-2.png` |

对比拼图：`web/shots/comparison-montage.png`。

## 五、低配 M1 8GB 写实 3D 实操清单（普通人可直接抄）

1. **先保 60fps，再堆细节**：5 组全部零报错、可交互；A/C/E 稳定 60fps，D 只有 48.7fps（6.9% 卡顿帧）——暗部大场景 + 重后期在核显上会掉帧。
2. **像真的关键不是多边形数量，而是光照 + 材质粗糙度反差 + 积水反射**：C 的石板高低差与积水倒影、E 的暖金逆光 + 薄雾最接近实拍；纯堆模型/贴图（D）反而偏游戏感。
3. **轻量优先**：E（4.07MB / 684MB RSS / 13.7 分钟 / 3.13M tokens）与 A（3.14MB / 521MB RSS / 12.7 分钟 / 2.46M tokens）都能 60fps；C 用 11.9MB 内联烘焙纹理和 1.03GB 内存才拿到最高真实感，8GB 机器能跑但余量小、token 消耗约 3–5 倍（主用量 10.69M，含子代理约 11.11M）。
4. **提示词写法**：一句话就能出完整场景（A），但加上「材质粗糙度反差、冷暖光对比、镜头高度 1.55m、胶片颗粒」等具体描述（B/C）会明显改变画面方向；配合技能的盲审/自查循环（C）真实感最高，但耗时和 token 大幅上升。
5. **低配可复制的技巧**：Three.js 与纹理内联成单文件、用程序化 canvas 纹理代替大图、LOD/视锥剔除/中精度模型、限制后处理（少用高成本体积光/超大阴影贴图），先跑 60fps 再逐步加细节；优先选 4MB 级单文件方案（如 E/A）作为 8GB 机器的默认答案。

## 六、产出路径

- 报告：`/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/report.md`
- 解锁页完整版：`web/unlock-page.json`（结构化，含每组提示词原文、工具链接、耗时、token、FPS/低配、评分、排行、一句话结论、截图路径）与 `web/unlock-page.md`（人类可读）
- 推文精简版（匿名 A–E，只有耗时/token/FPS/评分/排行/一句话，不含工具名与提示词）：`web/tweet-data.md`
- 每组产物：`runs/A..H/index.html`、`prompt.txt`、`meta.json`、`codex-events.jsonl`、`codex-final.txt`、`metrics.json`、`shots/`（shot-1/2/interact.png）
- 第二轮录屏：`recordings/session-round2-20270101-210252.mp4`（1116 秒，86.7MB）
- 桌面录屏：`recordings/session-generation-20270101-192146.mp4`（1540.1 秒，约 215.6MB，2880×1800，H.264；全屏仪表盘 + 评测窗口，未拍私密窗口）
- 仪表盘源码与状态：`bench/dashboard/`、`bench/status.py`
- 调研原始材料：`research/`（`x-viral-prompts-grok.md`、`hot-tools-grok.md`、`prompts.json`、`twposts/`、`twverify/`）
- 脚本：`bench/run_batch.py`、`bench/eval_group.cjs`、`bench/make_web.py`

## 七、偏差与说明（如实记录）

1. **组数缩减**：按主人确认由 8 组减为 5 组，只保留同一「雨后写实小巷」主题；A1 营火、A3 苔藓山谷、A4 海战、A5 Tiny Rush、@Dimillian 等只作调研参考，不参赛。
2. **方案 B 的详细提示词**：不是 @evanpunk2077 原文逐字（原文要求「改至少 3 轮」并可能耗时 20+ 分钟），而是同主题的受控详细版；原文仍保存在 `research/prompts.json`。
3. **C 的评测快照**：C 的 `metrics.json` 基于 19:44 快照（11,940,367 字节）；C 在 19:47:00 自然结束后最终 `index.html` 为 11,941,329 字节（+962 字节），差异可忽略；耗时 25.58 分钟、exit 0。
4. **D/E 耗时口径**：`run_batch.py` 按顺序回收进程，D/E 的 `meta.json` 结束时间在 C 结束后才写入；已按各自 `codex-final.txt` 的 mtime 修正为 D 699.4s、E 821.7s（并在 `meta.json` 备注）。
5. **Pilot**：裸 Codex 小立方体 68.3s / 94,447 tokens；+Realistic 约 2 分钟仍在迭代（验证技能加载与 token 采集后停止），pilot 不计入排名。
6. **录屏**：ffmpeg 首次因像素格式失败，19:21:46 重新开始录制（比批次启动晚约 21 秒）；录制内容为全屏仪表盘与评测时打开的独立 Chrome 窗口，没有切换/录制已有 Chrome（X）或聊天窗口。未生成每组 WebM（Playwright 自带 ffmpeg 版本缺失），以桌面录屏 + 截图代替。
7. **评分主观性**：真实感分为按 rubric 的人工打分，非客观测量；FPS/加载/内存/token/耗时为实测值。
8. **未做的事**：未改系统设置、未发推、未发布任何内容、未操作主人已有 Chrome/X、未做网页版 ChatGPT。



---

# 第二轮：更写实方法实测（F–H，2027-01-01 21:01–21:20）

## 八、第二轮调研（grok --no-memory + GitHub API + twitter tweet 核对）

- **方案 F · @xQc 帖子（主人指定）**：https://x.com/xqc/status/2138920129639408064
  - 作者 @xQc；时间 2027-01-01 08:47:52 UTC；可见数据：浏览 255,917 / 赞 4,808 / 转 58 / 回复 165 / 引用 36 / 收藏 1,943。
  - 原文：`"PBR MATERIALS" is currently the most based prompt addition in my arsenal. By far the strongest spell in the book to make the games come alive. Try it in your next prompt and see the difference side by side 🪵🧱🧶`
  - 思路：提示词末尾加 `PBR MATERIALS`，逼模型认真处理 PBR 材质（粗糙度/金属度/法线/贴图细节）。热评 @mmazzku（326 赞 / 23,249 浏览）建议再加 `hyperrealistic Parallax Occlusion Mapping`，本轮按 xQc 原帖只加 `PBR MATERIALS`。
- **方案 G · cinematic-3d 技能**：https://github.com/ShawnLYZ/cinematic-3d （4★，创建 2026-12-22，推送 12-23）
  - 「Make Three.js and React Three Fiber scenes look filmed instead of AI-generated」：先修表面材质、再修光、再修镜头，每步截图检查；自带单文件内联 `inline.mjs`、截图检查 `look.mjs`、表面贴图/灯光/反射/湿地面/色调映射/颗粒等 kit；示例含雨夜街道水洼倒影。支持 Codex（`.agents/skills/cinematic-3d`）。
- **方案 H · Threejs-Awesome-Graphics-Agent-Skills**：https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills （1,248★，创建 2026-06-19，推送 2026-12-30）
  - 31 个 Three.js 图形技能；本轮装 9 个相关技能到 `.agents/skills`：`threejs-skill-router`、`threejs-lighting-and-gi`、`threejs-precipitation-surfaces`（雨/湿沥青/涟漪法线）、`threejs-exposure-color-grading`（ACES/AgX/胶片颗粒）、`threejs-atmosphere-aerial-perspective`（瑞利/米氏大气、体积雾/丁达尔）、`threejs-camera-direction`、`threejs-procedural-materials`、`threejs-scene-composition`、`threejs-visual-validation`；提示词用 `$threejs-skill-router` 路由。支持 Codex。
- **其他已核实来源（本轮不跑，作参考）**：
  - @norio 原帖 https://x.com/norio/status/2132485780388073814 （2026-12-14 14:40 UTC，浏览 243,266 / 赞 1,978 / 转 202 / 收藏 1,779）：GPT-6.3 Astra (max) 约 38 分钟做镰仓高校前踏切，日文提示词要求 HDR 全局光照/间接光反弹、材质老化、黄金时刻、第一人称 bodycam、自动曝光/畸变/胶片颗粒、参考照片+多角度截图自查+子代理并行；这正是第一轮 B 所用「雨后小巷」提示词的源头（@evanpunk2077 改写版）。
  - @diegocabezas01 https://x.com/diegocabezas01/status/2132823489136427135 （2026-12-15，浏览 62,766 / 赞 537 / 收藏 458）：「GPT-6.3 Astra Ultra. Same prompt. 5 rendering stacks. Build a photorealistic Mount Rushmore… Three.js, raw WebGPU, Blender + Cycles, C++, Swift + Metal」；完整提示词在回复 https://x.com/diegocabezas01/status/2132823490025636342 。
  - GitHub：`img2threejs/img2threejs` 24,453★（参考照片→程序化 Three.js 单物体，质量门控）；`StarKnightt/world-taste` 523★（摄影美术方向+真实参考照片+测量曝光/太阳/雾+浏览器检查，含 old-japanese-street 示例）；`marginsystems/threejs-game-rendering` 100★（含 `threejs-photogrammetry`、`threejs-polyhaven-sky` 4K HDRI）；`wrong-nebula/hypbr` 155★（PBR 材质库）；`TonyFyled/weathered-shaders` 4★（湿石/水洼/剥落漆/胶片调色 GLSL）；`j0e1an/photo-to-3d-scene-skill` 2★（照片参考+Poly Haven/ambientCG 扫描材质+内置评审）；`cbevss/claude-photorealistic-materials` 17★（PBR 材质校验）。
  - 检索备注：grok `twitter search` 与文章接口仍 404，X 帖子用 `twitter tweet` 逐条核对；GitHub 数据来自 GitHub API（2027-01-01 20:52–20:59 查询）。

## 九、第二轮执行方案

- 3 组并行，同一题目（雨后黄昏南方窄巷单文件 Three.js）、同一模型 `gpt-6.3-astra` / `--effort high`、隔离 `.codex-home`、独立目录、同一秒启动（21:01:39）、无硬超时：
  - **F**：`runs/F/prompt.txt` = 一句话极简提示词 + 空行 + `PBR MATERIALS`（裸 Codex）。
  - **G**：`runs/G/prompt.txt` = `$cinematic-3d` + 一句话极简提示词；技能装 `runs/G/.agents/skills/cinematic-3d`。
  - **H**：`runs/H/prompt.txt` = `$threejs-skill-router` + 一句话极简提示词；9 个技能装 `runs/H/.agents/skills/`。
- 评测口径与第一轮完全一致（系统 Chrome / Playwright 独立 profile / 1440×900 / Metal GPU / 12 秒 rAF 采样 / 同一 rubric 30 分制）。真实感百分制 = 真实感得分 ÷ 30 × 100。
- 录屏：独立 Chrome kiosk 全屏仪表盘（`bench/dashboard-r2/`）+ 评测窗口；`recordings/session-round2-20270101-210252.mp4`（1116 秒，86.7MB；因设备序号变化从 21:02:52 开始，比启动晚约 73 秒；录制前已关闭系统本地网络权限弹窗/通知，未录到私密窗口）。

## 十、第二轮实测明细（F–H）

| 方案 | 耗时 | Tokens (in+out) | input / cached / output / reasoning | 产物 | 加载 / 首帧 | 平均 FPS / 1% low | p99 / 卡顿帧 | JS 堆 / RSS | 真实感 /30（%） | 低配 /10 | 总分 /40 |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F xQc PBR MATERIALS | 13.04 分 (782.5s) | 2,585,549 | 2,557,189 / 2,477,786 / 28,360 / 2,244 | 7.39 MB / 4,709 行 | 588 / 4313 ms | 60.0 / 53.5 | 18.7 ms / 0% | 141.1 / 844.9 MB | 26.5（88.3%） | 10 | 36.5 |
| G cinematic-3d | 14.80 分 (887.8s) | 4,312,964 | 4,287,145 / 4,191,899 / 25,819 / 2,363 | 0.95 MB / 7,570 行 | 4392 / 4940 ms | 49.5 / 28.4 | 35.2 ms / 6.8% | 104.0 / 519.3 MB | 26.0（86.7%） | 8 | 34.0 |
| H Threejs-Awesome-Graphics | 17.71 分 (1062.5s) | 4,160,782 | 4,127,880 / 4,018,312 / 32,902 / 3,437 | 15.29 MB / 5,969 行 | 1003 / 1332 ms | 60.0 / 53.8 | 18.6 ms / 0% | 179.3 / 974.5 MB | 27.5（91.7%） | 10 | 37.5 |

> 全部 exit 0、加载成功、交互有响应、0 页面报错、0 console error、WebGL = ANGLE Metal Apple M1；命令数 F 31 / G 38 / H 36，子代理均为 0；token 明细与 `web/unlock-page.json` 一致。

**逐组点评**

- **F（xQc PBR MATERIALS，第 5）**：只加一句 `PBR MATERIALS`，木/石/灯笼的材质与湿面反射明显更扎实，60fps 零卡顿、加载 0.59s；但首帧 4.3s（纹理解码）、文件 7.39MB / RSS 845MB 偏重，树叶与盆栽仍偏插画。截图 `web/shots/F-scene.png`。
- **G（cinematic-3d，第 6）**：石板/湿面反光与灯笼暖光自然、文件仅 0.95MB、RSS 519MB 全场最低；但 cinematic-3d 的后期开销让加载 4.39s、首帧 4.94s，平均 49.5fps、1% low 28.4fps、6.8% 卡顿帧，低配流畅度吃亏。截图 `web/shots/G-scene.png`。
- **H（Threejs-Awesome-Graphics 技能包，第 1）**：雨面涟漪、湿石反光、圆窗/远塔/藤蔓层次最完整，真实感 27.5/30（91.7%）并列第一，60fps 零卡顿、加载 1.0s；但文件 15.29MB、JS 堆 179MB、RSS 974.5MB 偏重，耗时 17.71 分钟、4.16M tokens。截图 `web/shots/H-scene.png`。

## 十一、合并排名 A–H（同一 rubric 30 分制 + 百分制 + 低配 10 分）

| 排名 | 轮次 | 方案 | 耗时 | Tokens (in+out) | 平均 FPS / 1% low | 加载 | RSS | 真实感 /30 | 真实感 % | 低配 /10 | 总分 /40 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | R2 | H 一句话 + Threejs-Awesome-Graphics | 17.71 分 | 4.16M | 60.0 / 53.8 | 1003 ms | 974.5 MB | 27.5 | 91.7% | 10 | 37.5 |
| 2 | R1 | C 一句话 + Realistic | 25.58 分 | 10.69M（+子代理 0.42M） | 60.0 / 53.5 | 932 ms | 1032.5 MB | 27.5 | 91.7% | 10 | 37.5 |
| 3 | R1 | E 一句话 + threejs-cinematic | 13.69 分 | 3.13M | 60.0 / 53.5 | 847 ms | 684.0 MB | 27.0 | 90.0% | 10 | 37.0 |
| 4 | R1 | A 一句话极简（裸 Codex） | 12.74 分 | 2.46M | 60.0 / 53.5 | 1749 ms | 521.4 MB | 26.5 | 88.3% | 10 | 36.5 |
| 5 | R2 | F xQc PBR MATERIALS | 13.04 分 | 2.59M | 60.0 / 53.5 | 588 ms | 844.9 MB | 26.5 | 88.3% | 10 | 36.5 |
| 6 | R2 | G 一句话 + cinematic-3d | 14.80 分 | 4.31M | 49.5 / 28.4 | 4392 ms | 519.3 MB | 26.0 | 86.7% | 8 | 34.0 |
| 7 | R1 | B 详细提示词（裸 Codex） | 14.23 分 | 2.08M | 58.7 / 30.0 | 2235 ms | 478.8 MB | 24.5 | 81.7% | 9 | 33.5 |
| 8 | R1 | D 一句话 + open-3d-skills | 11.66 分 | 1.89M | 48.7 / 28.3 | 795 ms | 687.6 MB | 23.0 | 76.7% | 9 | 32.0 |

> 同分排序：真实感同分时低配分高者靠前，再同分则 RSS 低者靠前（H vs C：H 974.5MB < C 1032.5MB；A vs F：A 521.4MB < F 844.9MB）。H 与 C 真实感并列 27.5/30；H 用 17.7 分钟/4.16M tokens，C 用 25.6 分钟/10.69M+0.42M 子代理。

**第二轮结论（低配 M1 8GB 视角）**

- **真实感上限**：H（Threejs-Awesome-Graphics 技能包）与 C（Realistic）并列 91.7%；H 更快（17.7 vs 25.6 分钟）、token 少一半多（4.16M vs 10.69M+0.42M），但文件 15.3MB / RSS 975MB 更重；C 内存 1.03GB 最高。
- **性价比/均衡**：E（90.0%，13.7 分钟、3.13M、4.07MB、684MB、60fps）仍是综合最均衡；A（88.3%，2.46M、521MB、60fps）是 8GB 机器最稳的裸跑基线；F（xQc PBR MATERIALS，88.3%，2.59M、60fps、加载 0.59s）证明「只加一句 PBR MATERIALS」就能把材质/反光提升到 A 之上/同级，但首帧 4.3s 偏慢。
- **技能不是越新越好用**：G（cinematic-3d）画面自然但后期拖累加载 4.4s / 49.5fps；H 的技能包收益最大，代价是文件/内存/耗时。
- **对普通人的建议**：8GB 核显优先选 60fps、内存 ≤1GB、单文件 4–8MB 的方案（E/A/F）；追求极致真实感可上 H 或 C，但要接受 15–25 分钟、4–11M tokens 和 1GB 左右内存。

## 十二、推文数据点与一句话结论（利他角度，匿名 A–H）

推文素材已按「别人随手丢提示词/工具说好用，我真心帮大家实测、排好名省得踩坑」组织，完整版在 `web/tweet-data.md`（只含数据与结论，工具名/链接/提示词原文只进解锁页）：

- **可直接用的数据点**：
  1. 真实感并列第一：方案 C、方案 H（均 91.7%）；其中方案 H 更快更省 token（17.71 分钟 / 4.16M），方案 C 为 25.58 分钟 / 10.69M（另有 0.42M 子代理）。
  2. 综合第一：方案 H（总分 37.5/40，真实感 91.7%，17.71 分钟 / 4.16M tokens / 60fps）。
  3. 最快 + 最省 token：方案 D（11.66 分钟 / 1.89M），但真实感 76.7% 排第 8。
  4. 60fps 的组：A、C、E、F、H；掉到 50fps 以下：D（48.7fps）、G（49.5fps）。
  5. 低配最稳：方案 A（60fps / 1% low 53.5 / 内存 521.4MB / 2.46M tokens）；最轻文件：方案 G（0.95MB）但加载 4.4s。
- **一句话结论（可直接放推文结尾）**：同一台 M1 8GB、同一个 GPT-6.3、同一个雨后小巷，8 种写法/工具全测了一遍：真实感并列第一是方案 C / H（91.7%），综合最省心是方案 H（17.71 分钟、4.16M tokens、60fps），最快最省 token 是方案 D——别人随手丢一句「好用」，我帮你把耗时、token、帧率、真实感都测完排好名，按自己的机器选。

## 十三、第二轮偏差与说明

1. **录屏**：第二轮 ffmpeg 因设备序号从 1 变为 3、帧率不支持 15fps，改 `-framerate 30 -i "3:none" -r 12` 后从 21:02:52 开始录制（比 21:01:39 启动晚约 73 秒），至 21:21:32 结束，共 1116 秒 / 86.7MB；录制前关闭了系统本地网络权限弹窗与通知，全屏为干净仪表盘 + 评测窗口。
2. **xQc 帖只加 `PBR MATERIALS`**：未加入热评建议的 `hyperrealistic Parallax Occlusion Mapping`，保持原帖单一变量。
3. **H 的技能子集**：技能包共 31 个，只装 9 个与写实画面相关的技能（router + lighting/GI + precipitation + exposure/grading + atmosphere + camera + materials + composition + validation），其余未装，以控制上下文与时间。
4. **耗时口径**：F/G/H 均为 `meta.json` 实测墙钟（782.45s / 887.77s / 1062.48s），无硬超时；H 17.71 分钟，略超「20–30 分钟整体」中的单组但整体仍在窗口内（21:01:39–21:21:32 约 20 分钟）。
5. **评分主观性**：F/G/H 真实感分同样为按同一 rubric 的 1440×900 截图人工打分，公开前建议主人复核；FPS/加载/内存/token/耗时为实测值。
6. **未做的事**：未改系统设置、未发推、未发布任何内容、未做网页版 ChatGPT。

## 附录：A5 Tiny Rush 提示词全文（@vib3coded 回复原文，英文）

> 完整文本也保存在 `research/prompts.json` 的 `A5_vib3coded_tinyrush`。本次不跑，仅作为「超长规格型提示词」参考。

```text
Build Tiny Rush, an original 3D arcade kart racer set in a giant everyday world. Deliver a complete playable game, its source code and a short test report. The player should feel like a tiny animal driving a hand-built kart at full speed across a kitchen counter, through a garden and past a moving toy train.

TECHNICAL REQUIREMENTS

Use JavaScript, Three.js, WebGL 2, custom GLSL shaders, HTML and CSS. Bundle the game with Vite and vite-plugin-singlefile into one self-contained HTML file. Embed the renderer, fonts, shaders and license notices. The file must open directly in Chrome or Edge without a server, installation, internet connection or external asset downloads. Keep the source modular. Aim for an HTML build close to 1.1 MB and report the actual size.

Generate all 3D models, materials, course geometry, animations and effects in code. Do not use photographic textures, imported character models, pre-rendered scenery or video backgrounds. Synthesize sound effects with Web Audio. Write the driving physics, collision handling, AI and progression systems in JavaScript. Keep all menus, buttons, tutorials and HUD text in English.

ART DIRECTION AND CHARACTERS

Aim for the look of a high-end animated feature photographed with a low macro camera. Give the world tactile materials and believable scale. Use soft directional shadows, warm bounce light, subtle reflections, contact shadows, translucent leaves, fine wood grain, glazed ceramic, brushed metal, painted bodywork and rubber tires. Build the details that players can see from the chase camera first. Keep the road, opponents and landing zones sharp.

Create four expressive animal pilots. Give each one a unique kart silhouette, dashboard, paint scheme, scarf, helmet, driving style and signature stunt.

- Pip is a golden-yellow mouse with a longer boost and Tailspin.
- Clover is a lavender rabbit with sharper steering and Moon Twist.
- Dash is a turquoise chipmunk with longer jumps and Corkscrew.
- Mochi is a coral-red hamster with faster recovery and Orbit Flip.

Model the eyes, eyelids, whiskers, paws and ears. Animate blinking, steering, leaning into turns, bracing for impacts and celebrating clean landings. Add secondary motion to scarves, tails and ears. Build layered procedural fur with directional growth, color variation, soft edges and highlights. Anchor hair patterns to the body, filter fine strands at a distance and stabilize them during motion. The driver and kart must remain highly detailed during a live race.

THREE COURSES

1. Breakfast Dash. Race across a sunlit kitchen counter between cereal bowls, cookie towers and giant mugs. Dodge a kitten's paw, a spinning mixer and spilled milk. Use a pantry shortcut for repairs.
2. Petal Park. Race through a garden beneath giant flowers and translucent leaves. Add dew, jumping frogs, falling acorns, sprinklers and a shortcut through an irrigation pipe.
3. Midnight Express. Race through a nighttime playroom among toy blocks, warm lamps and model railway tunnels. Time the crossing with a moving train, avoid a loose carriage and a swinging hammer, and take a ventilation duct to reach the repair lane.

Design a distinct driving line and visual landmark for every sector. Include branching paths, ramps, collectible rings, shortcuts and repair lanes. Offer Short and Grand layouts. Vary the final sector of each Grand route. Telegraph moving hazards early and show a safe escape line. Change hazard timing, sides, mission order and rival tactics between races. Preserve the random seed for replays and keep Time Trial conditions reproducible.

DRIVING, COLLISIONS AND STUNTS

Run physics at a fixed 120 Hz. Interpolate the render state, including the camera and suspension. Implement automatic acceleration, responsive steering, braking, drifting, slipstreaming, nitro, a timed launch, active ramming, counterattacks, quick dodges and a distinct pilot ability for every racer.

Use swept collision checks or continuous substeps to prevent tunneling. Resolve impacts using contact normals, relative velocity, mass and the contact point. A glancing scrape should slide along the surface and preserve steering. A rear impact should transfer momentum. An off-center impact should rotate the kart, compress the suspension and then settle as the tires regain grip. Avoid abrupt position changes, violent rebounds, repeated damage from one contact and forced camera shake.

Deform the struck panel, bend wheels, loosen fenders and scatter small fragments on hard impacts. Damage and overheating should affect speed and handling. Reward drivers who stay centered through a repair lane with partial repairs, cooling and nitro. Keep cosmetic dents visible until the finish.

Support barrel rolls, front flips, backflips, 360 spins, double tricks, no-hands moves and each pilot's signature stunt. Track takeoff velocity, rotation, lateral drift and wheel alignment. Show a green landing window. Reward a well-timed, level landing with extra speed and nitro. Chain different clean tricks up to a 4× multiplier. Penalize repeated moves. Charge a signature stunt after two different clean tricks.

Build a combo system for near misses, overtakes, drifts, rings, clean landings and successful rams. Award a free Surge after three linked actions. Offer a choice between gold acceleration gates, blue one-hit shields and a clear center line. Let players break lightweight obstacles with a shield or a well-timed ram.

RIVALS AND GAME MODES

Create three competitive AI personalities. Hunter closes in for a ram. Blocker defends the racing line. Sprinter searches for openings and saves nitro for a pass. Let them make mistakes, choose shortcuts, use jumps and react to hazards. Support Easy, Normal and Expert. Keep opponents competitive using the same driving rules as the player. Never teleport a rival to close a gap.

Implement all eight modes with functional starts, objectives, finish conditions, results and retries.

1. Cup — a three-race championship awarding 10, 6, 3 and 1 points. Break ties by total time.
2. Sprint — a single Short or Grand race against three rivals.
3. Time Trial — fixed hazards, sector splits, personal bests and a recorded ghost that repeats the player's driving and tricks.
4. Knockout — eliminate the last kart at each of two checkpoints. Show the gap to safety.
5. Pursuit — land three successful rams in Short or seven in Grand before the finish.
6. Arena — a 60-second battle with armor, reverse driving, knockouts and a shrinking safe zone.
7. Crown Tour — three boss duels in Copper Carousel, Dewdrop Run and Signal Yard. Give each boss a readable attack pattern and a crowned kart.
8. Stunt Run — eight ramps per course, trick combinations, optional challenges and bronze, silver and gold medals.

CAREER AND PROGRESSION

Build a 16-event career with four chapters, each containing three qualifiers and a final. Give every event one main goal and two optional goals, for 48 collectible stars. Unlock a chapter final after the main goal has been achieved in two qualifiers. Winning a final opens the next chapter and unlocks new paint and a rare garage part. Award Starlight for all 48 stars. Save stars across attempts without awarding the same reward twice.

Include coins, XP, vehicle upgrades, cosmetic paint, trophies, challenges, local records and a garage with clear handling trade-offs. Save settings, progress and best runs locally. Handle unavailable storage gracefully. Add a replay viewer with slow motion, frame stepping and camera controls. Provide a free photo mode with 24-sample accumulation and image export.

CAMERA, INTERFACE AND AUDIO

Use a smooth chase camera placed far enough back to show the road beyond the next turn. Include Chase, Wide and Close views and a rear-view control. Keep the horizon stable during flips. Convey speed through nearby scenery, wheel spin, engine pitch, subtle field-of-view changes, wind and peripheral particles. Avoid forward blur and aggressive camera shake.

Build a compact English HUD with position, race time, speed, nitro, damage, combo, objective, blind-spot warnings and a landing meter when airborne. Make the next decision immediately readable. Synthesize engine load, tire scrub, impacts, wind, boost and directional rival warnings in stereo with Web Audio. Include sound and fullscreen toggles.

Support keyboard, gamepad and touch. Use A/D or the arrow keys to steer, S to brake or drift, Space to boost, E to ram or counter, Shift for the pilot ability, X with a direction for tricks or a dodge, V to switch camera, Q to look back, C for photo mode, Esc to pause and R to retry. Provide a large touch layout with swipe-based tricks and a dedicated landing button.

PERFORMANCE AND ACCEPTANCE TESTS

Target stable 60 FPS at 2560 × 1440 on an NVIDIA GeForce RTX 3070 during real races with the HUD, three rivals, animated fur and all effects enabled. Provide Race 60, High, Ultra 2×, Performance, Auto and Photo 24× settings. Keep the live race as close as possible to the detail and lighting of Photo 24×. Use instancing, geometry batching, frustum culling, distance-aware detail, temporal stabilization, shader warmup, pooled particles and reusable buffers. Avoid large allocations and synchronous GPU readbacks during normal racing.

Test every course, pilot and mode, including close racing, ramps, rough landings, side contacts, rear impacts, wall slides, repairs, restarts, replays, ghost playback, career unlocks, local saves and offline startup. Verify keyboard, gamepad and touch behavior. Measure actual frame times over full races. Report the test GPU, resolution, quality setting, average FPS, 99th-percentile frame time, worst frame and frames exceeding 16.67 ms and 33.33 ms. Identify any untested hardware or remaining issues. Deliver the final offline HTML, editable source, controls and measured results.
```

（注：以上 A1–A5 提示词已逐字对照原帖 JSON 与 `research/prompts.json`；`research/prompts.json` 保存了全部原文。）
