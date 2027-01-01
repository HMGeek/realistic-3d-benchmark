# GPT-6.3 Astra 写实 3D 场景实测对比 | Realistic 3D Benchmark

[中文](#中文说明) · [English](#english)

---

<a id="中文说明"></a>
## 中文说明

本仓库整理并开源了在低配笔记本上使用 **GPT-6.3 Astra** 结合社区开源 3D 技能与爆火提示词生成写实 Three.js 单文件 3D 场景的完整横向实测数据（第一轮 A–E + 第二轮 F–H，共 8 组）、原始产物与交互式展示页。

- **实测设备**：MacBook Air M1 · 8GB 内存 · 无独立显卡
- **实测模型**：GPT-6.3 Astra（思考程度 `high`）
- **在线体验**：https://orca-unlock-page.pages.dev/

### 实测排名（A–H 八组 · 百分制）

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

> 说明：所有技能与提示词均归原作者所有，详见 [report.md](report.md) 与 [research/](research/)。百分制评分由原 40 分制（真实感 30 + 低配性能 10）按比例四舍五入换算。

### 仓库结构

```text
realistic-3d-benchmark/
├── README.md                 # 中英双语说明
├── report.md                 # 完整实测报告与调研记录
├── runs/                     # A–H 八组原始单文件 3D 场景与评测数据
│   └── {A..H}/               # index.html, prompt.txt, metrics.json, meta.json
├── research/                 # 社区原帖与 GitHub 开源技能调研资料
├── web/                      # 结构化对比数据与截图（含两轮结果）
├── bench/                    # 批量实测与性能采集脚本
└── unlock-page/              # 展示与解锁页源码（含进度条加载 + 手机虚拟摇杆）
    ├── public/
    ├── scripts/sync-live.sh  # 从 runs/ 同步 A–H 场景到 public/live/
    └── wrangler.toml
```

> 原始全过程桌面录屏文件体积超过 200 MB，未直接提交进 Git 仓库（如有需要可作为 GitHub Release 附件上传）。

### 本地体验与复现

1. **直接体验 8 个 3D 场景**：浏览器直接打开 `runs/A/index.html` 至 `runs/H/index.html` 即可离线运行（桌面端 WASD + 鼠标拖动环顾）。
2. **复现实测脚本**：参见 `bench/run_batch.py` 与 `bench/eval_group.cjs`。
3. **部署展示/解锁页到 Cloudflare Pages**：

```bash
cd unlock-page
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```

---

<a id="english"></a>
## English

This repository open-sources the 8-run benchmark (Round 1 A–E + Round 2 F–H), raw Three.js single-file outputs, community research, and interactive showcase page comparing open-source 3D skills and community prompts powered by **GPT-6.3 Astra** on an entry-level Mac.

- **Device**: MacBook Air M1 · 8GB RAM · No dGPU
- **Model**: GPT-6.3 Astra (Reasoning effort: `high`)
- **Live Page**: https://orca-unlock-page.pages.dev/

### Benchmark Results (A–H · 100-Point Scale)

| Rank | Setup & Source | Score (/100) | FPS (1% low) | RAM (RSS) | Time | Tokens | Load | File Size | Live HTML |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **#1** | **H · Threejs-Awesome-Graphics** ([scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)) | **94** | 60 (53.8) | 975 MB | 17.7 min | 4.16M | 1003 ms | 14.58 MB | [`runs/H/index.html`](runs/H/index.html) |
| **#2** | **C · Realistic** ([Haoming9527/realistic](https://github.com/Haoming9527/realistic)) | **94** | 60 (53.5) | 1.03 GB | 25.6 min | 10.69M | 932 ms | 11.39 MB | [`runs/C/index.html`](runs/C/index.html) |
| **#3** | **E · threejs-cinematic** ([michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)) | **93** | 60 (53.5) | 684 MB | 13.7 min | 3.13M | 847 ms | 3.88 MB | [`runs/E/index.html`](runs/E/index.html) |
| **#4** | **A · One-liner Prompt** (inspired by [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138)) | **91** | 60 (53.5) | 521 MB | 12.7 min | 2.46M | 1749 ms | 2.99 MB | [`runs/A/index.html`](runs/A/index.html) |
| **#5** | **F · @xQc "PBR MATERIALS"** ([@xQc post](https://x.com/xqc/status/2138920129639408064)) | **91** | 60 (53.5) | 845 MB | 13.0 min | 2.59M | 588 ms | 7.04 MB | [`runs/F/index.html`](runs/F/index.html) |
| **#6** | **G · cinematic-3d** ([ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d)) | **85** | 49.5 (28.4) | 519 MB | 14.8 min | 4.31M | 4392 ms | 0.91 MB | [`runs/G/index.html`](runs/G/index.html) |
| **#7** | **B · @evanpunk2077 Detailed Prompt** ([@evanpunk2077 post](https://x.com/evanpunk2077/status/2132675010368061453)) | **84** | 58.7 (30.0) | 479 MB | 14.2 min | 2.08M | 2235 ms | 0.72 MB | [`runs/B/index.html`](runs/B/index.html) |
| **#8** | **D · open-3d-skills** ([Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills)) | **80** | 48.7 (28.3) | 688 MB | 11.7 min | 1.89M | 795 ms | 0.54 MB | [`runs/D/index.html`](runs/D/index.html) |

### Deploy Showcase Page

```bash
cd unlock-page
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```

## License

MIT — see [LICENSE](LICENSE). Third-party skills and community prompts remain credited to their respective authors.
