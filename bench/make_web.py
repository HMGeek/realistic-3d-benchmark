#!/usr/bin/env python3
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def parse_events(p):
    usage = {}; turns = 0; cmds = 0; msgs = 0; subagents = 0
    if not os.path.exists(p): return usage, turns, cmds, msgs, subagents
    for ln in open(p, encoding='utf-8', errors='ignore'):
        try: d = json.loads(ln)
        except: continue
        t = d.get('type'); it = d.get('item', {})
        if t == 'turn.completed':
            turns += 1
            for k, v in (d.get('usage') or {}).items():
                if isinstance(v, (int, float)): usage[k] = usage.get(k, 0) + v
        if t == 'item.completed':
            ty = it.get('item_type') or it.get('type')
            if ty == 'command_execution': cmds += 1
            if ty == 'agent_message': msgs += 1
            if ty == 'collab_tool_call' and it.get('tool') == 'spawn_agent': subagents += 1
    return usage, turns, cmds, msgs, subagents

bs = json.load(open(os.path.join(ROOT, 'bench', 'batch_start.json')))['start_epoch'] + 0.5

SCORES = {
    'A': dict(lighting=5, materials=5, geometry=4.5, atmosphere=5, camera=4, overall=3),
    'B': dict(lighting=4.5, materials=4, geometry=4.5, atmosphere=4.5, camera=4, overall=3),
    'C': dict(lighting=5.5, materials=5.5, geometry=4.5, atmosphere=4.5, camera=4, overall=3.5),
    'D': dict(lighting=4, materials=4, geometry=4.5, atmosphere=4.5, camera=3.5, overall=2.5),
    'E': dict(lighting=5.5, materials=5, geometry=4.5, atmosphere=5, camera=4, overall=3),
}
META = {
    'A': dict(name='方案 A · 一句话极简提示词（裸 Codex）', short='一句话极简', tool='Codex CLI（无技能）', tool_url='https://github.com/openai/codex',
              prompt_file='bench/prompts/one_liner.txt',
              conclusion='一句话就让裸 Codex 交出最完整的巷景，60fps 流畅，但材质偏插画感；综合表现意外地强。',
              pros='构图饱满、道具最多（灯笼/盆栽/自行车/招牌）、60fps 流畅、加载 1.7s', cons='材质与植被略偏插画/CG，暗部与远景层次一般'),
    'B': dict(name='方案 B · 详细提示词（裸 Codex）', short='详细提示词', tool='Codex CLI（无技能）', tool_url='https://github.com/openai/codex',
              prompt_file='bench/prompts/detailed.txt',
              conclusion='详细提示词把黄昏车灯和积水倒影拉满，构图最抓眼，但 HDR/饱和偏 CG，1% low 掉到 30fps。',
              pros='黄金时刻逆光+车灯倒影最抢眼，生活细节丰富（空调/电线/车），首帧 2.6s', cons='天空和色彩偏 HDR/CG 感，1% low 30fps、p99 33ms 有轻微卡顿'),
    'C': dict(name='方案 C · 一句话 + Realistic 技能', short='一句话 + Realistic', tool='Realistic（Haoming9527/realistic）', tool_url='https://github.com/Haoming9527/realistic',
              prompt_file='runs/C/prompt.txt',
              conclusion='Realistic 技能把石板缝、积水倒影和墙面光感做得最接近实拍，60fps，但文件 11.9MB、内存占用最高，且迭代最久。',
              pros='画面真实感第一：石板高低差/水洼倒影/墙面受光最自然；60fps 零卡顿；无报错', cons='文件 11.9MB、JS 堆 179MB、Chrome RSS 1.03GB 最高；耗时最长（Realistic 自带盲审迭代，评测时仍在收尾）'),
    'D': dict(name='方案 D · 一句话 + open-3d-skills（threejs-scene）', short='一句话 + open-3d-skills', tool='Open 3D Skills / threejs-scene（Moh4696/open-3d-skills）', tool_url='https://github.com/Moh4696/open-3d-skills',
              prompt_file='runs/D/prompt.txt',
              conclusion='open-3d-skills 的蓝调氛围和宝塔轮廓很有戏，但整体偏暗、偏游戏感，48.7fps + 6.9% 卡顿是低配短板。',
              pros='蓝调氛围强、宝塔/酒坛/植物细节多；文件最小 548KB、加载最快 0.8s', cons='画面偏暗偏游戏感；48.7fps、1% low 28.3fps、6.9% 帧 >33ms，低配流畅度最弱'),
    'E': dict(name='方案 E · 一句话 + threejs-cinematic 技能', short='一句话 + threejs-cinematic', tool='threejs-cinematic-scenes（michaelheina/threejs-cinematic-skill-for-agents）', tool_url='https://github.com/michaelheina/threejs-cinematic-skill-for-agents',
              prompt_file='runs/E/prompt.txt',
              conclusion='threejs-cinematic 的暖金逆光、竹影和湿石板最像电影剧照，60fps/4MB 轻量，综合最均衡。',
              pros='电影感最强：暖金逆光、薄雾、竹影/自行车/花盆层次；60fps 零卡顿；4MB 体积与 684MB 内存均衡', cons='首帧 1.27s 时仍是加载画面（场景随后出现）；树叶略风格化'),
}

