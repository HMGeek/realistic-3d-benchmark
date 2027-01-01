// Evaluate one run dir: load, FPS, memory, interaction, screenshots, video.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { execSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..');
const group = process.argv[2];
const runDir = path.join(ROOT, 'runs', group);
const outDir = path.join(runDir, 'shots');
fs.mkdirSync(outDir, { recursive: true });
const indexHtml = process.argv[3] ? path.resolve(process.argv[3]) : path.join(runDir, 'index.html');
const metricsOut = process.argv[4] ? path.resolve(process.argv[4]) : path.join(runDir, 'metrics.json');
const metrics = { group, file_exists: fs.existsSync(indexHtml) };
if (!metrics.file_exists) {
  fs.writeFileSync(metricsOut, JSON.stringify(metrics, null, 2));
  console.log('NO_INDEX', group); process.exit(0);
}
metrics.bytes = fs.statSync(indexHtml).size;
metrics.lines = fs.readFileSync(indexHtml, 'utf8').split('\n').length;
const profileDir = `/tmp/bench-eval-${group}-${Date.now()}`;
function chromeRss() {
  try {
    const out = execSync(`ps -axo rss,command | grep '${profileDir}' | grep -v grep`, { encoding: 'utf8' });
    return out.split('\n').filter(Boolean).reduce((a, l) => a + parseInt(l.trim().split(/\s+/)[0], 10), 0) * 1024;
  } catch (e) { return 0; }
}
(async () => {
  const ctx = await chromium.launchPersistentContext(profileDir, {
    channel: 'chrome', headless: false, viewport: { width: 1440, height: 900 },
    args: ['--window-position=0,0', '--window-size=1440,900',
           '--no-first-run', '--no-default-browser-check', '--disable-session-crashed-bubble',
           '--disable-features=Translate', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required']
  });
  const page = ctx.pages()[0] || await ctx.newPage();
  const errors = [], consoleErrors = [];
  page.on('pageerror', e => errors.push(String(e).slice(0, 300)));
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text().slice(0, 300)); });
  await page.addInitScript(() => {
    window.__frames = []; window.__fpsRun = false;
    const raf = window.requestAnimationFrame.bind(window);
    window.requestAnimationFrame = (cb) => raf((t) => { if (window.__fpsRun) window.__frames.push(t); cb(t); });
  });
  const url = pathToFileURL(indexHtml).href;
  const t0 = Date.now();
  let loaded = false, loadError = null;
  try {
    await page.goto(url, { waitUntil: 'load', timeout: 30000 });
    loaded = true;
  } catch (e) { loadError = String(e).slice(0, 300); }
  const loadMs = Date.now() - t0;
  // wait for first non-blank frame (screenshot size heuristic) up to 10s
  let firstFrameMs = null, shot1 = null, peakRss = 0, peakHeap = 0;
  const tLoad = Date.now();
  for (let i = 0; i < 40; i++) {
    const buf = await page.screenshot({ type: 'png' }).catch(() => null);
    if (buf && buf.length > 25000) { firstFrameMs = Date.now() - t0; shot1 = buf; break; }
    await page.waitForTimeout(250);
  }
  if (!shot1) shot1 = await page.screenshot({ type: 'png' }).catch(() => Buffer.alloc(0));
  fs.writeFileSync(path.join(outDir, 'shot-1.png'), shot1);
  // warmup 3s while sampling memory
  for (let i = 0; i < 6; i++) {
    await page.waitForTimeout(500);
    peakRss = Math.max(peakRss, chromeRss());
    const h = await page.evaluate(() => (performance.memory ? performance.memory.usedJSHeapSize : 0)).catch(() => 0);
    peakHeap = Math.max(peakHeap, h || 0);
  }
  // FPS sample 12s
  await page.evaluate(() => { window.__frames = []; window.__fpsRun = true; }).catch(() => {});
  const sampleStart = Date.now();
  for (let i = 0; i < 12; i++) {
    await page.waitForTimeout(1000);
    peakRss = Math.max(peakRss, chromeRss());
    const h = await page.evaluate(() => (performance.memory ? performance.memory.usedJSHeapSize : 0)).catch(() => 0);
    peakHeap = Math.max(peakHeap, h || 0);
  }
  const sampleDur = (Date.now() - sampleStart) / 1000;
  const frames = await page.evaluate(() => { window.__fpsRun = false; return window.__frames || []; }).catch(() => []);
  let fps = null, low1 = null, p99 = null, maxFrame = null, jankPct = null;
  if (frames.length > 2) {
    const dts = [];
    for (let i = 1; i < frames.length; i++) dts.push(frames[i] - frames[i - 1]);
    const sorted = [...dts].sort((a, b) => a - b);
    const avg = dts.reduce((a, b) => a + b, 0) / dts.length;
    fps = +(1000 / avg).toFixed(1);
    p99 = +sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * 0.99))].toFixed(1);
    maxFrame = +sorted[sorted.length - 1].toFixed(1);
    low1 = +(1000 / sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * 0.99))]).toFixed(1);
    jankPct = +(100 * dts.filter(d => d > 33.4).length / dts.length).toFixed(1);
  }
  const shot2 = await page.screenshot({ type: 'png' }).catch(() => Buffer.alloc(0));
  fs.writeFileSync(path.join(outDir, 'shot-2.png'), shot2);
  // interaction smoke: hold W + drag mouse
  const before = await page.screenshot({ type: 'png' }).catch(() => Buffer.alloc(0));
  await page.mouse.move(720, 450); await page.mouse.down(); await page.mouse.move(900, 450, { steps: 10 }); await page.mouse.up();
  await page.keyboard.down('KeyW'); await page.waitForTimeout(1200); await page.keyboard.up('KeyW');
  await page.keyboard.down('ArrowLeft'); await page.waitForTimeout(600); await page.keyboard.up('ArrowLeft');
  await page.waitForTimeout(300);
  const after = await page.screenshot({ type: 'png' }).catch(() => Buffer.alloc(0));
  fs.writeFileSync(path.join(outDir, 'shot-interact.png'), after);
  const changed = before.length !== after.length || !before.equals(after);
  const glInfo = await page.evaluate(() => {
    const c = document.querySelector('canvas');
    if (!c) return { canvas: false };
    const gl = c.getContext('webgl2') || c.getContext('webgl');
    let renderer = null, vendor = null;
    if (gl) {
      const ext = gl.getExtension('WEBGL_debug_renderer_info');
      renderer = ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER);
      vendor = ext ? gl.getParameter(ext.UNMASKED_VENDOR_WEBGL) : gl.getParameter(gl.VENDOR);
    }
    return { canvas: true, w: c.width, h: c.height, renderer, vendor };
  }).catch(e => ({ error: String(e).slice(0, 200) }));
  const bodyText = await page.evaluate(() => (document.body ? document.body.innerText.slice(0, 400) : '')).catch(() => '');
  Object.assign(metrics, {
    loaded, load_error: loadError, load_ms: loadMs, first_frame_ms: firstFrameMs,
    fps_avg: fps, fps_1pct_low: low1, frame_p99_ms: p99, frame_max_ms: maxFrame, jank_pct: jankPct,
    frames_sampled: frames.length, sample_s: +sampleDur.toFixed(1),
    js_heap_peak_mb: +(peakHeap / 1048576).toFixed(1), chrome_rss_peak_mb: +(peakRss / 1048576).toFixed(1),
    interaction_changed: changed, pageerrors: errors, console_errors: consoleErrors.slice(0, 5),
    gl: glInfo, body_text: bodyText, shot_bytes: [shot1.length, shot2.length, after.length]
  });
  await ctx.close();
  fs.writeFileSync(metricsOut, JSON.stringify(metrics, null, 2));
  try { fs.rmSync(profileDir, { recursive: true, force: true }); } catch (e) {}
  console.log(JSON.stringify(metrics));
})();
