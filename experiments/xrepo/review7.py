#!/usr/bin/env python3
"""Round seven: the five passes of this round on the faults of round six again, on the lean form, and on mechanical faults that a script would find.   review7.py run <pr>/<variant>/<n>... | table
large/x, large/y, api/*, ui/*: as in review6.py. lean/x, lean/y: the same large pull requests with the record in the lean form. lean/m, large/n: mechanical faults only, in both forms."""
import concurrent.futures as cf, json, os, re, shutil, sys
import review6 as V, run6
from run2 import WORK, X, sh
G = "git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false"
SL, GE = "docs/product/shopping-lists.md", "docs/product/general.md"


def sub(t, f, a, b):
    s = (t / f).read_text(); assert s.count(a) == 1, (f, s.count(a), a[:90]); (t / f).write_text(s.replace(a, b))


def entry(t, f, title):
    """text of an entry with its heading"""
    s = (t / f).read_text(); m = re.search(rf"(?ms)^(#+) {re.escape(title)}\n.*?(?=^#|\Z)", s); assert m, title; return m[0]


def base(t): sh(f"git reset -q --hard HEAD~1", t, os.environ)


def lean(v):
    """The large pull request with the lean record: same code, its new entries without links and tests"""
    t = WORK / "review7" / f"lean-{v}"
    if t.exists(): return t
    src = V.tree("large", v if v in "xy" else "x"); tmp = WORK / "review7" / f"lean-{v}.tmp"; shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(src, tmp, symlinks=True)
    old, new = (sh(f"git show {r}:{SL}", tmp, os.environ)[1] for r in ("HEAD~1", "HEAD")); msg = sh("git log -1 --format=%s", tmp, os.environ)[1].strip()
    if v == "m":  # clean code: the pull request without the faults of x
        for f, a, b in [e for k in V.F["large/x"].values() for e in k[2]]: 
            if f != SL and b: sub(tmp, f, b, a)
        c = V.P["large"]; q, o = sh(f"git -C {(WORK / c['src']).resolve()} show {c['head']}:{V.TT} > {V.TT}", tmp, os.environ); assert not q, o
        new = sh(f"git -C {(WORK / c['src']).resolve()} show {c['head']}:{SL}", tmp, os.environ)[1]
    code = WORK / "review7" / "code"; shutil.rmtree(code, ignore_errors=True); shutil.copytree(tmp, code, ignore=shutil.ignore_patterns(".git", "product"), symlinks=True)
    clean = lambda s: re.sub(r"(?m)^(Tests|Builds on|Follows|Applies to): .*\n\n?", "", re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", s))
    base(tmp); shutil.rmtree(tmp / "docs/product"); shutil.copytree(WORK / "record7/lean", tmp / "docs/product"); sh(f"rm -rf .git; git init -q -b main; git add -A; {G} commit -qm Main", tmp, os.environ)
    sh(f"find . -mindepth 1 -maxdepth 1 ! -name .git ! -name docs -exec rm -rf {{}} +", tmp, os.environ); shutil.copytree(code, tmp, dirs_exist_ok=True, symlinks=True); shutil.rmtree(code)
    trips = clean(re.search(r"(?ms)^## Shopping trips\n.*?(?=^## )", new)[0]); s = (tmp / SL).read_text()
    s = s.replace("checks items off and orders them by label.", "checks items off, orders them by label and keeps what was bought on each trip."); k = "Deleting a user removes the lists they own."; assert s.count(k) == 1; s = s.replace(k, k + "\nThe trips of those lists stay.")
    k = "that names the items."; assert s.count(k) == 1; s = s.replace(k, k + "\nFinishing a trip sends one such event for the removed items, with the message that a trip was finished.")
    if v == "x": k = "anybody else gets 403."; assert s.count(k) == 1, s.count(k); s = s.replace(k, k + "\nFinishing a trip is open to every member.")
    if v == "m":
        (tmp / "docs/product/shopping-trips.md").write_text(re.sub(r"(?m)^#(#+)", r"\1", trips) + "\n## Finishing accepts an Idempotency-Key\n\nThe same user sending the same key for the same list again within 24 hours gets the first trip back.\nNothing is added a second time.\n\n## Trips of the same moment\n\nTrips that were finished at the same moment come in no fixed order.\n")
        (tmp / SL).write_text(s); e = entry(tmp, SL, "Unknown item ids are skipped"); s = s.replace(e, e.split("\n", 2)[2])  # heading lost
        g = (tmp / GE).read_text(); e = entry(tmp, GE, "A label set by hand on an item stays"); (tmp / GE).write_text(g.replace(e, ""))  # rule gone
        f = tmp / "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"; z = f.read_text(); m = re.search(r"(?ms)^def test_shopping_lists_delete_one\(.*?(?=^(?:def |@|class ))", z); assert m; f.write_text(z.replace(m[0], ""))
    else: k = re.search(r"(?m)^## (?!A list belongs)", s).start(); s = s[:k] + trips + s[k:]
    (tmp / SL).write_text(s); q, o = sh(f"git add -A; {G} commit -qm '{msg}'", tmp, os.environ); assert not q, o; tmp.rename(t); return t


def mech():
    """large/n: dead references and tests, in the form with links"""
    t = WORK / "review7/large-n"
    if t.exists(): return t
    tmp = WORK / "review7/large-n.tmp"; shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(V.tree("large", "x"), tmp, symlinks=True); c = V.P["large"]; src = (WORK / c["src"]).resolve()
    q, o = sh(f"git -C {src} archive {c['head']} | tar x -C .", tmp, os.environ); assert not q, o
    sub(tmp, SL, "## A repeated request adds only once\n", "## A repeated request adds once\n")  # renamed, references left
    f = tmp / "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"; z = f.read_text(); assert z.count("def test_shopping_lists_delete_one(") == 1; f.write_text(z.replace("def test_shopping_lists_delete_one(", "def test_deleting_a_list("))  # test renamed
    z = (tmp / V.TT).read_text(); m = re.search(r"(?ms)^def test_finish_is_all_or_nothing\(.*?(?=^def )", z); (tmp / V.TT).write_text(z.replace(m[0], ""))  # test gone that a new entry names
    e = entry(tmp, SL, "A list shows a recipe while unchecked items draw on it"); s = (tmp / SL).read_text().replace(e, ""); (tmp / SL).write_text(s)  # entry gone, references left
    (tmp / "docs/product/shopping-trips-api.md").write_text("# Calls for shopping trips\n\nPOST /lists/{id}/finish answers 200 with the trip, GET /trips 200 with a page of trips.\n\nTests: none, because the entries on trips name them.\n")  # not in the index
    q, o = sh(f"git add -A; {G} commit -q --amend --no-edit", tmp, os.environ); assert not q, o; tmp.rename(t); return t


def readme(v):
    """lean/<v> with the five passes in the README of the record, so that a reviewer needs nothing but a pointer to it"""
    t = WORK / "review7" / f"readme-{v}"
    if t.exists(): return t
    tmp = WORK / "review7" / f"readme-{v}.tmp"; shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(lean(v), tmp, symlinks=True); r = "docs/product/README.md"
    add = "\n## How changes are reviewed\n\n" + (X / "prompts/r7/passes.md").read_text().replace("{WHERE} describe", "These files describe")
    git = lambda c: sh(f"git {c}", tmp, os.environ)[1].strip(); head, msg = git("rev-parse HEAD^{tree}"), git("log -1 --format=%s")
    git("reset -q --hard HEAD~1"); (tmp / r).open("a").write(add); sh(f"git add -A; {G} commit -q --amend --no-edit", tmp, os.environ); git(f"read-tree -u --reset {head}"); (tmp / r).open("a").write(add)
    q, o = sh(f"git add -A; {G} commit -qm '{msg}'", tmp, os.environ); assert not q, o; assert "README" not in git("diff --stat HEAD~1"); tmp.rename(t); return t


def tree(pr, v): return readme(v) if pr == "readme" else lean(v) if pr == "lean" else mech() if v == "n" else V.tree(pr, v)


def review(a):
    pr, v, n = a.split("/"); n, _, m = n.partition("@"); p = V.P["large" if pr in ("lean", "readme") else pr]; s = run6.Flow("rv7", f"{p['case']}/passes{'@' + m if m else ''}/9-{pr}-{v}-{n}"); s.way, s.w = "passes", {}
    if (s.run / "review/review.json").exists(): return
    o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); shutil.copytree(tree(pr, v), o, symlinks=True)
    l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o); s.setup = lambda *_: None; rec = "The files in `docs/product/`" if p["record"].endswith("/") else "`docs/product.md`"
    how = (X / "prompts/r7/passes.md").read_text().replace("{WHERE} describe", rec + (" describe" if "files" in rec else " describes")) + "\n"
    if "files" not in rec: how = how.replace("they have to be true", "it has to be true").replace("keep all of them, also those", "keep all of its rules, also those")
    if pr == "readme": how = "`docs/product/README.md` says how changes are reviewed here.\n\n"
    s.agent("review", s.fill("r6/review-ask.md", HOW=how, REQUEST=(X / "cases" / p["req"]).read_text(), ENV=""), 3 if s.model == "sonnet" else 8); shutil.rmtree(o); l.unlink()


def table():
    for d in sorted((WORK / "runs/rv7").glob("*/*/*")):
        f = d / "review/review.json"
        if not f.exists(): continue
        r = json.loads((d / "review/result.json").read_text()); print(f"\n## {d.name[2:]} {d.parent.name} {r['cost_usd']:.2f} USD {r['minutes']} min")
        for y in json.loads(f.read_text())["findings"]: print(" -", y["severity"], y["file"].split("/")[-1], "|", y["what"][:230])


if __name__ == "__main__":
    if sys.argv[1] == "table": table()
    elif sys.argv[1] == "trees": [tree(*k.split("/")) for k in ("lean/x", "lean/y", "lean/m", "large/n")]
    else:
        def go(a):
            try: review(a)
            except (Exception, SystemExit): import traceback; traceback.print_exc(); print(a, "FAILED", flush=True)
        with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, sys.argv[2:]))
