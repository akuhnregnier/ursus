"""How long do agents wait for commands, and how much of that is for breaking the code on purpose to see whether a check notices (needs the raw streams)?   break_time.py ROUND
Counts a call as 'breaking' if it writes, runs or waits for a script or log named mut..., or patches code and restores it around a test run. Minutes per chain; tests run by such a script are counted from its own list."""
import collections, glob, gzip, json, os, re, sys
from datetime import datetime
os.chdir(os.environ["XWORK"] + "/runs/" + sys.argv[1])
P = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
KIND = (("breaking", r"\bmut\w*\.(py|sh|log|txt)|mutant|mutat|SURVIVED|CAUGHT"), ("node checks", r"--checks|/checks\b"), ("tests", r"pytest|vitest"), ("waiting", r"\bsleep \d"))
rows = collections.defaultdict(collections.Counter)
for f in sorted(glob.glob("*/*/*/s[1-5]/stream.jsonl.gz")):
    case, way, n, k, _ = f.split("/"); use = {}; seen = False; c = rows[case, way, n]
    for l in gzip.open(f, "rt", errors="replace"):
        try: e = json.loads(l)
        except ValueError: continue
        b = e.get("message", {}).get("content")
        if not isinstance(b, list) or not e.get("timestamp"): continue
        for x in b:
            if x.get("type") == "tool_use": use[x["id"]] = P(e["timestamp"]), x["input"].get("command", "")
            elif x.get("type") == "tool_result" and x["tool_use_id"] in use:
                t, cmd = use[x["tool_use_id"]]; kind = next((a for a, r in KIND if re.search(r, cmd)), "other"); c[kind] += (P(e["timestamp"]) - t) / 60; seen |= kind == "breaking"
    c["sessions that break"] += seen
for r, c in rows.items(): print("/".join(r), {a: round(b, 1) for a, b in sorted(c.items())})
