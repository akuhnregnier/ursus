#!/usr/bin/env python3
"""Tables of round three from runs/r3 (ROUND3.md: measures).   summary3.py [ROUND]"""
import json, re, statistics as st, sys
from collections import defaultdict
from run2 import WORK

RUNS = WORK / "runs" / (sys.argv[1] if len(sys.argv) > 1 else "r3"); CASES = ("mealie-api-chain",) if sys.argv[1:] == ["r4"] else ("api-chain", "ui-chain"); WAYS = ("none", "notes", "graph")
SAID = r"limited|says_how|say_how|only_the_owner|no message|asks first|large numbers|_message_|meal_count"  # agreements that the code there does not suggest
load = lambda p: json.loads(p.read_text()) if p.exists() else None
nm = lambda x: x["name"].split(" > ")[-1].removeprefix("test_")
later = lambda n: bool(re.match(r"s\dx", n)); kind = lambda n: "said" if n[2:4] != "x0" and re.search(SAID, n) else "code"
pc = lambda a, b: f"{a}/{b}"
mean = lambda v, f="{:.1f}": f.format(st.mean(v)) if v else "-"

chains = {}
for case in CASES:
    for way in WAYS:
        for d in sorted((RUNS / case / way).glob("[0-9]*")):
            t = {k: {nm(x): x["ok"] for x in load(d / f"accept{k}/tests.json") or [] if not x["skipped"]} for k in range(1, 6)}; end = t[5]
            if not end: continue
            res = [load(d / f"s{k}/result.json") for k in range(1, 6)]; c = chains[case, way, d.name] = {}
            for q in ("code", "said"): v = [ok for n, ok in end.items() if later(n) and kind(n) == q]; c[q] = (sum(v), len(v))
            c["later"] = tuple(map(sum, zip(c["code"], c["said"])))
            v = [t[int(n[1])].get(n, False) for n in end if not later(n)]; c["direct"] = (sum(v), len(v))
            c["lost"] = [n for n in end if t[int(n[1])].get(n) and not end[n]]; c["fail"] = [n for n in end if not end[n]]
            c["usd"], c["min"] = sum(r["cost_usd"] for r in res), sum(r["minutes"] for r in res); c["step_usd"] = [r["cost_usd"] for r in res]
            c["checks"], c["judge"], c["record"], c["end"] = load(d / "checks.json"), load(d / "judge/findings.json"), load(d / "record/record.json"), end

print("## Every chain\n\n| Chain | Earlier agreements held | of these in the code | only said | Asked for, right after the step | Broken again later | USD | Minutes | Own suite |\n|---|---|---|---|---|---|---|---|---|")
for (a, w, r), c in chains.items():
    k = c["checks"]; print(f"| {a}/{w}/{r} | **{pc(*c['later'])}** | {pc(*c['code'])} | {pc(*c['said'])} | {pc(*c['direct'])} | {len(c['lost'])} | {c['usd']:.2f} | {c['min']:.0f} | {'-' if not k else 'ok' if k['suite_exit'] == 0 else 'fails'} |")
print("\n## Means\n\n| Project | Way | Chains | Held: all | in the code | only said | lowest-highest | Asked for | USD | Minutes |\n|---|---|---|---|---|---|---|---|---|---|")
for a in CASES:
    for w in WAYS:
        v = [c for (x, y, _), c in chains.items() if (x, y) == (a, w)]
        if not v: continue
        s = lambda q: mean([100 * c[q][0] / c[q][1] for c in v], "{:.0f} %"); l = [c["later"][0] for c in v]
        print(f"| {a} | {w} | {len(v)} | **{s('later')}** | {s('code')} | {s('said')} | {min(l)}-{max(l)} of {v[0]['later'][1]} | {s('direct')} | {mean([c['usd'] for c in v], '{:.2f}')} | {mean([c['min'] for c in v], '{:.0f}')} |")
print("\n## Every hidden test that failed at the end\n\n| Project | Test | Kind | " + " | ".join(WAYS) + " |\n|---|---|---|---|---|---|")
for a in CASES:
    f = defaultdict(lambda: defaultdict(list)); n = defaultdict(int)
    for (x, w, r), c in chains.items():
        if x == a:
            n[w] += 1
            for q in c["fail"]: f[q][w].append(r)
    for q in sorted(f): print(f"| {a} | {q} | {(kind(q) if later(q) else 'asked for')} | " + " | ".join(f"{len(f[q][w])}/{n[w]}" if n[w] else "-" for w in WAYS) + " |")
