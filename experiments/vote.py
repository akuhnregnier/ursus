import json,re,sys,os
def verdict(p):
    if not os.path.exists(p): return None
    m=re.search(r'(?i)verdict[^a-z]{0,12}(coherent|incoherent|unsure)',open(p).read()); return m.group(1).lower() if m else '?'
A=[f'a{i:02d}' for i in range(1,23)]; M=['m01','m02','m03','m04','m05','m06']
runs={'a':[('a8h','v9'),('a9h','v10'),('a10h','v10')],'m':[('m1h','v9'),('a9h','v10'),('a10h','v10')]}
# m: also m2h v9, m3h v10 available
runs['m']=[('m1h','v9'),('m2h','v9'),('a9h','v10'),('a10h','v10'),('m3h','v10')]
for grp,cases in (('a',A),('m',M)):
    single=[0,0]; maj=0; n=0
    for k in cases:
        exp=json.load(open(f'cases/{k}/case.json'))['expected_verdict']
        vs=[verdict(f'runs/{b}/{v}/{k}.md') for b,v in runs[grp]]; vs=[x for x in vs if x]
        sc=[1 if x==exp else (0.5 if x=='unsure' else 0) for x in vs]
        single[0]+=sum(sc); single[1]+=len(sc)
        inc=sum(1 for x in vs[:3] if x=='incoherent'); mv='incoherent' if inc>=2 else 'coherent'
        maj+= (mv==exp); n+=1
        print(k,exp[:3],' '.join(x[:3] for x in vs),'maj',mv[:3], '' if mv==exp else 'X')
    print(grp,'single-run mean acc',round(single[0]/single[1],3),'majority-of-3 acc',f'{maj}/{n}')
