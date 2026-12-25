#!/usr/bin/env python3
"""Round three, see ROUND3.md: chains of five requests, each carried out by a new agent.   run3.py ROUND STAGE FLOW...   FLOW: case/way/rep, e.g. api-chain/graph/1.
STAGE: work (all five steps, with the hidden tests after each) | check (hidden tests at the end again) | eval | blindcheck; `in FLOW 'command'`."""
import concurrent.futures as cf, json, os, re, shutil, subprocess, sys, time
import run2 as R2
from run2 import CASES, SRC, TOOLS, WORK, X, Flow, junit, ns, sh

for c, b in (("api-chain", "api-medium"), ("ui-chain", "ui-medium")): CASES[c] = {**CASES[b], "base": b}
CASES["mealie-api-chain"] = {**CASES["api-complex"], "base": "mealie-plan"}  # round four
CASES["mealie-api-chain"]["accept"] = "T=tests/integration_tests/test_xaccept.py; cp {A}/test_accept.py $T && timeout 900 uv run --frozen pytest -q -p no:cacheprovider --junitxml={J} {K} $T; rm -f $T"
CASES["api-chain"]["accept"] = "cd backend && bash scripts/prestart.sh && cp {A}/test_accept.py tests/test_xaccept.py && timeout 600 pytest -q -p no:cacheprovider --junitxml={J} {K} tests/test_xaccept.py; rm -f tests/test_xaccept.py"
CASES["ui-chain"]["accept"] = "cd apps/react-vite && T=src/app/routes/app/xaccept.test.tsx && cp {A}/accept.test.tsx $T && timeout 800 yarn -s vitest run $T {K} --reporter=default --reporter=junit --outputFile.junit={J}; rm -f $T"
STEPS = 5


