"""Which text of `ursus context` a session had been shown unchanged before: with and without --rule-titles, and which types.   repeats.py RUNS/ROUND
Counts like probes/r3c/context_parts.py (needs the raw streams)."""
import collections, glob, gzip, json, re, sys
T = collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(sys.argv[1] + "/*/graph/*/s[1-5]/stream.jsonl.gz")):
    calls, seen = {}, {}; proj = "api" if "/api-" in f else "ui"
    for l in gzip.open(f, "rt"):
        if '"type":"assistant"' not in l and '"type":"user"' not in l: continue
        e = json.loads(l)
        if e.get("type") not in ("assistant", "user") or isinstance(e["message"]["content"], str): continue
        for b in e["message"]["content"]:
            if b["type"] == "tool_use": calls[b["id"]] = b["input"].get("command", "")
            elif b["type"] == "tool_result":
                c = calls.get(b["tool_use_id"], "")
                if "ursus context" not in c: continue
                t = b["content"] if isinstance(b["content"], str) else "".join(x.get("text", "") for x in b["content"])
                kind = "outline" if "--outline" in c else "titles" if "--rule-titles" in c else "full"; kind += " after nodes" if re.search(r"ursus (new|edit)\b|\$U new", "\n".join(list(calls.values()))) else ""
                for p in re.split(r"(?m)^(?=#{1,2} )", t):
                    m = re.match(r"#{1,2} ([A-Z][A-Z0-9-]*) \[(\w+)", p)
                    if not m: continue
                    body = re.sub(r"\n(Rules|In|Implements|Depends on|Contains|Binds|Other work in it|Named or linked|Shared rules|What to run|This is an)[^\n]*", "", p).strip(); body = re.sub(r"^#+ ", "", body)
                    again = seen.get(m[1]) == body; seen[m[1]] = body
                    for k in ("all", proj, "call: " + kind, "type: " + m[2]): T[k]["total"] += len(p); T[k]["again"] += again * len(p)
for k, c in sorted(T.items()): print(f"{k:32} {c['again']:8} of {c['total']:8} = {c['again'] / c['total']:.0%}")
