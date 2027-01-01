我先按检索规范读取 X/网页搜索的用法，再按 2026 年 10 月到 2027 年 1 月这个窗口去找「一句话提示词做出小游戏、3D、逼真画面或可交互网页」的原帖。

使用 agent-reach 的 Twitter 平台 / twitter-cli 后端，同时用内置 X 搜索和网页搜索交叉核对。先查命令用法，再按中英文关键词检索 2026 年 10 月之后的原帖。

检索时间是 2027-01-01。X 搜索用的是内置关键词搜索和网页搜索。`twitter-cli` 的搜索接口连续两次返回 HTTP 404，`opencli` 未安装。单帖和回复用 `twitter tweet` 读过的，下面会标明。互动数是接口当时的返回值，之后会变。看不到的字段写「看不到」。提示词只抄原文，不翻译。

## 1. Aftershock：破坏沙盒

- 链接：https://x.com/mattshumer_/status/2131474253505573013
- 作者：Matt Shumer（@mattshumer_）
- 时间：2026-12-11 19:40:37 UTC
- 互动：浏览 7,908,650；点赞 17,771；转发 1,350；回复 1,032；引用 803；收藏 10,869
- 数据来源：`twitter tweet` 复核
- 提示词原文：这条帖和同一次拉到的前几条回复里都没有提示词。作者只写了 “one-shotted”。提示词本次无法核实。
- 原帖正文：

```text
GPT-6.3 Astra one-shotted this jaw-dropping destruction game.

It's fucking unreal. Watch this video.

You have to try it: https://t.co/zSXTJEiG88
```

展开后的试玩地址是 https://www.spawn.co/@mattshumer/aftershock。帖内有视频。
- 产出物：可在浏览器玩的破坏类 3D 沙盒 Aftershock。
- 是否写明 GPT/Codex：正文写 GPT-6.3 Astra。没有写 ChatGPT，也没有写 Codex。

## 2. Blacktide：海盗船海战

- 成片帖：https://x.com/akakuma0219/status/2131561938668945746
- 提示词在作者自己的回复：https://x.com/akakuma0219/status/2131615182627786838
- 作者：あかくま屋（@akakuma0219）
- 成片时间：2026-12-12 01:29:03 UTC
- 成片互动：浏览 954,570；点赞 3,083；转发 349；回复 60；引用 87；收藏 1,773
- 提示词回复时间：2026-12-12 05:00:37 UTC
- 提示词回复互动：浏览 16,984；点赞 26；转发 1；回复 1；引用看不到（接口未给）；收藏 27
- 数据来源：X 关键词搜索。这条日文帖互动最高，而且作者后来把指令原文贴了出来。
- 成片帖原文：

```text
GPT 6.3 Astra
これはあかんやろ。。。
海賊船で大砲で撃ち合うゲーム作ってって伝えたら20分で作ってきよった😅
Blender等は使わずThree.jsのコードのみです。

ここから遊べます⬇️⬇️
https://blacktide.ododo1981.chatgpt.site
```

- 作者在回复里给出的指令原文：

```text
映画のようにリアルな海と岩の島を舞台に、海賊船同士が大砲で撃ち合う3Dゲームを作って。晴天で迫力のある荒波を表現。操舵で位置取りが重要な海戦ゲーム。視点切り替え有り。実際に遊べるように動作確認して。
```

同一条回复里，作者还写了前提：「Three.jsでかなりskills作り込んでるので、まっさらなAstraではさすがに出ないですが」以及「マジでこれだけです。」另一条回复（https://x.com/akakuma0219/status/2131617400554680509）写：「海賊船は作った事ないのでskill影響はおそらくないです。画像読み込みもデザイン指定もしていない」。
- 产出物：浏览器里可玩的海盗船互射 3D 游戏，作者称约 20 分钟、只用 Three.js 代码，不用 Blender。试玩地址在成片帖里。
- 是否写明 GPT/Codex：正文写 GPT 6.3 Astra。没有写 Codex。作者明确说不是空白 Astra，事先有一套做得很深的 Three.js skills。

## 3. GTA 风格：35 个 Blender 模型