class Chain(Flow):
    def __init__(s, rnd, flow):
        super().__init__(rnd, flow); s.ursus, s.change = s.way == "graph", True
        s.dir = X / "cases" / flow.split("/")[0]

    def begin(s):
        if (s.ws / "w").exists(): return
        s.start(graph=s.ursus)
        if s.way == "notes":  # the same facts as the graph of the base, as ordinary notes
            w = s.ws / "w"; (w / "docs").mkdir(exist_ok=True); shutil.copy(X / "bases" / f"{s.c['base']}-notes.md", w / "docs/product.md")
            sh("git add -A && git commit -q --amend --no-edit", w, os.environ)

    def agent(s, stage, tree, *a, **k):
        """As before, but a session that ends at the account's usage limit doesn't count: wait until the limit is reset and start again from the same state."""
        w = (s.ws / tree).resolve(); head = sh("git rev-parse HEAD", w, os.environ)[1].strip()
        while True:
            super().agent(stage, tree, *a, **k); f = s.run / stage / "result.json"; t = str(json.loads(f.read_text()).get("final")) if f.exists() else ""
            m = re.search(r"hit your .*limit.*?resets (\d+)(?::(\d+))?(am|pm)", t)
            if not m: return
            at = (int(m[1]) % 12 + 12 * (m[3] == "pm")) * 60 + int(m[2] or 0); g = time.gmtime(); wait = (at - g.tm_hour * 60 - g.tm_min) % 1440 + 2
            f.unlink(); print(f"{time.strftime('%H:%M:%S')} {s.flow} {stage}: usage limit, waiting {wait} min", flush=True); time.sleep(60 * (wait if wait < 400 else 5))
            sh(f"git reset -q --hard {head}; git clean -fdq", w, os.environ); s.fresh_db(tree); s.setup(tree)

    def fresh_db(s, tree):
        """The database without what a session left there that was cut off."""
        if s.c.get("db"): sh(f"su postgres -c 'psql -c \"drop database if exists {s.db(tree)} with (force)\" -c \"create database {s.db(tree)}\"'", "/", os.environ)

    def git(s, c): return sh(f"git {c}", s.ws / "w", os.environ)[1].strip()

    def work(s):
        s.begin(); w = s.ws / "w"; f = s.run / "heads.json"; heads = json.loads(f.read_text()) if f.exists() else [s.git("rev-parse HEAD")]
        for k in range(len(heads), STEPS + 1):
            if not (s.run / f"s{k}/result.json").exists():  # a broken session starts again from the state before it
                s.git(f"reset -q --hard {heads[-1]}"); s.git("clean -fdq")
                if (s.run / f"s{k}/prompt.md").exists(): s.fresh_db("w")
                s.setup("w")
                for a in range(2):
                    s.agent(f"s{k}", "w", s.fill(f"r3/{s.way}.md", REQUEST=(s.dir / f"{k}.md").read_text()), s.ursus, 5)
                    r = s.run / f"s{k}/result.json"; j = json.loads(r.read_text()) if r.exists() else {"is_error": True}
                    if not j["is_error"]: break
                    print(f"{s.flow} s{k}: session failed: {str(j.get('final'))[:200]}", flush=True)
                    if a: raise SystemExit("gave up")
                    if r.exists(): r.unlink()
                    time.sleep(120); s.git(f"reset -q --hard {heads[-1]}"); s.git("clean -fdq")
            d = s.git("status --short")
            if d:
                (s.run / f"s{k}/dirty.txt").write_text(d); s.git("add -A"); s.git("commit -qm 'Remaining changes'")
            heads.append(s.git("rev-parse HEAD")); f.write_text(json.dumps(heads)); s.git(f"diff {heads[-2]} {heads[-1]} -- . ':!*lock*' > {s.run}/s{k}/change.patch")
            if s.ursus: shutil.copytree(w / "specgraph", s.run / f"s{k}/graph", dirs_exist_ok=True)
            s.tests(k)
        s.slim("w")

    def tests(s, k):
        """The hidden tests of all steps so far."""
        o = s.run / f"accept{k}"; o.mkdir(exist_ok=True); (o / "out.xml").unlink(missing_ok=True)
        if not list((s.dir / "accept").iterdir()): return
        code, out = s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K="" if k == STEPS else "-k '" + " or ".join(f"test_s{i}" for i in range(1, k + 1)) + "'" if "api" in s.flow else f"-t '^s[1-{k}]'"), 1000, o / "out.log", [(s.dir / "accept", "/work/accept"), (o, "/work/out")], ursus=False)
        t = junit(o / "out.xml") if (o / "out.xml").exists() else []
        (o / "tests.json").write_text(json.dumps(t, indent=1, ensure_ascii=False))
        t = [x for x in t if not x["skipped"]]; bad = [x["name"] for x in t if not x["ok"]]
        print(f"{time.strftime('%H:%M:%S')} {s.flow} after step {k}: {sum(x['ok'] for x in t)}/{len(t)}; failing: {bad}", flush=True)
        s.git("checkout -q -- ."); s.git("clean -fdq")

    def check(s):
        s.setup("w"); s.git(f"reset -q --hard {json.loads((s.run / 'heads.json').read_text())[-1]}"); s.tests(5)
        r = {}; r["suite_exit"], o = s.inside("w", "r=0; set -x; " + "; ".join(f"{x} || r=1" for x in s.c["suite"].split("; ")) + "; exit $r", 1500, s.run / "suite.log", ursus=False); r["suite_tail"] = o[-1500:]
        if s.ursus:
            for k in ("check --strict -g specgraph", "fmt --check -g specgraph", "lint -g specgraph", "stats -g specgraph"): r["ursus " + k.split()[0]] = sh(f"{R2.URSUS} {k}", s.ws / "w", os.environ)
        s.git("checkout -q -- ."); s.git("clean -fdq")
        (s.run / "checks.json").write_text(json.dumps(r, indent=1, ensure_ascii=False)); s.slim("w"); print(f"{s.flow}: suite exit {r['suite_exit']}", flush=True)


    def record(s):
        """How true is what the notes or the graph say at the end, and is each agreement in there?"""
        if s.way == "none" or (s.run / "record/record.json").exists(): return
        s.start("rec", source=s.ws / "w", graph=False); r = (s.dir / "rules.md").read_text()
        where = "The spec graph in `specgraph/` (one JSON file per node; `ursus context ID...`, `ursus show ID` and `ursus search TERM` print them)" if s.ursus else "The file `docs/product.md` (and other documents that the last commits added or changed)"
        s.agent("record", "rec", s.fill("r3/record.md", WHERE=where, RULES=r), s.ursus, 4); s.slim("rec")

    def judge(s, again=""):
        """A reviewer looks for broken rules in the final code; graph, notes, history and the name of the way are taken out."""
        o = s.run / f"judge{again}"
        if (o / "findings.json").exists(): return
        case, n = s.flow.split("/")[0], R2.R.hashlib.sha256(f"{s.flow}{again}".encode()).hexdigest()[:6]; j = Chain("jud", f"{case}/p/{n}"); j.run.mkdir(parents=True, exist_ok=True)
        w, src = j.opaque("w"), (s.ws / "w").resolve(); shutil.rmtree(w, ignore_errors=True); w.mkdir(); j.ws.mkdir(parents=True, exist_ok=True); (j.ws / "w").unlink(missing_ok=True); (j.ws / "w").symlink_to(w)
        d = j.opaque("review"); shutil.rmtree(d, ignore_errors=True); (d / "start").mkdir(parents=True); first, last = (h := json.loads((s.run / "heads.json").read_text()))[0], h[-1]; out = "':!specgraph' ':!docs/product.md' ':!.claude/skills'"
        sh(f"git archive {last} | tar x -C {w}; rm -rf {w}/specgraph {w}/docs/product.md; git archive {first} | tar x -C {d}/start; rm -rf {d}/start/specgraph {d}/start/docs/product.md; git diff {first} {last} -- . {out} ':!*lock*' > {d}/changes.patch", src, os.environ)
        for k in range(1, STEPS + 1): shutil.copy(s.dir / f"{k}.md", d)
        if j.c.get("db"): sh(f"su postgres -c 'psql -c \"drop database if exists {j.db('w')}\" -c \"create database {j.db('w')}\"'", "/", os.environ)
        sh("git init -q -b main && git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false add -A && git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false commit -qm 'Current state'", w, os.environ); j.setup("w")
        j.agent("judge", "w", j.fill("r3/judge.md"), False, 5, binds=[(d, "/work/review")]); shutil.copytree(j.run / "judge", o, dirs_exist_ok=True); j.slim("w"); shutil.rmtree(d)

    def judge2(s): s.judge("2")