rows = []
for g in 'ABCDE':
    d = os.path.join(ROOT, 'runs', g)
    usage, turns, cmds, msgs, subagents = parse_events(os.path.join(d, 'codex-events.jsonl'))
    meta = json.load(open(os.path.join(d, 'meta.json'))) if os.path.exists(os.path.join(d, 'meta.json')) else None
    metrics = json.load(open(os.path.join(d, 'metrics.json'))) if os.path.exists(os.path.join(d, 'metrics.json')) else {}
    if meta:
        dur = meta['duration_s']; exit_code = meta['exit_code']; finished = True
    else:
        # derive from final message mtime if available, else pending
        fp = os.path.join(d, 'codex-final.txt')
        if os.path.exists(fp) and os.path.getsize(fp) > 0:
            dur = round(os.path.getmtime(fp) - bs, 1); exit_code = 0; finished = True
        else:
            dur = round(datetime.datetime.now().timestamp() - bs, 1); exit_code = None; finished = False
    # fallback: read incremental token usage from Codex rollout files (for still-running C)
    if not usage and g == 'C':
        import glob, re
        main_thread = '01a2d0fb-b182-7c42-a86f-151b350dc583'
        known_main = {'01a2d0fb-b182-7492-8389-adb4affe5e7e','01a2d0fb-b182-7bf0-9199-ebfb1af48591','01a2d0fb-b182-7c42-a86f-151b350dc583','01a2d0fb-b182-7b31-95fd-0760db6ed090','01a2d0fb-b182-7602-9eba-5842248d9443','01a2d0f8-ca13-75d3-a49c-f52add11f752','01a2d0f8-ca13-7b90-90e1-18f5c69baa47'}
        tot = {}
        sub_n = 0
        for f in glob.glob(os.path.join(ROOT, '.codex-home/sessions/2027/01/01/rollout-*.jsonl')):
            base = os.path.basename(f)
            m = re.search(r'rollout-2027-01-01T(\d\d-\d\d-\d\d)-([0-9a-f-]{36})', base)
            if not m: continue
            hh, mm, ss = map(int, m.group(1).split('-'))
            tid = m.group(2)
            if tid == main_thread:
                pass
            elif tid not in known_main and (hh, mm, ss) >= (19, 21, 25):
                sub_n += 1
            else:
                continue
            last = None
            for ln in open(f, encoding='utf-8', errors='ignore'):
                if 'total_token_usage' in ln:
                    try:
                        d = json.loads(ln)
                        info = d.get('payload', {}).get('info') or {}
                        if info.get('total_token_usage'): last = info['total_token_usage']
                    except: pass
            if last:
                for k, v in last.items():
                    if isinstance(v, (int, float)): tot[k] = tot.get(k, 0) + v
        if tot:
            usage = {'input_tokens': tot.get('input_tokens'), 'cached_input_tokens': tot.get('cached_input_tokens'), 'output_tokens': tot.get('output_tokens'), 'reasoning_output_tokens': tot.get('reasoning_output_tokens'), 'snapshot': True, 'subagent_rollouts': sub_n}
    inp = usage.get('input_tokens'); out = usage.get('output_tokens')
    total = (inp + out) if inp is not None else None
    sc = SCORES[g]; realism = sum(sc.values())
    m = metrics
    fps = m.get('fps_avg'); low1 = m.get('fps_1pct_low'); p99 = m.get('frame_p99_ms'); jank = m.get('jank_pct')
    load = m.get('load_ms'); rss = m.get('chrome_rss_peak_mb'); heap = m.get('js_heap_peak_mb')
    ls = 0
    ls += 4 if (fps or 0) >= 30 else (3 if (fps or 0) >= 20 else (2 if (fps or 0) >= 12 else (1 if (fps or 0) >= 6 else 0)))
    ls += 2 if ((p99 or 999) < 33 and (jank or 0) < 5) else (1 if (p99 or 999) < 66 else 0)
    ls += 2 if (load or 9999) <= 3000 else (1 if (load or 9999) <= 6000 else 0)
    ls += 2 if (rss or 9999) <= 1500 else (1 if (rss or 9999) <= 2500 else 0)
    prompt = open(os.path.join(d, 'prompt.txt'), encoding='utf-8').read().strip()
    rows.append(dict(
        id=g, name=META[g]['name'], short=META[g]['short'], tool=META[g]['tool'], tool_url=META[g]['tool_url'],
        prompt=prompt, prompt_file=META[g]['prompt_file'],
        finished=finished, exit_code=exit_code, duration_s=dur, duration_min=round(dur / 60, 2),
        tokens=dict(input=inp, cached_input=usage.get('cached_input_tokens'), output=out, reasoning=usage.get('reasoning_output_tokens'), total=total, snapshot=bool(usage.get('snapshot')), subagent_rollouts=usage.get('subagent_rollouts', 0), subagent_tokens=(json.load(open(os.path.join(d, 'subagent-usage.json'))) if os.path.exists(os.path.join(d, 'subagent-usage.json')) else None)),
        commands=cmds, messages=msgs, subagents=subagents,
        artifact=dict(path=f'runs/{g}/index.html', bytes=m.get('bytes'), lines=m.get('lines'), size_mb=round((m.get('bytes') or 0) / 1048576, 2)),
        low_spec=dict(loaded=m.get('loaded'), load_ms=load, first_frame_ms=m.get('first_frame_ms'), fps_avg=fps, fps_1pct_low=low1, frame_p99_ms=p99, frame_max_ms=m.get('frame_max_ms'), jank_pct=jank, js_heap_peak_mb=heap, chrome_rss_peak_mb=rss, interaction_changed=m.get('interaction_changed'), pageerrors=len(m.get('pageerrors') or []), console_errors=len(m.get('console_errors') or []), webgl_renderer=(m.get('gl') or {}).get('renderer')),
        realism_scores=sc, realism_total=realism, low_spec_total=ls, total_score=round(realism + ls, 1),
        screenshot=f'web/shots/{g}-scene.png', screenshot_abs=os.path.join(ROOT, f'web/shots/{g}-scene.png'),
        conclusion=META[g]['conclusion'], pros=META[g]['pros'], cons=META[g]['cons'],
    ))

