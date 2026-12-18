import json,glob,sys
# usage: summarize.py BATCH VARIANT...
B=sys.argv[1]
for v in sys.argv[2:]:
    c=0;n=0;t=0
    for f in glob.glob(f'runs/{B}/{v}/[ab][0-9][0-9]*.json'):
        try: d=json.loads(open(f).read().splitlines()[0]); c+=d['total_cost_usd']; n+=1; t+=d.get('num_turns',0)
        except: pass
    try: g=json.load(open(f'runs/{B}/{v}/grades.json'))['cases']
    except: print(v,'no grades'); continue
    ex={'valid':0,'dubious':0,'false':0}; bad=[]; vo=0; rec=[]; li=[]
    for k,x in sorted(g.items()):
        for e in ex: ex[e]+=x['extras'].get(e,0)
        vo+=x['verdict_ok']; rec+=[l.get('found',0) for l in x['labels'] if l.get('kind') not in ('coherent','clean')]
        if x.get('label_issue'): li.append(k)
        if x['verdict_ok']<1 or any(l.get('found',1)<1 for l in x['labels'] if l.get('kind') not in ('coherent','clean')): bad.append(f"{k}({x['verdict_ok']}):{x.get('note','')[:70]}")
    import re
    rv=0;rvn=0;wrong=[]
    for k in g:
        exp=json.load(open(f'cases/{k}/case.json'))['expected_verdict']
        if exp not in ('coherent','incoherent','clean','findings'): continue
        r=open(f'runs/{B}/{v}/{k}.md').read(); m=re.search(r'(?i)verdict[^a-z]{0,12}(coherent|incoherent|unsure|clean|findings)',r)
        got=m.group(1).lower() if m else '?'; rvn+=1
        sc=1 if got==exp else (0.5 if got=='unsure' else 0); rv+=sc
        if sc<1: wrong.append(f'{k}:{got}')
    print(f"{B}/{v}: regex_verdict={rv}/{rvn} wrong={wrong}")
    print(f"{B}/{v}: n={n} verdict={vo}/{len(g)} recall={sum(rec)}/{len(rec)} extras={ex} label_issues={li} cost=${c:.2f} turns={t}")
    for b in bad: print('   ',b)
