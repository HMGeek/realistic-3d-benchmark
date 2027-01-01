# 交互展示与解锁页

[English](README.md) | **简体中文**

零依赖静态展示与解锁页（`public/index.html` + `public/content.json`），托管在 Cloudflare Pages（`https://orca-unlock-page.pages.dev/`）。

## 核心特性
- **自动语言切换**：首次打开根据访客浏览器 `navigator.language` 自动选择（中文环境显示简体中文，其余语言统一回退英文），手动切换后持久化记住。
- **页内全屏 3D 试玩**：点击任意榜单截图即可全屏加载对应的单文件 Three.js 场景（`public/live/{A..H}/index.html`），带平滑 `0% -> 100%` 加载进度条，关闭即释放 WebGL 内存。
- **移动端虚拟摇杆**：触屏设备自动显示左下角虚拟摇杆（桥接 `W/A/S/D`）与右侧滑动转视角，桌面端自动隐藏并保留原生键鼠控制。
- **三步解锁流程**：进入模糊预览 1.5 秒 → 弹窗校验帖子链接 → 关注 3 秒倒计时 → 解锁展示完整内容。

## 同步场景与部署
为避免在 Git 仓库中重复存放 `../runs/` 下的 8 个单文件 3D 场景，`public/live/` 已加入 `.gitignore`。本地预览或部署前先运行同步脚本：

```bash
bash scripts/sync-live.sh
npx wrangler@latest pages deploy --project-name orca-unlock-page --branch main
```
