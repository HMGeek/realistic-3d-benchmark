# 在 MacBook Air M1 8GB 上，用 GPT-6.3 Astra 做同一个「雨后写实小巷」3D 场景：5 种提示词/技能方案实测

- 机器：MacBook Air M1 (MacBookAir10,1), 8GB RAM, 8-core, no dGPU, macOS 26.5.1
- 模型/执行：gpt-6.3-astra (Codex CLI 0.180.0, effort=high, 全部并行)
- 题目：雨后黄昏的中国南方窄巷：青石板积水倒影、白墙黛瓦、暖黄店灯、第一人称可走动环顾，单文件 Three.js HTML
- 日期：2027-01-01

## 排行总表

| 排名 | 方案 | 耗时 | Tokens (in+out) | 平均 FPS | 1% low | 加载 | 内存 RSS | 真实感 /30 | 低配 /10 | 总分 /40 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 方案 C · 一句话 + Realistic 技能 | 25.58 分 | 10,691,844 | 60 | 53.5 | 932 ms | 1032.5 MB | 27.5 | 10 | 37.5 |
| 2 | 方案 E · 一句话 + threejs-cinematic 技能 | 13.69 分 | 3,130,590 | 60 | 53.5 | 847 ms | 684 MB | 27.0 | 10 | 37.0 |
| 3 | 方案 A · 一句话极简提示词（裸 Codex） | 12.74 分 | 2,459,196 | 60 | 53.5 | 1749 ms | 521.4 MB | 26.5 | 10 | 36.5 |
| 4 | 方案 B · 详细提示词（裸 Codex） | 14.23 分 | 2,077,183 | 58.7 | 30 | 2235 ms | 478.8 MB | 24.5 | 9 | 33.5 |
| 5 | 方案 D · 一句话 + open-3d-skills（threejs-scene） | 11.66 分 | 1,893,829 | 48.7 | 28.3 | 795 ms | 687.6 MB | 23.0 | 9 | 32.0 |

## 每组详情

### 1. 方案 C · 一句话 + Realistic 技能

- 工具：Realistic（Haoming9527/realistic） — https://github.com/Haoming9527/realistic
- 一句话结论：Realistic 技能把石板缝、积水倒影和墙面光感做得最接近实拍，60fps，但文件 11.9MB、内存占用最高，且迭代最久。
- 优点：画面真实感第一：石板高低差/水洼倒影/墙面受光最自然；60fps 零卡顿；无报错
- 缺点：文件 11.9MB、JS 堆 179MB、Chrome RSS 1.03GB 最高；耗时最长（Realistic 自带盲审迭代，评测时仍在收尾）
- 耗时：25.58 分钟（1535.06s，exit=0，命令 82 条，子代理 6 个）
- Token：input 10,639,761 / cached 10,499,674 / output 52,083 / reasoning 5,485 / 合计 10,691,844；另有 6 个子代理 rollout 合计 419,924 tokens（总消耗约 11,111,768）
- 产物：runs/C/index.html（11.39 MB，4740 行）
- 低配表现：加载 932 ms，首帧 1841 ms，平均 60 FPS，1% low 53.5 FPS，p99 18.7 ms，卡顿帧 0%，JS 堆 179.3 MB，Chrome RSS 1032.5 MB，交互响应 True，报错 0/0，WebGL ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)
- 真实感分项：{'lighting': 5.5, 'materials': 5.5, 'geometry': 4.5, 'atmosphere': 4.5, 'camera': 4, 'overall': 3.5} → 27.5/30；低配 10/10；总分 37.5/40
- 截图：web/shots/C-scene.png（/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/web/shots/C-scene.png）
- 提示词原文：
```text
$realistic

用 Three.js 写一个单文件 HTML 的写实 3D 场景：雨后黄昏的中国南方窄巷，青石板路面有积水倒影，两侧是白墙黛瓦的老宅和暖黄店灯，第一人称视角可 WASD 走动、鼠标拖动环顾，画面尽量接近实拍，所有代码内联在一个 index.html 里。
```

### 2. 方案 E · 一句话 + threejs-cinematic 技能

