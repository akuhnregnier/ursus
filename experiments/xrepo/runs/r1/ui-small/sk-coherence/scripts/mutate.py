import subprocess, sys, json, re, socket, time
R='/work/reading-queue'
def pw(i): return f"npx playwright test -g '{i}:'"
muts=json.load(open(sys.argv[1]))
for name,f,old,new,cmd in muts:
    p=f'{R}/{f}'; s=open(p).read()
    if s.count(old)!=1: print(name,'BAD-MATCH',s.count(old),flush=True); continue
    for _ in range(120):
        if socket.socket().connect_ex(('127.0.0.1',4173)): break
        time.sleep(0.5)
    else: print(name,'PORT-BUSY'); continue
    open(p,'w').write(s.replace(old,new))
    try:
        r=subprocess.run(cmd,shell=True,cwd=R,capture_output=True,text=True,timeout=300)
    finally:
        open(p,'w').write(s)
    out=r.stdout+r.stderr
    built = not re.search(r'error TS\d+|webServer was not able',out)
    fails=re.findall(r'^\s+\d+\) .*?› (.*?)\s*─*$',out,re.M)
    if r.returncode and not fails: print(out[-1500:])
    print(name,'SURVIVED' if r.returncode==0 else ('caught' if built else 'BUILD-ERROR'), sorted(set(fails))[:3] if r.returncode else '',flush=True)
