# Interactive Showcase & Unlock Page

**English** | [简体中文](README.zh-CN.md)

Zero-dependency static web page (`public/index.html` + `public/content.json`) deployed on Cloudflare Pages (`https://orca-unlock-page.pages.dev/`).

## Features
- **Automatic Language Detection**: Detects `navigator.language` on first load (`zh*` selects Simplified Chinese; all other locales fall back to English) and persists manual selection in `localStorage`.
- **Fullscreen Live 3D Viewer**: Click any scene preview to open its single-file Three.js scene (`public/live/{A..H}/index.html`) inside an in-page fullscreen modal with a smooth `0% -> 100%` loading bar and WebGL cleanup on close.
- **Mobile Touch Controls**: Shows a bottom-left virtual joystick (`W/A/S/D` bridge) and a right-side drag-to-look area on touch devices while staying hidden on desktop mouse/keyboard.
- **Three-Step Unlock Flow**: Blurred preview -> post link check -> follow countdown -> full content reveal.

## Sync Live Scenes & Deploy
Run the sync script before local preview or deployment to copy `../runs/{A..H}/index.html` into `public/live/`:

```bash
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```
