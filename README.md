# Realistic 3D Benchmark — GPT-6.3 Astra

**English** | [简体中文](README.zh-CN.md)

Open-source benchmark comparing **8 community prompts & open-source 3D skills** powered by **GPT-6.3 Astra** on an entry-level Mac, complete with single-file Three.js scenes, runtime metrics, community research archives, and an interactive web showcase.

- **Device**: MacBook Air M1 · 8GB RAM · No dGPU (Apple M1 integrated GPU)
- **Model**: GPT-6.3 Astra (Reasoning effort: `high`)
- **Live Interactive Showcase**: https://orca-unlock-page.pages.dev/
- **Full Benchmark Report**: [report.md](report.md)

---

## Benchmark Leaderboard (100-Point Scale)

All 8 runs (Round 1 `A–E` + Round 2 `F–H`) generated a self-contained single-file Three.js HTML scene of the same twilight rainy alley, then ran sequentially in Chrome on Apple M1 (1440×900) for FPS, load latency, and RSS memory measurements.

| Rank | Approach & Source | Score (/100) | FPS (1% low) | RAM (RSS) | Time | Tokens | Load | File Size | Live HTML |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **#1** | **H · Threejs-Awesome-Graphics** ([scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)) | **94** | 60 (53.8) | 975 MB | 17.7 min | 4.16M | 1003 ms | 14.58 MB | [`runs/H/index.html`](runs/H/index.html) |
| **#2** | **C · Realistic** ([Haoming9527/realistic](https://github.com/Haoming9527/realistic)) | **94** | 60 (53.5) | 1.03 GB | 25.6 min | 10.69M | 932 ms | 11.39 MB | [`runs/C/index.html`](runs/C/index.html) |
| **#3** | **E · threejs-cinematic** ([michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)) | **93** | 60 (53.5) | 684 MB | 13.7 min | 3.13M | 847 ms | 3.88 MB | [`runs/E/index.html`](runs/E/index.html) |
| **#4** | **A · One-liner Prompt** (inspired by [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138)) | **91** | 60 (53.5) | 521 MB | 12.7 min | 2.46M | 1749 ms | 2.99 MB | [`runs/A/index.html`](runs/A/index.html) |
| **#5** | **F · @xQc "PBR MATERIALS"** ([@xQc post](https://x.com/xqc/status/2138920129639408064)) | **91** | 60 (53.5) | 845 MB | 13.0 min | 2.59M | 588 ms | 7.04 MB | [`runs/F/index.html`](runs/F/index.html) |
| **#6** | **G · cinematic-3d** ([ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d)) | **85** | 49.5 (28.4) | 519 MB | 14.8 min | 4.31M | 4392 ms | 0.91 MB | [`runs/G/index.html`](runs/G/index.html) |
| **#7** | **B · @evanpunk2077 Detailed Prompt** ([@evanpunk2077 post](https://x.com/evanpunk2077/status/2132675010368061453)) | **84** | 58.7 (30.0) | 479 MB | 14.2 min | 2.08M | 2235 ms | 0.72 MB | [`runs/B/index.html`](runs/B/index.html) |
| **#8** | **D · open-3d-skills** ([Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills)) | **80** | 48.7 (28.3) | 688 MB | 11.7 min | 1.89M | 795 ms | 0.54 MB | [`runs/D/index.html`](runs/D/index.html) |

> **Credits & Scoring**: All third-party skills and community prompts belong to their respective authors (see links above and [report.md](report.md)). The 100-point score is scaled from the 40-point rubric (`Realism /30 + Low-Spec Performance /10`).

---

## Repository Structure

```text
realistic-3d-benchmark/
├── README.md                 # English documentation (default)
├── README.zh-CN.md           # Simplified Chinese documentation
├── report.md                 # Full benchmark report (English)
├── report.zh-CN.md           # Full benchmark report (Simplified Chinese)
├── runs/                     # Raw single-file 3D outputs & metrics for runs A–H
│   └── {A..H}/               # index.html, prompt.txt, metrics.json, meta.json
├── research/                 # Raw community X posts & GitHub skill research
├── web/                      # Structured benchmark data & reference screenshots
├── bench/                    # Batch runner, dashboard & Playwright evaluation scripts
└── unlock-page/              # Interactive web showcase (see unlock-page/README.md)
    ├── README.md             # Deployment & customization guide (English)
    ├── README.zh-CN.md       # Deployment & customization guide (Simplified Chinese)
    ├── public/               # Static HTML, content.json, shots/, tweets/
    ├── scripts/sync-live.sh  # Copies runs/{A..H}/index.html -> public/live/{A..H}/
    └── wrangler.toml         # Cloudflare Pages configuration
```

> Full-session screen recordings (>200 MB) are excluded from Git to keep cloning fast and lightweight.

---

## Quick Start

### 1. Try the 8 Interactive 3D Scenes Offline
Clone the repository and open any `runs/{A..H}/index.html` directly in a desktop browser (`WASD` to move, drag to look).

### 2. Deploy the Interactive Web Showcase
The showcase supports automatic browser language detection (`zh` / `en`), fullscreen 3D preview with a smooth loading progress bar, and a mobile touch virtual joystick + right-side look pad. See [unlock-page/README.md](unlock-page/README.md) for details:

```bash
cd unlock-page
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```

### 3. Reproduce the Benchmark
See `bench/run_batch.py` (orchestrates parallel `gpt-6.3-astra` runs) and `bench/eval_group.cjs` (collects Chrome WebGL FPS, load time, and RSS memory via Playwright).

---

## License

MIT — see [LICENSE](LICENSE). All referenced community skills and prompts remain the work of their respective authors.
