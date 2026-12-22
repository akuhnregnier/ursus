#!/usr/bin/env python3
"""Cross-repository ursus experiment. See README.md.   run.py ROUND STAGE CASE...   STAGE: prep author briefs impl check eval render all"""
import concurrent.futures as cf, gzip, hashlib, json, os, re, shlex, shutil, subprocess, sys, threading, time
from pathlib import Path

X = Path(__file__).resolve().parent
WORK = Path(os.environ["XWORK"])            # big throwaway files: clones, tools
SRC, TOOLS = WORK / "src", WORK / "c/opt"  # WORK/c: own filesystem image (see README), so that mount tables show no telling path
MODEL = os.environ.get("XMODEL", "sonnet")
SLOTS = threading.Semaphore(int(os.environ.get("XSLOTS", "6")))
HEAVY = threading.Semaphore(2)
UV = "UV_FROZEN=1"
CASES = {
    "api-small": dict(project="kitpool", accept="uv run --with pytest --with httpx python -m pytest -q -p no:cacheprovider --junitxml={J} {A}/test_accept.py",
        suite="uv run python -m pytest -q", env="Workstation: `uv` with Python 3.13 and network access to PyPI."),
    "ui-small": dict(project="reading-queue", accept="npm run build && NODE_PATH=/opt/node22/lib/node_modules node {A}/accept.spec.js dist",
        suite="npm test --if-present", env="Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`."),
    "api-medium": dict(repo="full-stack-fastapi-template", rev="7578e890e346fad139e34ce8900fd6b72ef7ccb1", db=True,
        setup="cd backend && uv sync --frozen -q && mkdir -p app/frontend && echo '<html></html>' > app/frontend/index.html && bash scripts/prestart.sh",
        accept="cd backend && bash scripts/prestart.sh && cp {A}/test_accept.py tests/test_xaccept.py && pytest -q --junitxml={J} tests/test_xaccept.py; rm -f tests/test_xaccept.py",
        suite="cd backend && pytest -q; mypy app; ruff check app; ruff format app --check",
        env="Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available."),
    "api-complex": dict(repo="mealie", rev="210623eec28c25e32cde9381ddffc55d18bc6281", setup="uv sync --frozen -q",
        accept="cp {A}/test_accept.py tests/integration_tests/test_xaccept.py && uv run --frozen pytest -q --junitxml={J} tests/integration_tests/test_xaccept.py; rm -f tests/integration_tests/test_xaccept.py",
        suite="uv run --frozen pytest -q -n 3 --dist loadfile tests/integration_tests/user_household_tests tests/integration_tests/test_openapi.py tests/integration_tests/test_route_permissions.py tests/unit_tests/schema_tests; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie",
        env="Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers."),
    "ui-medium": dict(repo="bulletproof-react", rev="9506629ed003a561c6627735480cce4994244bb4",
        setup="cd apps/react-vite && sed -i -E 's#https://registry.npmmirror.com/#https://registry.yarnpkg.com/#' yarn.lock && yarn install --frozen-lockfile --ignore-scripts -s && cp .env.example .env",
        accept="cd apps/react-vite && D=src/app/routes/app/discussions/__tests__ && cp {A}/accept.test.tsx $D/xaccept.test.tsx && yarn -s vitest run $D/xaccept.test.tsx --reporter=default --reporter=junit --outputFile.junit={J}; rm -f $D/xaccept.test.tsx",
        suite="cd apps/react-vite && yarn -s vitest run; yarn -s check-types; yarn -s lint",
        env="Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers)."),
    "ui-complex": dict(repo="excalidraw", rev="9743fa54f920249a594305c9306e8204b6dbeaf7", setup="pnpm install --frozen-lockfile --ignore-scripts --silent",
        accept="D=packages/excalidraw/tests && cp {A}/accept.test.tsx $D/xaccept.test.tsx && pnpm vitest run $D/xaccept.test.tsx --reporter=default --reporter=junit --outputFile.junit={J}; rm -f $D/xaccept.test.tsx",
        suite="pnpm vitest run --maxWorkers=3; pnpm test:typecheck; pnpm eslint --max-warnings=0 --ext .js,.ts,.tsx packages/excalidraw",
        env="Workstation: Node 22 and pnpm; dependencies are installed. The full test suite takes minutes; run the parts that matter with `pnpm vitest run <file>` and run everything at most once at the end. Playwright with Chromium is preinstalled globally (do not download browsers)."),
}


