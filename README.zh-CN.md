# GPT-6.3 Astra 写实 3D 场景实测对比

[English](README.md) | **简体中文**

本仓库开源了在低配 Mac 上使用 **GPT-6.3 Astra** 结合 8 种社区提示词与开源 3D 技能生成单文件写实 Three.js 场景的横向实测结果，包含原始可交互 3D 产物、性能数据与交互式展示页源码。

- **实测设备**：MacBook Air M1 · 8GB 内存 · 无独立显卡
- **实测模型**：GPT-6.3 Astra（思考程度 `high`）
- **在线体验**：https://orca-unlock-page.pages.dev/
- **完整实测报告**：[report.zh-CN.md](report.zh-CN.md)

---

## 实测排名（A–H · 百分制）

全部 8 组方案（`A–H`）均针对同一「雨后黄昏中国南方窄巷」场景生成离线单文件 Three.js HTML，并在 Apple M1 核显 Chrome（`1440×900`）下串行采集帧率、加载耗时与内存占用。

| 排名 | 方案与出处 | 评分 (/100) | 帧率 (1% low) | 内存 (RSS) | 耗时 | Token | 加载 | 单文件体积 | 实时场景 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **#1** | **C · Realistic**（[Haoming9527/realistic](https://github.com/Haoming9527/realistic)） | **85** | 60 (53.5) | 1.03 GB | 25.6 分 | 10.69M | 932 ms | 11.39 MB | [`runs/C/index.html`](runs/C/index.html) |
| **#2** | **E · threejs-cinematic**（[michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)） | **83** | 60 (53.5) | 684 MB | 13.7 分 | 3.13M | 847 ms | 3.88 MB | [`runs/E/index.html`](runs/E/index.html) |
| **#3** | **A · 一句话极简提示词**（参考 [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138)） | **78** | 60 (53.5) | 521 MB | 12.7 分 | 2.46M | 1749 ms | 2.99 MB | [`runs/A/index.html`](runs/A/index.html) |
| **#4** | **F · @xQc「PBR MATERIALS」**（[@xQc 原帖](https://x.com/xqc/status/2138920129639408064)） | **76** | 60 (53.5) | 845 MB | 13.0 分 | 2.59M | 588 ms | 7.04 MB | [`runs/F/index.html`](runs/F/index.html) |
| **#5** | **H · Threejs-Awesome-Graphics**（[scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)） | **72** | 60 (53.8) | 975 MB | 17.7 分 | 4.16M | 1003 ms | 14.58 MB | [`runs/H/index.html`](runs/H/index.html) |
| **#6** | **G · cinematic-3d**（[ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d)） | **70** | 49.5 (28.4) | 519 MB | 14.8 分 | 4.31M | 4392 ms | 0.91 MB | [`runs/G/index.html`](runs/G/index.html) |
| **#7** | **D · open-3d-skills**（[Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills)） | **64** | 48.7 (28.3) | 688 MB | 11.7 分 | 1.89M | 795 ms | 0.54 MB | [`runs/D/index.html`](runs/D/index.html) |
| **#8** | **B · @evanpunk2077 详细提示词**（[@evanpunk2077 原帖](https://x.com/evanpunk2077/status/2132675010368061453)） | **59** | 58.7 (30.0) | 479 MB | 14.2 分 | 2.08M | 2235 ms | 0.72 MB | [`runs/B/index.html`](runs/B/index.html) |

> 说明：所有第三方技能与社区提示词均归原作者所有。百分制评分为整体真实感得分（0–100，基于统一 `1440×900` 截图评估），同分时参考帧率更高者靠前。完整细节见 [report.zh-CN.md](report.zh-CN.md)。

---

## 仓库结构

```text
realistic-3d-benchmark/
├── README.md                 # 英文说明
├── README.zh-CN.md           # 简体中文说明
├── report.md                 # 完整实测报告（英文）
├── report.zh-CN.md           # 完整实测报告（简体中文）
├── runs/                     # A–H 八组单文件 3D 场景与评测数据
│   └── {A..H}/               # index.html, prompt.txt, metrics.json, meta.json
├── research/                 # 社区原帖与开源技能来源归档
├── web/                      # 结构化数据与场景截图
├── bench/                    # 批量实测与性能采集脚本
└── unlock-page/              # 交互展示页源码（见 unlock-page/README.zh-CN.md）
    ├── README.md
    ├── README.zh-CN.md
    ├── public/               # 静态 HTML、content.json、shots/、tweets/
    ├── scripts/sync-live.sh  # 同步 runs/{A..H}/index.html 到 public/live/
    └── wrangler.toml         # Cloudflare Pages 配置
```

---

## 快速开始

### 1. 本地运行 8 个 3D 场景
克隆仓库后，用桌面浏览器直接打开 `runs/A/index.html` 至 `runs/H/index.html` 即可离线漫游（`WASD` 移动，鼠标拖动环顾）。

### 2. 部署交互展示页
详见 [unlock-page/README.zh-CN.md](unlock-page/README.zh-CN.md)：

```bash
cd unlock-page
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```

### 3. 复现实测
- 批量生成脚本：`bench/run_batch.py`
- 性能采集脚本（Playwright Chrome WebGL 帧率、加载与 RSS 内存）：`bench/eval_group.cjs`

---

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。所有引用的社区技能与提示词均归原作者所有。
