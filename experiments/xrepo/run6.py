#!/usr/bin/env python3
"""Round six, see ROUND6.md.   run6.py ROUND STAGE[,STAGE] FLOW...   FLOW: mealie-md/<way>[@model]/<request>-<n>
Every flow is two sessions: request <k>a on the starting state and <k>b, by a new agent, on what the first one left. After each one CI runs (as far as the way has one) and its log goes back into the same session, once.
STAGE: work | record (is what the record says now true?) | blindcheck"""
import concurrent.futures as cf, json, os, re, shlex, shutil, subprocess, sys, time
import run as R, run2 as R2, run3
from run2 import CASES, TOOLS, WORK, X, junit, ns, sh
import speccheck

CASES["mealie-md"] = {**CASES["mealie-api-chain"], "accept": "T=tests/integration_tests/test_xaccept.py; cat {A}/test_accept.py {A}/test_change.py > $T && timeout 900 uv run --frozen pytest -q -p no:cacheprovider --junitxml={J} {K} $T; rm -f $T"}
REC, LAT = WORK / "record6", "/work/tools/lat"
WHERE = {"lat": "`lat.md/` (`AGENTS.md` says how to work with it)", "comments": "`lat.md/` (`lat.md` there says how they work)"}
DROP = {1: ["s1_list_owner"], 2: ["s2_text_length"], 3: ["s3_numbered", "s3_limit"], 4: ["s4_fresh"], 5: ["s5_change_others", "s5_default_until", "s5_until_limit"], 6: ["s6_half_servings", "s6_planned_amount"]}  # what the follow-up takes back


def ways(w): return {"dir": "lat.md" if w in ("lat", "comments") else "docs/product", "ci": {"lat": "lat", "comments": "lat", "plain": None, "bare": None}.get(w, "links")}