- 链接：https://x.com/kimmonismus/status/2131522912675156443
- 作者：Chubby（@kimmonismus）
- 时间：2026-12-11 22:53:58 UTC
- 互动：浏览 247,856；点赞 2,347；转发 89；回复 127；引用 52；收藏 568
- 数据来源：X 关键词搜索；`twitter tweet` 又读了主帖和前 8 条回复
- 提示词原文：主帖和这 8 条回复里都没有。回复共 127 条，后面有没有，本次没核完。
- 原帖正文：

```text
First quick test with GPT-6.3 Astra. A GTA-style game, one prompt and one follow-up.

All 35 3D models were generated from scratch in Blender using Python. The game runs on Threejs.
```

帖内有视频。作者写的是 one prompt and one follow-up，不是零后续。
- 产出物：GTA 风格可玩片段。35 个模型用 Blender Python 从零生成，游戏跑在 Three.js。
- 是否写明 GPT/Codex：正文写 GPT-6.3 Astra。没有写 Codex。

同作者另一条也声称一发做出游戏，同样没贴提示词：

- https://x.com/kimmonismus/status/2131531545668182490
- 时间：2026-12-11 23:28:17 UTC
- 互动（仅关键词搜索，未再用读帖接口复核）：浏览 31,092；点赞 525；转发 28；回复 24；引用 8；收藏 144
- 正文里与提示词相关的原句是：`This clip shows a fully functioning game. One prompt, first shotted.`
- 产出物：90 年代 Spyro 风格平台跳跃，Blender + Three.js。
- 是否写明 GPT/Codex：正文写 6.3 Astra。没有写 Codex。

## 4. 巴黎地铁：1:1 模拟

- 成片帖：https://x.com/Dimillian/status/2131480908460957867
- 初始提示词在作者下一条：https://x.com/Dimillian/status/2131480914714931497
- 作者：Thomas Ricouard（@Dimillian）
- 成片时间：2026-12-11 20:07:04 UTC
- 成片互动：浏览 148,683；点赞 1,493；转发 122；回复 75；引用 66；收藏 959
- 提示词帖时间：2026-12-11 20:07:05 UTC
- 提示词帖互动：浏览 8,100；点赞 71；转发 4；回复 7；引用 1；收藏 62
- 数据来源：X 关键词搜索
- 成片帖原文：

```text
My favorite demo of the new GPT-6.3 Astra persistent mode is probably Paris Métro, an 1:1 simulation of the Paris Métro, with live data! You can be a passenger but also drive the train! This was built almost one shot with a persistent run. 

https://metro-paris-simulator.openai.chatgpt.site/
```

- 作者标明 “Here is the initial prompt:” 之后的原文：

```text
I want a 1:1 simulation of the Paris Métro, playable in the browser. All 16 lines, the real tracks and stations, and the right trains for each line. Connect it to live traffic data. Give me a nice map and a HUD so I can follow traffic in real time, pick any train and hop on as a passenger or drive it myself.

It has to look really, really good. Photorealistic trains inside and out, stations and tunnels, with proper materials, textures and dynamic lighting.

And it should sound like the Métro, too. I want to hear the doors close, the motors wind up, the wheels on the rails and the brakes as we pull into a station.
```

作者在同串另一条写：模型用了音频和视频参考。所以这是 persistent mode 下的 “almost one shot”，而且用了参考，不是孤立的一句话。
- 产出物：浏览器里可乘坐、可驾驶的巴黎地铁模拟，接实时数据。地址在成片帖里。
- 是否写明 GPT/Codex：正文写 GPT-6.3 Astra persistent mode。作者资料写 Developer Experience, Codex @OpenAI。这条帖的正文没有出现 Codex。

## 5. Tiny Rush：屋里开卡丁车

- 成片帖：https://x.com/vib3coded/status/2138587863075741900
- 提示词在作者 13 秒后的回复：https://x.com/vib3coded/status/2138587917199020058
- 作者：Vib3Coded（@vib3coded）
- 时间：两条都在 2026-12-31，成片 10:47:34 UTC，提示词 10:47:47 UTC
- 成片互动：浏览 42,785；点赞 626；转发 59；回复 67；引用 5；收藏 413
- 提示词帖互动：浏览 2,553；点赞 40；转发 2；回复 2；引用 0；收藏 44
- 数据来源：`twitter tweet` 复核。网页搜索曾把成片互动算到提示词那条链接上，以读帖结果为准。
- 成片帖原文：

