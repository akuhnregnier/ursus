"""What a chain cost, what its agents saw of the spec, what the owner has to read, and which proofs are left.   table12.py [v]   Needs XWORK"""
import collections, gzip, json, os, re, sys
from pathlib import Path
import mutants12 as MU
from seen11 import look
R = Path(os.environ["XWORK"]) / ("runs/r12" + os.environ.get("XTAG", "") + "/mealie-md"); S = ["zip", "copy", "users", "list", "tidy"]
def entries(arm):
    w = (R.parent.parent.parent / "ws" / R.parent.name / "mealie-md" / arm / "0-1/w").resolve(); import subprocess
    out = {}; h = None; t = subprocess.run("for f in $(git ls-tree -r --name-only $(git rev-list --max-parents=0 HEAD) spec | grep -v README); do git show $(git rev-list --max-parents=0 HEAD):$f; done", shell=True, cwd=w, capture_output=True, text=True).stdout
    for l in t.split("\n"):
        if l.startswith("#"): h = l.lstrip("# ")
        elif h and len(l) > 40 and h not in out and not l.startswith("Verified"): out[h] = l[:70]
    return out
def spec(p):
    """(changed lines of the spec, of them lines of verification, of them only test names)"""
    f = None; a = v = n = 0; old = []
    for l in p.read_text(errors="replace").split("\n"):
        if l.startswith("diff --git"): f = l.split(" b/")[-1]
        elif f and f.startswith("spec/") and re.match(r"[+-](?![+-]{2} )", l) and l[1:].strip():
            a += 1
            if l[1:].startswith("Verified by"): v += 1
    return a, v
if __name__ == "__main__":
    T = collections.defaultdict(lambda: collections.defaultdict(list)); rows = []
    for d in sorted(R.glob("*/0-[1-9]")):
        arm = d.parent.name; E = entries(arm)
        for k in S:
            if not (d / k / "ci.json").exists(): continue
            rs = [json.loads((p / "result.json").read_text()) for p in [d / k, *sorted(d.glob(f"{k}-ci*"))]]; o, c = look(d / k); seen = {h for h, x in E.items() if json.dumps(x, ensure_ascii=False)[1:-1] in o}; red = json.loads((d / k / "ci.json").read_text()); a, v = spec(d / k / "change.patch")
            row = dict(cost=sum(r["cost_usd"] for r in rs), min=sum(r["minutes"] for r in rs), seen=len(seen) / len(E), red=bool(red and red[0]), spec=a, ver=v); [T[arm][q].append(z) for q, z in row.items()]; rows.append((arm, d.name[2:], k, row))
    for r in rows if "v" in sys.argv else []: print(*r[:3], {k: round(v, 2) for k, v in r[3].items()})
    for arm, q in T.items(): print(f"{arm:6} runs {len(q['cost'])}  cost {sum(q['cost']):.2f} (mean {sum(q['cost']) / len(q['cost']):.2f})  minutes {sum(q['min']) / len(q['min']):.1f}  entries seen {100 * sum(q['seen']) / len(q['seen']):.0f} %  red at first {sum(q['red'])}  spec lines {sum(q['spec'])}, of them verification {sum(q['ver'])}")
    for d in sorted(R.glob("*/0-[1-9]")):
        for k in S:
            if (d / f"score-{k}.json").exists():
                z = json.loads((d / f"score-{k}.json").read_text()); print(d.parent.name, d.name[2:], k, "tests", z["tests"], "unnoticed", [m for m, x in z["killers"].items() if not x], "gone", [g[0] for g in z["gone"]], "failing", [x for x in z["failing"] if not re.match("test_nlp|test_claims_l|test_public_without", x)])
