# 交互展示与解锁页

[English](README.md) | **简体中文**

零依赖静态展示与解锁页（`public/index.html` + `public/content.json`），托管在 Cloudflare Pages（`https://orca-unlock-page.pages.dev/`）。

## 核心特性
- **自动语言切换**：首次打开根据浏览器 `navigator.language` 自动选择（中文环境显示简体中文，其余语言回退英文），手动切换后持久化记住。
- **页内全屏 3D 试玩**：点击任意榜单截图即可全屏加载对应的单文件 Three.js 场景（`public/live/{A..H}/index.html`），带平滑 `0% -> 100%` 加载进度条，关闭即释放 WebGL 内存。
- **移动端虚拟摇杆**：触屏设备自动显示左下角虚拟摇杆（桥接 `W/A/S/D`）与右侧滑动转视角，桌面端自动隐藏并保留原生键鼠控制。
- **三步解锁流程**：模糊预览 → 帖子链接校验 → 关注倒计时 → 展示完整内容。

## 同步场景与部署
本地预览或部署前先运行同步脚本，将 `../runs/{A..H}/index.html` 复制到 `public/live/`：

```bash
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```