# rank: total_score desc, then realism desc, then lower rss
ranked = sorted(rows, key=lambda r: (-r['total_score'], -r['realism_total'], r['low_spec']['chrome_rss_peak_mb'] or 1e9))
for i, r in enumerate(ranked, 1): r['rank'] = i

out = dict(
    title='在 MacBook Air M1 8GB 上，用 GPT-6.3 Astra 做同一个「雨后写实小巷」3D 场景：5 种提示词/技能方案实测',
    machine='MacBook Air M1 (MacBookAir10,1), 8GB RAM, 8-core, no dGPU, macOS 26.5.1',
    model='gpt-6.3-astra (Codex CLI 0.180.0, effort=high, 全部并行)',
    scene='雨后黄昏的中国南方窄巷：青石板积水倒影、白墙黛瓦、暖黄店灯、第一人称可走动环顾，单文件 Three.js HTML',
    date='2027-01-01', rank=ranked,
    notes=[
        '所有组统一 gpt-6.3-astra、effort high、同一台 M1 8GB、同一批并行启动；无硬超时。',
        'A/B 为裸 Codex CLI（分别用一句话极简提示词 / 详细提示词）；C/D/E 用同一句话提示词 + 对应技能。',
        '真实感 30 分 = 光照阴影6 + 材质纹理6 + 几何尺度5 + 氛围色彩5 + 镜头后处理4 + 整体像照片4；低配 10 分 = FPS4 + 卡顿2 + 加载2 + 内存2。评分为本机截图人工 rubric 打分，供参考。',
        'token 为 Codex JSONL turn.completed 的 input_tokens + output_tokens；cached_input 单列。',
        '全部产物在 runs/<id>/；录屏在 recordings/。'
    ]
)
os.makedirs(os.path.join(ROOT, 'web'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'web/unlock-page.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# markdown unlock page
md = []
md.append(f"# {out['title']}\n")
md.append(f"- 机器：{out['machine']}\n- 模型/执行：{out['model']}\n- 题目：{out['scene']}\n- 日期：{out['date']}\n")
md.append('## 排行总表\n')
md.append('| 排名 | 方案 | 耗时 | Tokens (in+out) | 平均 FPS | 1% low | 加载 | 内存 RSS | 真实感 /30 | 低配 /10 | 总分 /40 |')
md.append('|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
for r in ranked:
    ls = r['low_spec']; t = r['tokens']
    dur = f"{r['duration_min']} 分" + ('' if r['finished'] else '（仍在运行）')
    tok = f"{t['total']:,}" if t['total'] else '运行中'
    md.append(f"| {r['rank']} | {r['name']} | {dur} | {tok} | {ls['fps_avg']} | {ls['fps_1pct_low']} | {ls['load_ms']} ms | {ls['chrome_rss_peak_mb']} MB | {r['realism_total']} | {r['low_spec_total']} | {r['total_score']} |")
md.append('\n## 每组详情\n')
for r in ranked:
    ls = r['low_spec']; t = r['tokens']
    md.append(f"### {r['rank']}. {r['name']}\n")
    md.append(f"- 工具：{r['tool']} — {r['tool_url']}")
    md.append(f"- 一句话结论：{r['conclusion']}")
    md.append(f"- 优点：{r['pros']}")
    md.append(f"- 缺点：{r['cons']}")
    md.append(f"- 耗时：{r['duration_min']} 分钟（{r['duration_s']}s，exit={r['exit_code']}，命令 {r['commands']} 条，子代理 {r['subagents']} 个）")
    st = t.get('subagent_tokens')
    extra = ''
    if st:
        extra = f"；另有 6 个子代理 rollout 合计 {st.get('input_tokens',0)+st.get('output_tokens',0):,} tokens（总消耗约 {t['total']+st.get('input_tokens',0)+st.get('output_tokens',0):,}）"
    md.append(f"- Token：input {t['input']:,} / cached {t['cached_input']:,} / output {t['output']:,} / reasoning {t['reasoning']:,} / 合计 {t['total']:,}" + (f"（快照，含 {t['subagent_rollouts']} 个子代理 rollout；进程仍在运行）" if t.get('snapshot') else "") + extra if t['total'] else '- Token：运行中（尚未收到 turn.completed）')
    md.append(f"- 产物：{r['artifact']['path']}（{r['artifact']['size_mb']} MB，{r['artifact']['lines']} 行）")
    md.append(f"- 低配表现：加载 {ls['load_ms']} ms，首帧 {ls['first_frame_ms']} ms，平均 {ls['fps_avg']} FPS，1% low {ls['fps_1pct_low']} FPS，p99 {ls['frame_p99_ms']} ms，卡顿帧 {ls['jank_pct']}%，JS 堆 {ls['js_heap_peak_mb']} MB，Chrome RSS {ls['chrome_rss_peak_mb']} MB，交互响应 {ls['interaction_changed']}，报错 {ls['pageerrors']}/{ls['console_errors']}，WebGL {ls['webgl_renderer']}")
    md.append(f"- 真实感分项：{r['realism_scores']} → {r['realism_total']}/30；低配 {r['low_spec_total']}/10；总分 {r['total_score']}/40")
    md.append(f"- 截图：{r['screenshot']}（{r['screenshot_abs']}）")
    md.append('- 提示词原文：\n```text\n' + r['prompt'] + '\n```\n')
md.append('## 普通人能直接抄的做法（低配 M1 8GB 也能跑）\n')
md.append('1. **先保 60fps，再堆细节**：5 组全部零报错、可交互；A/C/E 稳定 60fps，D 只有 48.7fps（6.9% 卡顿帧）——D 的教训是暗部大场景+高开销后期在核显上会掉帧。')
md.append('2. **想让画面像真的，重点不是多边形数量，而是「光照 + 材质粗糙度反差 + 积水反射」**：C 的石板高低差与积水倒影、E 的暖金逆光+薄雾是最接近实拍的两组；纯加模型/贴图（D）反而偏游戏感。')
md.append('3. **轻量优先**：E（4MB / 684MB RSS）和 A（3MB / 521MB RSS）都能 60fps；C 用了 11.9MB 内联烘焙纹理和 1.03GB 内存才拿到最高真实感，8GB 机器能跑但余量小。')
md.append('4. **提示词写法**：一句话提示词就能出完整场景（A），但加上「材质粗糙度反差、冷暖光对比、镜头高度 1.55m、胶片颗粒」等具体描述（B/C）会明显改变画面方向；配合技能的盲审/自查循环（C）真实感最高，但耗时也最长。')
md.append('5. **低配可复制的技巧**：把 Three.js 和纹理内联成单文件、用程序化 canvas 纹理代替大图、用 LOD/视锥剔除/中精度模型、限制后处理（少用高成本体积光/大尺寸阴影贴图），先跑 60fps 再逐步加细节。')
md.append('\n## 录屏与产物路径\n')
md.append('- 桌面录屏（专用全屏仪表盘 + 评测窗口）：`recordings/session-generation-*.mp4`')
md.append('- 每组产物：`runs/A|B|C|D|E/index.html`、`prompt.txt`、`meta.json`、`codex-events.jsonl`、`metrics.json`、`shots/`')
md.append('- 对比拼图：`web/shots/comparison-montage.png`')
open(os.path.join(ROOT, 'web/unlock-page.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')

# tweet data (anonymous, numbers only, no tool names / prompt)
tw = []
tw.append('# 推文精简数据（匿名版，方案 A–E；工具名/提示词/链接只放解锁页）\n')
tw.append('同一台 MacBook Air M1 8GB，同一个模型 GPT-6.3 Astra，同一个题目「雨后写实小巷」单文件 3D 场景，5 组并行实测：\n')
tw.append('| 方案 | 耗时 | Tokens (in+out) | 平均 FPS | 1% low | 加载 | 真实感 /30 | 低配 /10 | 总分 /40 | 排名 |')
tw.append('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
for r in ranked:
    ls = r['low_spec']; t = r['tokens']
    dur = f"{r['duration_min']} 分" + ('' if r['finished'] else '*')
    tok = f"{t['total']/1e6:.2f}M" if t['total'] else '—'
    tw.append(f"| 方案 {r['id']} | {dur} | {tok} | {ls['fps_avg']} | {ls['fps_1pct_low']} | {ls['load_ms']} ms | {r['realism_total']} | {r['low_spec_total']} | {r['total_score']} | {r['rank']} |")
tw.append('\n一句话：')
TWEET_ONE = {
    'A': '一句话提示词就交出最完整的巷景，60fps 流畅，但材质偏插画感。',
    'B': '详细提示词把黄昏车灯和积水倒影拉满，构图最抓眼，但 HDR/饱和偏 CG，1% low 掉到 30fps。',
    'C': '石板缝、积水倒影和墙面光感最接近实拍，60fps，但文件 11.9MB、内存最高，耗时也最长（25.6 分钟）。',
    'D': '蓝调氛围和宝塔轮廓很有戏，但整体偏暗、偏游戏感，48.7fps + 6.9% 卡顿是低配短板。',
    'E': '暖金逆光、竹影和湿石板最像电影剧照，60fps / 4MB 轻量，综合最均衡。',
}
for r in ranked:
    tw.append(f"- 方案 {r['id']}（第 {r['rank']}）：{TWEET_ONE[r['id']]}")
tw.append('\n注：方案 C 的主用量 10.69M，另有 6 个子代理 rollout 合计约 0.42M tokens（总计约 11.11M）；其余方案无子代理。')
tw.append('\n配图：`web/shots/comparison-montage.png`；单组截图 `web/shots/{A..E}-scene.png`；录屏 `recordings/session-generation-*.mp4`。')
open(os.path.join(ROOT, 'web/tweet-data.md'), 'w', encoding='utf-8').write('\n'.join(tw) + '\n')

print('wrote web/unlock-page.json, web/unlock-page.md, web/tweet-data.md')
for r in ranked:
    print(r['rank'], r['id'], r['total_score'], r['duration_min'], 'min', r['tokens']['total'])
