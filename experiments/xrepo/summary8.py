#!/usr/bin/env python3
"""The twelve changes in a row of round eight, one line each."""
import json,re,subprocess as sp,os
X=os.environ['XWORK']; R=X+'/runs/r8/mealie-md/tree/1-1/'; w=os.path.realpath(X+'/ws/r8/mealie-md/tree/1-1/w'); h=json.load(open(R+'heads.json')); base=h['start']; tot=[]
g=lambda c: sp.run('git '+c,shell=True,cwd=w,capture_output=True,text=True).stdout
for st in "1a 2a 1b 3a 5a 2b 6a 3b 4a 5b 6b 4b".split():
    if st+'r' not in h: break
    a=json.load(open(R+st+'/result.json')); b=json.load(open(R+st+'r/result.json')); f=R+st+'rci/result.json'; c=json.load(open(f)) if os.path.exists(f) else None
    q=json.load(open(R+f'accept-{st}r/tests.json')); H=h[st+'r']; sizes=[(int(l.split()[3]),l.split('\t')[1]) for l in g(f'ls-tree -r -l {H} docs/product').splitlines()]
    p=g(f'diff {base} {H} -- docs/product'); add=sum(len(l[1:].split()) for l in p.splitlines() if l[0]=='+' and l[:3]!='+++'); rem=sum(len(l[1:].split()) for l in p.splitlines() if l[0]=='-' and l[:3]!='---')
    cost=(c or b)['cost_usd']; mins=a['minutes']+b['minutes']+(c['minutes'] if c else 0); tot.append(cost); ow=len(open(R+st+'r/owner.md').read().split())
    print(st,f"{sum(x['ok'] for x in q)}/{len(q)}",[x['name'] for x in q if not x['ok']],'USD',round(cost,2),'min',round(mins,1),'record +%d -%d words'%(add,rem),'owner',ow,'files',len(sizes),'KB',sum(s for s,_ in sizes)//1000,'max',max(sizes),'CIred' if c else ''); base=H
print(round(sum(tot),2),[round(sum(tot[i:i+4]),2) for i in (0,4,8)])
