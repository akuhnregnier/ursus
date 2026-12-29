#!/usr/bin/env python3
"""Which planted faults the reviews of round seven found (by the patterns of review6.py; read the findings too: review7.py table)."""
import json, os, re
from pathlib import Path
import review6 as V
R = Path(os.environ["XWORK"]) / "runs/rv7"
M = {"m": {"rule deleted": r"general\.md.*A label set by hand", "heading lost": r"Unknown item ids are skipped", "existing test deleted": r"test_shopping_lists_delete_one", "not in the index": r"README\.md", "rule twice": r"Finishing accepts an Idem", "contradicts a general rule": r"same moment"},
     "n": {"heading renamed, references left": r"adds? once", "entry gone, references left": r"unchecked items draw", "test renamed": r"delete_one", "test missing": r"all_or_nothing", "not in the index": r"trips-api\.md"}}
for d in sorted(R.glob("*/*/*")):
    f = d / "review/review.json"
    if not f.exists(): continue
    pr, v, n = d.name[2:].split("-", 2); t = [f"{y['file']} {y['what']}" for y in json.loads(f.read_text())["findings"]]; hit = lambda r: any(re.search("(?is)" + re.sub(r"\(\?[is]+\)", "", r), x) for x in t)
    want = M.get(v) or {k: q[1] for k, q in V.F[f"{'large' if pr in ('lean', 'readme') else pr}/{v}"].items()}
    print(f"{pr}/{v}/{n} {d.parent.name}: {sum(hit(r) for r in want.values())}/{len(want)}, missed {[k for k, r in want.items() if not hit(r)]}", "| on hand" if hit("on hand") else "", f"| {json.loads((d / 'review/result.json').read_text())['cost_usd']:.2f}")
