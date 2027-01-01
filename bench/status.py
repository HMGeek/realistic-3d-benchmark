#!/usr/bin/env python3
import json, os, time, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS=['A','B','C','D','E']
start_file=os.path.join(ROOT,'bench','batch_start.json')
def parse_events(p):
    usage={}; cmds=0; msgs=0; last=''
    if not os.path.exists(p): return usage,cmds,msgs,last
    for ln in open(p,encoding='utf-8',errors='ignore'):
        try: d=json.loads(ln)
        except: continue
        t=d.get('type')
        if t=='turn.completed':
            for k,v in (d.get('usage') or {}).items():
                if isinstance(v,(int,float)): usage[k]=usage.get(k,0)+v
        if t=='item.completed':
            it=d.get('item',{}); ty=it.get('item_type') or it.get('type')
            if ty=='command_execution':
                cmds+=1; last=(it.get('command') or '')[:90]
            if ty=='agent_message': msgs+=1; last=(it.get('text') or '')[:90]
    return usage,cmds,msgs,last
while True:
    try:
        bs=json.load(open(start_file)).get('start_epoch') if os.path.exists(start_file) else None
        now=time.time(); groups=[]
        for g in GROUPS:
            d=os.path.join(ROOT,'runs',g)
            meta=json.load(open(os.path.join(d,'meta.json'))) if os.path.exists(os.path.join(d,'meta.json')) else None
            ev=os.path.join(d,'codex-events.jsonl')
            usage,cmds,msgs,last=parse_events(ev)
            idx=os.path.join(d,'index.html')
            size=os.path.getsize(idx) if os.path.exists(idx) else 0
            if meta:
                status='done'; elapsed=meta.get('duration_s')
            elif os.path.exists(ev) and os.path.getsize(ev)>0:
                status='running'; elapsed=round(now-bs,1) if bs else None
            else:
                status='waiting'; elapsed=None
            tot=usage.get('input_tokens',0)+usage.get('output_tokens',0)
            groups.append({'id':g,'status':status,'elapsed_s':elapsed,'tokens':tot or None,'size_kb':round(size/1024) if size else None,
                           'progress':(f'{cmds} 条命令 · {last}' if status=='running' else ('完成' if status=='done' else ''))})
        done=sum(1 for x in groups if x['status']=='done')
        out={'groups':groups,'elapsed_s':round(now-bs,1) if bs else 0,'note':f'{done}/5 完成 · 全部 gpt-6.3-astra · effort high · 无硬超时','ts':datetime.datetime.now().isoformat()}
        tmp=os.path.join(ROOT,'bench','dashboard','status.json.tmp'); open(tmp,'w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False)); os.replace(tmp,os.path.join(ROOT,'bench','dashboard','status.json'))
    except Exception as e:
        open(os.path.join(ROOT,'bench','status.err'),'w').write(repr(e))
    time.sleep(1)