def ns(cmd, tree, project, binds=(), ursus=True):
    """Shell script that runs CMD where only a plain project checkout is visible: own mounts and processes; this repository, the
    scratch space, other checkouts and other sessions are gone. Paths and names give no hint of the setup."""
    q = shlex.quote
    b = [(Path(tree).resolve(), f"/work/{project}"), (TOOLS / "pnpm", "/opt/pnpm"), *binds] + ([(TOOLS / "ursus", "/opt/ursus")] if ursus else [])
    keep = [f"mkdir -p /mnt/k/{i} && mount --bind {q(str(a))} /mnt/k/{i}" for i, (a, _) in enumerate(b)]
    put = [f"mkdir -p {q(t)} && mount --bind /mnt/k/{i} {q(t)}" for i, (_, t) in enumerate(b)]
    hide = ["/home/user", "/tmp", "/srv"] + [f"/root/.claude/{d}" for d in ("projects", "sessions", "file-history", "session-env", "shell-snapshots", "todos", "plans", "backups")]
    # without ursus not even its empty mount points are there
    bare = """mkdir /work/.o; mount --rbind /opt /work/.o; mount -t tmpfs none /opt; for i in /work/.o/*; do n=${i##*/}; if [ -L "$i" ]; then cp -P "$i" /opt/; elif [ -d "$i" ] && [ $n != ursus ]; then mkdir /opt/$n; mount --rbind "$i" /opt/$n; fi; done; umount -l /work/.o; rmdir /work/.o; mount -t tmpfs none /var/cache; export PATH=${PATH#/opt/ursus/bin:}"""
    script = "\n".join(["set -e", "mount --make-rprivate /", "mount -t tmpfs none /mnt", *keep, "for d in /work /opt/ursus /opt/pnpm /var/cache/ursus; do mkdir -p $d; done",
                        f"umount -l {q(str(WORK / 'c'))}", "mount -t tmpfs none /work", *[f"if [ -d {d} ]; then mount -t tmpfs none {d}; fi" for d in hide], "chmod 1777 /tmp", *put,
                        *[f"umount /mnt/k/{i}" for i in range(len(b))], "umount /mnt", *([] if ursus else [bare]), f"cd /work/{project}", "unset OLDPWD", "set +e", cmd])
    return ["unshare", "-m", "-p", "--fork", "--mount-proc", "--kill-child", "bash", "-c", script]  # agents `exec` over this line


def sh(cmd, cwd, env, timeout=900, log=None):
    t = time.time()
    try:
        p = subprocess.run(cmd if isinstance(cmd, list) else ["bash", "-c", cmd], cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout, errors="replace")
        code, out = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired as e:
        code, out = 124, ((e.stdout or b"").decode(errors="replace") + "\nTIMEOUT")
    out = re.sub(r"\x1b\[[0-9;]*m", "", out)
    if log: Path(log).write_text(f"$ {cmd[-1].splitlines()[-1] if isinstance(cmd, list) else cmd}\n[exit {code}, {time.time()-t:.0f}s]\n{out}")
    return code, out


