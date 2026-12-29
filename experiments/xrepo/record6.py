#!/usr/bin/env python3
"""The large record of round five in the forms of round six.   record6.py OUT   (reads $XWORK/record5big/specgraph and the tests of mealie)
OUT/plain, OUT/links: docs/product with ordinary markdown links; `links` also names the tests of an entry. OUT/lat: the same entries as lat.md wants them. OUT/comments.json: where the `@lat:` comments go in the tests."""
import collections, json, os, re, shutil, sys
from pathlib import Path

W = Path(os.environ["XWORK"]); out = Path(sys.argv[1]); SRC = W / "src/mealie"; TEXT = ("description", "expectation", "statement")
N = {d["id"]: d for d in (json.loads(f.read_text()) for f in sorted((W / "record5big/specgraph/nodes").rglob("*.json")))}
order = [n["id"] for n in json.loads((W / "record5big/specgraph/graph.json").read_text())["nodes"]]; N = {i: N[i] for i in order}
links = lambda i, e: (N[i].get("links") or {}).get(e, [])
up = {c: i for i in N for c in links(i, "contains")}
ids = re.compile(r"\b(" + "|".join(sorted(map(re.escape, N), key=len, reverse=True)) + r")\b")
plain = lambda t: re.sub(r"(?<![`\w])\[([^\]`]+)\](?!\()", r"`[\1]`", ids.sub(lambda m: f'"{N[m[1]]["title"]}"', t))  # brackets in a text are no links


def top(i):
    while up.get(i, "MEALIE") != "MEALIE": i = up[i]
    return i


# -- tests that the areas' authors named, as functions that exist
src = {}
def tests(i):
    r = []
    for v in N[i].get("verification") or []:
        c = v.get("command") or ""; k = re.search(r"-k '?([^'\"]+)", c); words = re.split(r"\s+or\s+", k[1].strip()) if k else []
        for f, name in re.findall(r"(tests/\S+?\.py)((?:::\w+)*)", c):
            if not (src.setdefault(f, (SRC_TREE[f] if f in SRC_TREE else ""))): continue
            fn = re.findall(r"^\s*(?:async )?def (test_\w+)", src[f], re.M); want = name.split("::")[-1] if name else ""
            r += [(f, x) for x in fn if (x == want if want.startswith("test_") else any(w.strip() in x for w in words) if words else x == fn[0])][:3]
    return list(dict.fromkeys(r))[:4]


import io, subprocess, tarfile
rev = "210623eec28c25e32cde9381ddffc55d18bc6281"; tar = tarfile.open(fileobj=io.BytesIO(subprocess.run(["git", "-C", str(SRC), "archive", rev, "tests"], capture_output=True, check=True).stdout)); SRC_TREE = {m.name: tar.extractfile(m).read().decode() for m in tar if m.name.endswith(".py")}
base = (Path(__file__).parent / "bases/mealie-plan.patch").read_text()  # tests that came with the first request (copying the plan)
for m in re.finditer(r"^diff --git a/(tests/\S+\.py) b/\S+\nnew file.*?\n@@[^\n]*\n(.*?)(?=^diff --git|\Z)", base, re.M | re.S): SRC_TREE[m[1]] = "\n".join(l[1:] for l in m[2].splitlines() if l.startswith("+"))
T = {i: tests(i) for i in N}

# -- where every entry stands (as in record5.py)
tops = [c for c in links("MEALIE", "contains") if N[c]["type"] == "feature"]; loose = [i for i in N if i not in up and i != "MEALIE"] + [c for c in links("MEALIE", "contains") if N[c]["type"] != "feature"]
def home(i):
    users = {top(j) for j in N if i in links(j, "implements") + links(j, "depends_on") and top(j) != j}; to = {top(c) for c in links(i, "constrains")} or users
    return next(iter(to)) if len(to) == 1 and to <= set(tops) else None
where = {i: home(i) for i in loose}; seen = {"MEALIE"}
def tree(i, depth, h):
    if i in seen: return []
    seen.add(i); first = ("policy", "decision", "domain"); kids = sorted(links(i, "contains"), key=lambda c: first.index(N[c]["type"]) if N[c]["type"] in first else 9)
    return [(i, depth, h)] + [x for c in kids for x in tree(c, min(depth + 1, 6), h)]