class Flow(run3.Chain):
    def __init__(s, rnd, flow):
        super().__init__(rnd, flow); s.k = int(s.rep.split("-")[0]); s.way, _, m = s.way.partition("@"); s.model = m or "sonnet"; s.w = ways(s.way)

    def env(s, tree):
        e = super().env(tree); e["PATH"] = e["PATH"].replace("/opt/ursus/bin:", "")
        if s.way == "lat": e["PATH"] = f"{LAT}/node_modules/.bin:" + e["PATH"]
        return e

    def begin(s):
        if (s.ws / "w").exists(): return
        s.start(graph=False); w = s.ws / "w"
        if s.way in ("lat", "comments"):
            sh(f"git apply {REC}/tests.patch", w, os.environ); shutil.copytree(REC / "lat", w / "lat.md")
        else: shutil.copytree(next(r / s.way for r in (REC, WORK / "record6b") if (r / s.way).exists()), w / "docs/product")
        if s.way == "lat": sh(f"cp -a {REC}/lat-init/. .", w, os.environ)
        if s.way == "comments": shutil.copy(REC / "comments-index.md", w / "lat.md/lat.md")
        if (s.dir / f"{s.k}.patch").exists(): c, o = sh(f"git apply {s.dir}/{s.k}.patch", w, os.environ); assert not c, o
        sh("git add -A && git commit -q --amend --no-edit", w, os.environ)

    def binds(s): return [(TOOLS / "lat", LAT)] if s.way == "lat" else []

    def agent(s, stage, prompt, budget, resume=None, tree="w"):
        """One session, or the next message in one. A session that ends at the usage limit doesn't count."""
        d = s.run / stage; d.mkdir(parents=True, exist_ok=True); w = (s.ws / tree).resolve(); head = sh("git rev-parse HEAD", w, os.environ)[1].strip()
        log, mem = s.opaque(stage + "/log"), s.opaque((resume or stage) + "/mem")
        while not (d / "result.json").exists():
            (d / "prompt.md").write_text(prompt)
            for x in (log, *([] if resume else [mem])): shutil.rmtree(x, ignore_errors=True); x.mkdir(parents=True)
            if resume: shutil.rmtree(str(mem) + "k", ignore_errors=True); shutil.copytree(mem, str(mem) + "k")
            cmd = ["claude", "-p", "--model", s.model, "--setting-sources", "project", "--strict-mcp-config", "--output-format", "stream-json", "--verbose", "--max-budget-usd", str(budget), "--allowedTools", "Bash", "Read", "Write", "Edit", "Grep", "Glob", *getattr(s, "more", []),
                   "--disallowedTools", *([] if getattr(s, "helpers", False) else ["Task", "Agent"]), "WebSearch", "WebFetch", "Workflow", "SendMessage", "Monitor"] + (["--continue"] if resume else [])
            cmd = ns("exec " + shlex.join(cmd), w, s.project, [(log, "/work/handoff"), (mem, "/root/.claude/projects"), *s.binds()], False)
            print(f"{time.strftime('%H:%M:%S')} {s.flow} {stage}: start", flush=True)
            with open(d / "stream.jsonl", "wb") as o, open(d / "stderr.log", "wb") as e:
                try: subprocess.run(cmd, input=prompt.encode(), stdout=o, stderr=e, cwd="/", env=s.env(tree), timeout=7200)
                except subprocess.TimeoutExpired: print(f"{s.flow} {stage}: TIMEOUT", flush=True)
            shutil.copytree(log, d, dirs_exist_ok=True); r = R.render(d); f = d / "result.json"; t = str(json.loads(f.read_text()).get("final")) if f.exists() else ""; print(f"{time.strftime('%H:%M:%S')} {s.flow} {stage}: {str(r)[:160]}", flush=True)
            m = re.search(r"hit your .*limit.*?resets (?:\w+ \d+, )?(\d+)(?::(\d+))?(am|pm)", t)
            if not m:
                if not f.exists(): raise SystemExit("no result")
                return
            at = (int(m[1]) % 12 + 12 * (m[3] == "pm")) * 60 + int(m[2] or 0); g = time.gmtime(); wait = (at - g.tm_hour * 60 - g.tm_min) % 1440 + 2
            f.unlink(); print(f"{time.strftime('%H:%M:%S')} {s.flow} {stage}: usage limit, waiting {wait} min", flush=True); time.sleep(60 * (wait if wait < 400 else 5))
            sh(f"git reset -q --hard {head}; git clean -fdq", w, os.environ); s.setup(tree)
            if resume: shutil.rmtree(mem); shutil.copytree(str(mem) + "k", mem)

    def ci(s, base):
        """(red, log)"""
        w = s.ws / "w"
        if s.w["ci"] == "lat":
            c, o = sh(f"{TOOLS}/lat/node_modules/.bin/lat check", w, {**os.environ, "NO_COLOR": "1"}); o = "\n".join(l for l in o.splitlines() if "No init version" not in l).strip(); return bool(c), o if c else ""
        if s.w["ci"] == "links":
            e, n, _ = speccheck.check(str(w.resolve()), base); return bool(e), speccheck.report(e, n)
        return False, ""

    def commit(s, d):
        x = s.git("status --short")
        if x: (d / "dirty.txt").write_text(x); s.git("add -A"); s.git("commit -qm 'Remaining changes'")
        return s.git("rev-parse HEAD")

    def work(s):
        if (s.run / "done").exists(): return
        s.begin(); f = s.run / "heads.json"; heads = json.loads(f.read_text()) if f.exists() else {"start": s.git("rev-parse HEAD")}; base = heads["start"]
        for x in os.environ.get("XSTEPS", "ab"):
            if x in heads: base = heads[x]; continue
            if not (s.run / x / "result.json").exists(): s.git(f"reset -q --hard {base}"); s.git("clean -fdq")
            s.setup("w"); s.agent(x, s.fill("r6/work.md", WHERE=WHERE.get(s.way, "`docs/product/` (`README.md` there says how they work)"), REQUEST=(s.dir / f"{s.k}{x}.md").read_text()), 8 if s.model == "sonnet" else 25)
            first = heads[x + "0"] = s.commit(s.run / x); red, log = s.ci(base)
            if log:
                (s.run / x / "ci.txt").write_text(("RED\n" if red else "REMARKS\n") + log); s.agent(x + "ci", s.fill("r6/ci-red.md" if red else "r6/ci-notes.md", LOG=log), 4 if s.model == "sonnet" else 12, resume=x)
                s.commit(s.run / (x + "ci")); red, log = s.ci(base); (s.run / (x + "ci") / "ci.txt").write_text(("RED\n" if red else "REMARKS\n" if log else "") + log)
            heads[x] = s.git("rev-parse HEAD"); s.git(f"diff {base} {first} -- . ':!*lock*' > {s.run}/{x}/change.patch")
            if heads[x] != first: s.git(f"diff {first} {heads[x]} -- . ':!*lock*' > {s.run}/{x}ci/change.patch")
            shutil.copytree(s.ws / "w" / s.w["dir"], s.run / x / "record", dirs_exist_ok=True, ignore=shutil.ignore_patterns(".cache", ".gitignore"))
            s.slim("w"); s.tests(x); base = heads[x]; f.write_text(json.dumps(heads))
        s.slim("w"); (s.run / "done").write_text("")

    def slim(s, tree):
        super().slim(tree)
        for d in (".pnpm-store", "frontend/node_modules"): shutil.rmtree(s.ws / tree / d, ignore_errors=True)  # a session's own downloads

    def tests(s, x):
        o = s.run / f"accept-{x}"; o.mkdir(exist_ok=True); (o / "out.xml").unlink(missing_ok=True); a = s.opaque("accept"); shutil.rmtree(a, ignore_errors=True); shutil.copytree(s.dir / "accept", a); shutil.copy(X / "cases/mealie-large/accept/test_accept.py", a)
        k = f"test_s{s.k}_" + ("".join(f" and not {d}" for d in DROP.get(s.k, [])) + f" or test_s{s.k}b_" if x == "b" else "")
        s.setup("w"); s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K=f"-k '{k}'"), 1000, o / "out.log", [(a, "/work/accept"), (o, "/work/out")], ursus=False)
        t = junit(o / "out.xml") if (o / "out.xml").exists() else []; (o / "tests.json").write_text(json.dumps(t, indent=1, ensure_ascii=False)); s.git("checkout -q -- ."); s.git("clean -fdq")
        print(f"{time.strftime('%H:%M:%S')} {s.flow} {x}: {sum(q['ok'] for q in t)}/{len(t)}; failing: {[q['name'].removeprefix('test_') for q in t if not q['ok']]}", flush=True)

    def record(s):
        """Is the record true after both requests? By a reviewer in the finished checkout, who isn't told which ways there are."""
        if (s.run / "record/record.json").exists(): return
        s.setup("w"); h = json.loads((s.run / "heads.json").read_text())
        from rules5 import A
        rules = "\n".join(f"- {a[0]}: {a[3]}. {a[4]}" for a in A if f"s{s.k}_" in a[5])
        s.agent("record", s.fill("r6/record.md", DIR=s.w["dir"], BASE=h["start"][:10], RULES=rules, A=(s.dir / f"{s.k}a.md").read_text(), B=(s.dir / f"{s.k}b.md").read_text()), 4)
        s.git(f"reset -q --hard {h['b']}"); s.git("clean -fdq"); s.slim("w")


if __name__ == "__main__":
    rnd, stage, a = sys.argv[1], sys.argv[2], sys.argv[3:]
    def go(x):
        for st in stage.split(","):
            try: getattr(Flow(rnd, x), st)()
            except (Exception, SystemExit) as e:
                import traceback; traceback.print_exc(); return print(f"{x} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))