```text
I asked ChatGPT-6.3 Astra to build a game where you race toy cars around the house

Three.js + WebGL 2. All 3D models generated with code

The entire game fits in a single 1.08 MB HTML file

Runs offline right in your browser

Would you play this with friends?
```

帖内视频链接在接口里是 https://t.co/PaUUutQBMl，本次没有展开。另一条回复给了试玩地址 https://tiny-rush-v20.maze-pillow.workers.dev/
- 提示词原文（回复以 `PROMPT` 起头，下面是全文）：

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

- 产出物：作者称单文件约 1.08 MB、可离线打开的 Three.js / WebGL 2 玩具卡丁车游戏。帖文没有证明成品覆盖了提示词里的全部模式。
- 是否写明 GPT/Codex：成片帖写 ChatGPT-6.3 Astra。没有写 Codex。这是一篇很长的规格说明，不是一句话。

## 6. 巴黎废弃地铁僵尸射击

- 成片帖：https://x.com/Dimillian/status/2135450206284214565
- 提示词回复：https://x.com/Dimillian/status/2135453437533868283
- 作者：Thomas Ricouard（@Dimillian）
- 成片时间：2026-12-22 18:59:38 UTC
- 成片互动：浏览 39,617；点赞 587；转发 42；回复 54；引用 4；收藏 306
- 提示词回复时间：2026-12-22 19:12:28 UTC
- 提示词回复互动：浏览 5,756；点赞 79；转发 3；回复 5；引用 1；收藏 129
- 数据来源：X 关键词搜索
- 成片帖原文：

```text
Little Arcade game made with GPT-6.3 Astra. Might publish it later. Persistent mode, steered a bit to get good gameplay but just a couple hours.
```

帖内有视频。
- 提示词回复原文：

```text
The prompt 

Build an original, highly photorealistic first-person zombie shooter set in an abandoned Paris subway station. Make it playable in a desktop browser using a custom WebGPU engine.

Graphics — Aim for AAA-quality cinematic realism. Use physically based materials, photogrammetry assets, global illumination, HDR, volumetric lighting, realistic shadows and reflections. Fill the environment with destroyed trains, rubble, graffiti, exposed infrastructure, water, fire and environmental storytelling. Make it incredibly detailed, gritty and messy.

Gunplay — Create a realistic bodycam experience with detailed weapons, anatomically correct hands, natural movement, convincing reloads, recoil, muzzle flashes, spatial audio and visceral enemy reactions. Study real-world video references for animation.

Gameplay — Make it an addictive arcade high-score game with increasingly difficult waves, location-based damage and scoring, animated kill rewards, combo multipliers and leaderboards. Give it a distinctive, polished arcade UI.

Execution — Use as many parallel agents as available. Source high-quality, generate original assets where needed. Build everything end to end.

Continuously playtest the actual game, capture screenshots and videos, critically evaluate the results, improve weak areas and profile performance. Keep iterating on graphics, animation, gameplay and optimization until the result feels exceptional.

Give me a playable local build. Surprise me with how good it is.

And again, I steered a little bit as a played the build.
```

最后一句是作者说明，不是提示词正文。原文就是 “as a played”。
- 产出物：桌面浏览器里的第一人称僵尸射击。作者说开了 persistent mode，为了手感又引导过，大约几小时。
- 是否写明 GPT/Codex：正文写 GPT-6.3 Astra。没有写 Codex。

## 7. ElevenCreative 的 5 段模板

- 链接：https://x.com/ElevenCreative/status/2133027051510898741
- 作者：ElevenCreative（@ElevenCreative）
- 时间：2026-12-16 02:30:53 UTC
- 互动：浏览 134,051；点赞 246；转发 63；回复 17；引用 31；收藏 77
- 数据来源：`twitter tweet` 复核。正文 3,085 字符，下面是全文。
- 提示词原文：

