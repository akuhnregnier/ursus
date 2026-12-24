"""How sessions changed the text of nodes that existed before them: with `ursus edit` or by writing the node files.   edits.py RUNS/ROUND
'changed' compares the graphs before and after a session (without links); 'edit' are the successful calls of `ursus edit`; 'writes' are tool calls that write node files,
found by pattern, so read them by hand (-v prints them). A changed node that no `edit` call names was written directly, or by a command such as rename."""
import collections, glob, gzip, json, pathlib, re, sys
LINKS = {"links", "edges", "id", "$schema"}
def nodes(d): return {f.stem: json.loads(f.read_text()) for f in pathlib.Path(d).rglob("nodes/**/*.json")}
def text(n): return {k: v for k, v in n.items() if k not in LINKS}
def blocks(d):
    for l in gzip.open(d + "/stream.jsonl.gz", "rt", errors="replace"):
        try: e = json.loads(l)
        except ValueError: continue
        c = (e.get("message") or {}).get("content")
        if e.get("type") == "assistant": yield from (b for b in c if b.get("type") == "tool_use")
tot = collections.Counter()
for d in sorted(glob.glob(sys.argv[1] + "/*/graph/*/s[1-5]")):
    if not pathlib.Path(d, "ursus-calls.jsonl").exists(): continue
    p = pathlib.Path(d); k = int(p.name[1:]); prev = p.parent / f"s{k-1}" / "graph"
    calls = [json.loads(l) for l in open(d + "/ursus-calls.jsonl")]
    edits = collections.Counter(c["argv"][c["argv"].index("edit") + 1] for c in calls if "edit" in c["argv"][:3] and "--help" not in c["argv"] and c["exit"] == 0)
    bad = [c for c in calls if "edit" in c["argv"][:3] and c["exit"] != 0]
    new = {a for c in calls if "new" in c["argv"][:3] and c["exit"] == 0 for a in c["argv"]}
    after = nodes(p / "graph"); before = nodes(prev) if k > 1 else {}
    changed = [n for n in before if n in after and text(before[n]) != text(after[n])]
    if k == 1: changed = [n for n in edits if n not in new]   # the start graph is not in the run directory: edited nodes the session did not create
    writes = []
    for b in blocks(d):
        a = b["input"]; c = a.get("command", ""); fp = a.get("file_path", "")
        if b["name"] in ("Write", "Edit") and re.search(r"specgraph/.*\.json$", fp): writes.append(fp)
        elif re.search(r"specgraph|nodes/", c) and re.search(r"write_text|json\.dump\(|\.write\(|sed -i|>\s*\S*nodes/\S*\.json|writeFile", c): writes.append(c)
    direct = [n for n in changed if n not in edits]
    tot["sessions"] += 1; tot["changes text"] += bool(changed); tot["uses edit for it"] += bool(set(changed) & set(edits)); tot["changed, not by edit"] += bool(direct); tot["possible writes"] += bool(writes)
    print(d[-24:], "| changed", len(changed), "| edit", sum(edits.values()), "on own new nodes", sum(v for n, v in edits.items() if n not in changed), "refused", len(bad), "| not by edit", direct, "| possible writes", len(writes))
    if "-v" in sys.argv:
        for w in writes: print("     W", w[:1500].replace("\n", "\n       "))
print(dict(tot))
