"""Briefs of the partial builds of round two: which nodes that the features depend on did the old brief give in full, which does --basis?   OLD=<old ursus> python3 probes/r3/basis.py"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from run2 import SOME, WORK, URSUS
for k, f in SOME.items():
    g = WORK / "runs/r2" / k.replace("/", "/graph/") / "graph"; g = g if g.exists() else WORK / "ws/r2" / k.replace("/", "/graph/") / "w/specgraph"
    out = {}
    for n, b, x in (("old", os.environ["OLD"], []), ("new --basis", URSUS, ["--basis"])):
        t = subprocess.run([b, "context", *f, "--subtree", *x, "-g", str(g)], capture_output=True, text=True).stdout; out[n] = (len(t), set(re.findall(r"^#+ ([A-Z][A-Z0-9-]+) \[", t, re.M)))
    d = out["new --basis"][1] - out["old"][1]; print(k, {n: f"{v[0] / 1000:.1f} kB, {len(v[1])} nodes in full" for n, v in out.items()}, "added:", sorted(d))