```text
We've been creating all day with GPT-6.3 Astra and the ElevenCreative MCP.

Now it's your turn.

Steal these 5 prompts for your next project.

1. POV Shots:
Create a 20-second photorealistic 3D POV video based on [YOUR IDEA]. Build a detailed, living environment with cinematic lighting, realistic physics and continuous camera movement.
Structure it as a captivating opening, building speed, a dramatic transition into a breathtaking new view, a brief calm, an energetic climax, then a seamless loop back to the opening shot.
Use the ElevenCreative MCP for synced sound effects and instrumental music. Check it frame by frame for glitches, then export a 16:9 MP4 at 30fps.

2. Narrated Tours:
Create an immersive first-person 3D world based on [YOUR IDEA], with realistic lighting, textures, and shadows. Users walk with WASD or on-screen controls and drag to look around.
Add clickable objects throughout. Clicking one brings it into focus with its name and a short description, while a tour-guide voiceover from the ElevenCreative MCP shares 20 to 30 seconds of stories and facts.
Keep the interface minimal and cinematic, with fullscreen for screen recording. Test everything and deliver a shareable website link.

3. Video Games:
Build a polished, AAA-quality 3D browser game from this idea: [YOUR GAME IDEA]
Use Blender, Three.js and WebGPU for cinematic lighting, detailed environments, fluid animation and responsive controls. Use the ElevenCreative MCP for an original soundtrack, ambience and reactive sound effects.
Playtest and refine until it feels finished. Deliver a playable link with fullscreen and a hide-UI toggle for screen recording.

4. Living Mood Boards:
Create an interactive moodboard website for [YOUR CREATIVE IDEA], acting as a creative director. Use the ElevenCreative MCP to generate original imagery, textures and voiceovers.
Design it as a realistic bulletin board with pushpins, tape, handwritten notes and overlapping photos, organized into sections like concept, typography, color palette and environment.
Hovering fades everything else to grayscale. Clicking zooms in while a voice explains the creative thinking behind it. Add free pan and zoom, plus a narrated guided tour.
Publish it as a polished, shareable website.

5. Interactive Mail:
Create a hyper-realistic 3D interactive mail experience for [YOUR IDEA].
The user opens a piece of mail step by step: picking up the envelope, breaking the wax seal, pulling out the letter and unfolding it, building to a surprising, shareable final reveal.
Use cinematic lighting, realistic paper textures and physics, and smooth, weighty animation.
Use the ElevenCreative MCP to generate synced sound effects for every interaction (paper rustles, the seal cracking, the unfold), plus original music and a voiceover reading the letter.
Keep the UI minimal. Build it as one self-contained index.html in Three.js that works on desktop and mobile.

Until December 31, 2026: generations made through the ElevenCreative MCP use 50 percent fewer credits. Available on self-serve paid plans, Starter to Business.
```

帖内有多张图和多段视频。本次没有逐段打开媒体，核对它们是不是这 5 段提示词一次生成的。方括号是原文里的占位符。
- 产出物：模板指向的是 3D POV 视频、可走动网页、浏览器 3D 游戏、互动情绪板、单文件 Three.js 拆信体验。
- 是否写明 GPT/Codex：正文写 GPT-6.3 Astra，并要求用 ElevenCreative MCP。这是官方产品账号的模板帖，不是某人晒自己的一次生成记录。

## 8. 中文：把 Megascans 交给 Codex 做苔藓山谷

- 链接：https://x.com/Jackmudr/status/2138691933736485063
- 作者：Jack（@Jackmudr）
- 时间：2026-12-31 17:41:06 UTC
- 互动：浏览 37,738；点赞 409；转发 28；回复 13；引用 1；收藏 768
- 数据来源：X 关键词搜索。这是本次检索里，正文直接含完整中文提示词、互动又比较高的一条。浏览量远低于前面几条英文成片帖。
- 作者没有在这条帖里展示自己用这段提示词跑出的成片。帖子是素材清单加一段可直接交给模型的提示词。提示词原文：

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

接口返回的正文在这段前后各有一个「」。13 个素材链接在提示词前面，这里不逐条重列。
- 产出物：提示词要求的是可第一人称走动的写实苔藓山谷网页场景。帖子本身没有给出该场景的试玩链接。
- 是否写明 GPT/Codex：正文写「交给 Claude Code 或 Codex」。同时点名 Claude，不是只写 GPT。

同一作者 2026-12-31 22:58:00 UTC 还有一条赛车提示词：https://x.com/Jackmudr/status/2138771683096080665。互动：浏览 18,905；点赞 242；转发 19；回复 27；引用 4；收藏 467。同样写明交给 Claude Code 或 Codex。提示词原文：

