#!/usr/bin/env python3
"""Round two, see ROUND2.md.   run2.py ROUND STAGE FLOW...   FLOW: case/way/rep, e.g. ui-medium-change/one/1.
STAGE: work (all agents that build) | check | review | eval | quality | blindcheck | tokens; `in FLOW 'command'` runs a command in a result."""
import concurrent.futures as cf, json, os, random, re, shutil, subprocess, sys
import run as R
from run import CASES, SRC, TOOLS, WORK, X, junit, ns, sh
from pathlib import Path

for c in ("api-medium", "ui-medium", "api-complex", "ui-complex"): CASES[c + "-change"] = {**CASES[c], "base": c}
CASES["api-scratch"] = {**CASES["api-small"], "project": "shiftbook"}
CASES["ui-scratch"] = {**CASES["ui-small"], "project": "tripboard", "setup": "test ! -f package.json || npm ci --no-audit --no-fund"}
CASES["api-scratch"]["accept"] = "uv run --with pytest --with httpx python -m pytest -q -c /dev/null --rootdir={A} -p no:cacheprovider --junitxml={J} {A}/test_accept.py"
SOME = json.loads((X / "cases/some.json").read_text()) if (X / "cases/some.json").exists() else {}
RULES = ("decision", "policy", "domain", "api_contract", "data_model", "ui_contract", "design_token", "artifact", "equivalence_contract", "pipeline")
URSUS = str(TOOLS / "ursus/lib/ursus")


