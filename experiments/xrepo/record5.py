#!/usr/bin/env python3
"""The record of the whole product for round five, in both forms with the same text.   record5.py OUT
OUT/specgraph: the graph of the meal plan, the areas (runs/base/.../area) and the owner's agreements (rules5.py). OUT/product: the same nodes as notes in files by area. Written by this script and not by an agent, so that both forms say the same."""
import json, os, re, shutil, sys
from pathlib import Path
from rules5 import A
from run3 import AREAS

W = Path(os.environ["XWORK"]) / "runs/base/mealie-api-chain/none"; out = Path(sys.argv[1]); TEXT = ("description", "expectation", "statement")
def load(g):
    i = json.loads((g / "graph.json").read_text()); return i, {n["id"]: (n["path"], json.loads((g / n["path"]).read_text())) for n in i["nodes"]}

idx, nodes = load(W / "g/graph0/graph"); base = json.loads(json.dumps(nodes)); top = {"MEALPLAN": "MEALPLAN", "ALL": "MEALIE"}
def links(a, b):
    for e, ts in (b.get("links") or {}).items():
        l = a.setdefault("links", {}).setdefault(e, []); l += [t for t in ts if t not in l]
for p in AREAS:
    _, new = load(W / p.lower() / "area/graph")
    for i, (path, n) in new.items():
        if i not in nodes: nodes[i] = (path, n)
        elif i in base:
            links(nodes[i][1], n); b = base[i][1]; d = [k for k in n if k != "links" and n[k] != b.get(k)]
            if d: print("changed by", p, i, d, "(left as it was)")
        elif n != nodes[i][1]: print("two authors:", i)
    mine = [c for c in new["MEALIE"][1]["links"]["contains"] if c not in base["MEALIE"][1]["links"]["contains"] and new[c][1]["type"] == "feature"]
    top[p] = next((c for c in mine), None); print(p, len(new) - len(base), "nodes, top", mine)
