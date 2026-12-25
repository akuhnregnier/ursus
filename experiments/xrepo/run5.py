#!/usr/bin/env python3
"""Round five, see ROUND5.md.   run5.py ROUND STAGE[,STAGE] FLOW...   FLOW: mealie-large/<way>/<request>-<n>
Ways: none | told (the agreements that the request touches stand in the prompt: the ceiling, and a check of the hidden tests) | notes | graph (the same record of the whole product in two forms, record5.py).
Every session is on its own: one request on the same starting state. STAGE: work (session, hidden tests, own suite) | blindcheck"""
import concurrent.futures as cf, json, os, re, shutil, sys, time
import run2 as R2, run3
from run2 import CASES, X, junit, sh
from rules5 import A

CASES["mealie-large"] = {**CASES["mealie-api-chain"], "accept": "T=tests/integration_tests/test_xaccept.py; cp {A}/test_accept.py $T && timeout 900 uv run --frozen pytest -q -p no:cacheprovider --junitxml={J} {K} $T; rm -f $T",
    "suite": "uv run --frozen pytest -q -n 3 --dist loadfile tests/integration_tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie"}
RECORD = R2.WORK / "record5"


class Single(run3.Chain):
    def __init__(s, rnd, flow):
        super().__init__(rnd, flow); s.k = int(s.rep.split("-")[0])

    def begin(s):
        if (s.ws / "w").exists(): return
        s.start(graph=False); w = s.ws / "w"
        if s.way == "graph":
            shutil.copytree(RECORD / "specgraph", w / "specgraph")
            for k in (R2.TOOLS / "ursus/skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)
        if s.way == "notes": shutil.copytree(RECORD / "product", w / "docs/product")
        sh("git add -A && git commit -q --amend --no-edit", w, os.environ)

    def tests(s):
        o = s.run / "accept"; o.mkdir(exist_ok=True); (o / "out.xml").unlink(missing_ok=True)
        s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K=f"-k test_s{s.k}_"), 1000, o / "out.log", [(s.dir / "accept", "/work/accept"), (o, "/work/out")], ursus=False)
        t = junit(o / "out.xml") if (o / "out.xml").exists() else []; (o / "tests.json").write_text(json.dumps(t, indent=1, ensure_ascii=False))
        print(f"{time.strftime('%H:%M:%S')} {s.flow}: {sum(x['ok'] for x in t)}/{len(t)}; failing: {[x['name'].removeprefix('test_') for x in t if not x['ok']]}", flush=True)

    def work(s):
        if (s.run / "done").exists(): return
        s.begin(); w = s.ws / "w"; base = s.git("rev-list --max-parents=0 HEAD")
        if not (s.run / "s/result.json").exists():
            s.git(f"reset -q --hard {base}"); s.git("clean -fdq"); s.setup("w")
            rules = "\n".join(f"- {a[3]}. {a[4]}" for a in A if f"s{s.k}_" in a[5])
            s.agent("s", "w", s.fill(f"r5/{s.way}.md", REQUEST=(s.dir / f"{s.k}.md").read_text(), RULES=rules), s.ursus, 5)
        d = s.git("status --short")
        if d: (s.run / "s/dirty.txt").write_text(d); s.git("add -A"); s.git("commit -qm 'Remaining changes'")
        s.git(f"diff {base} HEAD -- . ':!*lock*' > {s.run}/s/change.patch"); s.setup("w"); s.tests(); s.git("checkout -q -- ."); s.git("clean -fdq")
        if s.ursus:
            shutil.copytree(w / "specgraph", s.run / "s/graph", dirs_exist_ok=True); r = {k.split()[0]: sh(f"{R2.URSUS} {k} -g specgraph", w, os.environ) for k in ("check --strict", "fmt --check", "lint")}
            (s.run / "checks.json").write_text(json.dumps(r, indent=1, ensure_ascii=False))
        s.slim("w"); (s.run / "done").write_text("")

    def slim(s, tree):
        super().slim(tree)
        for d in (".pnpm-store", "frontend/node_modules"): shutil.rmtree(s.ws / tree / d, ignore_errors=True)  # a session's own downloads


if __name__ == "__main__":
    rnd, stage, a = sys.argv[1], sys.argv[2], sys.argv[3:]
    def go(x):
        for st in stage.split(","):
            try: getattr(Single(rnd, x), st)()
            except (Exception, SystemExit) as e: return print(f"{x} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))