```text
开发一款可以在浏览器中运行的3D开放世界赛车游戏。

使用 Three.js 构建场景，Rapier 处理车辆物理和碰撞，Procedural Terrains 生成山地赛道，EZ-Tree 生成植被，Postprocessing 改善画面，ZzFX 生成游戏音效。

实现昼夜变化、雨天驾驶、车辆漂移、AI对手、氮气加速和第三人称跟随镜头。

优先复用成熟的开源组件，不要重复实现已有功能。

完成后自行启动浏览器，实际试玩并截图检查画面，测试碰撞、操作手感和帧率，发现问题后继续迭代。

支持电脑和手机操作，最终交付一个可以直接访问的网页游戏。
```

## 贴了原文，但算不上爆

这些是真实检索到的，互动低，不放进上面的主列表。

**南方老街，中文，完整提示词。** https://x.com/evanpunk2077/status/2132675010368061453  
黄小凡Evan2077（@evanpunk2077），2026-12-15 03:12:00 UTC。`twitter tweet`：浏览 830；点赞 2；转发 0；回复 3；引用 0；收藏 0。正文写 GPT-6.3 Astra (max)，二十来分钟，纯代码。作者后来说檐滴涟漪和雨声是后补的。提示词原文：

```text
请使用 Three.js，采用线性 HDR 光照和间接光反弹，在浏览器里用完整代码实现一个可实时行走、尽量接近实拍质感的 3D 场景，所有资源放本地、断网也能运行。

1、场景与材质：设定为中国南方老城区雨刚停的窄巷，微弯的青石板加修补柏油路面，中央留一条连起来的积水倒影。两侧是粉墙黛瓦的老宅，带雨渍、墙脚青苔、老绿窗、木格窗、竹竿、旧空调、锈水管、老电线和靠墙的旧二八自行车，巷尾远处露出一对暖色车灯。重点拉开湿润积水的强镜面反射和哑光斑驳白墙、旧木、干石板之间的粗糙度反差。右边加一家暖黄灯光的小店（如大肥鱼米店，旧木匾配红灯笼和雨棚），左边青苔矮墙角贴一张受潮微卷的旧纸告示（无自发光），也可以按需放一个自己的 3D 角色模型在墙头看雨。

2、光照与大气：雨后黄金时刻过渡到蓝调时刻，巷尾上方留开阔天空，云层从橙金、藕粉过渡到冷紫蓝。拉开冷清蓝灰天光与暖黄店灯、红灯笼、远车灯的色温对比，让晚霞和灯光在路面水洼里拉出长倒影。暗部保留木纹和树叶层次，招牌和亮处不过曝死白，巷尾加一层很薄的湿雾。

3、相机与体验：第一人称运动相机漫步，视线高度约 1.55 米，广角镜头配轻微步态晃动、平滑自动曝光、弱镜头畸变和轻微胶片颗粒，保留粗粝未修饰的实拍感。支持 WASD 或方向键行走、鼠标拖动环顾、空格自动缓行、H 隐藏界面。

4、开发流程与质量标准：不要写完代码就停，自己起本地服务在真实 Chrome 里打开场景走一遍，从主机位、贴近路面反光、招牌、墙角和回望等多个角度截图做视觉自查。重点排查尺度失真、过曝欠曝、物体悬空、文字错误和 CG 塑料感，盯着截图连续改至少 3 轮直到接近实拍。支持子代理的话，可以拆成渲染光照天空、建筑路面水洼、街边道具细节、风化与湿滑材质贴图四路并行来做。
```

试玩和仓库在下一条回复 https://x.com/evanpunk2077/status/2132675011093627340，链接是短链，本次没有展开。

**Codex 系统提示词，中文，没有对应成片。** https://x.com/zhouluobo/status/2135878116207907011  
zhouluobo（@zhouluobo），2026-12-23 23:20:00 UTC。浏览 1,256；点赞 7；转发 0；回复 2；引用 0；收藏 5。明确写放进 Codex 系统提示词。全文：