files = {re.sub(r"[^a-z]+", "-", N[c]["title"].lower()).strip("-")[:40].strip("-"): (N[c]["title"], tree(c, 1, c) + [x for i in loose if where[i] == c for x in tree(i, 2, c)]) for c in tops}
files = {"general": ("Rules for the whole product", [x for i in loose if where[i] is None for x in tree(i, 2, "MEALIE")]), **files}

# -- one title once in a file
TITLE, FILE, PATH = {}, {}, {}
for f, (_, es) in files.items():
    used = {files[f][0].lower()} if f == "general" else set(); stack = [files[f][0]] if f == "general" else []
    for i, d, _ in es:
        t = N[i]["title"].replace("<>", "Not equal"); t = t if t.lower() not in used else f"{t}: {TITLE[up[i]].lower()}"; assert t.lower() not in used, t
        used.add(t.lower()); TITLE[i], FILE[i] = t, f; stack = stack[:d - 1] + [t]; PATH[i] = "#".join(stack)
slug = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
prose = lambda n: ([plain(n[k]) for k in TEXT if n.get(k)], plain((n.get("metadata") or {}).get("rationale") or ""), [plain(c if isinstance(c, str) else c.get("text", json.dumps(c))) for c in n.get("constraints") or []])


def lead(t):
    """lat wants an opening paragraph of at most 250 characters."""
    if len(t) <= 245: return [t]
    k = max((m.end() for m in re.finditer(r"[.!?]\s+(?=[A-Z/`])", t) if m.end() <= 245), default=0) or max(m.end() for m in re.finditer(r"[,;:]\s+", t) if m.end() <= 245)
    return [t[:k].strip(), t[k:].strip()]


# -- `rules`: what binds new work apart from how things work today
RULE = ("policy", "decision", "domain")
def spot(way, i):
    """(file, heading) of an entry"""
    return (FILE[i] if way not in ("rules", "ruleshere") or N[i]["type"] in RULE or FILE[i] == "general" or i in tops else f"details/{FILE[i]}"), TITLE[i]


def rules_files():
    out = {}
    for f, (t, es) in files.items():
        if f == "general": out[f] = (t, es); continue
        out[f] = (t, [es[0]] + [(i, 2, h) for i, d, h in es[1:] if N[i]["type"] in RULE]); out[f"details/{f}"] = (f"{t}: how it works today", [(i, max(2, d), h) for i, d, h in es[1:] if N[i]["type"] not in RULE])
    return out


def from_elsewhere(way, f, files):
    """`here`: the rules of other files that say they hold here, listed where whoever works here reads"""
    g = f.removeprefix("details/")
    if g != f: return []
    to = lambda c: "general" if c == "MEALIE" else FILE[c]
    x = [i for h in files for i, _, _ in files[h][1] if FILE[i] != g and any(to(c) == g for c in links(i, "constrains"))]
    return list(dict.fromkeys(x))