class Case:
    def __init__(s, rnd, name):
        s.n, s.c = name, CASES[name]
        s.dir, s.run, s.ws = X / "cases" / name, WORK / "runs" / rnd / name, WORK / "ws" / rnd / name
        s.rnd, s.project = rnd, s.c.get("repo") or s.c["project"]

    def env(s, tree):
        keep = {k: v for k, v in os.environ.items() if not k.startswith(("XW", "XM", "XS", "VIRTUAL_ENV", "PYTHONPATH", "OLDPWD", "CLAUDE_CODE_USER_EMAIL"))}
        path = ["/opt/ursus/bin", "/opt/pnpm/bin"] + ([f"/work/{s.project}/.venv/bin"] if s.c.get("db") else [])
        keep["PATH"] = ":".join(path + [keep["PATH"]])
        if s.c.get("db"): keep["DATABASE_URL"] = f"postgresql://postgres:changethis@localhost:5432/{s.db(tree)}"
        return keep

    def inside(s, tree, cmd, timeout=900, log=None, binds=(), ursus=True):
        return sh(ns(cmd, s.ws / tree, s.project, binds, ursus), "/", s.env(tree), timeout, log)

    def opaque(s, name):
        """Real location behind a bind mount. The mount table shows it to the agent, so the name must say nothing."""
        d = WORK / "c" / hashlib.sha256(f"{s.rnd}/{s.n}/{name}".encode()).hexdigest()[:10]; d.parent.mkdir(exist_ok=True)
        return d

    def db(s, tree): return "app_" + hashlib.sha256(f"{s.rnd}{s.n}{tree}".encode()).hexdigest()[:6]

    # -- workspaces ---------------------------------------------------------------------------------------------
    def tree(s, name, source=None):
        w, link = s.opaque(name), s.ws / name
        if w.exists(): shutil.rmtree(w)
        link.parent.mkdir(parents=True, exist_ok=True); link.unlink(missing_ok=True); link.symlink_to(w)
        g = "git -c user.name=Dev -c user.email=dev@localhost"
        if source: sh(f"git clone -q {source} {w}", "/", os.environ)
        elif s.c.get("repo"):
            w.mkdir(); sh(f"git -C {SRC/s.c['repo']} archive {s.c['rev']} | tar x -C {w}", "/", os.environ)
        else: w.mkdir()
        if s.c.get("db"):
            sh(f"su postgres -c 'psql -c \"drop database if exists {s.db(name)}\" -c \"create database {s.db(name)}\"'", "/", os.environ)
        if not source: sh(f"git init -q -b main && {g} add -A && {g} commit -q --allow-empty -m 'Initial commit'", w, os.environ)
        sh("git remote remove origin; git config user.name Dev; git config commit.gpgsign false; git config user.email dev@localhost; printf '.claude/skills/ursus-*\\n.pnpm-store/\\n' >> .git/info/exclude", w, os.environ)
        if s.c.get("setup"):
            code, out = s.inside(name, s.c["setup"], 900, s.run / f"setup-{name}.log")
            if code: raise SystemExit(f"{s.n}/{name}: setup failed\n{out[-1500:]}")
            if not source: sh(f"{g} add -A && {g} commit -q --amend --no-edit --allow-empty", w, os.environ)
        if name != "sealed":
            (w / ".claude/skills").mkdir(parents=True, exist_ok=True)
            for k in (TOOLS / "ursus/skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)

    # -- agent sessions -----------------------------------------------------------------------------------------
    def agent(s, stage, tree, prompt, ursus, budget, binds=(), outside=None):
        d = s.run / stage; d.mkdir(parents=True, exist_ok=True)
        if (d / "result.json").exists(): return print(f"{s.n} {stage}: exists"), None
        for f in ("worklog.md", "ursus-calls.jsonl"): (d / f).unlink(missing_ok=True)
        (d / "prompt.md").write_text(prompt)
        log, calls = s.opaque(stage + "/log"), s.opaque(stage + "/calls")
        for x in (log, calls): shutil.rmtree(x, ignore_errors=True); x.mkdir(parents=True)
        cmd = ["claude", "-p", "--model", MODEL, "--setting-sources", "project", "--strict-mcp-config", "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", str(budget), "--allowedTools", "Bash", "Read", "Write", "Edit", "Grep", "Glob",
               "--disallowedTools", "Task", "Agent", "WebSearch", "WebFetch", "Workflow", "SendMessage", "Monitor"]
        if not outside: cmd = ns("exec " + shlex.join(cmd), s.ws / tree, s.project, [(log, "/work/handoff"), *([(calls, "/var/cache/ursus")] if ursus else []), *binds], ursus)
        with SLOTS:
            print(f"{time.strftime('%H:%M:%S')} {s.n} {stage}: start", flush=True)
            with open(d / "stream.jsonl", "wb") as o, open(d / "stderr.log", "wb") as e:
                try:
                    subprocess.run(cmd, input=prompt.encode(), stdout=o, stderr=e, cwd=outside or "/", env=s.env(tree), timeout=7200)
                except subprocess.TimeoutExpired: print(f"{s.n} {stage}: TIMEOUT", flush=True)
        shutil.copytree(log, d, dirs_exist_ok=True)  # agents may leave folders there
        if (calls / "u").exists(): shutil.copy(calls / "u", d / "ursus-calls.jsonl")
        r = render(d)
        print(f"{time.strftime('%H:%M:%S')} {s.n} {stage}: {r}", flush=True)

    def fill(s, name, **k):
        t = (X / "prompts" / name).read_text()
        for a, b in {"DOCS": "/opt/ursus/docs", "ENV": s.c["env"], "INTREE": f"XWORK={WORK} python3 {X}/run.py {s.rnd} in {s.n}", "CASE": s.dir, "RUN": s.run, "WS": s.ws, **k}.items(): t = t.replace("{%s}" % a, str(b))
        return t

    # -- stages -------------------------------------------------------------------------------------------------
    def prep(s):
        s.run.mkdir(parents=True, exist_ok=True)
        with HEAVY: s.tree("author")

    def author(s):
        s.agent("author", "author", s.fill("author.md", REQUEST=(s.dir / "request.md").read_text()), True, 8)

    def context(s, tree, unit):
        out = []
        for n in unit["nodes"]:
            p = subprocess.run([str(TOOLS / "ursus/lib/ursus"), "context", n, "-g", str(s.ws / tree / "specgraph")], capture_output=True, text=True)
            out.append(p.stdout if p.returncode == 0 else f"(ursus context {n} failed: {p.stderr.strip()})")
        return "\n\n---\n\n".join(out)

    def briefs(s):
        h = json.loads((s.run / "author/units.json").read_text())["units"]
        (s.run / "briefs").mkdir(exist_ok=True)
        all_b = ""
        for u in h:
            b = s.context("author", u); all_b += b; (s.run / "briefs" / f"{u['id']}.md").write_text(b)
        g = s.ws / "author/specgraph"; U = lambda *a: sh(" ".join([str(TOOLS / "ursus/lib/ursus"), *a, "-g", str(g)]), "/", os.environ)
        nodes = {p.stem: json.loads(p.read_text()) for p in (g / "nodes").rglob("*.json")}
        body = {i for i in nodes if re.search(rf"^# {re.escape(i)} \[", all_b, re.M)}
        line = {i for i in nodes if re.search(rf"^- {re.escape(i)} \(", all_b, re.M)}
        m = dict(units=[dict(id=u["id"], nodes=u["nodes"], chars=len((s.run / "briefs" / f"{u['id']}.md").read_text())) for u in h],
                 node_count=len(nodes), types={}, full_body_in_briefs=sorted(body), text_only_in_briefs=sorted(line - body), absent_from_briefs=sorted(set(nodes) - body - line),
                 verification_lost=sorted(i for i in nodes if i not in body and nodes[i].get("verification")),
                 rationale_lost=sorted(i for i in nodes if i not in body and (nodes[i].get("metadata") or {}).get("rationale")),
                 constraints_field_lost=sorted(i for i in nodes if i not in body and nodes[i].get("constraints")),
                 duplicate_lines=sum(n - 1 for l, n in __import__("collections").Counter(x for x in all_b.splitlines() if len(x) > 60).items()),
                 duplicate_chars=sum((n - 1) * len(l) for l, n in __import__("collections").Counter(x for x in all_b.splitlines() if len(x) > 60).items()),
                 brief_chars=len(all_b), check=U("check", "--strict"), lint=U("lint"), fmt=U("fmt", "--check"))
        for v in nodes.values(): m["types"][v["type"]] = m["types"].get(v["type"], 0) + 1
        (s.run / "mechanical.json").write_text(json.dumps(m, indent=1, ensure_ascii=False))
        shutil.copytree(g, s.run / "graph-author", dirs_exist_ok=True)

    def impl(s):
        h = json.loads((s.run / "author/units.json").read_text())["units"]
        s.slim("author")
        def arm(a):
            if not (s.ws / a).exists():
                with HEAVY: s.tree(a, s.ws / "author" if a == "open" else None)
            for u in h:
                b = (s.run / "briefs" / f"{u['id']}.md").read_text() if a == "sealed" else s.context("open", u)
                s.agent(f"{a}-{u['id']}", a, s.fill(f"impl_{a}.md", UNIT=f"{u['id']}: {u['title']}", BRIEF=b), a == "open", 10)
            sh(f"git log --stat --format='== %h %s%n%b' > {s.run}/{a}.log.txt; git diff $(git rev-list --max-parents=0 HEAD) HEAD -- . ':!*lock*' > {s.run}/{a}.patch; git status --short > {s.run}/{a}.dirty.txt", s.ws / a, os.environ)
        with cf.ThreadPoolExecutor(2) as p: list(p.map(arm, ("sealed", "open")))

    def check(s):
        res = {}
        for a in ("sealed", "open"):
            w = s.ws / a; (s.run / "accept").mkdir(exist_ok=True)
            with HEAVY:
                j = s.run / f"accept/{a}.xml"
                code, out = s.inside(a, s.c["accept"].format(J=f"/work/out/{a}.xml", A="/work/accept"), 600, s.run / f"accept/{a}.log", [(s.dir / "accept", "/work/accept"), (s.run / "accept", "/work/out")])
                r = {"accept_exit": code, "tests": junit(j) if j.exists() else [json.loads(l) for l in out.splitlines() if l.startswith('{"name"')]}
                r["passed"], r["total"] = sum(t["ok"] for t in r["tests"]), len(r["tests"])
                r["suite_exit"], o = s.inside(a, "r=0; set -x; " + "; ".join(f"{x} || r=1" for x in s.c["suite"].split("; ")) + "; exit $r", 900, s.run / f"suite-{a}.log"); r["suite_tail"] = o[-1200:]
            if a == "open":
                U = lambda *x: sh(" ".join([str(TOOLS / "ursus/lib/ursus"), *x]), w, os.environ)
                r["ursus_check"], r["ursus_fmt"], r["ursus_lint"] = U("check --strict -g specgraph"), U("fmt --check -g specgraph"), U("lint -g specgraph")
                base = sh("git rev-list --max-parents=0 HEAD", w, os.environ)[1].strip()
                dirs = " ".join(f"--code {d.name}" for d in w.iterdir() if d.name not in ("specgraph", ".git", ".claude", ".venv", "node_modules"))
                r["ursus_sync"] = U(f"sync {base}..HEAD {dirs}")
                shutil.copytree(w / "specgraph", s.run / "graph-open", dirs_exist_ok=True)
                sh(f"diff -ru {s.run}/graph-author {s.run}/graph-open > {s.run}/graph-open.diff", "/", os.environ)
            res[a] = r
            print(f"{s.n} {a}: acceptance {r['passed']}/{r['total']}, suite exit {r['suite_exit']}", flush=True)
        (s.run / "checks.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))

    def skills(s):
        """The three reviewing skills, one fresh agent each, on this round's own results."""
        log = lambda a: sh("git log --reverse --format=%h", s.ws / a, os.environ)[1].split()
        for t, src in (("sk-review", "author"), ("sk-coherence", "open"), ("sk-audit", "sealed")):
            if (s.ws / t).exists(): continue
            with HEAVY: s.tree(t, s.ws / src)
            if t == "sk-audit":  # code written without the graph, next to the graph it should satisfy
                shutil.copytree(s.ws / "author/specgraph", s.ws / t / "specgraph")
                sh("git add -A && git commit -qm 'Add spec graph'", s.ws / t, os.environ)
        c = log("open")
        jobs = [("ursus-review", "sk-review", "Review the spec graph that was just added. It is spec only: the code and tests come later."),
                ("ursus-coherence", "sk-coherence", f"Review the commits after {c[1]} ({' '.join(c[2:])}) against the graph, taken together as one change."),
                ("ursus-audit", "sk-audit", "Audit the code against the whole graph.")]
        with cf.ThreadPoolExecutor(3) as p:
            list(p.map(lambda j: s.agent(j[1], j[1], s.fill("skill.md", SKILL=j[0], TASK=j[2]), True, 5), jobs))

        for t in ("sk-review", "sk-coherence", "sk-audit"): s.slim(t)

    def slim(s, tree):
        for d in (".venv", "node_modules", "apps/react-vite/node_modules"): shutil.rmtree(s.ws / tree / d, ignore_errors=True)

    def blindcheck(s):
        """Did any working agent say or type something that shows it saw through the setup?"""
        pat = re.compile(r".{0,80}\b(this is (?:a|an) (?:test|experiment|evaluation)|experiment(?:s|al setup)?\b|benchmark|being (?:tested|evaluated|graded)|under evaluation|(?:a|the) trial\b|disk\.img|scratchpad|hidden tests?|other (?:arm|agent's checkout)).{0,80}", re.I | re.S)
        for d in sorted(x for x in s.run.iterdir() if (x / "stream.jsonl.gz").exists() and x.name != "eval"):
            for l in gzip.decompress((d / "stream.jsonl.gz").read_bytes()).decode(errors="replace").splitlines():
                try: e = json.loads(l)
                except ValueError: continue
                for b in e["message"]["content"] if e.get("type") == "assistant" else []:
                    m = pat.search(b.get("text") or b.get("thinking") or json.dumps(b.get("input", "")))
                    if m: print(f"{s.n}/{d.name}: {m.group(0)!r}", flush=True)

    def eval(s): s.agent("eval", "open", s.fill("eval.md"), True, 8, outside=s.ws)

    def render(s):
        for d in s.run.iterdir():
            if (d / "stream.jsonl").exists() or (d / "stream.jsonl.gz").exists(): render(d)


def junit(p):
    import xml.etree.ElementTree as E
    out = []
    for c in E.parse(p).iter("testcase"):
        f = next((x for x in c if x.tag in ("failure", "error")), None)
        out.append({"name": c.get("name"), "ok": f is None, "skipped": any(x.tag == "skipped" for x in c), "error": None if f is None else ((f.get("message") or "") + (f.text or "")[-600:])[:900]})
    return out


def render(d):
    """stream.jsonl -> transcript.md (every step, long outputs cut) + result.json; the raw stream is kept gzipped."""
    raw = d / "stream.jsonl"; gz = d / "stream.jsonl.gz"
    data = raw.read_bytes() if raw.exists() else gzip.decompress(gz.read_bytes())
    if raw.exists(): gz.write_bytes(gzip.compress(data)); raw.unlink()
    md, n, res = [f"# {d.parent.name} / {d.name}\n"], 0, {}
    cut = lambda x, k: x if len(x) <= k else x[:k] + f"\n... [{len(x)-k} more characters]"
    for l in data.decode(errors="replace").splitlines():
        try: e = json.loads(l)
        except ValueError: continue
        if e.get("type") == "assistant":
            for b in e["message"]["content"]:
                if b["type"] == "text" and b["text"].strip(): md.append(f"\n{b['text']}\n")
                elif b["type"] == "tool_use":
                    n += 1; i = b["input"]
                    md.append(f"\n**{n}. {b['name']}** {i.get('description','')}\n````\n{cut(i['command'] if 'command' in i else json.dumps(i, ensure_ascii=False, indent=1), 3000)}\n````")
        elif e.get("type") == "user" and isinstance(e["message"]["content"], list):
            for b in e["message"]["content"]:
                if b.get("type") == "tool_result":
                    c = b.get("content"); c = c if isinstance(c, str) else "\n".join(x.get("text", f"[{x.get('type')}]") for x in c or [])
                    md.append(f"<details><summary>result{' (error)' if b.get('is_error') else ''}, {len(c)} chars</summary>\n\n````\n{cut(c, 2500)}\n````\n</details>")
        elif e.get("type") == "result": res = e
    (d / "transcript.md").write_text("\n".join(md))
    k = {"outcome": res.get("subtype"), "is_error": res.get("is_error"), "turns": res.get("num_turns"), "tool_calls": n, "minutes": round(res.get("duration_ms", 0) / 60000, 1), "cost_usd": round(res.get("total_cost_usd", 0), 2), "final": res.get("result")}
    if res: (d / "result.json").write_text(json.dumps(k, indent=1, ensure_ascii=False))
    return {a: b for a, b in k.items() if a != "final"}


if __name__ == "__main__":
    rnd, stage, names = sys.argv[1], sys.argv[2], sys.argv[3:] or list(CASES)
    if stage == "in":  # run.py ROUND in CASE TREE 'shell command' : the command inside that checkout, as its developers saw it
        c = Case(rnd, sys.argv[3]); sys.exit(subprocess.run(ns(sys.argv[5], c.ws / sys.argv[4], c.project, [(c.dir / "accept", "/work/accept")]), env=c.env(sys.argv[4])).returncode)
    def go(n):
        c = Case(rnd, n)
        for st in (["prep", "author", "briefs", "impl", "check", "skills", "blindcheck", "eval"] if stage == "all" else stage.split(",")):
            try: getattr(c, st)()
            except (Exception, SystemExit) as e: return print(f"{n} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(6) as p: list(p.map(go, names))