```text
我希望最终成果达到足以让专业从业者都为之惊叹的质量水准。你可以使用完成任务所需的全部时间，不必急于求成。我不会一直在线回答你的问题，因此，请自主判断并做出必要的创意决策。

首先，深入研究真实事物的参考资料，建立对目标效果的充分理解，然后制作一个能够从头到尾完整运行的初步版本。接下来，将大部分时间投入到对已有成果的审视、分析和持续优化中。

进行渲染，放大检查画面细节，并与参考资料逐一对比。检查连续帧之间是否存在闪烁、异常运动或不自然的动态变化。如果作品具有交互功能，就站在我的角度亲自体验和操作。优先修复表现最差、最影响整体质量的部分，完成修复后重新检查，并持续迭代。

我会留意那些容易被忽略的细节，即使只是背景中某一棵树显得不够真实，或者水面的表现缺乏真实感，我也能够察觉。如果某个部分经过多次调整后仍然不尽如人意，完全可以将其舍弃并重新构建。

当你认为作品已经完成时，请将此时的成果视为第一版初稿。安排一个尚未参与前期制作的独立子智能体，以专业且挑剔的专家视角审查画面，逐帧评估作品质量，并根据审查反馈再进行一轮全面的优化。

在制作过程中，使用快速预览提高迭代效率，同时为最终的高质量、高清晰度渲染预留充足的时间。

最终渲染完成后，仍然需要对成品进行全面检查，并如实告诉我哪些部分仍然存在不足，以及哪些内容由于客观条件限制而未能得到充分验证。
```

**英文短提示词，互动也低。** https://x.com/_simonsmith/status/2131500871510819209  
Simon Smith（@_simonsmith），2026-12-11 21:26:23 UTC。`twitter tweet`：浏览 1,072；点赞 22；转发 3；回复 0；引用 0；收藏 3。明确写 GPT-6.3 Astra，部署在 ChatGPT Sites，16 分 50 秒，含音频，游戏点子由模型自己想。提示词原文：

```text
Use Sites to create an incredible biology-related video game that people at Klick will love to play. Make it visually stunning and engaging with great game play. Built it entirely with code, including the visuals and audio. Use a library like threejs and any other library you have access to and think would be useful. Impress people with your creativity, taste, attention to detail, ability to create engaging game play, and understanding of Klick's work and what would impress people here. Create something that is relevant to work we do for clients, that could even be something we did for a client's brand for patients or healthcare professionals.
```

产出物是生物主题网页游戏。帖内有两张图。游戏名和试玩链接不在这段正文里。

**日文一句营火。** https://x.com/hajimetwi3/status/2131660409761399138  
ついはじめ | Hajime Tsui（@hajimetwi3），2026-12-12 08:00:20 UTC。浏览 8,052；点赞 31；转发 3；回复 2；引用 3；收藏 15。明确写 Codex Cloud GPT-6.3 Astra Max 和 Three.js。作者说提示词就是这句，而且比较随便：

```text
AAA級のたき火が見たい！！
```

产出物是单个 HTML、作者称为一次完成、合计约 1 小时的营火场景。6.2 用同样随便的提示词做不到，是作者自己的对比，本次没有核到 6.2 那条原帖。

## 看到了、但不符合「GPT/Codex + 原帖里有提示词」

- Min Choi 的 Echo Isle（https://x.com/minchoi/status/2109669169234944325，2026-10-12）写的是 Manus 2.0，one prompt。关键词搜索到的回复里没有把提示词原文展开。不把它算进 GPT/Codex。
- Silicon Valley 片头那条 https://x.com/talkaboutdesign/status/2131746284176372015 声称 one prompt，但浏览只有 355、点赞 0，正文也没有提示词。
- 中文长文 https://x.com/DC__Yang/status/2132130679492317401 说自己整理了 1,063 个案例和 6 套模板。这条帖本身浏览 6,874、点赞 25。模板在文章链接里，本次没有把文章正文逐字抽出来。

## 这次核不到的部分

高播放成片帖里，Aftershock 和 kimmonismus 的 GTA / Spyro 都没有在已读文本里给出提示词。Blacktide、巴黎地铁、僵尸射击、Tiny Rush 的提示词在作者自己的回复里，不在成片那一条正文里。中文这边，浏览量上万且正文里有完整提示词的，主要是「把这段交给 Codex」的模板帖。作者自己贴出中文提示词、并说已经跑出场景的，本次只稳定核到老街那条，而它只有 830 次浏览。图片里的提示词本次没有做截图识字。
