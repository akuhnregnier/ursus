#!/usr/bin/env python3
"""summary.py RUNDIR : one overview of a round as Markdown (numbers only; the reading is in REPORT.md)."""
import collections, json, sys
from pathlib import Path
R = Path(sys.argv[1]); J = lambda p: json.loads(p.read_text()) if p.exists() else None
cases = [c for c in ("api-small", "ui-small", "api-medium", "ui-medium", "api-complex", "ui-complex") if (R / c).exists()]
print("## Graphs and briefs\n\n| Case | Nodes | Units | Brief, 1000 characters | Repeated text | `check --strict` | `fmt --check` |\n|---|---|---|---|---|---|---|")
for c in cases:
    m = J(R / c / "mechanical.json")
    if m: print(f"| {c} | {m['node_count']} | {len(m['units'])} | {m['brief_chars']/1000:.0f} | {100*m['duplicate_chars']/m['brief_chars']:.0f}% | {'ok' if not m['check'][0] else 'FAIL'} | {'ok' if not m['fmt'][0] else 'FAIL'} |")
print("\n## Hidden acceptance tests\n\n| Case | Arm | Passed | Failed tests | Own suite |\n|---|---|---|---|---|")
for c in cases:
    k = J(R / c / "checks.json")
    for a in ("sealed", "open") if k else (): print(f"| {c} | {a} | {k[a]['passed']}/{k[a]['total']} | {', '.join(t['name'] for t in k[a]['tests'] if not t['ok']) or '-'} | exit {k[a]['suite_exit']} |")
print("\n## Sessions\n\n| Case | Session | Outcome | Steps | Minutes | Cost, USD (list price) | ursus calls | ursus errors |\n|---|---|---|---|---|---|---|---|")
tot = 0
for c in cases:
    for d in sorted(x for x in (R / c).iterdir() if (x / "result.json").exists()):
        r = J(d / "result.json"); f = d / "ursus-calls.jsonl"; tot += r["cost_usd"]
        k = [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
        print(f"| {c} | {d.name} | {r['outcome']} | {r['tool_calls']} | {r['minutes']} | {r['cost_usd']} | {len(k)} | {sum(x['exit'] == 2 for x in k)} |")
print(f"\nTotal {tot:.2f} USD at list price.\n\n## ursus commands used\n")
C = collections.defaultdict(collections.Counter)
CMD = set("check show search context affected sync new link unlink fmt pin stats lint help".split())
for c in cases:
    for f in (R / c).glob("*/ursus-calls.jsonl"):
        for l in f.read_text().splitlines():
            a = json.loads(l)["argv"]; C[f.parent.name.split("-U")[0]][next((x for x in a if x in CMD), " ".join(a[:1]) or "(none)")] += 1
for s, k in sorted(C.items()): print(f"- {s}: " + ", ".join(f"{a} {b}" for a, b in k.most_common()))
print("\n## Requirements (evaluator)\n\n| Case | Req | In graph | In brief | Sealed | Open | First loss |\n|---|---|---|---|---|---|---|")
for c in cases:
    e = J(R / c / "eval.json")
    for r in (e or {}).get("requirements", []): print(f"| {c} | {r['id']} | {r['in_graph']} | {r['in_brief']} | {r['sealed']} | {r['open']} | {r['first_loss']} |")
