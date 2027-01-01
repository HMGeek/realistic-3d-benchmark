我先按检索技能的要求，用有限次数的真实搜索把 GitHub 仓库和 X 上的高互动原帖捞出来。

使用 agent-reach 的 GitHub（gh CLI）和 X（twitter-cli）。接下来做 6 次检索：3 次仓库、3 次推文。

GitHub 这 3 次返回空列表，X 搜索接口 404。按重试链换更窄的查询，并用网页搜索补一轮真实结果。

检索时间是 2027-01-01。GitHub 数字来自当时的仓库 API；X 正文和互动数来自帖子抓取。`twitter-cli` 搜索和文章接口返回 404，OpenCLI 未安装，所以推文没有走 twitter-cli。这次没有检索到以 Megascans 为主的技能仓库。

## GitHub：照片级 / PBR / HDRI / 照片参考

| 仓库 | 时间 | Stars | 思路 |
| --- | --- | --- | --- |
| [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) | 创建 2026-07-15，推送 2027-01-01 | 24,453 | 给 Agent 一张参考照片，用程序化 Three.js 重建可编辑模型，并拿渲染图和照片对比。 |
| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | 创建 2026-06-19，推送 2026-12-30 | 1,248 | Three.js 画面技能包：光照与 GI、曝光与调色、程序化材质、水面、体积云、SSAO、参考图解读、画面验收。 |
| [wrong-nebula/hypbr](https://github.com/wrong-nebula/hypbr) | 创建 2026-11-21，推送 2026-11-25 | 155 | 给 Agent 用的无缝 PBR 图集。README 写 500 套材质，其中 400 套按 Poly Haven、ambientCG 的 CC0 扫描校准；仓库简介仍写 69 套。带 Three.js 预览。 |
| [Haoming9527/realistic](https://github.com/Haoming9527/realistic) | 创建 2026-12-24，推送 2027-01-01 | 111 | Codex / Claude Code / Cursor 技能：用参考或分镜搭可编辑场景，再做盲审。覆盖 Blender、Three.js、Godot、Unreal。 |
| [marginsystems/threejs-game-rendering](https://github.com/marginsystems/threejs-game-rendering) | 创建 2026-12-21，推送 2027-01-01 | 100 | 仓库里确认有 `threejs-photogrammetry` 和 `threejs-polyhaven-sky`。前者从 Poly Haven 取扫描模型和照片级 PBR；后者下载并校验 4K Poly Haven HDRI，当作天空和环境光。 |
| [wesbos/3d-model-anything](https://github.com/wesbos/3d-model-anything) | 创建 2026-10-21，推送 2026-12-14 | 3,840 | iPhone LiDAR 加照片，重建可在浏览器里走的 Three.js 房间。API 简介未写 PBR / HDRI。 |
| [cbevss/claude-photorealistic-materials](https://github.com/cbevss/claude-photorealistic-materials) | 创建并推送 2026-12-22 | 17 | Claude Code 技能：Blender Principled 预设，经 glTF 接到 Three.js `MeshPhysicalMaterial`。 |

`img2threejs` README 里的安装后提示词原文：

> Read /path/to/img2threejs/SKILL.md. Rebuild the object in this photo as editable procedural Three.js without mesh providers. Compare your renders with the photo, show close-ups and label any details you inferred.

`realistic` README「Try a prompt」里的 Three.js 一句原文：

> Build a walkable pottery studio in Three.js. As I pass a glazed jug, the window reflection slides across it while the speckles in the glaze stay put.

同页还有三句，分别给 Blender 静帧、Blender 跟拍和修已有场景。README 写这些对比用的是同一句提示词加 GPT-6.3 Astra Low，只有一侧启用了该技能。

## X：带提示词原文、且互动较高的帖

**[@norio](https://x.com/norio/status/2132485780388073814)** · 2026-12-14 14:40 UTC · 赞 1,978 · 转帖 202 · 回复 36 · 引用 30 · 书签 1,779 · 浏览 243,266

思路：附参考照片，让 GPT-6.3 Astra（max）用最新 Three.js 做可步行的镰仓高校前踏切，约 38 分钟。要求 HDR 全局光照、材质老化、黄金时刻、第一人称和摄影后期。

提示词原文：

> 最新の Three.js を使用し、HDR対応のグローバルイルミネーション（間接光・バウンスライト）を用いて、ブラウザ上でリアルタイムに動作する可能な限りフォトリアリスティックで印象的な3Dシーンを完全なコードで実装してください。添付写真も参照してください。
>
> 【舞台・モチーフ】
> 舞台は神奈川県鎌倉市の鎌倉高校前駅近くにある踏切（鎌倉高校前1号踏切）周辺にしてください。海に向かって下る坂道の先に江ノ島電鉄（江ノ電）の単線線路と踏切があり、そのすぐ奥を国道134号線が走り、さらに向こう側には七里ヶ浜の海岸と相模湾、遠くに江の島を望む象徴的なロケーションを再現してください。
> 黄色と黒の遮断機、赤く点滅する踏切警報機と方向指示器、バラスト（砕石）の敷かれた線路と架線柱・架線、坂道沿いのコンクリート擁壁やガードレール、カーブミラー、道路標識、電柱と電線、路面の「止まれ」や横断歩道の白線、そして踏切を通過するレトロな緑とクリーム色の江ノ電車両など、現地特有のディテールを徹底的に作り込んでください。
> 空間は均一にせず、海沿いならではの潮風による金属部の錆や塩害の白化、アスファルトの摩耗やひび割れ、白線の塗装剥がれ、コンクリートの雨だれや苔など、日常的な使用感と経年変化をリアルに表現してください。乾いたアスファルトや砕石・コンクリートといったマットな素材と、西日を強く反射する相模湾の波打つ水面、江ノ電の塗装ボディやガラス窓、金属レールやガードレールといった光沢のある素材のラフネス差によるコントラストを強調し、実写的な説得力を持たせてください。
>
> 【ライティングと大気表現】
> 外は晴れたゴールデンアワー（夕暮れ時）とし、相模湾と江の島方面から低い角度で差し込む強い西日（逆光〜半逆光）によって、海面の眩いスペキュラー反射（きらめき）と、踏切や電柱・江ノ電のシルエット、路面に長く伸びる影による劇的な明暗のコントラストを作り出してください。海沿い特有のわずかな潮霧（ボリューメトリックな空気感・大気散乱）と、赤く光る踏切警報機や江ノ電のヘッドライト・室内灯との色温度の対比も取り入れてください。
>
> 【カメラと体験設計】
> リアルな一人称視点の歩行体験としてプレイできるようにしてください。ボディカメラを装着して坂道の上から踏切周辺・海沿いを歩き回っているような感覚を目指し、適切なアイレベル（目線の高さ）、歩行時の微細な揺れ（ヘッドボブ）、広角レンズ特有のパース感、露出の自動調整（Auto Exposure）、わずかなレンズ歪みやフィルムグレインなど、生々しく（グリッティで）実写映像に近いカメラワークとポストプロセスを実装してください。
>
> 【開発ワークフローと品質基準】
> - 必要な参考画像を積極的に取得し、視覚理解ツールを活用してください。
> - コードを書くだけで終わらせず、実際にブラウザ上でシーンを起動・歩行し、複数の視点（坂道の上からの定番アングル、踏切の至近距離、海側など）からスクリーンショットを撮影して視覚的に評価してください。スケール感の破綻、ライティングの白飛び・黒つぶれ、オブジェクトの浮き、CG特有の不自然さを検知し、リファレンスに近づくまで反復的に改善（ルックデブ）を行ってください。
> - サブエージェントは好きなだけ活用し、「レンダリング基盤・HDR/GI・海面と大気シェーダー」「坂道・線路・国道134号線・海岸線の空間構造」「踏切設備・江ノ電車両・架線・ガードレール・標識などの細部プロップ」「潮風で風化した金属・摩耗したアスファルト・バラストのオリジナルテクスチャ生成」などを適切に分業・並列化して、圧倒的な情報密度を実現してください。

帖子开头还有一行：`GPT-6.3 Astra (max) 38分`，以及 `プロンプト（今回は参考写真も使用）`。

**[@diegocabezas01](https://x.com/diegocabezas01/status/2132823489136427135)** · 2026-12-15 13:02 UTC · 赞 537 · 转帖 30 · 回复 29 · 引用 5 · 书签 458 · 浏览 62,766

思路：同一提示词分别丢给 Three.js、raw WebGPU、Blender + Cycles、C++、Swift + Metal，做可环绕的总统山。完整提示词在同分钟的回复 [2132823490025636342](https://x.com/diegocabezas01/status/2132823490025636342)（赞 10，浏览 3,204）。

主帖原文：

> GPT-6.3 Astra Ultra. Same prompt. 5 rendering stacks.
>
> Build a photorealistic Mount Rushmore I can orbit 360° and zoom into…
>
> Three.js, raw WebGPU, Blender + Cycles, C++, Swift + Metal.

回复中的提示词原文：

> Build a cinematic, photorealistic, interactive 3D recreation of Mount Rushmore in the Black Hills of South Dakota using [STACK]. Make it feel like I’m standing in front of a mountain, not looking at four heads on a backdrop. Surprise me with the scale and the detail.
>
> Open from a three-quarter view with dark ponderosa pines in the foreground, the full monument visible beyond them, and low golden sunlight raking across the granite. I want to scroll in close enough to see chisel marks and fractures, then pull back far enough to see the mountain rising out of the forest. Washington, Jefferson, Theodore Roosevelt, and Lincoln should be recognizable in that order from the front. Carve them into one continuous cliff. Build a believable back and sides so the illusion holds when I go around the mountain.
>
> Click and drag to orbit the full 360° around the monument and tilt up or down. Scroll to zoom in and out smoothly. Add a reset key that returns to the opening view so I can repeat the same move across versions. The scene should stay put when I let go. Keep the camera out of the rock and terrain. Give me a clean fullscreen or presentation view with no controls, labels, or overlays in the shot.
>
> Generate the scene through code in the assigned stack. No ImageGen, downloaded photos, textures, or 3D models, and no reuse from another run. Choose your own techniques for geometry, lighting, atmosphere, and lens effects. Prioritize recognizable faces, believable stone, and responsive controls over effects that only look good from one angle.
>
> Use up to six hours if needed. Get a working scene on screen early, then inspect it and iterate. Actually drag through a full orbit, zoom in on the faces, zoom back out, and check what happens from the rear. Fix anything that breaks the illusion or makes the controls feel rough. If the assigned stack can’t run here, explain what’s missing rather than switching stacks.
>
> Deliver the runnable interactive scene, editable source, and one clear launch instruction. No MP4, prerecorded camera path, or screen recording. Tell me what you tested and what hardware you ran it on.

## 互动高，但这轮没有拿到提示词原文

- [@danikkk_wqs](https://x.com/danikkk_wqs/status/2136977256043905199) · 2026-12-27 · 赞 520 · 转帖 59 · 回复 16 · 引用 13 · 书签 1,365 · 浏览 373,350。帖子说 12 条可复制提示词在文章里。文章接口 404，提示词正文没有取到。
- [@higgsfield_ai](https://x.com/higgsfield_ai/status/2131500862757560344) · 2026-12-11 21:26 UTC · 赞 351 · 转帖 27 · 回复 16。写的是 GPT-6.3 Astra 在 Higgsfield 上用单条提示词在 Blender 里从线框做到成片。抓到的正文没有提示词。
- [@TypingMindApp](https://x.com/TypingMindApp/status/2131704488675434542) · 2026-12-12 10:55 UTC · 赞 210 · 转帖 17 · 回复 18。GPT-6.3 Astra 与 Claude Fable 5.2 都用 Three.js 做了竹林，费用写的是 $2.12 和 $17。正文没有提示词。