def notes(b):
    """bases/<b>-notes.md: the graph of the base, retold as ordinary notes."""
    s = Chain("base", f"{ {'api-medium': 'api-chain', 'ui-medium': 'ui-chain', 'mealie-plan': 'mealie-api-chain'}[b] }/none/n"); s.ursus = True; s.start(graph=True); w = s.ws / "w"
    ids = sorted(p.stem for p in (w / "specgraph/nodes").rglob("*.json"))
    t = "\n\n".join(sh(f"{R2.URSUS} context {' '.join(ids)} -g specgraph", w, os.environ)[1:2]); shutil.rmtree(w / "specgraph"); s.ursus = False
    s.agent("notes", "w", s.fill("r3/notes-base.md", TEXT=t), False, 3); shutil.copy(w / "docs/product.md", X / "bases" / f"{b}-notes.md"); s.slim("w")


def graph0(b):
    """The starting graph of round four, written by an agent that knows only today's code and the request that the starting code was built from. Goes into bases/<b>.patch."""
    s = Chain("base", "mealie-api-chain/none/g"); s.ursus = True; w = s.ws / "w"
    if not w.exists(): s.start(graph=True)
    s.agent("graph0", "w", s.fill("r3/graph-base.md", REQUEST=(X / "cases/api-complex/request.md").read_text()), True, 6)
    s.git("add specgraph && git commit -qm Graph"); shutil.copytree(w / "specgraph", s.run / "graph0/graph", dirs_exist_ok=True)
    f = X / "bases" / f"{b}.patch"; code = f.read_text().split("diff --git a/specgraph/")[0]
    f.write_text(code + s.git(f"diff $(git rev-list --max-parents=0 HEAD) HEAD -- specgraph") + "\n"); s.slim("w")


AREAS = {"RCP": "recipes themselves (`/api/recipes`: creating, reading, changing, duplicating, deleting, slugs, images and assets, settings, last made, search and paging, bulk actions, exports).",
    "SOC": "what people add to recipes (comments, timeline events, ratings and favourites) and share links of recipes.",
    "IMP": "getting recipes in (importing from an address, from HTML, JSON, zip and images, the ingredient parser, AI providers, migrations from other apps with their reports).",
    "ORG": "cookbooks and organizers (categories, tags, tools), with the query filters they use.",
    "FOOD": "foods, units, labels and seeding them, with merging and aliases.",
    "SHOP": "shopping lists and their items (`/api/households/shopping`), with recipes on lists and label order. Shopping lists only, not the meal plan.",
    "HH": "households (`/api/households`: preferences, members and their permissions, invitations, webhooks, notifications, recipe actions, meal plan rules, statistics).",
    "USR": "users and signing in (login, tokens, password reset, registration, OIDC and LDAP, profile and picture, API tokens, lockout).",
    "ADM": "administration (`/api/admin`: managing groups, households and users, backups and restore, maintenance, e-mail, about) and scheduled tasks.",
    "PUB": "what is reachable without signing in (`/api/explore`, media, link previews, the calendar feed only where it is not the meal plan's) and the group's own pages (`/api/groups`: self service, preferences, storage)."}


def area(p):
    """Round five: one more area of the product in the starting graph, by an agent that knows only today's code."""
    s = Chain("base", f"mealie-api-chain/none/{p.lower()}"); s.ursus = True; w = s.ws / "w"
    if (s.run / "area/result.json").exists(): return
    s.start(graph=True); s.agent("area", "w", s.fill("r5/area.md", AREA=AREAS[p], PREFIX=p), True, 6)
    s.git("add specgraph && git commit -qm Graph"); shutil.copytree(w / "specgraph", s.run / "area/graph", dirs_exist_ok=True); s.slim("w"); print(f"{time.strftime('%H:%M:%S')} {p}: {len(list((w / 'specgraph/nodes').rglob('*.json')))} nodes", flush=True)


if __name__ == "__main__":
    rnd, stage, a = sys.argv[1], sys.argv[2], sys.argv[3:]
    if stage == "in":
        f = Chain(rnd, a[0]); sys.exit(subprocess.run(ns(a[1], f.ws / "w", f.project, [(f.dir / "accept", "/work/accept")], f.ursus), env=f.env("w")).returncode)
    def go(x):
        for st in stage.split(","):
            try: {"notes": notes, "graph0": graph0, "area": area}[st](x) if st in ("notes", "graph0", "area") else getattr(Chain(rnd, x), st)()
            except (Exception, SystemExit) as e: return print(f"{x} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))