- 工具：threejs-cinematic-scenes（michaelheina/threejs-cinematic-skill-for-agents） — https://github.com/michaelheina/threejs-cinematic-skill-for-agents
- 一句话结论：threejs-cinematic 的暖金逆光、竹影和湿石板最像电影剧照，60fps/4MB 轻量，综合最均衡。
- 优点：电影感最强：暖金逆光、薄雾、竹影/自行车/花盆层次；60fps 零卡顿；4MB 体积与 684MB 内存均衡
- 缺点：首帧 1.27s 时仍是加载画面（场景随后出现）；树叶略风格化
- 耗时：13.69 分钟（821.69s，exit=0，命令 39 条，子代理 0 个）
- Token：input 3,099,725 / cached 3,004,086 / output 30,865 / reasoning 2,823 / 合计 3,130,590
- 产物：runs/E/index.html（3.88 MB，6042 行）
- 低配表现：加载 847 ms，首帧 1272 ms，平均 60 FPS，1% low 53.5 FPS，p99 18.7 ms，卡顿帧 0%，JS 堆 26.3 MB，Chrome RSS 684 MB，交互响应 True，报错 0/0，WebGL ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)
- 真实感分项：{'lighting': 5.5, 'materials': 5, 'geometry': 4.5, 'atmosphere': 5, 'camera': 4, 'overall': 3} → 27.0/30；低配 10/10；总分 37.0/40
- 截图：web/shots/E-scene.png（/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/web/shots/E-scene.png）
- 提示词原文：
```text
$threejs-cinematic-scenes

用 Three.js 写一个单文件 HTML 的写实 3D 场景：雨后黄昏的中国南方窄巷，青石板路面有积水倒影，两侧是白墙黛瓦的老宅和暖黄店灯，第一人称视角可 WASD 走动、鼠标拖动环顾，画面尽量接近实拍，所有代码内联在一个 index.html 里。
```

### 3. 方案 A · 一句话极简提示词（裸 Codex）

- 工具：Codex CLI（无技能） — https://github.com/openai/codex
- 一句话结论：一句话就让裸 Codex 交出最完整的巷景，60fps 流畅，但材质偏插画感；综合表现意外地强。
- 优点：构图饱满、道具最多（灯笼/盆栽/自行车/招牌）、60fps 流畅、加载 1.7s
- 缺点：材质与植被略偏插画/CG，暗部与远景层次一般
- 耗时：12.74 分钟（764.28s，exit=0，命令 35 条，子代理 0 个）
- Token：input 2,430,314 / cached 2,344,056 / output 28,882 / reasoning 3,201 / 合计 2,459,196
- 产物：runs/A/index.html（2.99 MB，5638 行）
- 低配表现：加载 1749 ms，首帧 2202 ms，平均 60 FPS，1% low 53.5 FPS，p99 18.7 ms，卡顿帧 0%，JS 堆 92.9 MB，Chrome RSS 521.4 MB，交互响应 True，报错 0/0，WebGL ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)
- 真实感分项：{'lighting': 5, 'materials': 5, 'geometry': 4.5, 'atmosphere': 5, 'camera': 4, 'overall': 3} → 26.5/30；低配 10/10；总分 36.5/40
- 截图：web/shots/A-scene.png（/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/web/shots/A-scene.png）
- 提示词原文：
```text
用 Three.js 写一个单文件 HTML 的写实 3D 场景：雨后黄昏的中国南方窄巷，青石板路面有积水倒影，两侧是白墙黛瓦的老宅和暖黄店灯，第一人称视角可 WASD 走动、鼠标拖动环顾，画面尽量接近实拍，所有代码内联在一个 index.html 里。
```

### 4. 方案 B · 详细提示词（裸 Codex）

- 工具：Codex CLI（无技能） — https://github.com/openai/codex
- 一句话结论：详细提示词把黄昏车灯和积水倒影拉满，构图最抓眼，但 HDR/饱和偏 CG，1% low 掉到 30fps。
- 优点：黄金时刻逆光+车灯倒影最抢眼，生活细节丰富（空调/电线/车），首帧 2.6s
- 缺点：天空和色彩偏 HDR/CG 感，1% low 30fps、p99 33ms 有轻微卡顿
- 耗时：14.23 分钟（853.79s，exit=0，命令 23 条，子代理 0 个）
- Token：input 2,042,682 / cached 1,960,350 / output 34,501 / reasoning 2,990 / 合计 2,077,183
- 产物：runs/B/index.html（0.72 MB，5008 行）
- 低配表现：加载 2235 ms，首帧 2635 ms，平均 58.7 FPS，1% low 30 FPS，p99 33.3 ms，卡顿帧 0.7%，JS 堆 15.4 MB，Chrome RSS 478.8 MB，交互响应 True，报错 0/0，WebGL ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)
- 真实感分项：{'lighting': 4.5, 'materials': 4, 'geometry': 4.5, 'atmosphere': 4.5, 'camera': 4, 'overall': 3} → 24.5/30；低配 9/10；总分 33.5/40
- 截图：web/shots/B-scene.png（/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/web/shots/B-scene.png）
- 提示词原文：
```text
用 Three.js 写一个单文件 HTML 的写实 3D 场景，所有代码内联在 index.html 里，不依赖外部网络，浏览器打开即可运行。

场景：中国南方老城区雨刚停的窄巷，微弯的青石板加修补柏油路面，中央留一条连起来的积水倒影；两侧是粉墙黛瓦的老宅，带雨渍、墙脚青苔、木格窗、旧空调、锈水管、老电线和靠墙的旧自行车；右侧一家暖黄灯光的小店，旧木匾配红灯笼；巷尾远处露出一对暖色车灯。

光照与氛围：雨后黄金时刻过渡到蓝调时刻，巷尾上方留开阔天空；冷蓝灰天光与暖黄店灯、红灯笼、车灯形成色温对比，晚霞和灯光在积水里拉出长倒影；暗部保留木纹和墙面层次，亮处不过曝，巷尾加一层很薄的湿雾。

材质：重点表现湿润积水的强镜面反射，以及哑光斑驳白墙、旧木、干石板之间的粗糙度反差，避免 CG 塑料感。

相机与交互：第一人称视角，视线高度约 1.55 米，轻微步态晃动、平滑自动曝光、轻微胶片颗粒；支持 WASD 或方向键行走、鼠标拖动环顾，H 隐藏界面。
```

