"""How much does `ursus affected --since` list per step of the graph chains of round three?   python3 probes/r3/affected-size.py"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from run2 import WORK, URSUS
q = lambda c, d: subprocess.run(c, shell=True, cwd=d, capture_output=True, text=True).stdout
print("| Chain | Step | Nodes in graph | Nodes edited | Listed as affected | of these only through a rule | Rules with other text | Output kB |\n|---|---|---|---|---|---|---|---|")
for c in ("api-chain", "ui-chain"):
    for r in "123":
        s = f"{c}/graph/{r}"; h = json.loads((WORK / "runs/r3" / s / "heads.json").read_text())
        with tempfile.TemporaryDirectory(dir=WORK) as d:
            q(f"git clone -q {(WORK / 'ws/r3' / s / 'w').resolve()} {d}/w", d); w = f"{d}/w"
            for k in range(1, 6):
                q(f"git checkout -q {h[k]}", w); o = q(f"{URSUS} affected --since {h[k-1]} -g specgraph", w)
                nodes = {p.stem for p in Path(w, "specgraph/nodes").rglob("*.json")}; ed = {Path(x).stem for x in q(f"git diff --name-only {h[k-1]} {h[k]} -- specgraph/nodes", w).split()}
                parts = re.split(r"(?m)^(?=\S.*:$)", o); ids = lambda t: {x for x in re.findall(r"[A-Z][A-Z0-9]+(?:-[A-Z0-9]+)*", t) if x in nodes}
                rule = set().union(*[ids(p) for p in parts if "rule" in p.split("\n")[0]] or [set()]) - ed; rest = set().union(*[ids(p) for p in parts if "rule" not in p.split("\n")[0]] or [set()]) - ed
                text = 0
                for x in ed:
                    a = q(f"git show {h[k-1]}:$(git ls-files 'specgraph/nodes/*/{x}.json')", w); b = q(f"cat $(git ls-files 'specgraph/nodes/*/{x}.json')", w)
                    if a and b and '"constrains"' in b: A, B = json.loads(a), json.loads(b); [y.pop("links", 0) for y in (A, B)]; text += A != B
                print(f"| {s} | {k} | {len(nodes)} | {len(ed)} | {len(rule | rest)} | {len(rule - rest)} | {text} | {len(o)/1000:.1f} |")
                if (c, r, k) == ("ui-chain", "1", 5): sample = o
print("\n" + sample[:1800])
