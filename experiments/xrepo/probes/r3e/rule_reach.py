"""Do the rules that a session found in the graph reach the nodes it added?   rule_reach.py URSUS RULE,RULE... ROUND...
For each API session from step 2 on: does the rule bind none, some or all of the nodes that are new in the graph at the end of the session (`ursus context NEW... --titles`)?
Needs the graphs after every step, which export.py leaves out. Rules, features and layers don't count as new nodes. Says what the graphs say, not whether a rule should have been linked."""
import glob, json, os, re, subprocess, sys
os.chdir(os.environ["XWORK"] + "/runs")
def nodes(g): return {os.path.basename(p)[:-5]: json.load(open(p))["type"] for p in glob.glob(g + "/nodes/*/*.json")}
ursus, rules = sys.argv[1], sys.argv[2].split(",")
for rnd in sys.argv[3:]:
    t = {r: dict(none=0, some=0, all=0, gone=0) for r in rules}; missed = []
    for flow in sorted(glob.glob(rnd + "/*api-chain/graph/*")):
        for k in range(2, 6):
            old, now = nodes(f"{flow}/s{k-1}/graph"), nodes(f"{flow}/s{k}/graph")
            new = [n for n in now if n not in old and now[n] not in ("policy", "decision", "domain", "feature", "layer")]
            out = subprocess.run([ursus, "context", *new, "--titles", "-g", f"{flow}/s{k}/graph"], capture_output=True, text=True, check=True).stdout
            bind, _, none = out.partition("Rules that bind none of them")
            for r in rules:
                m = re.search(rf"^.*\b{r}\b.*$", none, re.M)
                b = re.search(rf"^.*\b{r}\b.*\n?.*$", bind.split("Rules that bind them")[-1], re.M)
                w = "gone" if r not in now else "none" if m else "all" if b and "all of them" in b[0] else "some" if b else "?"
                t[r][w] = t[r].get(w, 0) + 1
                if w == "none": missed.append(f"{flow[-1]}/s{k} {r}")
    print(rnd, t, "\n   none:", missed)
