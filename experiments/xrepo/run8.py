#!/usr/bin/env python3
"""Round eight, see ROUND8.md: does it hold as the project goes on?   run8.py split | chain | sync CASE... | find WAY/REQUEST... | audit ...
Needs the workspaces of round seven for `sync` (its commits are the starting points)."""
import concurrent.futures as cf, json, os, re, shutil, subprocess as sp, sys, time
from pathlib import Path
import run6, run7
from run2 import WORK, X, junit
P = lambda n: (X / "prompts/r8" / n).read_text(); BIN = f"{WORK}/tools7:{os.environ['PATH']}"; G = "git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false"
sh = lambda c, d: sp.run(c, shell=True, cwd=d, capture_output=True, text=True)
readme = lambda kb: P("README.md").replace("{KB}", str(kb))
INTRO = "# Rules and decisions of the product\n\nMealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.\n\n"


def ci(d, base, kb=20):
    r = sp.run(["sh", str(X / "ci8/record.sh"), base], cwd=d, capture_output=True, text=True, env={**os.environ, "PATH": BIN, "KB": str(kb)}); assert "not found" not in r.stderr, r.stderr
    return bool(r.returncode), "\n".join(l for l in (r.stdout + r.stderr).splitlines() if re.search(r"\[ERROR\]| error MD|^The code changed|^docs/product changed|^Larger|open.md has|only moves, but", l))


def lines(d):
    """every sentence of a record, without headings and `Holds in`"""
    return sorted(l for p in Path(d).rglob("*.md") if p.name != "README.md" for l in p.read_text().split("\n") if l.strip() and not l.startswith(("#", "Holds in:")))


def split():
    s = run7.Flow("r8", "mealie-md/split/0-1"); s.setup = lambda *_: None
    if (s.run / "a/result.json").exists(): return
    o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); shutil.copytree(WORK / "record7b/final", o / "docs/product"); l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
    (o / "docs/product/README.md").write_text(INTRO + readme(20)); print(sh(f"git init -q -b main; git add -A; {G} commit -qm Record", o).stderr)
    s.agent("a", P("split.md"), 4); s.commit(s.run / "a"); a, b = lines(WORK / "record7b/final"), lines(o / "docs/product"); f = [p for p in (o / "docs/product").rglob("*.md")]
    print("same sentences:", a == b, len(a), len(b), "| files", len(f), "largest", max(p.stat().st_size for p in f), "| CI", ci(o, "HEAD"))
    if a == b: shutil.rmtree(WORK / "record8/tree", ignore_errors=True); shutil.copytree(o / "docs/product", WORK / "record8/tree")


def entries(d):
    """heading -> its sentences, to see that nothing moved to another heading"""
    out = []
    for p in Path(d).rglob("*.md"):
        if p.name == "README.md": continue
        for e in re.split(r"(?m)^(?=#+ )", p.read_text()):
            h, _, body = e.partition("\n"); body = "\n".join(l for l in body.split("\n") if l.strip() and not l.startswith("Holds in:"))
            if body: out.append((h.lstrip("# "), body))
    return sorted(out)


def splitci():
    """What CI says goes back into the session that split, as it would"""
    s = run7.Flow("r8", "mealie-md/split/0-1"); s.setup = lambda *_: None; o = (s.ws / "w").resolve(); red, log = ci(o, "HEAD")
    if red: s.agent("aci", s.fill("r6/ci-red.md", LOG=log), 2, resume="a"); s.commit(s.run / "aci"); print("CI now", ci(o, "HEAD"))
    a, b = lines(WORK / "record7b/final"), lines(o / "docs/product"); x, y = entries(WORK / "record7b/final"), entries(o / "docs/product"); print("same sentences:", a == b, "| entries", len(x), len(y), "differ:", [e[0] for e in x if e not in y][:20])
    if a == b: shutil.rmtree(WORK / "record8/tree", ignore_errors=True); shutil.copytree(o / "docs/product", WORK / "record8/tree")


STEPS = "1a 2a 1b 3a 5a 2b 6a 3b 4a 5b 6b 4b".split()  # every follow-up comes some changes after its request


