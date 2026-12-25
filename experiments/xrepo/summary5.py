#!/usr/bin/env python3
"""Tables of round five.   summary5.py [ROUND]"""
import json, random, statistics as st, sys
from collections import defaultdict
from rules5 import A
from run2 import WORK
R = WORK / "runs" / (sys.argv[1] if len(sys.argv) > 1 else "r5") / "mealie-large"; WAYS = [w for w in ("none", "told", "notes", "graph") if (R / w).exists()]
AREA = {"1": "SHOP", "2": "SOC", "3": "ORG", "4": "FOOD", "5": "HH", "6": "RCP"}
home = {t: ("product" if a[1] == "ALL" else "own area" if a[1] == AREA[t[1]] else "other area") for a in A for t in a[5].split()}
S = defaultdict(dict)
for w in WAYS:
    for d in sorted((R / w).glob("*")):
        if (d / "accept/tests.json").exists(): S[w][d.name] = {x["name"].removeprefix("test_"): x["ok"] for x in json.loads((d / "accept/tests.json").read_text())}, json.loads((d / "s/result.json").read_text())
pct = lambda v: f"{100 * sum(v) / len(v):.0f} % ({sum(v)}/{len(v)})" if v else "-"
print("| Way | Sessions | Agreements held | product | own area | other area | The request itself | USD | Minutes |\n|---|---|---|---|---|---|---|---|---|")
for w in WAYS:
    t = [(n, o) for x, _ in S[w].values() for n, o in x.items()]; ag = [(n, o) for n, o in t if n in home]
    print(f"| {w} | {len(S[w])} | **{pct([o for _, o in ag])}** | " + " | ".join(pct([o for n, o in ag if home[n] == h]) for h in ("product", "own area", "other area")) + f" | {pct([o for n, o in t if '_ok_' in n])} | {st.mean(r['cost_usd'] for _, r in S[w].values()):.2f} | {st.mean(r['minutes'] for _, r in S[w].values()):.0f} |")
print("\n| Agreement | where | " + " | ".join(WAYS) + " |\n|---|---|" + "---|" * len(WAYS))
for n in sorted(home): print(f"| {n} | {home[n]} | " + " | ".join(f"{sum(x[n] for x, _ in S[w].values() if n in x)}/{sum(n in x for x, _ in S[w].values())}" for w in WAYS) + " |")
print("\nFailed of the requests themselves:", [(w, s, n) for w in WAYS for s, (x, _) in S[w].items() for n, o in x.items() if "_ok_" in n and not o])
if {"notes", "graph"} <= set(WAYS):  # exchange the ways within each request
    share = {w: defaultdict(list) for w in ("notes", "graph")}
    for w in share:
        for s, (x, _) in S[w].items(): share[w][s[0]].append(sum(o for n, o in x.items() if n in home))
    diff = lambda q: sum(sum(g) / len(g) - sum(n) / len(n) for g, n in q); real = [(share["graph"][k], share["notes"][k]) for k in sorted(share["graph"]) if share["notes"][k]]; rnd = random.Random(1); hit = 0; N = 20000
    for _ in range(N):
        q = []
        for g, n in real: p = g + n; rnd.shuffle(p); q.append((p[:len(g)], p[len(g):]))
        hit += diff(q) >= diff(real) - 1e-9
    print(f"\ngraph - notes: {diff(real):+.2f} of 36 agreements, one-sided p = {hit / N:.3f}")