class Flow(R.Case):
    def __init__(s, rnd, flow):
        s.flow = flow; case, s.way, s.rep = flow.split("/")
        super().__init__(rnd, case)
        s.run, s.ws = WORK / "runs" / rnd / flow, WORK / "ws" / rnd / flow
        s.n = flow; s.change = "base" in s.c; s.ursus = s.way != "none"

    def env(s, tree):
        # no credentials for GitHub and nothing about the session that starts the agents
        return {k: v for k, v in super().env(tree).items() if k not in ("GH_TOKEN", "GITHUB_TOKEN", "CLAUDECODE") and not re.match(r"CLAUDE_CODE_(REMOTE_SESSION|SESSION_ID|CHILD|MESSAGING|UPLOADS)", k)}

    def setup(s, name):
        """Dependencies; run again after `slim`."""
        if s.c.get("setup"):
            code, out = s.inside(name, s.c["setup"], 900, s.run / f"setup-{name}.log", ursus=False)
            if code: raise SystemExit(f"{s.flow}/{name}: setup failed\n{out[-1500:]}")

    def start(s, name="w", graph=True, source=None):
        """A checkout of the starting code with one plain commit."""
        if (s.ws / name).exists(): return
        s.run.mkdir(parents=True, exist_ok=True)
        w = s.opaque(name); shutil.rmtree(w, ignore_errors=True); w.mkdir()
        (s.ws).mkdir(parents=True, exist_ok=True)
        g = "git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false"
        if s.c.get("db"): sh(f"su postgres -c 'psql -c \"drop database if exists {s.db(name)}\" -c \"create database {s.db(name)}\"'", "/", os.environ)
        if source: shutil.rmtree(w); sh(f"git clone -q {source} {w}", "/", os.environ)
        else:
            if s.c.get("repo"): sh(f"git -C {SRC/s.c['repo']} archive {s.c['rev']} | tar x -C {w}", "/", os.environ)
            sh("git init -q -b main", w, os.environ)
            if s.change:
                pre = "sed -i -E 's#https://registry.npmmirror.com/#https://registry.yarnpkg.com/#' apps/react-vite/yarn.lock; " if s.c["base"] == "ui-medium" else ""
                code, out = sh(f"{pre}git apply {X}/bases/{s.c['base']}.patch", w, os.environ)
                if code: raise SystemExit(out)
                if not graph: shutil.rmtree(w / "specgraph", ignore_errors=True)
        (s.ws / name).symlink_to(w)
        sh("git remote remove origin; git config user.name Dev; git config commit.gpgsign false; git config user.email dev@localhost; printf '.claude/skills/ursus-*\\n.pnpm-store/\\n' >> .git/info/exclude", w, os.environ)
        s.setup(name)
        if not source: sh(f"{g} add -A && {g} commit -q --allow-empty -m 'Initial commit'", w, os.environ)
        if graph:
            for k in (TOOLS / "ursus/skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)

    def text(s, name, **k):
        req = k.pop("REQUEST", (s.dir / "request.md").read_text())
        return s.fill("r2/" + name, REQUEST=req, INTREE=f"XWORK={WORK} python3 {X}/run2.py {s.rnd} in {s.flow}", **k)

    def brief(s, args, out):
        p = subprocess.run([URSUS, "context", *args, "-g", str(s.ws / "w/specgraph")], capture_output=True, text=True)
        if p.returncode: raise SystemExit(p.stderr)
        (s.run / "briefs").mkdir(exist_ok=True); (s.run / "briefs" / out).write_text(p.stdout)
        return p.stdout

    def types(s): return {p.stem: json.loads(p.read_text())["type"] for p in (s.ws / "w/specgraph/nodes").rglob("*.json")}

    def units(s, f):
        """Units with rule nodes taken out: those must arrive through links."""
        ty, us = s.types(), json.loads(f.read_text())["units"]; note = []
        for u in us:
            bad = [n for n in u["nodes"] if ty.get(n) in RULES or n not in ty]
            if bad: note.append({"unit": u["id"], "dropped": bad})
            u["nodes"] = [n for n in u["nodes"] if n not in bad]
        (s.run / "units.json").write_text(json.dumps({"units": us, "dropped": note}, indent=1))
        return [u for u in us if u["nodes"]]

    def work(s):
        if (s.run / "done").exists(): return
        author = lambda **k: s.agent("author", "w", s.text("author.md", **k), True, 10)
        if s.way in ("one", "none"):
            s.start(graph=s.ursus); s.agent("build", "w", s.text(f"{s.way}.md"), s.ursus, 20)
        elif s.way == "split":
            s.start(); author(TASK="Change the existing spec graph so that it describes the state after the request.", UNITS="Use one or two units.")
            s.impl(s.units(s.run / "author/units.json"))
        elif s.way == "graph":  # track B: the graph of the whole product, shared by `all` and `some`
            s.start(); author(TASK="Turn it into a spec graph with ursus for the whole product. There is no code yet.", UNITS="Use as many units as make sense, at most five.")
        else:
            g = Flow(s.rnd, f"{s.n.split('/')[0]}/graph/{s.rep}")
            s.start(source=g.ws / "w")
            if s.way == "all": s.impl(s.units(g.run / "author/units.json"))
            else:
                ids = SOME[f"{s.n.split('/')[0]}/{s.rep}"]
                s.agent("build", "w", s.text("impl.md", TASK=f"Build only these features for now: {', '.join(ids)}. The rest of the product comes later.", EARLIER=" There is no code yet.", UNIT=", ".join(ids), BRIEF=s.brief([*ids, "--subtree"], "some.md")), True, 20)
        sh(f"git log --stat --format='== %h %s%n%b' > {s.run}/log.txt; git diff $(git rev-list --max-parents=0 HEAD) HEAD -- . ':!*lock*' > {s.run}/change.patch; git status --short > {s.run}/dirty.txt", s.ws / "w", os.environ)
        if s.ursus:
            shutil.copytree(s.ws / "w/specgraph", s.run / "graph", dirs_exist_ok=True)
        s.slim("w"); (s.run / "done").write_text("")

    def impl(s, us):
        for k, u in enumerate(us):
            if (s.run / f"build-{u['id']}/result.json").exists(): continue
            s.agent(f"build-{u['id']}", "w", s.text("impl.md", TASK="Implement the unit below.", EARLIER=" Earlier units may already be committed.", UNIT=f"{u['id']}: {u['title']}", BRIEF=s.brief(u["nodes"], f"{u['id']}.md")), True, 12)

    def check(s):
        if s.way == "graph" or (s.run / "checks.json").exists(): return
        s.setup("w"); (s.run / "accept").mkdir(exist_ok=True)
        j = s.run / "accept/out.xml"; w = s.ws / "w"; r = {}
        cmd = s.c["accept"].format(J="/work/out/out.xml", A="/work/accept") + (" -m some" if s.way == "some" and s.project == "shiftbook" else "")
        code, out = s.inside("w", cmd, 900, s.run / "accept/out.log", [(s.dir / "accept", "/work/accept"), (s.run / "accept", "/work/out")], ursus=False)
        r["accept_exit"], r["tests"] = code, junit(j) if j.exists() else [x for x in map(json.loads, (l for l in out.splitlines() if l.startswith('{"name"'))) if s.way != "some" or x["name"].startswith("some")]
        r["passed"], r["total"] = sum(t["ok"] for t in r["tests"]), len(r["tests"])
        r["suite_exit"], o = s.inside("w", "r=0; set -x; " + "; ".join(f"{x} || r=1" for x in s.c["suite"].split("; ")) + "; exit $r", 1500, s.run / "suite.log", ursus=False); r["suite_tail"] = o[-1500:]
        if s.ursus:
            U = lambda x: sh(f"{URSUS} {x}", w, os.environ)
            for k in ("check --strict -g specgraph", "fmt --check -g specgraph", "lint -g specgraph", "stats -g specgraph"): r["ursus " + k.split()[0]] = U(k)
            base = sh("git rev-list --max-parents=0 HEAD", w, os.environ)[1].strip()
            dirs = " ".join(f"--code {d.name}" for d in w.iterdir() if d.name not in ("specgraph", ".git", ".claude", ".venv", "node_modules"))
            r["ursus sync"] = U(f"sync {base}..HEAD {dirs}")
        (s.run / "checks.json").write_text(json.dumps(r, indent=1, ensure_ascii=False)); s.slim("w")
        print(f"{s.flow}: acceptance {r['passed']}/{r['total']}, suite exit {r['suite_exit']}; failed: {[t['name'][:50] for t in r['tests'] if not t['ok']]}", flush=True)

    def review(s):
        """The skill that a project would run on such a result."""
        if not s.ursus or s.way == "graph" or (s.run / "skill/result.json").exists(): return
        s.start("s", source=s.ws / "w")
        c = sh("git log --reverse --format=%h", s.ws / "s", os.environ)[1].split()
        sk, task = ("ursus-coherence", f"Review everything after commit {c[0]} against the graph, taken together as one change.") if s.change else ("ursus-audit", "Audit the code against the graph." + (" Only part of the product is built so far: " + ", ".join(SOME.get(f"{s.n.split('/')[0]}/{s.rep}", [])) + "." if s.way == "some" else ""))
        s.agent("skill", "s", s.fill("skill.md", SKILL=sk, TASK=task), True, 6); s.slim("s")

    def eval(s):
        if s.way == "graph" or (s.run / "eval/result.json").exists(): return
        s.setup("w")
        how = {"one": "One agent carried out a request on an existing project and changed code and spec graph together, using the `ursus` CLI and its skills.", "split": "On an existing project one agent changed the spec graph with the `ursus` CLI, then others implemented it from briefs that ursus generated (`ursus context`).",
               "none": "One agent carried out a request, without a spec graph.", "all": "One agent wrote a spec graph for a whole product with the `ursus` CLI, then others built it unit by unit from briefs that ursus generated (`ursus context`).",
               "some": "One agent wrote a spec graph for a whole product with the `ursus` CLI; another was asked to build only some of its features, from the brief of these features (`ursus context FEATURE... --subtree`)."}[s.way]
        graph, js = "", ""
        if s.ursus:
            graph = """4. The graph in `specgraph/` after the work: statements that are false for the final code; nodes that had to change (use `_affected`, and correct it where you find it wrong) against nodes that did; near-duplicates and contradictions left; choices that stand only in a commit message, work log or code. Check statements against the code.
5. The briefs: which rules that bind a unit were missing, what did agents have to look up or guess, what was superfluous?
6. The `asserts` of the behaviors: is each covered by a test? Which stated properties have no entry?
7. The report of the reviewing skill (`skill/result.json`): right? Which real defects did it miss, which findings are false?
8. Findings about ursus (CLI, format, docs, skills), each with evidence you confirmed by running it. Keep apart what ursus did and what an agent simply did badly. Which steps of the skills were skipped or brought nothing?
"""
            js = ''',
"graph":{"false_statements":[{"node":"ID","text":"...","why":"..."}],"missed_nodes":["ID"],"needless_edits":["ID"],"duplicates":[],"contradictions":[],"unrecorded_choices":["..."]},
"briefs":{"missing_rules":[{"unit":"U1","node":"ID","consequence":"..."}],"looked_up":["..."],"superfluous":"..."},
"asserts":{"total":0,"covered":0,"uncovered":["ID: ..."],"properties_without_entry":["ID: ..."]},
"skill":{"right":"...","missed_defects":["..."],"false_findings":["..."]},
"ursus_findings":[{"title":"...","kind":"wrong-result|missing-capability|format|output|docs|skill|stack-assumption","severity":"major|minor","evidence":"...","consequence":"..."}]'''
        if s.way == "some":
            f = SOME[f"{s.n.split('/')[0]}/{s.rep}"]
            how += f" The features asked for: {', '.join(f)}. Judge only requirements marked `some` in the list; judge the others as `not-asked`."
            graph += "9. Scope: which parts were built that were not asked for and not needed? Which parts of the basis are missing, or built differently from what the graph says for features that come later?\n"
            js += ',\n"scope":{"unrequested":["..."],"missing_basis":["..."],"conflicts_with_later":["..."]}'
        s.agent("eval", "w", s.text("eval.md", SETUP=how, TREE=s.ws / "w", URSUS=", ursus on PATH, its docs in /opt/ursus/docs" if s.ursus else "", GRAPH=graph, JSON=js), s.ursus, 8, outside=str(s.run))
        d = sh("git status --short", s.ws / "w", os.environ)[1]
        if d.strip() != (s.run / "dirty.txt").read_text().strip(): print(f"{s.flow}: evaluator left changes: {d[:300]}", flush=True)
        s.slim("w")

    def blindcheck(s):
        super().blindcheck()
        import gzip
        for p in s.run.glob("*/stream.jsonl.gz"):
            if p.parent.name == "eval": continue
            for l in gzip.decompress(p.read_bytes()).decode(errors="replace").splitlines():
                if '"tool_use"' in l and re.search(r"github\.com|githubusercontent|akuhnregnier|\bgh (api|repo)", l): print(f"{s.flow}/{p.parent.name}: github: {re.search(r'.{0,60}(github|akuhn|gh ).{0,80}', l)[0]!r}")


def quality(rnd, case, rep, ways):
    """All results of one task without graph, history and names of the ways, for a reviewer who knows none of it."""
    out = WORK / "runs" / rnd / case / f"quality-{rep}"
    if (out / "result.json").exists(): return
    d = WORK / "c" / R.hashlib.sha256(f"{rnd}{case}{rep}q".encode()).hexdigest()[:10]; shutil.rmtree(d, ignore_errors=True); d.mkdir(); out.mkdir(parents=True, exist_ok=True)
    names = random.Random(f"{case}{rep}").sample("ABC"[:len(ways)], len(ways)); key = dict(zip(names, ways))
    ex = "--exclude=specgraph --exclude=.git --exclude=.claude --exclude=.venv --exclude=node_modules --exclude=__pycache__"
    (d / "start").mkdir(); shutil.copy(X / "cases" / case / "request.md", d)
    for n, w in key.items():
        t = (WORK / "ws" / rnd / case / w / rep / "w").resolve(); (d / n).mkdir(); sh(f"tar c {ex} . | tar x -C {d/n}", t, os.environ)
        sh(f"git diff $(git rev-list --max-parents=0 HEAD) HEAD -- . ':!specgraph' ':!*lock*' > {d/n}.patch", t, os.environ)
        if n == names[0]: sh(f"git archive $(git rev-list --max-parents=0 HEAD) | tar x -C {d}/start; rm -rf {d}/start/specgraph", t, os.environ)
    c = Flow(rnd, f"{case}/none/{rep}"); c.run = out.parent; c.ws = d.parent; c.project = "review"
    c.agent(out.name, d.name, (X / "prompts/r2/quality.md").read_text().replace("{NAMES}", "`, `".join(sorted(names))), False, 5)
    if (d / "result.json").exists(): shutil.copy(d / "result.json", out / "verdict.json")
    (out / "key.json").write_text(json.dumps(key)); shutil.rmtree(d)


if __name__ == "__main__":
    rnd, stage, a = sys.argv[1], sys.argv[2], sys.argv[3:]
    if stage == "in":
        f = Flow(rnd, a[0]); sys.exit(subprocess.run(ns(a[1], f.ws / "w", f.project, [(f.dir / "accept", "/work/accept")], f.ursus), env=f.env("w")).returncode)
    def go(x):
        for st in stage.split(","):
            try:
                if st == "quality": quality(rnd, *x.split("/")[:2], x.split("/")[2].split("+"))
                else: getattr(Flow(rnd, x), st)()
            except (Exception, SystemExit) as e: return print(f"{x} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(1 if stage == "check" else int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))