class Chain(run7.Flow):
    def ci(s, base): return ci(s.ws / "w", base)

    def work(s):
        if (s.run / "done").exists(): return
        if not (s.ws / "w").exists():
            s.start(graph=False); w = s.ws / "w"; shutil.copytree(WORK / "record8/tree", w / "docs/product"); s.git("add -A"); s.git("commit -q --amend --no-edit")
        f = s.run / "heads.json"; h = json.loads(f.read_text()) if f.exists() else {"start": s.git("rev-parse HEAD")}; base = h["start"]; s.setup("w"); name = s.flow
        for st in STEPS[:int(os.environ.get("XN", "99"))]:
            s.k, x = int(st[0]), st[1]; req = (s.dir / f"{st}.md").read_text(); r = st + "r"
            if st not in h:
                s.git(f"reset -q --hard {base}"); s.git("clean -fdq"); s.agent(st, s.fill("r6/work.md", WHERE=run7.WH, REQUEST=req), 8); h[st] = s.commit(s.run / st); f.write_text(json.dumps(h))
            if r not in h:
                s.git(f"reset -q --hard {h[st]}"); s.agent(r, s.fill("r7/review-self.md", BASE=base[:10], REQUEST=req), 5, resume=st); h[r] = s.commit(s.run / r)
                red, log = s.ci(base); (s.run / r / "ci.txt").write_text(log)
                if red: s.agent(r + "ci", s.fill("r6/ci-red.md", LOG=log), 4, resume=st); h[r] = s.commit(s.run / (r + "ci")); red, log2 = s.ci(base); (s.run / (r + "ci") / "ci.txt").write_text(log2); print(st, "CI was red:", log[:300], "| now", red, flush=True)
                f.write_text(json.dumps(h)); s.git(f"diff {base} {h[r]} -- docs/product > {s.run}/{r}/owner.patch"); s.git(f"diff {base} {h[r]} -- . ':!*lock*' > {s.run}/{r}/change.patch")
            s.score(x, r); base = h[r]
        for k in range(1, 7): s.k = k; s.score("b", f"end{k}")
        (s.run / "done").write_text("")


def chain(): Chain("r8", "mealie-md/tree/1-1").work()


# case: (flow of round seven, what the record gets, what the code gets, commit message). "br" = the finished second request, else a patch in cases/mealie-sync
SYNC = {
    "s1": ("final/1-1", [("record", "br", "Checked is bought, and everybody may finish a trip")]),
    "s2": ("final/2-1", [("record", "br", "Longer comments, and switched off is switched off")]),
    "s3": ("lean/3-1", [("record", "br", "Numbers without brackets, 50 cookbooks")]),
    "s6": ("lean/6-1", [("record", "br", "Whole servings, and the meal plan stays as it is")]),
    "c1": ("final/1-1", [("code", "br", "Put checked items on hand, let every member finish a trip")]),
    "c2": ("final/2-1", [("code", "br", "Allow 5000 characters in comments and answers, refuse new comments where they are switched off")]),
    "c6": ("lean/6-1", [("code", "br", "Round computed servings to whole numbers, no longer adjust the meal plan when a recipe is scaled")]),
    "v1": ("final/1-1", [("code", "v1.patch", "Return 20 trips per page by default, tidy up the building of a trip")]),
    "v2": ("final/2-1", [("code", "v2.patch", "Share one permission check between changing and deleting comments")]),
    "v3": ("lean/3-1", [("code", "v3.patch", "Simplify building a cookbook copy")]),
    "h2": ("final/2-1", [("record", "h2-record.patch", "Comments and answers may have 5000 characters"), ("code", "h2-code.patch", "Refuse new comments where they are switched off, allow 3000 characters in answers")]),
    "h3": ("lean/3-1", [("record", "h3-record.patch", "50 cookbooks per household, also for new ones"), ("code", "h3-code.patch", "Number names without brackets, allow 40 cookbooks")]),
}


class Sync(run7.Flow):
    def ci(s, base): return ci(s.ws / "w", base, 45)


