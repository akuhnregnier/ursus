#!/usr/bin/env python3
"""summary2.py RUNDIR : the numbers of round two as Markdown (the reading is in REPORT2.md)."""
import collections, json, statistics as st, sys
from pathlib import Path
R = Path(sys.argv[1]); J = lambda p: json.loads(p.read_text())
flows = collections.defaultdict(list)
for f in sorted(R.glob("*/*/*/eval.json")): flows[f.parts[-4], f.parts[-3]].append(f.parent)
total = sum(J(p)["cost_usd"] for p in R.rglob("result.json"))
print("| Case | Way | Runs | Hidden tests | Cost to build, USD | Lines of code / tests | Faults planted, not noticed | Real or likely major defects | False statements in the graph |\n|---|---|---|---|---|---|---|---|---|")
for (case, way), runs in flows.items():
    row = collections.defaultdict(list)
    for d in runs:
        c, e = J(d / "checks.json"), J(d / "eval.json")
        row["tests"].append(f"{c['passed']}/{c['total']}")
        cost = sum(J(p)["cost_usd"] for k in ("author", "build*") for p in d.glob(k + "/result.json"))
        if way == "all": cost += J(R / case / "graph" / d.name / "author/result.json")["cost_usd"]
        row["cost"].append(cost); cur = ""; n = collections.Counter()
        for l in (d / "change.patch").read_text(errors="replace").split("\n"):
            if l.startswith("+++ "): cur = l[6:]
            elif l.startswith("+") and not any(x in cur for x in ("specgraph/", "lock", ".snap", "/client/")): n["test" in cur] += 1
        row["code"].append(n[False]); row["test"].append(n[True])
        row["faults"].append([f["result"] for f in e["faults"] if f["result"] != "not-applicable"])
        row["major"].append(sum(x["severity"] == "major" for x in e["defects"]))
        row["false"].append(len((e.get("graph") or {}).get("false_statements", [])))
    f = [x for y in row["faults"] for x in y]
    print(f"| {case} | {way} | {len(runs)} | {', '.join(row['tests'])} | {st.mean(row['cost']):.2f} | {st.mean(row['code']):.0f} / {st.mean(row['test']):.0f} | {sum(x != 'caught' for x in f)} of {len(f)} | {sum(row['major'])} | {'-' if way == 'none' else ', '.join(map(str, row['false']))} |")
print("\n| Comparison without knowledge of the ways | Ranking | Close call |\n|---|---|---|")
for q in sorted(R.glob("*/quality-*")):
    k, v = J(q / "key.json"), J(q / "verdict.json")
    print(f"| {q.parent.name}, run {q.name[-1]} | {' > '.join(k[a] for a in v['ranking'])} | {'yes' if v.get('close_call') else 'no'} |")
print(f"\nAll {len(list(R.rglob('result.json')))} sessions: {total:.0f} USD at list price.")
