"""Was `context` run on the session's own new nodes before the first code (needs the raw streams)?   new_nodes.py ROUND...
Counts a call that names a node created so far or uses --since, in an earlier tool call than the first code. 'cut': its output went into head, grep and the like.
'then': the agent changed the graph between that look and the first code."""
import glob, gzip, json, os, re, sys
os.chdir(os.environ["XWORK"] + "/runs")
SRC = r'(?:mealie|backend|apps|frontend|packages|src|tests|e2e|app)[\w./$\[\]-]*\.(?:py|tsx?|mjml|html)\b'
U = r'(?:\bursus|\$\{?[A-Za-z]\w*\}?|\bu)'
for rnd in sys.argv[1:]:
    n = dict(sessions=0, look=0, uncut=0, then=0, none=[])
    for d in sorted(glob.glob(rnd + "/*/graph/*/s*/")):
        calls = []
        for l in gzip.open(d + "stream.jsonl.gz", "rt", errors="replace"):
            try: e = json.loads(l)
            except ValueError: continue
            c = e.get("message", {}).get("content")
            calls += [(b["name"], b["input"]) for b in c if b.get("type") == "tool_use"] if isinstance(c, list) and e.get("type") == "assistant" else []
        new, look, cut, then, code = set(), None, True, False, None
        for k, (name, a) in enumerate(calls):
            c = a.get("command", "").replace("\\\n", " "); fp = a.get("file_path", "")
            w = name in ("Write", "Edit") and re.search(r"\.(py|tsx?)$", fp) or re.search(r'(?:>|tee|sed -i[^\n|;]*?) *[\'"]?\S*' + SRC, c) or re.search(r'write_text|\.write\(|open\([^)]*[\'"]w', c) and re.search(SRC, c) or re.search("git apply|patch -p", c)
            made = re.findall(U + r' new [a-z_]+ ([A-Z][A-Z0-9-]*)', c)
            if w and not made and not re.search(r"specgraph/|nodes/", c): code = k; break
            if look is not None and k > look and (made or re.search(U + r" (link|edit|unlink) ", c)): then = True
            new |= set(made)
            for m in re.finditer(U + r" context ([^|;&\n]*)(\|[^;&\n]*)?", c):
                if "--outline" in m[1] or "--checks" in m[1]: continue
                if "--since" in m[1] or new & set(re.findall(r"[A-Z][A-Z0-9-]+", m[1])):
                    look = k if look is None else look; cut = cut and bool(m[2] and re.search(r"\b(head|tail|grep|sed|awk|cut)\b", m[2]))
        n["sessions"] += 1; n["look"] += look is not None; n["uncut"] += look is not None and not cut; n["then"] += then
        if look is None or cut: n["none"].append(d[len(rnd) + 1:-1].replace("-chain/graph", "") + ("" if look is None else " cut"))
    print(rnd, n)
