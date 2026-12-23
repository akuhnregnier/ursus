"""Does `ursus affected --since BASE` list the unedited nodes that evaluators of round two found stale?   python3 probes/r3/affected.py"""
import glob, json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from run2 import WORK, URSUS
hit = miss = edited = 0; rows = {}
for f in sorted((WORK / "runs/r2").glob("*-change/*/*/eval.json")):
    g = json.loads(f.read_text()).get("graph")
    if not g: continue
    w = WORK / "ws/r2" / f.parent.relative_to(WORK / "runs/r2") / "w"; sh = lambda c: subprocess.run(c, shell=True, cwd=w, capture_output=True, text=True).stdout
    base = sh("git rev-list --max-parents=0 HEAD").strip(); o = json.loads(sh(f"{URSUS} affected --since {base} --json -g specgraph")); text = json.dumps(o)
    ch = sh(f"git diff --name-only {base} HEAD -- specgraph/nodes"); chd = {Path(x).stem for x in ch.split()}
    listed = {i for i in re.findall(r'"([A-Z][A-Z0-9-]+)"', text)} - chd; total = len(list((w / "specgraph/nodes").rglob("*.json")))
    stale = {re.match(r"[A-Z0-9-]+", x["node"])[0] for x in g["false_statements"]} | {m[0] for x in g["missed_nodes"] if (m := re.match(r"[A-Z][A-Z0-9-]+", x))}
    stale = {x for x in stale if list((w / "specgraph/nodes").rglob(x + ".json"))}
    rows[str(f.parent.relative_to(WORK / "runs/r2"))] = r = dict(nodes=total, edited=len(chd), listed=len(listed), stale_unedited_listed=sorted((stale - chd) & listed), stale_unedited_not_listed=sorted(stale - chd - listed), stale_in_edited_nodes=sorted(stale & chd)); print(f.parent.relative_to(WORK / "runs/r2"), r)
(Path(__file__).parent / "affected.json").write_text(json.dumps(rows, indent=1))
