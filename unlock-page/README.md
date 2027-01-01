# Interactive Showcase & Unlock Page

**English** | [简体中文](README.zh-CN.md)

Zero-dependency static web page (`public/index.html` + `public/content.json`) deployed on Cloudflare Pages (`https://orca-unlock-page.pages.dev/`).

## Features
- **Automatic Language Detection**: Detects `navigator.language` on first load (`zh*` selects Simplified Chinese; all other locales fall back to English) and persists manual selection in `localStorage`.
- **Fullscreen Live 3D Viewer**: Click any benchmark card preview to launch the corresponding self-contained Three.js scene (`public/live/{A..H}/index.html`) inside an in-page fullscreen modal with a smooth `0% -> 100%` loading progress bar and automatic WebGL memory teardown on close.
- **Mobile Touch Controls**: Automatically shows a bottom-left virtual joystick (`W/A/S/D` bridge) and a right-side drag-to-look surface on touch devices while staying hidden on desktop mouse/keyboard.
- **Three-Step Unlock Flow**: 1.5-second blurred preview -> post link verification -> follow countdown (3 seconds) -> unlock transition.

## Sync Live Scenes & Deploy
`public/live/` is gitignored to avoid duplicating the 40+ MB of single-file HTML scenes already tracked under `../runs/`. Run the sync script before local testing or deployment:

```bash
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```
