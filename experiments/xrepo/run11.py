#!/usr/bin/env python3
"""Many user stories, beside the rules or apart.   run11.py write N... | ...   Needs XWORK, and XNEW = the checkout with the new ursus"""
import json, os, random, re, shutil, sys, threading
from pathlib import Path
import run9
from run9 import NEW, WORK, X, Repo, many, sh, ur
Q = lambda n: (X / "prompts/r11" / n).read_text(); C = X / "cases/stories"; LOCK = threading.Lock(); README = ""; RND = "r11" + os.environ.get("XTAG", "")
BASE = (Repo("r9", "mealie-md/separate/0-1").ws / "w").resolve()
PARTS = [["accounts"], ["cooking/recipes/comments-ratings-sharing", "cooking/recipes/cookbooks-organizers"], ["cooking/recipes/importing", "cooking/recipes/recipe-basics", "cooking/recipes/general.md"],
         ["cooking/shopping-lists", "cooking/meal-plan", "cooking/foods-units-labels"], ["cooking/households", "cooking/public-access", "cooking/general.md", "general.md"]]


def base(s, code=True):
    s.setup = lambda *_: None; o = s.fresh(); r = sh(f"git -C {BASE} archive HEAD {'' if code else 'docs'} | tar x -C {o}", "/"); assert not r.returncode, r.stderr; return o


def write(*a):
    def one(n):
        s = Repo("r11w", f"levels/x/0-{n}")
        if (s.run / "write/result.json").exists(): return
        base(s, False); s.repo(); s.agent("write", Q("write.md").replace("{FILES}", ", ".join(f"`product/{p}`" for p in PARTS[int(n) - 1])), 3)
    many(one, a)


def rd(old, new): 
    global README
    assert README.count(old) == 1, old; README = README.replace(old, new)


def goals(d):
    """{story: file} of a spec, whatever its layout"""
    out = {}
    for p in sorted(Path(d).rglob("*.md")):
        lvl = ""
        for l in p.read_text().split("\n") if p.name not in ("README.md", "open.md") else []:
            if l.startswith("## "): lvl = l[3:].strip()
            elif lvl == "Goals" and l.strip() and not l.startswith("#"): out.setdefault(l.strip().removeprefix("- "), []).append(str(p.relative_to(d)))
    return out


def layout(o, way):
    """The same stories in both layouts; planted ones stand at a random place among those of their subject"""
    global README
    d = o / "docs/spec"; S = {k: list(v) for k, v in json.loads((C / "stories.json").read_text()).items()}; pl = json.loads((C / "planted.json").read_text()); g = random.Random(11)
    for f, t in [r[k] for r in pl["requests"].values() for k in ("near", "far")] + pl["unserved"] + pl["comments"]: S[f].insert(g.randrange(len(S[f]) + 1), t)
    for f in ("docs/spec/README.md", "ci/check-spec.sh"): shutil.copy(NEW / f, o / f)
    for f, v in S.items():
        p = d / "product" / f; t = p.read_text(); assert t.count("\n## Rules\n") == 1, f; new = "\n\n".join(v)
        if "\n## Goals\n" in t: h, r = t.split("\n## Rules\n"); t = h.rstrip() + "\n\n" + new + "\n\n## Rules\n" + r
        else: t = t.replace("\n## Rules\n", "\n## Goals\n\n" + new + "\n\n## Rules\n")
        p.write_text(t)
    if way == "beside": return
    for p in sorted((d / "product").rglob("*.md")):
        t = p.read_text()
        if "\n## Goals\n" not in t: continue
        h, r = t.split("\n## Goals\n"); gs, r = r.split("\n## Rules\n"); p.write_text(h + "\n## Rules\n" + r); f = p.relative_to(d / "product"); up = f.parent
        kids = any(q.is_dir() for q in p.parent.iterdir()); q = d / "stories" / (up / "general.md" if kids else up.with_suffix(".md")); q.parent.mkdir(parents=True, exist_ok=True)
        name = "All of it" if p.name == "general.md" else re.sub("^# *(Rules for )?", "", t.split("\n")[0]).strip()
        if not q.exists(): q.write_text("# Stories: " + (str(up).split("/")[-1].replace("-", " ") if str(up) != "." else "the whole product") + "\n\n## Goals\n")
        body = f"\n### {name[0].upper() + name[1:]}\n\n{gs.strip()}\n"; x = q.read_text(); i = x.index("## Goals\n") + 9; q.write_text(x[:i] + body + x[i:] if p.name == "general.md" else x + body)
    README = (d / "README.md").read_text()
    rd("| who wants what, and what for | `product/`, under `## Goals` |", "| who wants what, and what for | `stories/`, under `## Goals` |")
    if "This prints them all" in README: rd("This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`", "They are all in `stories/`: read each file there.")
    rd("- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too.", "- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject.")
    rd("on the way from `product/` and from `technical/` down to your subject, and the files of your subject.", "on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.")
    rd("A goal is one sentence. Any other entry", "A goal is one sentence, under the heading of its subject. Any other entry"); rd("In `product/` a user would", "In `product/` and `stories/` a user would"); rd("The owner reads what changed in `product/`", "The owner reads what changed in `product/`, in `stories/`")
    (d / "README.md").write_text(README); c = (o / "ci/check-spec.sh"); t = c.read_text()
    for a, b in (('wrong="$(levels product Goals Rules)$(levels', 'wrong="$(levels product Rules Rules)$(levels stories Goals Goals)$(levels'), ('Goals and Rules in product/,', 'Goals in stories/, Rules in product/,'), ('! -path "$SPEC/product/*"', '! -path "$SPEC/product/*" ! -path "$SPEC/stories/*"'), ("Neither in product/ nor", "Neither in stories/ nor in product/ nor")): assert t.count(a) == 1, a; t = t.replace(a, b)
    c.write_text(t)


