"""The measurement of affected-size.py with the shorter `affected --since` made after round three (needs `cargo build --release`)."""
import json,subprocess,tempfile,sys,statistics as st
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from run2 import WORK
URSUS=Path(__file__).resolve().parents[4]/"target/release/ursus"
q=lambda c,d:subprocess.run(c,shell=True,cwd=d,capture_output=True,text=True).stdout
R=[]
for c in("api-chain","ui-chain"):
  for r in "123":
    s=f"{c}/graph/{r}";h=json.loads((WORK/"runs/r3"/s/"heads.json").read_text())
    with tempfile.TemporaryDirectory(dir=WORK) as d:
      q(f"git clone -q {(WORK/'ws/r3'/s/'w').resolve()} {d}/w",d);w=d+"/w"
      for k in range(1,6):
        q(f"git checkout -q {h[k]}",w);j=json.loads(q(f"{URSUS} affected --since {h[k-1]} -g specgraph --json",w));t=q(f"{URSUS} affected --since {h[k-1]} -g specgraph",w)
        n=len(list(Path(w,"specgraph/nodes").rglob("*.json")));ed=len(set(j["changed"]+j["minor"]))
        L=set(x for r_ in j["rules"] if not r_["changed"] for x in r_["binds"]+r_["released"]);b={x["id"] for x in j["built_on"]}
        few=set(x for r_ in j["rules"] if r_["changed"] and len(r_["binds"])<=10 for x in r_["binds"])
        big=sum(len(r_["binds"])>10 for r_ in j["rules"])
        named=len(L|b|few);R.append((named/(n-ed),len(t)));print(s,k,"nodes",n,"edited",ed,"built",len(b),"relinked",len(L),"few",len(few),"bigrules",big,"named",named,"kB",round(len(t)/1000,1))
        if (s,k)==("ui-chain/graph/1",5): ex=t
print("mean share named",st.mean(x[0] for x in R),"mean kB",st.mean(x[1] for x in R)/1000);print(ex)
