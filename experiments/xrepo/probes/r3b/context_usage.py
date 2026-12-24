"""What the graph sessions of r3, r3b and r3c had read before their first code change (needs the raw streams: run in $XWORK/runs)."""
import json,glob,gzip,re,sys
from collections import Counter
T=Counter()
for rnd in sys.argv[1:] or ('r3','r3b','r3c'):
  C=Counter()
  for d in sorted(glob.glob(f'{rnd}/*/graph/*/s*/')):
    k=int(d.rstrip('/')[-1]); prev=d.replace(f's{k}/',f's{k-1}/')+'graph/graph.json'
    calls=[];out={}
    for l in gzip.open(d+'stream.jsonl.gz','rt',errors='replace'):
        try:e=json.loads(l)
        except ValueError: continue
        c=e.get('message',{}).get('content')
        for b in c if isinstance(c,list) else []:
            if b.get('type')=='tool_use': calls.append((b['id'],b['name'],b['input']))
            if b.get('type')=='tool_result':
                x=b.get('content'); out[b['tool_use_id']]=x if isinstance(x,str) else ''.join(y.get('text','') for y in x or [])
    src=re.compile(r'\.(py|tsx?)\b')
    first=None
    for n,(i,name,a) in enumerate(calls):
        c=a.get('command','')
        w=(name in('Write','Edit') and src.search(a.get('file_path',''))) or re.search(r"(>|tee) *[\w./$-]*(src|app|tests)/[\w./-]+\.(py|tsx?)\b|git apply|(open|Path)\([^)]*\.(py|tsx?)['\"].*(write|'w')",c,re.S) or re.search(r'\.write(_text)?\(',c) and src.search(c) and 'specgraph' not in c[:200]
        if w: first=n;break
    before=calls[:first]; txt='\n'.join(out.get(i,'') for i,_,_ in before)
    try: g=json.load(open(prev)); ids=[r['id'] for r in g['nodes']]
    except Exception: ids=[]
    pol=[]
    if ids:
        for r in g['nodes']:
            n=json.load(open(prev[:-10]+r['path']))
            if n.get('links',{}).get('constrains'): pol.append((r['id'],(n.get('statement') or n.get('expectation') or '')[:70]))
    seen=sum(s[:60] in txt or json.dumps(s[:50],ensure_ascii=False)[1:-1] in txt for _,s in pol)
    ctx=[a.get('command','') for _,_,a in before if re.search(r'ursus (-g \S+ )?context',a.get('command',''))]
    allctx=[a.get('command','') for _,_,a in calls if re.search(r'ursus (-g \S+ )?context',a.get('command',''))]
    cut=[c for c in allctx if re.search(r'context[^;&\n]*\| *(head|grep|sed|tail|wc)',c)]
    cat=any(re.search(r'(cat|jq|python|for ).*specgraph|specgraph.*(cat|jq)|nodes/',a.get('command',''),re.S) for _,_,a in before)
    graphedit=any(re.search(r'ursus (-g \S+ )?new',a.get('command','')) for _,_,a in before)
    C['sessions']+=1; C['context before code']+=bool(ctx); C['any context']+=bool(allctx); C['cut']+=bool(cut); C['node files read directly before']+=cat; C['nodes written before code']+=graphedit
    if pol: C['rules']+=len(pol); C['rules seen before code']+=seen; C['sessions with all rules seen']+=seen==len(pol); C['sessions with rules']+=1
    if pol and seen<len(pol): print(d[:-1],f'{seen}/{len(pol)} rules seen before code (call {first}/{len(calls)})')
  print(rnd,dict(C))