def app(o, where):
    """The four agreements, with the detail in the entry or in an appendix (one of them in the glossary)"""
    d = o / "docs/spec"
    for k, v in json.loads((C / "appendix.json").read_text()).items():
        p = d / "product" / v["file"]; t = p.read_text().rstrip() + "\n"; rows = "\n".join(v["rows"]); own = "term" in v
        if where == "inline": t += f"\n### {v['head']}\n\n{v['main']}\n" + ("" if own else "\n") + rows + "\n"
        elif own: t += f"\n### {v['head']}\n\nA household can have [guests](../../../glossary.md#guest).\n"; (d / "glossary.md").write_text(f"# Glossary\n\n## Terms\n\n### Flatmate\n\nA member of a household whose people aren't a family. Has the same rights as every member.\n\n### Guest\n\n{rows}\n\n### Kitty\n\nThe money that flatmates put together for shopping. The product only knows it from what people write.\n")
        else: t += f"\n### {v['head']}\n\n{v['main']}\n[The table]({'#' + v['part'].lower().replace(' ', '-')}) has all of them.\n\n## Appendix\n\n### {v['part']}\n\n{rows}\n"
        p.write_text(t)


def ci(o, b): r = sh(f"sh ci/check-spec.sh {b}", o); return r.returncode, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not re.match(r"Finding|Linting|Summary|markdownlint-cli2 v|🔍|$", l))[:500]


APP = json.loads((C / "appendix.json").read_text())
TASK = {k: ("say", v["say"]) for k, v in json.loads((C / "planted.json").read_text())["requests"].items()} | {k: ("say", v["say"]) for k, v in APP.items()}


def do(*a):
    """WAY-N/TASK"""
    def one(x):
        w, t = x.split("/"); way, n = w.split("-"); s = Repo(RND, f"levels/{way}_{t}/0-{n}")
        if (s.run / "do/result.json").exists(): return
        o = base(s)
        with LOCK: layout(o, "beside" if way in ("inline", "appendix") else way)
        if way in ("inline", "appendix"): app(o, way)
        s.repo(); s.skills(); s.git("commit -q --amend --no-edit"); st = goals(o / "docs/spec")
        if os.environ.get("XDRY"):
            print(x, ci(o, "HEAD"), len(st), sum(map(len, st.values())), "largest", max((p.stat().st_size, p.name) for p in (o / "docs/spec").rglob("*.md")), flush=True); shutil.copytree(o / "docs/spec", s.run / "start", dirs_exist_ok=True); return
        s.git("switch -qc change"); p = Q("say.md").replace("{REQUEST}", TASK[t][1]) if t in TASK else Q(t + ".md"); s.agent("do", p.replace("{WHERE}", "`product/cooking/recipes/`, its folders included" if way == "beside" else "`stories/cooking/recipes/`"), 5)
        if t != "unserved": s.commit(s.run / "do")
        d = s.run / "do"; s.git(f"diff main HEAD > {d}/change.patch"); s.git(f"log --format=%h%n%B%n --stat main..HEAD > {d}/log.txt"); now = goals(o / "docs/spec"); q = o / "docs/spec/open.md"; op = q.read_text() if q.exists() else ""
        (d / "stories.json").write_text(json.dumps({"added": {k: v for k, v in now.items() if k not in st}, "gone": {k: v for k, v in st.items() if k not in now}, "twice": {k: v for k, v in now.items() if len(v) > 1}, "open": op}, indent=1, ensure_ascii=False)); print(x, ci(o, "main"), "added", len(now.keys() - st.keys()), "gone", len(st.keys() - now.keys()), "open", op.count("\n## "), flush=True); shutil.rmtree(o)
    many(one, a)