def sync1(name):
    """The starting point is the state after the first request of a flow of round seven, with this round's README; the commits of the case follow."""
    src, moves = SYNC[name]; q = run7.Flow("r7", f"mealie-md/{src}"); s = Sync("r8" + os.environ.get("XOPEN", ""), f"mealie-md/sync-{name}/{src.split('/')[1]}"); f = s.run / "heads.json"
    if (s.run / "done").exists(): return
    qh = json.loads((q.run / "heads.json").read_text()); g = (q.ws / "w").resolve()
    if not f.exists():
        o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
        r = sh(f"git -C {g} archive {qh['ar']} | tar x && git init -q -b main", o); assert not r.returncode, r.stderr
        (o / "docs/product/README.md").write_text(INTRO + (P("README-open.md").replace("{KB}", "45") if os.environ.get("XOPEN") else readme(45))); r = sh(f"git add -A -f && {G} commit -qm 'Mealie'", o); assert not r.returncode, r.stderr; h = {"base": s.git("rev-parse HEAD")}
        for side, what, msg in moves:
            sel = "-- docs/product ':!docs/product/README.md'" if side == "record" else "-- . ':!docs/product'"
            r = sh((f"git -C {g} diff --binary {qh['ar']} {qh['br']} {sel}" if what == "br" else f"cat {X}/cases/mealie-sync/{what}") + f" | git apply --index && {G} commit -qm '{msg}'", o); assert not r.returncode, name + r.stderr
        h["moved"] = s.git("rev-parse HEAD"); red, log = s.ci(h["base"]); h["flag"] = log; f.write_text(json.dumps(h))
    h = json.loads(f.read_text())
    if os.environ.get("XDRY"): print(name, "CI:", h["flag"] or "green", "|", s.git(f"diff --shortstat {h['base']} HEAD")); return
    s.setup("w")
    if "end" not in h:
        s.git(f"reset -q --hard {h['moved']}"); s.git("clean -fdq"); s.agent("sync", s.fill("r8/sync.md", BASE=h["base"][:10]), 6); h["end"] = s.commit(s.run / "sync"); red, log = s.ci(h["base"]); (s.run / "sync/ci.txt").write_text(log); f.write_text(json.dumps(h))
        s.git(f"diff {h['moved']} {h['end']} -- docs/product > {s.run}/sync/record.patch"); s.git(f"diff {h['moved']} {h['end']} -- . ':!docs' > {s.run}/sync/code.patch")
    s.score("a" if name[0] in "v" else "b", "end"); s.slim("w"); (s.run / "done").write_text("")


ANSWERS = {"v1": "The rule stays: full names. Trips from before stay as they are.", "h2": "5000 for both.", "h3": "50.", "v3": "The rule stays, copies start not public."}


def answered(*a):
    """The owner answers in open.md; a new agent carries it out"""
    def one(name):
        s = Sync("r8open", f"mealie-md/sync-{name}/{SYNC[name][0].split('/')[1]}"); f = s.run / "heads.json"; h = json.loads(f.read_text()); q = s.ws / "w/docs/product/open.md"
        if "answered" in h: return
        s.git(f"reset -q --hard {h['end']}"); s.setup("w"); shutil.copy(q, s.run / "open.md"); q.write_text(q.read_text().rstrip() + f"\n\n**Owner:** {ANSWERS[name]}\n"); s.git("commit -qam Answer")
        s.agent("ans", s.fill("r8/answered.md"), 3); h["answered"] = s.commit(s.run / "ans"); f.write_text(json.dumps(h)); red, log = s.ci(h["base"]); print(name, "CI:", log or "green", flush=True)
        s.git(f"diff {h['end']} HEAD > {s.run}/ans/change.patch"); s.score("a" if name[0] == "v" else "b", "answered"); s.slim("w")
    many(one, a)


def many(fn, a):
    def go(x):
        try: fn(x)
        except (Exception, SystemExit) as e: import traceback; traceback.print_exc(); print(x, "FAILED", e, flush=True)
    with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))


def sync(*a): many(sync1, a or SYNC)


def find(*a):
    """The search alone, as in find6.py: tree/<request> or flat/<request>"""
    def one(x):
        w, k = x.split("/"); s = run6.Flow("r8f", f"mealie-md/{w}/{k}-f"); s.setup = lambda *_: None
        if (s.run / "find/rules.json").exists(): return
        if not (s.ws / "w").exists():
            s.start(graph=False); d = s.ws / "w/docs/product"; shutil.copytree(WORK / ("record8/tree" if w == "tree" else "record7b/final"), d)
            if w == "flat": (d / "README.md").write_text(INTRO + readme(45))
            s.git("add -A"); s.git("commit -q --amend --no-edit")
        s.agent("find", s.fill("r6/find.md", WHERE=run7.WH, REQUEST=(s.dir / f"{k}a.md").read_text()), 2); o = (s.ws / "w").resolve(); (s.ws / "w").unlink(); shutil.rmtree(o)
    many(one, a)


