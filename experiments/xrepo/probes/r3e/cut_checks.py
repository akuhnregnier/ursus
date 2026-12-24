"""Sessions that cut the output of `context --checks` / `show --checks`: cut_checks.py RUNS_DIR"""
import gzip, json, pathlib, re, sys
PAT = re.compile(r"ursus[^\n|;&]*\b(?:context|show)\b[^\n|;&]*--checks[^\n|;&]*\|\s*(?:head|grep|sed|tail|wc|cut|awk|python3?|less)\b[^\n]{0,80}")
USE = re.compile(r"ursus[^\n|;&]*\b(context|show)\b[^\n|;&]*--checks")
cut = {}; use = {}; ns = 0
for f in sorted(pathlib.Path(sys.argv[1]).glob("*/graph/*/s*/stream.jsonl.gz")):
    ns += 1; s = "/".join(f.parts[-5:-1]).replace("-chain/graph", "")
    for l in gzip.open(f, "rt"):
        try: m = json.loads(l)
        except ValueError: continue
        if m.get("type") != "assistant": continue
        for b in m["message"]["content"]:
            if b.get("type") == "tool_use":
                cmd = (b["input"].get("command") or "").replace("\\\n", " ")
                for u in USE.finditer(cmd): use.setdefault(s, []).append(u.group(1))
                for h in PAT.finditer(cmd): cut.setdefault(s, []).append(h.group(0))
for s, c in cut.items():
    for h in c: print(s, "|", h[:260])
print(f"cut: {len(cut)} of {ns} sessions, {sum(map(len, cut.values()))} calls; used in {len(use)} sessions, {sum(map(len, use.values()))} calls "
      f"(show {sum(v.count('show') for v in use.values())})")