def judge(*a):
    """One reader per request, all versions under names that say nothing, without file names and layout"""
    pl = json.loads((C / "planted.json").read_text())["requests"]; ALL = os.environ.get("XWAYS", "beside-1 beside-2 apart-1 apart-2").split()
    def one(t):
        s = Repo("r11j" + os.environ.get("XTAG", ""), f"levels/x_{t}/0-1"); s.setup = lambda *_: None
        if (s.run / "judge/result.json").exists(): return
        o = s.fresh(); v = [w for w in ALL if (Repo(RND, f"levels/{w.split('-')[0]}_{t}/0-{w.split('-')[1]}").run / 'do/stories.json').exists()]; random.Random(t).shuffle(v); key = {}
        for i, w in enumerate(v):
            way, n = w.split("-"); d = Repo(RND, f"levels/{way}_{t}/0-{n}").run / "do"; k = chr(97 + i); key[k] = w; ls = [l for l in (d / "change.patch").read_text().split("\n") if re.match(r"[+-](?![+-]{2} )", l) and l[1:].strip()]
            cut = (d / "stories.json").read_text(); op = json.loads(cut)["open"]; ls = [l for l in ls if l[1:].strip() not in op]
            fin = re.sub(r"\(?`?[\w./-]*\.md`?\)?|`?(stories|product)/[\w/-]*`?", "(a file)", json.loads((d / "result.json").read_text())["final"]); (o / f"{k}.md").write_text("# Added (+) and removed (-)\n\n" + "\n".join(ls) + "\n\n# Questions to the owner\n\n" + (op or "None.") + "\n\n# Message to the owner\n\n" + fin + "\n")
        s.repo(); (s.run / "key.json").write_text(json.dumps(key)); s.agent("judge", Q("judge.md").replace("{REQUEST}", pl[t]["say"]).replace("{NEAR}", pl[t]["near"][1]).replace("{FAR}", pl[t]["far"][1]).replace("{LAST}", chr(96 + len(v))), 2)
    many(one, a or list(pl))


def table(*a):
    import collections; T = collections.defaultdict(dict)
    for p in sorted((WORK / ("runs/r11j" + os.environ.get("XTAG", "")) / "levels").glob("x_*/0-1")):
        k = json.loads((p / "key.json").read_text()); J = json.loads((p / "judge/judge.json").read_text())
        for q, w in k.items():
            for n, e in (("1", "near"), ("2", "far")): T[w][p.parent.name[2:], e] = J[q][n]
    for w in sorted(T): print(w, {e: dict(collections.Counter(v[0] for (t, x), v in T[w].items() if x == e)) for e in ("near", "far")}, "broken:", [k for k, v in T[w].items() if v[0] == "broken"])
    if a: [print(w, *k, v) for w in sorted(T) for k, v in sorted(T[w].items())]


def judge1(*a):
    """The same for the four agreements"""
    import collections; T = collections.defaultdict(list)
    def one(t):
        s = Repo("r11j" + os.environ.get("XTAG", ""), f"levels/x_{t}/0-1"); s.setup = lambda *_: None
        if not (s.run / "judge/result.json").exists():
            o = s.fresh(); v = ["inline-1", "inline-2", "appendix-1", "appendix-2"]; random.Random(t).shuffle(v); key = {}
            for i, w in enumerate(v):
                way, n = w.split("-"); d = Repo(RND, f"levels/{way}_{t}/0-{n}").run / "do"; k = chr(97 + i); key[k] = w; op = json.loads((d / "stories.json").read_text())["open"]
                ls = [l for l in (d / "change.patch").read_text().split("\n") if re.match(r"[+-](?![+-]{2} )", l) and l[1:].strip() and l[1:].strip() not in op]
                (o / f"{k}.md").write_text("# Added (+) and removed (-)\n\n" + "\n".join(ls) + "\n\n# Questions to the owner\n\n" + (op or "None.") + "\n\n# Message to the owner\n\n" + json.loads((d / "result.json").read_text())["final"] + "\n")
            s.repo(); (s.run / "key.json").write_text(json.dumps(key)); s.agent("judge", Q("judge-one.md").replace("{REQUEST}", APP[t]["say"]).replace("{NEED}", APP[t]["need"]).replace("{LAST}", "d"), 2)
        k = json.loads((s.run / "key.json").read_text()); J = json.loads((s.run / "judge/judge.json").read_text())
        for q, w in k.items(): T[w.split("-")[0]].append((t, w, J[q][0], J[q][1][:230]))
    many(one, list(APP))
    for w in T: print(w, dict(collections.Counter(x[2] for x in T[w]))); [print("   ", *x) for x in sorted(T[w])]


if __name__ == "__main__": ur(); globals()[sys.argv[1]](*sys.argv[2:])
