"""What the output of `ursus context` consisted of, per session (needs the raw streams).   context_parts.py $XWORK/runs/ROUND"""
import json,gzip,glob,re,sys
from collections import Counter
root=sys.argv[1]; T=Counter(); 
for f in sorted(glob.glob(root+'/*/graph/*/s*/stream.jsonl.gz')):
    calls={}; seen={}; C=Counter(); cmds=[]
    for l in gzip.open(f,'rt'):
        if '"type":"assistant"' not in l and '"type":"user"' not in l: continue
        e=json.loads(l)
        if e.get('type') not in('assistant','user') or isinstance(e['message']['content'],str): continue
        for b in e['message']['content']:
            if b['type']=='tool_use': calls[b['id']]=b['input'].get('command','')
            elif b['type']=='tool_result':
                c=calls.get(b['tool_use_id'],'')
                if 'ursus context' not in c: continue
                t=b['content'] if isinstance(b['content'],str) else ''.join(x.get('text','') for x in b['content'])
                sec='asked'
                # split at headings
                for p in re.split(r'(?m)^(?=#{1,2} )',t):
                    h=p.split('\n')[0]
                    if h.startswith('# Binding'): sec='binding'
                    elif h.startswith('# Built on'): sec='built on'
                    elif h.startswith('# Groups'): sec='groups'
                    elif h.startswith('# Rules that bind'): sec='outline rules'
                    elif h.startswith('# Nodes'): sec='outline list'; C[sec]+=len(p); continue
                    m=re.match(r'#{1,2} ([A-Z][A-Z0-9-]*) \[(\w+)',h)
                    if not m: continue
                    if h.startswith('# '): sec='asked'
                    body=re.sub(r'\n(Rules|In|Implements|Depends on|Contains|Binds|Other work in it|Named or linked|Shared rules|What to run|This is an)[^\n]*','',p).strip()
                    body=re.sub(r'^#+ ','',body)
                    k=(m[1],body[:4000]); 
                    if m[1] in seen and seen[m[1]]==body: C['repeat unchanged']+=len(p)
                    else: C[sec]+=len(p)
                    seen[m[1]]=body
                    C['total']+=len(p)
                cmds.append(len(t))
    T+=C; T['sessions']+=1; print(f[len(root)+1:-16],dict(C),cmds)
print(dict(T))
