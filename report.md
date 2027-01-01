# Realistic 3D Benchmark Report — GPT-6.3 Astra

**English** | [简体中文](report.zh-CN.md)

- **Date**: 2027-01-01
- **Status**: Both rounds completed (`A–E` in Round 1, `F–H` in Round 2). All 8 runs finished cleanly (`exit 0`), loaded with zero console/page errors, and passed interactive WebGL verification on Apple M1.
- **Test Machine**: MacBook Air (`MacBookAir10,1`), Apple M1, 8 GB unified memory, 8-core CPU (4P + 4E), integrated Apple M1 GPU (no dGPU), macOS 26.5.1.
- **Model & Parameters**: `gpt-6.3-astra`, reasoning effort `high`, isolated per-run workspaces, no hard timeout.

---

## 1. Benchmark Design & Evaluation Protocol

### Unified Target Scene
All 8 runs targeted the exact same benchmark scene: a **self-contained single-file offline Three.js HTML scene** depicting a twilight rainy narrow alley in southern China with wet bluestone paving, puddle reflections, whitewashed brick walls with dark tiles, warm shopfront lanterns, and first-person `WASD` + drag-to-look navigation.

### Runs Tested
- **Round 1 (`A–E`)** — launched simultaneously on 2027-01-01 19:21:25 (CST):
  - **A**: One-liner prompt (inspired by [@hajimetwi3](https://x.com/hajimetwi3/status/2131660409761399138))
  - **B**: Detailed scene/lighting/camera prompt (adapted from [@evanpunk2077](https://x.com/evanpunk2077/status/2132675010368061453))
  - **C**: One-liner prompt + [Haoming9527/realistic](https://github.com/Haoming9527/realistic) (`$realistic`)
  - **D**: One-liner prompt + [Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills) (`$threejs-scene`)
  - **E**: One-liner prompt + [michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents) (`$threejs-cinematic-scenes`)
- **Round 2 (`F–H`)** — launched simultaneously on 2027-01-01 21:01:39 (CST):
  - **F**: One-liner prompt + `PBR MATERIALS` (from [@xQc](https://x.com/xqc/status/2138920129639408064))
  - **G**: One-liner prompt + [ShawnLYZ/cinematic-3d](https://github.com/ShawnLYZ/cinematic-3d) (`$cinematic-3d`)
  - **H**: One-liner prompt + [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) (`$threejs-skill-router` with 9 graphics skills installed)

### Runtime Measurement
After generation finished, each `runs/{A..H}/index.html` was evaluated sequentially in Chrome via Playwright (`launchPersistentContext`, isolated temporary profile, `1440×900`, `ANGLE Metal Apple M1`) to measure:
- Page load time and first rendered frame latency
- 12-second `requestAnimationFrame` sampling: average FPS, 1% low FPS, p99 frame time, and jank ratio (`>33 ms` frames)
- JavaScript heap usage and Chrome process-tree RSS memory
- Interactive control response (drag look + `W` + left arrow), console/page error count, and screenshots

### Scoring Rubric
- **Realism (30 pts)**: Lighting & shadows (6) + Material & texture response (6) + Geometry & scale (5) + Atmosphere & color (5) + Camera & post-processing (4) + Overall photographic impression (4). Evaluated from unified `1440×900` captures.
- **Low-Spec Performance (10 pts)**: Average FPS (4) + Frame pacing/jank (2) + Load latency (2) + Memory footprint (2), computed deterministically from measured thresholds.
- **100-Point Score**: Scaled proportionally from the 40-point total (`Realism + Low-Spec`). Tie-breakers: higher low-spec score first, then lower Chrome RSS.

---

## 2. Combined Leaderboard (A–H)

| Rank | Round | Setup & Source | Score (/100) | Raw (/40) | Realism (/30) | Low-Spec (/10) | Avg FPS / 1% low | Load | Chrome RSS | Time | Tokens | File Size |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#1** | R2 | **H · Threejs-Awesome-Graphics** ([repo](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)) | **94** | 37.5 | 27.5 (91.7%) | 10 | 60.0 / 53.8 | 1003 ms | 974.5 MB | 17.71 min | 4.16M | 14.58 MB |
| **#2** | R1 | **C · Realistic** ([repo](https://github.com/Haoming9527/realistic)) | **94** | 37.5 | 27.5 (91.7%) | 10 | 60.0 / 53.5 | 932 ms | 1032.5 MB | 25.58 min | 10.69M (+0.42M sub) | 11.39 MB |
| **#3** | R1 | **E · threejs-cinematic** ([repo](https://github.com/michaelheina/threejs-cinematic-skill-for-agents)) | **93** | 37.0 | 27.0 (90.0%) | 10 | 60.0 / 53.5 | 847 ms | 684.0 MB | 13.69 min | 3.13M | 3.88 MB |
| **#4** | R1 | **A · One-liner Prompt** ([post](https://x.com/hajimetwi3/status/2131660409761399138)) | **91** | 36.5 | 26.5 (88.3%) | 10 | 60.0 / 53.5 | 1749 ms | 521.4 MB | 12.74 min | 2.46M | 2.99 MB |
| **#5** | R2 | **F · @xQc "PBR MATERIALS"** ([post](https://x.com/xqc/status/2138920129639408064)) | **91** | 36.5 | 26.5 (88.3%) | 10 | 60.0 / 53.5 | 588 ms | 844.9 MB | 13.04 min | 2.59M | 7.04 MB |
| **#6** | R2 | **G · cinematic-3d** ([repo](https://github.com/ShawnLYZ/cinematic-3d)) | **85** | 34.0 | 26.0 (86.7%) | 8 | 49.5 / 28.4 | 4392 ms | 519.3 MB | 14.80 min | 4.31M | 0.91 MB |
| **#7** | R1 | **B · @evanpunk2077 Detailed Prompt** ([post](https://x.com/evanpunk2077/status/2132675010368061453)) | **84** | 33.5 | 24.5 (81.7%) | 9 | 58.7 / 30.0 | 2235 ms | 478.8 MB | 14.23 min | 2.08M | 0.72 MB |
| **#8** | R1 | **D · open-3d-skills** ([repo](https://github.com/Moh4696/open-3d-skills)) | **80** | 32.0 | 23.0 (76.7%) | 9 | 48.7 / 28.3 | 795 ms | 687.6 MB | 11.66 min | 1.89M | 0.54 MB |

> All 8 scenes rendered on `ANGLE Metal Apple M1` with `0` console errors, `0` page errors, and verified interactive movement/look controls.

---

## 3. Token & Runtime Breakdown

| Run | Wall Time | Input Tokens | Cached Input | Output Tokens | Reasoning Tokens | Total (in+out) | Commands | Subagents | First Frame | p99 / Jank (>33ms) | JS Heap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| **A** | 764.3 s | 2,430,314 | 2,344,056 | 28,882 | 3,201 | 2,459,196 | 35 | 0 | 2202 ms | 18.7 ms / 0.0% | 92.9 MB |
| **B** | 853.8 s | 2,042,682 | 1,960,350 | 34,501 | 2,990 | 2,077,183 | 23 | 0 | 2635 ms | 33.3 ms / 0.7% | 15.4 MB |
| **C** | 1535.1 s | 10,639,761 | 10,499,674 | 52,083 | 5,485 | 10,691,844 | 77 | 6 (+0.42M) | 1841 ms | 18.7 ms / 0.0% | 179.3 MB |
| **D** | 699.4 s | 1,867,443 | 1,788,128 | 26,386 | 2,469 | 1,893,829 | 17 | 0 | 1647 ms | 35.3 ms / 6.9% | 26.3 MB |
| **E** | 821.7 s | 3,099,725 | 3,004,086 | 30,865 | 2,823 | 3,130,590 | 39 | 0 | 1272 ms | 18.7 ms / 0.0% | 26.3 MB |
| **F** | 782.5 s | 2,557,189 | 2,477,786 | 28,360 | 2,244 | 2,585,549 | 31 | 0 | 4313 ms | 18.7 ms / 0.0% | 141.1 MB |
| **G** | 887.8 s | 4,287,145 | 4,191,899 | 25,819 | 2,363 | 4,312,964 | 38 | 0 | 4940 ms | 35.2 ms / 6.8% | 104.0 MB |
| **H** | 1062.5 s | 4,127,880 | 4,018,312 | 32,902 | 3,437 | 4,160,782 | 36 | 0 | 1332 ms | 18.6 ms / 0.0% | 179.3 MB |

---

## 4. Per-Run Observations

- **#1 · H (`Threejs-Awesome-Graphics`)** — Tied for the highest realism (27.5/30) with rain ripples, wet stone specular contrast, arched windows, distant pagoda silhouette, and vines, all holding a locked 60 FPS (1% low 53.8) with 1.0 s load time. Trade-offs: largest output file (14.58 MB) and 974.5 MB RSS.
- **#2 · C (`Realistic`)** — Tied for top realism (27.5/30) thanks to natural stone-joint relief, grounded puddle reflections, and subtle wall light falloff across a 45-meter walkable alley at 60 FPS. Trade-offs: longest generation time (25.6 min), highest token budget (10.69M + 0.42M across 6 review subagents), and highest memory usage (1.03 GB RSS).
- **#3 · E (`threejs-cinematic`)** — Most cinematic lighting and framing (warm golden backlight, mist, bamboo shadows, bicycle and potted-plant depth) at a crisp 60 FPS, 3.88 MB HTML, and 684 MB RSS. Best balance of visual polish and efficiency.
- **#4 · A (`One-liner Prompt`)** — Surprisingly rich scene density (lanterns, plants, bicycle, storefronts) at a locked 60 FPS and low 521 MB RSS from a single sentence, though foliage and surfaces lean slightly illustrative.
- **#5 · F (`@xQc "PBR MATERIALS"`)** — Adding the single phrase `PBR MATERIALS` substantially upgraded wood, stone, and wet-surface response while keeping 60 FPS and fast 588 ms DOM load. First-frame texture decode takes 4.3 s and RSS reaches 845 MB.
- **#6 · G (`cinematic-3d`)** — Natural stone reflections and warm lantern bounce in a tiny 0.91 MB file with 519 MB RSS, but heavy post-processing drags load time to 4.39 s and drops frame rate to 49.5 FPS (6.8% jank).
- **#7 · B (`@evanpunk2077 Detailed Prompt`)** — Dramatic golden-hour backlighting, distant headlights, and rich street props in a compact 0.72 MB file with the lowest RSS (479 MB), though color grading leans toward high-saturation HDR and 1% low dips to 30 FPS.
- **#8 · D (`open-3d-skills`)** — Fastest generation (11.7 min), lowest token usage (1.89M), and smallest output (0.54 MB) with strong twilight blue mood and pagoda skyline, but dark framing and 48.7 FPS (6.9% jank) limit low-spec smoothness.

---

## 5. Practical Takeaways for 8 GB Integrated-GPU Machines

1. **Protect 60 FPS before piling on post-processing**: Five runs (`H`, `C`, `E`, `A`, `F`) maintained locked 60 FPS on Apple M1; heavy dark-scene post-processing (`D`, `G`) dropped below 50 FPS with ~7% jank frames.
2. **Material roughness contrast beats raw polygon count**: Wet-vs-matte specular contrast, stone height variation, and restrained warm/cool light separation drove realism far more than dense geometry.
3. **Sweet spot for everyday hardware**: `E` (`threejs-cinematic`, 3.88 MB / 684 MB RSS / 60 FPS), `A` (2.99 MB / 521 MB RSS / 60 FPS), and `F` (`PBR MATERIALS`, 7.04 MB / 60 FPS) offer high visual quality without pushing 8 GB memory limits.
4. **Top-tier realism trade-off**: `H` and `C` deliver the most photographic scenes (94/100), at the cost of 11–15 MB single-file sizes, ~1 GB Chrome RSS, and 18–26 minutes of generation.

---

## 6. Methodology Notes & Disclaimers

- **Visual rubric**: Realism scores (/30) are human rubric ratings on uniform `1440×900` screenshots; FPS, load latency, memory, file size, generation time, and token counts are direct measurements.
- **Single-variable control for F**: Only `PBR MATERIALS` from `@xQc`'s original post was appended (without reply-thread add-ons such as Parallax Occlusion Mapping).
- **Skill subset for H**: 9 visual-focused skills out of the 31 in `Threejs-Awesome-Graphics-Agent-Skills` were installed (`threejs-skill-router`, `threejs-lighting-and-gi`, `threejs-precipitation-surfaces`, `threejs-exposure-color-grading`, `threejs-atmosphere-aerial-perspective`, `threejs-camera-direction`, `threejs-procedural-materials`, `threejs-scene-composition`, `threejs-visual-validation`).
- **Round 1 timing note**: `D` and `E` end timestamps were corrected to their `codex-final.txt` modification times (`699.4 s` and `821.7 s`) because the batch runner waited on `C` sequentially.
- **Full research logs**: Raw community X post scrapes, verbatim Japanese/Chinese/English prompts, and candidate GitHub skill surveys are archived in `research/` and in the full Chinese log at [report.zh-CN.md](report.zh-CN.md).
