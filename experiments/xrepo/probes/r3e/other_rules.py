"""Second fix of round four: was "Other rules on the nodes that these bind" seen, and did the agent then look at or change one of the rules listed there (needs the raw streams)?   other_rules.py ROUND"""
import glob, gzip, json, os, re, sys
os.chdir(os.environ["XWORK"] + "/runs/" + sys.argv[1]); seen = looked = changed = n = 0
for f in sorted(glob.glob("*/graph/*/s[1-5]/stream.jsonl.gz")):
    ids, new, look, chg, told = set(), set(), [], [], []; n += 1
    for l in gzip.open(f, "rt", errors="replace"):
        try: e = json.loads(l)
        except ValueError: continue
        b = e.get("message", {}).get("content")
        for x in b if isinstance(b, list) else []:
            if x.get("type") == "tool_result":
                t = x["content"] if isinstance(x["content"], str) else "\n".join(y.get("text", "") for y in x["content"])
                for m in re.findall(r"Other rules on the nodes that these bind.*?\n((?:[A-Z][A-Z0-9-]+\t.*\n?)+)", t): ids |= set(re.findall(r"^([A-Z][A-Z0-9-]+)\t", m, re.M))
            if x.get("type") == "tool_use" and ids:
                c = x["input"].get("command", "").replace("\\\n", " ")
                look += [i for i in ids if re.search(rf"\bshow [^|;&\n]*\b{i}\b", c)]
                chg += [(i, m[0][:200]) for i in ids for m in re.finditer(rf"\bedit {i}\b[^\n]*", c)]
            if x.get("type") == "text" and ids and e.get("type") == "assistant" and re.search(r"contradict|other rules", x["text"], re.I): told.append(x["text"][:300].replace("\n", " "))
    seen += bool(ids); looked += bool(look); changed += bool(chg); print(f[:-16].replace("mealie-api-chain/graph/", ""), "rules listed:", len(ids), "| looked at:", sorted(set(look)), "| edited after:", chg, "| said:", told)
print(f"{n} sessions, list seen in {seen}, a listed rule looked at in {looked}, edited in {changed}")