# -- round seven: `lean`: a rule that binds more than one area stands in general.md, nothing refers to anything, one sentence per line
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z`/\"“'(])")
def lean(link=False):
    far = {i for f in files for i in from_elsewhere("here", f, files)}; name = {f: f"[{t}]({f}.md)" if link else t for f, (t, _) in files.items()}; new = {}
    def entry(i, d, to=None):
        text, why, cs = prose(N[i]); out = [f"{'#' * d} {TITLE[i]}", ""]
        for t in text + (["Why: " + why] if why else []): out += [*SENT.split(t), ""]
        if cs: out += [f"- {c}" for c in cs] + [""]
        return out + ([f"Holds in: {to}.", ""] if to else [])
    out = [f"# {files['general'][0]}", "", "## In every area", ""]
    for i, d, h in files["general"][1]: out += entry(i, min(d + 1, 6))
    for f in files:
        for i, d, h in files[f][1]:
            if i in far and "MEALIE" in links(i, "constrains"): out += entry(i, 3)
    out += ["## In several areas", ""]
    for f in files:
        for i, d, h in files[f][1]:
            if i in far and "MEALIE" not in links(i, "constrains"): out += entry(i, 3, (", " if link else "; ").join(dict.fromkeys(name[g] for g in [f] + [FILE[c] for c in links(i, "constrains") if FILE[c] != "general"])))
    new["general"] = out
    for f in files:
        if f != "general": new[f] = [x for i, d, h in files[f][1] if i not in far for x in entry(i, d)]
    return {f: "\n".join(o).rstrip() + "\n" for f, o in new.items()}


def render(way, f, files=files):
    out = [f"# {files[f][0]}", ""] + (["Rules that hold in every area.", ""] if way == "lat" else []) if f == "general" or f.startswith("details/") else []
    def ref(c):
        if way == "lat": return f"[[{FILE[c]}#{PATH[c]}|{TITLE[c]}]]"
        to = spot(way, c)[0]; return f"[{TITLE[c]}](" + ("" if to == f else os.path.relpath(to, os.path.dirname(f) or ".") + ".md") + ("" if c in tops else "#" + slug(TITLE[c])) + ")"
    for i, d, h in files[f][1]:
        text, why, cs = prose(N[i]); out += [f"{'#' * d} {TITLE[i]}", ""]
        if way == "rich": text = ["\n".join(SENT.split(t)) for t in text]; why = "\n".join(SENT.split(why))
        for t in text: out += [y for x in (lead(t) if way == "lat" else [t]) for y in (x, "")]
        if why: out += ["Why: " + why, ""]
        if cs: out += [f"- {c}" for c in cs] + [""]
        for e, w in () if way == "bare" else (("constrains", "Applies to"), ("implements", "Follows"), ("depends_on", "Builds on")):
            x = [c for c in links(i, e) if not (e == "constrains" and c == h)]
            if x: out += [f"{w}: " + ", ".join("the whole product" if c == "MEALIE" else ref(c) for c in x) + ".", ""]
        if way in ("links", "rules", "here", "ruleshere", "rich") and T[i]: out += ["Tests: " + ", ".join(f"[{t}]({'../' * (2 + f.count('/'))}{p})" for p, t in T[i]), ""]
    if way in ("here", "ruleshere", "rich") and (x := from_elsewhere(way, f, files)):
        k = next(n for n, l in enumerate(out) if l.startswith("## ")); out[k:k] = ["Also holds here:", "", *[f"- {ref(i)}" for i in x], ""]
    return "\n".join(out).rstrip() + "\n"


ABOUT = plain(N["MEALIE"]["description"]); HOW = (Path(__file__).parent / "prompts/r6/how").glob("*.md"); HOW = {p.stem: p.read_text() for p in HOW}
shutil.rmtree(out, ignore_errors=True)
WAYS = sys.argv[2:] or ("plain", "links", "lat")
for way in WAYS:
    d = out / way; d.mkdir(parents=True); fs = rules_files() if way in ("rules", "ruleshere") else files
    if way in ("rules", "ruleshere"): (d / "details").mkdir()
    if way in ("lean", "final"):
        for f, t in lean(way == "final").items(): (d / f"{f}.md").write_text(t)
    else:
        for f in fs: (d / f"{f}.md").write_text(render(way, f, fs))
    if way == "lat": (d / "lat.md").write_text(f"# Rules and decisions of the product\n\n{ABOUT.split('. ')[0]}.\n\n" + "\n".join(f"- [[{f}]] — {t}" for f, (t, _) in files.items()) + "\n")
    elif way == "final": (d / "README.md").write_text(f"# Rules and decisions of the product\n\n{ABOUT}\n\n{HOW[way]}")
    else: (d / "README.md").write_text(f"# Rules and decisions of the product\n\n{ABOUT}\n\n" + "\n".join(f"- [{t}]({f}.md)" + (f", [details](details/{f}.md)" if way in ("rules", "ruleshere") and f != "general" else "") for f, (t, _) in files.items()) + "\n\n" + HOW[way])
(out / "comments.json").write_text(json.dumps([{"file": T[i][0][0], "test": T[i][0][1], "ref": f"{FILE[i]}#{PATH[i]}"} for i in N if T[i]], indent=1))
print("left out:", sorted(set(N) - seen), len(N), "entries,", sum(map(bool, T.values())), "with tests;", {w: sum(p.stat().st_size for p in (out / w).rglob("*.md")) // 1000 for w in WAYS}, "KB")