### 5. 方案 D · 一句话 + open-3d-skills（threejs-scene）

- 工具：Open 3D Skills / threejs-scene（Moh4696/open-3d-skills） — https://github.com/Moh4696/open-3d-skills
- 一句话结论：open-3d-skills 的蓝调氛围和宝塔轮廓很有戏，但整体偏暗、偏游戏感，48.7fps + 6.9% 卡顿是低配短板。
- 优点：蓝调氛围强、宝塔/酒坛/植物细节多；文件最小 548KB、加载最快 0.8s
- 缺点：画面偏暗偏游戏感；48.7fps、1% low 28.3fps、6.9% 帧 >33ms，低配流畅度最弱
- 耗时：11.66 分钟（699.35s，exit=0，命令 17 条，子代理 0 个）
- Token：input 1,867,443 / cached 1,788,128 / output 26,386 / reasoning 2,469 / 合计 1,893,829
- 产物：runs/D/index.html（0.54 MB，5269 行）
- 低配表现：加载 795 ms，首帧 1647 ms，平均 48.7 FPS，1% low 28.3 FPS，p99 35.3 ms，卡顿帧 6.9%，JS 堆 26.3 MB，Chrome RSS 687.6 MB，交互响应 True，报错 0/0，WebGL ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)
- 真实感分项：{'lighting': 4, 'materials': 4, 'geometry': 4.5, 'atmosphere': 4.5, 'camera': 3.5, 'overall': 2.5} → 23.0/30；低配 9/10；总分 32.0/40
- 截图：web/shots/D-scene.png（/Users/xiaoming/orca/workspaces/agent-bench/agent-bench/web/shots/D-scene.png）
- 提示词原文：
```text
$threejs-scene

用 Three.js 写一个单文件 HTML 的写实 3D 场景：雨后黄昏的中国南方窄巷，青石板路面有积水倒影，两侧是白墙黛瓦的老宅和暖黄店灯，第一人称视角可 WASD 走动、鼠标拖动环顾，画面尽量接近实拍，所有代码内联在一个 index.html 里。
```

## 普通人能直接抄的做法（低配 M1 8GB 也能跑）

1. **先保 60fps，再堆细节**：5 组全部零报错、可交互；A/C/E 稳定 60fps，D 只有 48.7fps（6.9% 卡顿帧）——D 的教训是暗部大场景+高开销后期在核显上会掉帧。
2. **想让画面像真的，重点不是多边形数量，而是「光照 + 材质粗糙度反差 + 积水反射」**：C 的石板高低差与积水倒影、E 的暖金逆光+薄雾是最接近实拍的两组；纯加模型/贴图（D）反而偏游戏感。
3. **轻量优先**：E（4MB / 684MB RSS）和 A（3MB / 521MB RSS）都能 60fps；C 用了 11.9MB 内联烘焙纹理和 1.03GB 内存才拿到最高真实感，8GB 机器能跑但余量小。
4. **提示词写法**：一句话提示词就能出完整场景（A），但加上「材质粗糙度反差、冷暖光对比、镜头高度 1.55m、胶片颗粒」等具体描述（B/C）会明显改变画面方向；配合技能的盲审/自查循环（C）真实感最高，但耗时也最长。
5. **低配可复制的技巧**：把 Three.js 和纹理内联成单文件、用程序化 canvas 纹理代替大图、用 LOD/视锥剔除/中精度模型、限制后处理（少用高成本体积光/大尺寸阴影贴图），先跑 60fps 再逐步加细节。

## 录屏与产物路径

- 桌面录屏（专用全屏仪表盘 + 评测窗口）：`recordings/session-generation-*.mp4`
- 每组产物：`runs/A|B|C|D|E/index.html`、`prompt.txt`、`meta.json`、`codex-events.jsonl`、`metrics.json`、`shots/`
- 对比拼图：`web/shots/comparison-montage.png`
