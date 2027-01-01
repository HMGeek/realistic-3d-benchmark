# GPT-6.3 Astra 写实 3D 场景实测报告

[English](report.md) | **简体中文**

本报告记录了在低配 Apple M1 Mac 上，使用 **GPT-6.3 Astra** 结合 8 种社区提示词与开源 3D 技能生成单文件写实 Three.js 场景的横向实测数据与对比分析。

- **实测设备**：MacBook Air（`MacBookAir10,1`），Apple M1，8 GB 统一内存，集成核显（无独显），macOS 26.5.1
- **实测模型**：`gpt-6.3-astra`（思考程度 `high`）
- **目标产物**：离线单文件 Three.js HTML 场景（`index.html`）

---

## 一、评测设计与口径

### 统一目标场景
全部 8 组方案（`A–H`）均生成同一目标场景：雨后黄昏的中国南方窄巷，包含湿润青石板与积水倒影、白墙黛瓦老宅与暖黄店灯，支持第一人称 `WASD` 走动与鼠标拖动环顾，全部代码内联在单个离线 `index.html` 中。

### 参测的 8 种方案
- **A · 一句话极简提示词** — 参考 [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138) 的极简写法
- **B · 详细提示词** — 基于 [@evanpunk2077](https://x.com/evanpunk2077/status/2132675010368061453) 的光照、材质、相机与交互细节写法
- **C · Realistic** — 一句话提示词 + [Haoming9527/realistic](https://github.com/Haoming9527/realistic)（`$realistic`）
- **D · open-3d-skills** — 一句话提示词 + [Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills)（`$threejs-scene`）
- **E · threejs-cinematic** — 一句话提示词 + [michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)（`$threejs-cinematic-scenes`）
- **F · @xQc「PBR MATERIALS」** — 一句话提示词 + 末尾追加 `PBR MATERIALS`（来自 [@xQc](https://x.com/xqc/status/2138920129639408064)）
- **G · cinematic-3d** — 一句话提示词 + [ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d)（`$cinematic-3d`）
- **H · Threejs-Awesome-Graphics** — 一句话提示词 + [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)（`$threejs-skill-router` + 9 个画面核心技能：光照/GI、雨湿表面、曝光调色、大气雾效、镜头语言、程序化材质、场景构图、视觉校验）

### 性能采集方法
生成完成后，使用 Playwright 启动独立配置文件的系统 Chrome（`1440×900`，`ANGLE Metal Apple M1`）串行打开每组 `runs/{A..H}/index.html`，统一采集：
- 页面加载耗时与首帧渲染耗时
- 12 秒 `requestAnimationFrame` 采样：平均 FPS、1% low FPS、p99 帧时间、卡顿帧占比（`>33 ms`）
- JS 堆大小与 Chrome 进程树 RSS 内存
- 交互响应验证（鼠标拖动环顾 + `W` + 左方向键）与控制台/页面报错数

### 评分标准
- **真实感（30 分）**：光照阴影 6 + 材质纹理 6 + 几何尺度 5 + 氛围色彩 5 + 镜头后处理 4 + 整体照片感 4（基于统一 `1440×900` 截图评估）。
- **低配性能（10 分）**：平均帧率 4 + 帧稳/卡顿 2 + 加载速度 2 + 内存占用 2（按统一阈值自动计算）。
- **百分制总分**：由 40 分制总分（真实感 + 低配性能）按比例换算。同分时优先低配分高者，再同分按 Chrome RSS 更低者靠前。

---

## 二、实测排名总表（A–H）

| 排名 | 方案与出处 | 百分制 (/100) | 原始分 (/40) | 真实感 (/30) | 低配 (/10) | 平均 FPS / 1% low | 加载 | Chrome RSS | 耗时 | Token | 单文件体积 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#1** | **H · Threejs-Awesome-Graphics**（[仓库](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)） | **94** | 37.5 | 27.5 (91.7%) | 10 | 60.0 / 53.8 | 1003 ms | 974.5 MB | 17.71 分 | 4.16M | 14.58 MB |
| **#2** | **C · Realistic**（[仓库](https://github.com/Haoming9527/realistic)） | **94** | 37.5 | 27.5 (91.7%) | 10 | 60.0 / 53.5 | 932 ms | 1032.5 MB | 25.58 分 | 10.69M（+子代理 0.42M） | 11.39 MB |
| **#3** | **E · threejs-cinematic**（[仓库](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)） | **93** | 37.0 | 27.0 (90.0%) | 10 | 60.0 / 53.5 | 847 ms | 684.0 MB | 13.69 分 | 3.13M | 3.88 MB |
| **#4** | **A · 一句话极简提示词**（[原帖](https://x.com/hajimetwi3/status/2131660409761399138)） | **91** | 36.5 | 26.5 (88.3%) | 10 | 60.0 / 53.5 | 1749 ms | 521.4 MB | 12.74 分 | 2.46M | 2.99 MB |
| **#5** | **F · @xQc「PBR MATERIALS」**（[原帖](https://x.com/xqc/status/2138920129639408064)） | **91** | 36.5 | 26.5 (88.3%) | 10 | 60.0 / 53.5 | 588 ms | 844.9 MB | 13.04 分 | 2.59M | 7.04 MB |
| **#6** | **G · cinematic-3d**（[仓库](https://github.com/ShawnLYZ/cinematic-3d)） | **85** | 34.0 | 26.0 (86.7%) | 8 | 49.5 / 28.4 | 4392 ms | 519.3 MB | 14.80 分 | 4.31M | 0.91 MB |
| **#7** | **B · @evanpunk2077 详细提示词**（[原帖](https://x.com/evanpunk2077/status/2132675010368061453)） | **84** | 33.5 | 24.5 (81.7%) | 9 | 58.7 / 30.0 | 2235 ms | 478.8 MB | 14.23 分 | 2.08M | 0.72 MB |
| **#8** | **D · open-3d-skills**（[仓库](https://github.com/Moh4696/open-3d-skills)） | **80** | 32.0 | 23.0 (76.7%) | 9 | 48.7 / 28.3 | 795 ms | 687.6 MB | 11.66 分 | 1.89M | 0.54 MB |

> 全部 8 组均在 `ANGLE Metal Apple M1` 上正常加载，0 控制台报错、0 页面报错，移动与视角交互正常。

---

## 三、Token 与运行时明细

| 方案 | 耗时 | Input Token | Cached Input | Output Token | Reasoning Token | 合计 (in+out) | 命令数 | 子代理 | 首帧耗时 | p99 / 卡顿帧 (>33ms) | JS 堆 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| **H** | 1062.5 s | 4,127,880 | 4,018,312 | 32,902 | 3,437 | 4,160,782 | 36 | 0 | 1332 ms | 18.6 ms / 0.0% | 179.3 MB |
| **C** | 1535.1 s | 10,639,761 | 10,499,674 | 52,083 | 5,485 | 10,691,844 | 77 | 6 (+0.42M) | 1841 ms | 18.7 ms / 0.0% | 179.3 MB |
| **E** | 821.7 s | 3,099,725 | 3,004,086 | 30,865 | 2,823 | 3,130,590 | 39 | 0 | 1272 ms | 18.7 ms / 0.0% | 26.3 MB |
| **A** | 764.3 s | 2,430,314 | 2,344,056 | 28,882 | 3,201 | 2,459,196 | 35 | 0 | 2202 ms | 18.7 ms / 0.0% | 92.9 MB |
| **F** | 782.5 s | 2,557,189 | 2,477,786 | 28,360 | 2,244 | 2,585,549 | 31 | 0 | 4313 ms | 18.7 ms / 0.0% | 141.1 MB |
| **G** | 887.8 s | 4,287,145 | 4,191,899 | 25,819 | 2,363 | 4,312,964 | 38 | 0 | 4940 ms | 35.2 ms / 6.8% | 104.0 MB |
| **B** | 853.8 s | 2,042,682 | 1,960,350 | 34,501 | 2,990 | 2,077,183 | 23 | 0 | 2635 ms | 33.3 ms / 0.7% | 15.4 MB |
| **D** | 699.4 s | 1,867,443 | 1,788,128 | 26,386 | 2,469 | 1,893,829 | 17 | 0 | 1647 ms | 35.3 ms / 6.9% | 26.3 MB |

---

## 四、逐组评测特点

- **#1 · H（`Threejs-Awesome-Graphics`）**：雨面涟漪、湿石反光、圆窗与远景塔影层次完整，真实感 27.5/30 并列第一，稳定 60 FPS（1% low 53.8），加载 1.0 秒；代价是单文件最大（14.58 MB）与 974.5 MB RSS。
- **#2 · C（`Realistic`）**：石板缝高低差、积水倒影与墙面光感自然，真实感 27.5/30 并列第一，45 米可走动巷道稳定 60 FPS；生成耗时最长（25.6 分钟）、Token 消耗最高（10.69M + 6 个子代理 0.42M），内存占用 1.03 GB。
- **#3 · E（`threejs-cinematic`）**：暖金逆光、薄雾、竹影与道具纵深电影感突出，稳定 60 FPS，单文件仅 3.88 MB、内存 684 MB，在画质与运行开销之间最均衡。
- **#4 · A（一句话极简提示词）**：单句提示词即可生成构图饱满、道具丰富的巷景，稳定 60 FPS、内存仅 521 MB，但植被与表面质感略偏插画感。
- **#5 · F（`@xQc "PBR MATERIALS"`）**：末尾加一句 `PBR MATERIALS` 后木石材质与湿面反光明显更扎实，稳定 60 FPS、DOM 加载仅 588 ms；首帧纹理解码约 4.3 秒，内存 845 MB。
- **#6 · G（`cinematic-3d`）**：石板湿面反光与暖灯氛围自然，单文件 0.91 MB、内存 519 MB 很轻；但后期链导致加载 4.39 秒、帧率降至 49.5 FPS（6.8% 卡顿帧）。
- **#7 · B（`@evanpunk2077` 详细提示词）**：黄金时刻逆光、远处车灯倒影与街头道具丰富，单文件 0.72 MB、内存 479 MB 全场最低；色彩略偏高饱和 HDR，1% low 掉到 30 FPS。
- **#8 · D（`open-3d-skills`）**：生成最快（11.7 分钟）、Token 最省（1.89M）、文件最小（0.54 MB），蓝调氛围与远景轮廓有特点；整体偏暗，帧率 48.7 FPS（6.9% 卡顿帧）。

---

## 五、低配 8GB 核显实操建议

1. **先守住 60 FPS，再叠后期**：`H`、`C`、`E`、`A`、`F` 五组在 Apple M1 上稳跑 60 FPS；较重的暗部后期管线（`D`、`G`）会让核显跌破 50 FPS 并出现约 7% 卡顿帧。
2. **真实感的关键是粗糙度反差与光影，而非堆多边形**：湿滑积水高光与哑光风化墙面的材质对比、石板起伏与克制的冷暖色温分离，比单纯堆砌几何体更接近实拍。
3. **日常均衡选择**：`E`（3.88 MB / 684 MB RSS / 60 FPS）、`A`（2.99 MB / 521 MB RSS / 60 FPS）与 `F`（7.04 MB / 60 FPS）在 8GB 机器上流畅度与观感兼顾。
4. **追求上限的代价**：`H` 与 `C` 可达到最高真实感（94/100），但需接受 11–15 MB 单文件体积、约 1 GB 浏览器内存以及 18–26 分钟生成时间。

---

## 六、复现与使用方式

- **离线试玩**：直接用桌面浏览器打开 `runs/{A..H}/index.html`（`WASD` 移动，鼠标拖动环顾）。
- **查看完整提示词与原始指标**：每组完整提示词保存在 `runs/{A..H}/prompt.txt`，实测指标保存在 `runs/{A..H}/metrics.json`。
- **重新运行与采集**：使用 `bench/run_batch.py` 批量生成，使用 `bench/eval_group.cjs` 通过 Playwright 采集 Chrome WebGL 帧率、加载耗时与 RSS 内存。
- **社区来源归档**：原帖链接与参考提示词保存在 `research/` 目录。