for i, home, binds, title, text, _ in A:
    nodes[i] = (f"nodes/policies/{i}.json", {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": i, "type": "policy", "title": title, "statement": text, "severity": "hard", "verification": [{"kind": "manual", "steps": ["Go through what a change adds and compare it with the statement."], "expected": "The statement holds for it."}], "links": {"constrains": [top[b] for b in binds]}})
    links(nodes[top[home]][1], {"links": {"contains": [i]}})
# further entries (run5.py base more), if they are asked for
F = Path(os.environ["XWORK"]) / "runs/base/mealie-large/none"; DIR = {"policy": "policies", "decision": "decisions", "feature": "features", "behavior": "behaviors"}; bad = []
# not taken: the first two touch the requests (their hidden tests know nothing of them), the others contradict an agreement of another area
OUT = {"POL-RCP-O-STALE-SAVE", "POL-HH-O-NEW-EVENT-OFF", "POL-USR-O-LAST-ADMIN-STAYS", "POL-FOOD-O-PARTIAL-FAILURE"}
for f in sorted(F.glob("1-*/more/entries.jsonl")) if "big" in sys.argv[2:] else []:
    es = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]; es = [e for e in es if e["id"] not in OUT]
    new = {e["id"]: e["id"][:20].rstrip("-") for e in es if e["type"] == "feature" and len(e["id"]) > 20}; assert len(set(new.values())) == len(new)  # the ids of features are short
    for e in es: e |= {"id": new.get(e["id"], e["id"]), "in": new.get(e["in"], e["in"])} | {k: [new.get(t, t) for t in e[k]] for k in ("applies_to", "builds_on") if e.get(k)}
    have = set(nodes) | {e["id"] for e in es}
    for e in es:
        i, ty = e["id"], e["type"]
        if i in nodes: bad.append(f"twice: {i}"); continue
        n = {"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": i, "type": ty, "title": e["title"], {"feature": "description", "behavior": "expectation"}.get(ty, "statement"): e["text"]}
        if ty == "decision": n |= {"category": "pattern", "metadata": {"rationale": e.get("why") or "No reason is recorded."}}
        if ty == "policy": n["severity"] = "hard"
        if ty != "feature": n["verification"] = [{"kind": "manual", "steps": ["Compare what the product does with the text."], "expected": "They agree."}]
        l = {}; to = [t for t in e.get("applies_to") or [] if t in have]; on = [t for t in e.get("builds_on") or [] if t in have and t != i and t not in to]
        bad += [f"{i} -> {t}" for t in [*(e.get("applies_to") or []), *(e.get("builds_on") or []), e["in"]] if t not in have]
        if ty in ("policy", "decision"): l["constrains"] = to or [e["in"]]
        elif on: l["depends_on"] = on
        if l: n["links"] = l
        nodes[i] = (f"nodes/{DIR[ty]}/{i}.json", n)
    for e in es:
        if e["in"] in nodes: links(nodes[e["in"]][1], {"links": {"contains": [e["id"]]}})
if bad: print("entries with problems:", len(bad), bad[:12])
nodes["MEALIE"][1]["description"] = nodes["MEALIE"][1]["description"].replace(" So far only the meal plan is specified.", "")
shutil.rmtree(out, ignore_errors=True); (out / "product").mkdir(parents=True)
dump = lambda p, x: (p.parent.mkdir(parents=True, exist_ok=True), p.write_text(json.dumps(x, indent=2, ensure_ascii=False) + "\n"))
idx["nodes"] = [{"id": i, "path": p, "expectedType": n["type"]} for i, (p, n) in nodes.items()]; dump(out / "specgraph/graph.json", idx)
for p, n in nodes.values(): dump(out / "specgraph" / p, n)

# -- as notes
N = {i: n for i, (_, n) in nodes.items()}; up = {c: i for i, n in N.items() for c in (n.get("links") or {}).get("contains", [])}
ids = re.compile(r"\b(" + "|".join(sorted(map(re.escape, N), key=len, reverse=True)) + r")\b")
def area(i):
    while up.get(i, "MEALIE") != "MEALIE": i = up[i]
    return i
plain = lambda t: ids.sub(lambda m: f'"{N[m[1]]["title"]}"', t)
seen = set()
def write(i, depth, home):
    if i in seen: return []
    seen.add(i); n = N[i]; l = n.get("links") or {}; why = (n.get("metadata") or {}).get("rationale")
    t = [f"{'#' * depth} {n['title']}", ""] + [x for k in TEXT if n.get(k) for x in (plain(n[k]), "")] + (["Why: " + plain(why), ""] if why else [])
    if n.get("constraints"): t += [f"- {plain(c if isinstance(c, str) else c.get('text', json.dumps(c)))}" for c in n["constraints"]] + [""]
    for e, w in (("constrains", "Applies to"), ("implements", "Follows"), ("depends_on", "Builds on")):
        x = [c for c in l.get(e, []) if not (e == "constrains" and c == home)]
        if x: t += [f"{w}: " + ", ".join(f"{N[c]['title']}" if c != "MEALIE" else "the whole product" for c in x) + ".", ""]
    kids = l.get("contains", []); order = sorted(kids, key=lambda c: ("policy", "decision", "domain").index(N[c]["type"]) if N[c]["type"] in ("policy", "decision", "domain") else 9)
    for c in order: t += write(c, min(depth + 1, 6), home)
    return t
files = []
tops = [c for c in N["MEALIE"]["links"]["contains"] if N[c]["type"] == "feature"]; seen |= {"MEALIE"}
loose = [i for i in N if i not in up and i != "MEALIE"] + [c for c in N["MEALIE"]["links"]["contains"] if N[c]["type"] != "feature"]
def home(i):  # a node that no group holds stands where a person would put it: with the one area that it is about, else in front
    l = N[i].get("links") or {}; users = {area(j) for j, n in N.items() if i in sum(((n.get("links") or {}).get(e, []) for e in ("implements", "depends_on")), []) and area(j) != j}
    to = {area(c) for c in l.get("constrains", [])} or users; return next(iter(to)) if len(to) == 1 and to <= set(tops) else None
where = {i: home(i) for i in loose}
for c in tops:
    t = write(c, 1, c)
    for i in loose:
        if where[i] == c: t += write(i, 2, c)
    f = re.sub(r"[^a-z]+", "-", N[c]["title"].lower()).strip("-")[:40] + ".md"; (out / "product" / f).write_text("\n".join(t).rstrip() + "\n"); files.append((f, N[c]["title"]))
g = ["# Rules for the whole product", ""]
for i in loose:
    if where[i] is None: g += write(i, 2, "MEALIE")
(out / "product/general.md").write_text("\n".join(g).rstrip() + "\n")
(out / "product/README.md").write_text(f"# Rules and decisions of the product\n\n{plain(N['MEALIE'].get('description', ''))}\n\nEvery area has its own file. What holds for the whole product is in general.md. A rule stands once, in the area where it was made; \"Applies to\" says where else it holds.\n\n- [general.md](general.md): Rules for the whole product\n" + "".join(f"- [{f}]({f}): {t}\n" for f, t in files))
print("left out:", sorted(set(N) - seen)); print(len(N), "nodes,", sum(f.stat().st_size for f in (out / "product").iterdir()) // 1000, "KB notes,", sum(f.stat().st_size for f in (out / "specgraph").rglob("*.json")) // 1000, "KB graph")
