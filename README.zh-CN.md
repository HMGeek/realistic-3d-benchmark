# GPT-6.3 Astra 写实 3D 场景实测对比

[English](README.md) | **简体中文**

本仓库整理并开源了在低配 Mac 上使用 **GPT-6.3 Astra** 结合社区开源 3D 技能与社区提示词生成写实 Three.js 单文件 3D 场景的完整横向实测（第一轮 `A–E` + 第二轮 `F–H`，共 8 组），包含原始单文件产物、实测性能数据、社区出处调研以及交互式展示解锁页源码。

- **实测设备**：MacBook Air M1 · 8GB 内存 · 无独立显卡
- **实测模型**：GPT-6.3 Astra（思考程度 `high`）
- **在线体验**：https://orca-unlock-page.pages.dev/
- **完整实测报告**：[report.zh-CN.md](report.zh-CN.md)

---

## 实测排名（A–H 八组 · 百分制）

| 排名 | 方案与出处 | 评分 (/100) | 帧率 (1% low) | 内存 (RSS) | 耗时 | Token | 加载 | 单文件体积 | 实时场景 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **#1** | **H · Threejs-Awesome-Graphics**（[scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)） | **94** | 60 (53.8) | 975 MB | 17.7 分 | 4.16M | 1003 ms | 14.58 MB | [`runs/H/index.html`](runs/H/index.html) |
| **#2** | **C · Realistic**（[Haoming9527/realistic](https://github.com/Haoming9527/realistic)） | **94** | 60 (53.5) | 1.03 GB | 25.6 分 | 10.69M | 932 ms | 11.39 MB | [`runs/C/index.html`](runs/C/index.html) |
| **#3** | **E · threejs-cinematic**（[michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)） | **93** | 60 (53.5) | 684 MB | 13.7 分 | 3.13M | 847 ms | 3.88 MB | [`runs/E/index.html`](runs/E/index.html) |
| **#4** | **A · 一句话极简提示词**（参考 [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138)） | **91** | 60 (53.5) | 521 MB | 12.7 分 | 2.46M | 1749 ms | 2.99 MB | [`runs/A/index.html`](runs/A/index.html) |
| **#5** | **F · @xQc「PBR MATERIALS」**（[@xQc 原帖](https://x.com/xqc/status/2138920129639408064)） | **91** | 60 (53.5) | 845 MB | 13.0 分 | 2.59M | 588 ms | 7.04 MB | [`runs/F/index.html`](runs/F/index.html) |
| **#6** | **G · cinematic-3d**（[ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d)） | **85** | 49.5 (28.4) | 519 MB | 14.8 分 | 4.31M | 4392 ms | 0.91 MB | [`runs/G/index.html`](runs/G/index.html) |
| **#7** | **B · @evanpunk2077 详细提示词**（[@evanpunk2077 原帖](https://x.com/evanpunk2077/status/2132675010368061453)） | **84** | 58.7 (30.0) | 479 MB | 14.2 分 | 2.08M | 2235 ms | 0.72 MB | [`runs/B/index.html`](runs/B/index.html) |
| **#8** | **D · open-3d-skills**（[Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills)） | **80** | 48.7 (28.3) | 688 MB | 11.7 分 | 1.89M | 795 ms | 0.54 MB | [`runs/D/index.html`](runs/D/index.html) |

> 说明：所有第三方技能与原帖提示词均归原作者所有，详见 [report.zh-CN.md](report.zh-CN.md) 与 [research/](research/)。百分制评分由原 40 分制（真实感 30 + 低配性能 10）按比例换算。

---

## 仓库结构

```text
realistic-3d-benchmark/
├── README.md                 # 英文主文档（默认）
├── README.zh-CN.md           # 简体中文文档
├── report.md                 # 完整实测报告（英文）
├── report.zh-CN.md           # 完整实测报告（简体中文）
├── runs/                     # A–H 八组原始单文件 3D 场景与评测数据
│   └── {A..H}/               # index.html, prompt.txt, metrics.json, meta.json
├── research/                 # 社区原帖与 GitHub 开源技能调研资料
├── web/                      # 结构化对比数据与截图（含两轮结果）
├── bench/                    # 批量实测与性能采集脚本
└── unlock-page/              # 交互展示与解锁页源码（见 unlock-page/README.zh-CN.md）
    ├── README.md             # 部署与说明（英文）
    ├── README.zh-CN.md       # 部署与说明（简体中文）
    ├── public/               # 静态 HTML、content.json、shots/、tweets/
    ├── scripts/sync-live.sh  # 从 runs/ 同步 A–H 场景到 public/live/
    └── wrangler.toml         # Cloudflare Pages 配置
```

> 原始全过程桌面录屏文件体积超过 200 MB，未直接提交进 Git 仓库以保持轻便。

---

## 快速开始

### 1. 本地直接体验 8 个 3D 场景
克隆仓库后，在浏览器中直接打开 `runs/A/index.html` 至 `runs/H/index.html` 即可离线运行（桌面端支持 WASD 移动、鼠标拖动环顾）。

### 2. 部署交互展示 / 解锁页
展示页支持按浏览器语言自动切换中英文、全屏 3D 场景进度条加载、手机触屏虚拟摇杆与右侧滑动转视角，详见 [unlock-page/README.zh-CN.md](unlock-page/README.zh-CN.md)：

```bash
cd unlock-page
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```

### 3. 复现实测脚本
批量执行与性能采集脚本位于 `bench/run_batch.py` 和 `bench/eval_group.cjs`。

---

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。所有引用的社区技能与提示词归原作者所有。
