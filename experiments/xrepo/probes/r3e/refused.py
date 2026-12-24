"""Calls of ursus that ended with an error, besides `check`: refused.py RUNS_DIR"""
import json, pathlib, sys
from collections import Counter
n = Counter(); tot = 0; allc = 0
for f in sorted(pathlib.Path(sys.argv[1]).glob("*/graph/*/s*/ursus-calls.jsonl")):
    s = "/".join(f.parts[-5:-1]).replace("-chain/graph", "")
    for l in f.open():
        c = json.loads(l); allc += 1
        if c["exit"] and c["argv"][:1] != ["check"]:
            tot += 1; n[s] += 1
            print(f"{s} [{c['exit']}] {json.dumps(c['argv'], ensure_ascii=False)[:420]}\n     -> {c['stderr'].strip()[:260]!r}")
print(f"{tot} of {allc} calls refused, in {len(n)} sessions: {dict(n)}")
