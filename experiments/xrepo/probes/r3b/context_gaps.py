"""Does `ursus context` lose anything that is linked? context_gaps.py URSUS GRAPH_DIR...
Prints how many linked nodes are neither printed nor named, by kind of path."""
import json,subprocess as sp,sys,os
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor as P
U=sys.argv[1]; bad=Counter(); ex={}; n=0; named_n=0
def ctx(G,i): return json.loads(sp.run([U,'context',i,'--json','-g',G],capture_output=True,text=True).stdout)
for G in sys.argv[2:]:
    ns={}
    for r in json.load(open(G+'/graph.json'))['nodes']: ns[r['id']]=json.load(open(os.path.join(G,r['path'])))
    out=lambda i,e:[t for t in ns[i].get('links',{}).get(e,[]) if t in ns]
    def star(i,e):
        s=[];q=[i]
        while q:
            for t in out(q.pop(),e):
                if t not in s: s.append(t);q.append(t)
        return s
    with P(4) as p: js=dict(zip(ns,p.map(lambda i:ctx(G,i),ns)))
    for i in ns:
        n+=1; j=js[i]; pr={i}|{x['id'] for k in('binding','relied','groups') for x in j[k]}; nm=pr|{x['id'] for x in j['named']}; named_n+=len(j['named'])
        def need(kind,ts,ok):
            for t in ts:
                if t not in ok: bad[kind]+=1; ex.setdefault(kind,(G[-30:],i,t))
        c=star(i,'implements'); need('contract',c,pr)
        for x in c: need('rule on contract',[r['id'] for r in js[x]['nodes'][0]['rules'] if r['origin']!='contract' and not any(r['id'] in out(y,'supersedes') for y in ns)],pr); need('contract dep',out(x,'depends_on'),pr)
        for d in out(i,'depends_on'): need('dep',[d],pr); need('dep contract',star(d,'implements'),pr)
        need('far dep',star(i,'depends_on'),nm); need('verified_by/derived_from',out(i,'verified_by')+out(i,'derived_from'),nm)
        for r in j['nodes'][0]['rules']: need('rule',[r['id']],pr); need('rule contract',star(r['id'],'implements'),pr); need('rule dep',out(r['id'],'depends_on'),nm)
print('nodes',n,'missing',dict(bad),ex,'named per node',round(named_n/n,1))
