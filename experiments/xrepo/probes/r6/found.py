#!/usr/bin/env python3
"""How did the entries of the owner's agreements come into a session?   XWORK=... found.py ROUND WAY... : per session a, the agreement, the first tool call whose result has its text or only its title"""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); os.chdir(Path(__file__).resolve().parents[2])
sys.argv[1:], a = sys.argv[1:2], sys.argv[2:]
import summary6 as S
from rules5 import A
for w in a:
    for d in sorted((S.R / w).glob("*-*")):
        t = {x["name"].removeprefix("test_"): x["ok"] for x in S.J(d / "accept-a/tests.json") or []}; cs = S.calls(d / "a")
        for r in A:
            n = [x for x in r[5].split() if x in t]
            if not n: continue
            text, title = r[4][:60], r[3]; k = next((c for c in cs if text in c[2]), None); m = next((c for c in cs if title in c[2]), None)
            how = (f"text: {k[0]} {json.dumps(k[1])[:150]}" if k else f"title only: {m[0]} {json.dumps(m[1])[:150]}" if m else "never")
            if not all(t[x] for x in n) or "-v" in sys.argv or os.environ.get("ALL") or not k: print(w, d.name, r[0], {x: t[x] for x in n}, how)