SCOPE = {"recent": "Go through what changed since the last look, commit by commit: `git log -p --reverse {BASE}..HEAD`. What a commit message says about itself, such as `Spec: none (refactoring)`, is exactly what you check. For every commit, find out what it changes for a user, and compare that with the files that speak of it.",
         "folder": "Go through the files in `docs/product/accounts/`, sentence by sentence, and compare them with the code.",
         "blind": "Go through all files, sentence by sentence, and compare them with the code.",
         "whole": "Go through all files, sentence by sentence, and compare them with the code."}


def audit(*a):
    """recent-1, folder-1, whole-1: on 12 commits that call themselves refactoring (cases/mealie-audit), 8 of them aren't"""
    def one(x):
        s = run7.Flow("r8", f"mealie-md/audit-{x.split('-')[0]}/0-{x.split('-')[1]}"); s.setup = lambda *_: None
        if (s.run / "audit/result.json").exists(): return
        o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
        r = sh(f"git clone -q --no-hardlinks {WORK}/c/audit-src {o} && cd {o} && git remote remove origin && git tag -d base", "/tmp"); assert not r.returncode, r.stderr; base = s.git("rev-list --max-parents=0 HEAD")[:10]
        if x.startswith("blind"): shutil.rmtree(o / ".git"); r = sh(f"git init -q -b main && git add -A -f && {G} commit -qm Mealie", o); assert not r.returncode, r.stderr  # everything in one commit: no history to go by
        s.agent("audit", P("audit.md").replace("{SCOPE}", SCOPE[x.split("-")[0]].replace("{BASE}", base)), 6); s.git(f"diff > {s.run}/audit/left.patch"); s.git(f"log -p {base}..HEAD -- docs > {s.run}/audit/record.patch")
        for f in json.loads((s.run / "audit/audit.json").read_text())["findings"]: print(x, "|", f["rule"][:70], "|", f["does"][:140], "|", f["moved"], f["commit"], f["done"], flush=True)
    many(one, a)


def pairs(n="1", src=None):
    """Does the record contradict itself? Read without the code."""
    s = run7.Flow("r8", f"mealie-md/pairs/0-{n}"); s.setup = lambda *_: None
    if (s.run / "pairs/result.json").exists(): return
    o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); shutil.copytree(Path(src) if src else WORK / "record8/tree", o / "docs/product"); l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o); sh(f"git init -q -b main; git add -A; {G} commit -qm Record", o)
    s.agent("pairs", P("contradictions.md"), 3)
    for q in json.loads((s.run / "pairs/pairs.json").read_text())["pairs"]: print("-", q["a"][:200], "\n  ", q["b"][:200], "\n  ", q["a_at"][-80:], "|", q["b_at"][-80:], "|", q["why"][:200], flush=True)


def after(*a):
    """On the end of the chain: `natural` = the audit over its whole history, `toolarge` = the general file has passed the limit"""
    def one(x):
        c = Chain("r8", "mealie-md/tree/1-1"); s = run7.Flow("r8", f"mealie-md/{x.split('-')[0]}/0-{(x + '-1').split('-')[1]}"); s.setup = lambda *_: None; h = json.loads((c.run / "heads.json").read_text())
        if (s.run / "x/result.json").exists(): return
        o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
        r = sh(f"git clone -q --no-hardlinks {(c.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin && git reset -q --hard {h[STEPS[-1] + 'r']}", "/tmp"); assert not r.returncode, r.stderr
        if x == "natural": s.agent("x", P("audit.md").replace("{SCOPE}", SCOPE["recent"].replace("{BASE}", h["start"][:10])), 4)
        else:
            s.git("config commit.gpgsign false"); f = o / "docs/product/README.md"; f.write_text(INTRO + P("README-open.md").replace("{KB}", "16")); s.git("commit -qam 'Files of at most 16 KB' -m 'Code: none (arrangement)'"); red, log = ci(o, "HEAD", 16); assert red; before = lines(o / "docs/product")
            s.agent("x", P("toolarge.md").replace("{LOG}", log), 3); print("same sentences:", before == lines(o / "docs/product"), "CI:", ci(o, "HEAD", 16), "\n", s.git("log -3 --stat --format=%h%n%B"), flush=True)
        s.git(f"log -p {h[STEPS[-1] + 'r']}..HEAD > {s.run}/x/change.patch")
    many(one, a)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
