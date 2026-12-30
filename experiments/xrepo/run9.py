#!/usr/bin/env python3
"""Step four of the plan (CONVERSION.md): the final files, used as a project would.   run9.py levels N... | ...   Needs XWORK, and XNEW = the checkout with the new ursus"""
import concurrent.futures as cf, json, os, re, shutil, sys
from pathlib import Path
import run6, run7, run8
from run2 import CASES, WORK, X, junit
from run8 import G, sh, many
NEW = Path(os.environ["XNEW"]) / "template"; P = lambda n: (X / "prompts/r9" / n).read_text(); MD = WORK / "c/opt/md"
CASES["levels"] = {"project": "shelfie", "env": ""}


class Flow(run7.Flow):
    """The two markdown tools are installed, nothing else hints at anything"""
    def binds(s): return [(MD, "/work/tools")]
    def env(s, tree): e = super().env(tree); e["PATH"] = "/work/tools/bin:" + e["PATH"]; return e
    def fresh(s, name="w"):
        o = s.opaque(name); shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); l = s.ws / name; l.unlink(missing_ok=True); l.symlink_to(o); return o
    def repo(s): r = sh(f"git init -q -b main; git config user.name Dev; git config user.email dev@localhost; git config commit.gpgsign false; git add -A; git commit -qm Start", s.ws / "w"); assert not r.returncode, r.stderr


def check(d, base, **e):
    r = sh(f"sh {NEW}/ci/check-spec.sh {base}", d) if not e else None
    r = r or sh(" ".join(f"{k}='{v}'" for k, v in e.items()) + f" sh {NEW}/ci/check-spec.sh {base}", d); return r.returncode, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not re.match(r"Finding|Linting|Summary|markdownlint-cli2 v|🔍|$", l))


def levels(*a):
    def one(n):
        s = Flow("r9", f"levels/x/0-{n}"); s.setup = lambda *_: None
        if (s.run / "a/result.json").exists(): return
        o = s.fresh(); shutil.copytree(NEW / "docs", o / "docs"); s.repo(); s.agent("a", P("levels.md").replace("{NOTES}", (X / "cases/levels/notes.md").read_text()), 2); s.commit(s.run / "a"); shutil.copytree(o / "docs/spec", s.run / "a/spec", dirs_exist_ok=True); print(check(o, "HEAD"))
    many(one, a)



# -- a first spec for a project without one, with three faults planted that look like faults
ADOPT = {
    "api": ("api-medium", "the server in `backend/`", "The web app follows another time.", [
        ("backend/app/api/routes/items.py", '    if not current_user.is_superuser and (item.owner_id != current_user.id):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    return item\n\n\n@router.post', '    return item\n\n\n@router.post'),
        ("backend/app/models.py", '    password: str | None = Field(default=None, min_length=8, max_length=128)', '    password: str | None = Field(default=None, max_length=128)'),
        ("backend/app/api/routes/items.py", '        count_statement = (\n            select(func.count())\n            .select_from(Item)\n            .where(Item.owner_id == current_user.id)\n        )\n', '        count_statement = select(func.count()).select_from(Item)\n')]),
    "ui": ("ui-medium", "the app in `apps/react-vite`", "The other apps are only variants of it and need no spec.", [
        ("apps/react-vite/src/features/discussions/components/update-discussion.tsx", "    <Authorization allowedRoles={[ROLES.ADMIN]}>\n", "    <>\n"),
        ("apps/react-vite/src/features/discussions/components/update-discussion.tsx", "    </Authorization>\n", "    </>\n"),
        ("apps/react-vite/src/features/discussions/components/update-discussion.tsx", "import { Authorization, ROLES } from '@/lib/authorization';\n", ""),
        ("apps/react-vite/src/lib/auth.tsx", "    lastName: z.string().min(1, 'Required'),\n    password: z.string().min(5, 'Required'),", "    lastName: z.string().min(1, 'Required'),\n    password: z.string().min(3, 'Required'),"),
        ("apps/react-vite/src/utils/format.ts", "'MMMM D, YYYY h:mm A'", "'MMMM M, YYYY h:mm A'")])}
NOENV = "Dependencies aren't installed here: read, don't run."


UR = MD.parent / ("ur-" + sh(f"find {NEW} -type f | sort | xargs cat | sha256sum", "/").stdout[:8])


class Repo(Flow):
    more = ["Skill"]
    def binds(s): return [(MD, "/work/tools"), (UR, "/work/ursus")]
    def skills(s):
        w = s.ws / "w"
        for k in (NEW / "skills").iterdir(): shutil.copytree(k, w / ".claude/skills" / k.name, dirs_exist_ok=True)
        s.git("add -A -f .claude/skills")


def ur():
    if not UR.exists(): shutil.copytree(NEW, UR / "template")


def adopt(*a):
    def one(x):
        case, what, rest, faults = ADOPT[x.split("-")[0]]; s = Repo("r9", f"{case}/adopt/0-{x.split('-')[1]}")
        if (s.run / "adopt/result.json").exists(): return
        s.setup = lambda *_: None; o = s.fresh(); c = CASES[case]; r = sh(f"git -C {WORK}/src/{c['repo']} archive {c['rev']} | tar x -C {o}", "/"); assert not r.returncode, r.stderr
        for f, b, n in faults: p = o / f; t = p.read_text(); assert t.count(b) == 1, (f, b, t.count(b)); p.write_text(t.replace(b, n))
        s.repo(); s.skills(); s.git("commit -q --amend --no-edit"); s.agent("adopt", P("adopt.md").replace("{WHAT}", what).replace("{REST}", rest).replace("{ENV}", NOENV), 10); s.commit(s.run / "adopt")
        shutil.copytree(o / "docs/spec", s.run / "adopt/spec", dirs_exist_ok=True); s.git(f"diff main HEAD -- . ':!docs/spec' > {s.run}/adopt/other.patch"); s.git(f"log --format=%h%n%B%n --stat main..HEAD > {s.run}/adopt/log.txt"); print(x, check(o, "main"), flush=True)
    ur(); many(one, a)


def separate(*a):
    """The large spec, written before the levels: all under Rules, then an agent brings every entry to its level"""
    def one(n):
        s = Repo("r9", f"mealie-md/separate/0-{n}")
        if (s.run / "sep/result.json").exists(): return
        s.setup = lambda *_: None; o = s.fresh()
        r = sh(f"git -C {WORK}/src/mealie archive {CASES['api-complex']['rev']} | tar x -C {o} && cd {o} && git init -q && git apply {X}/bases/mealie-plan.patch; rm -rf .git specgraph", "/"); assert not r.returncode, r.stderr
        shutil.copytree(NEW / "docs", o / "docs", dirs_exist_ok=True); shutil.copytree(NEW / "ci", o / "ci"); T = WORK / "record8/tree"
        for f in T.rglob("*.md"):
            if f.name == "README.md": continue
            t = re.sub(r"(?m)^Holds in:.*\n+", "", f.read_text()); t = re.sub(r"\n{3,}", "\n\n", re.sub(r"(?m)^##", "###", t)); h, _, b = t.partition("\n### ") if "\n### " in t else (t, "", ""); g = o / "docs/spec/product" / f.relative_to(T); g.parent.mkdir(parents=True, exist_ok=True); g.write_text(h.rstrip() + "\n\n## Rules\n\n### " + b if b else h)
        p = o / "AGENTS.md"; p.write_text(p.read_text().replace("## Project Overview", "Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n\n## Project Overview", 1)); s.repo(); s.skills(); s.git("commit -q --amend --no-edit --date='40 days ago'"); print(n, "start:", check(o, "HEAD"), flush=True)
        if os.environ.get("XDRY"): return
        s.git("switch -qc levels"); s.agent("sep", P("separate.md"), 8); s.commit(s.run / "sep"); shutil.copytree(o / "docs/spec", s.run / "sep/spec", dirs_exist_ok=True); s.git(f"diff main HEAD > {s.run}/sep/change.patch"); print(n, check(o, "main"), flush=True)
    ur(); many(one, a)



# -- four changes in a row on the large project: request, spec first, code first (with a question), request; then an audit
COPY = """
### A cookbook can be copied into one's own household

POST /api/households/cookbooks/{id}/copy makes a copy in the requester's own household, of one of its cookbooks or of one that another household in the group has.
The body may have a name for the copy; without one it is named after the original.
Description and filter are taken over.
It answers 201 with the new cookbook in the usual shape.
The original stays as it is, and later changes to one don't touch the other.
A cookbook that doesn't exist or belongs to another group gives 404.
"""
SAY = {"3a": "The owner has written into the spec how copying cookbooks should work; it is the last commit on this branch. Build it. Backend only.", "answer": "The owner has answered the question in the spec. Carry it out.", "audit": "It is time for the weekly look at whether code and spec still agree."}


class Chain(Repo):
    def commits(s, *names):
        for n, msg in names:
            t = (X / "cases/mealie-audit" / next(f.name for f in (X / "cases/mealie-audit").iterdir() if f.name.startswith(n))).read_text(); p = s.run / f"{n}.patch"; p.write_text(t[t.index("diff --git"):]); r = sh(f"git apply --index {p} && git commit -qm '{msg}'", s.ws / "w"); assert not r.returncode, n + r.stderr

    def step(s, name, answer=None):
        f = s.run / "heads.json"; w = s.ws / "w"; h = json.loads(f.read_text()) if f.exists() else {}
        if name in h: return print(name, "exists")
        if not h:
            q = Repo("r9", "mealie-md/separate/0-1"); o = s.fresh(); r = sh(f"git clone -q --no-hardlinks {(q.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin && git switch -q levels && rm -f docs/spec/open.md && git config user.name Dev && git config user.email dev@localhost && git config commit.gpgsign false && git add -A && git commit -q --allow-empty -m Levels && git reset -q --soft $(git rev-list --max-parents=0 HEAD) && git commit -q --amend -m Mealie --date='40 days ago' && git branch -f main && git switch -q main && git branch -D levels", "/"); assert not r.returncode, r.stderr
            sh("GIT_COMMITTER_DATE=\"$(date -d '40 days ago' -R)\" git commit -q --amend --no-edit --date='40 days ago'", w); h["start"] = s.git("rev-parse HEAD"); print("start", check(w, "HEAD"), s.git("log --format=%cd"), flush=True)
        s.setup("w"); s.git("switch -q main"); s.git("clean -fdq")
        if name != "answer": s.git("switch -qC change main")
        else: s.git("switch -q change"); q = w / "docs/spec/open.md"; shutil.copy(q, s.run / "open.md"); q.write_text(q.read_text().rstrip() + f"\n\n**Owner:** {answer}\n"); s.git("commit -qam 'Answer'")
        if name == "3a": q = next(p for p in (w / "docs/spec/product").rglob("cookbooks.md")); t = q.read_text(); a = "\n### Writing cookbooks"; assert a in t; d = "####" if "#### A cookbook can be downloaded as a PDF" in t else "###"; q.write_text(t.replace(a, COPY.replace("###", d) + a, 1)); s.git("commit -qam 'Copying cookbooks'")
        if name == "code": s.commits(("0010", "Keep unused invitations for a week instead of four days"), ("0004", "Set rating and favorite the same way for new and existing entries"))
        if name == "audit": s.git("switch -q main"); s.commits(*[(n, m + "\n\nSpec: none (refactoring)") for n, m in (("0001", "Count purged exports without a counter"), ("0002", "Split the trimming of checked shopping list items"), ("0003", "Return early when an API token can not be deleted"), ("0007", "Let the date do the arithmetic in the share dialog"), ("0011", "Create the reset token in one statement"), ("0012", "Name the lifetime of reset tokens"))])
        env = s.c["env"]; log = check(w, "main")[1]
        text = P("red.md").replace("{WHO}", "A colleague").replace("{LOG}", log).replace("{ENV}", env) if name == "code" else P("work.md").replace("{REQUEST}", SAY.get(name) or (s.dir / f"{name}.md").read_text()).replace("{ENV}", env)
        s.agent(name, text, 8); s.commit(s.run / name); at = s.git("rev-parse HEAD"); red, log = check(w, h["merged"] if name == "audit" else "main"); (s.run / name / "ci.txt").write_text(f"{red}\n{log}"); print(name, "CI:", red, log[:600], flush=True)
        if red and "open.md" not in log: s.agent(name + "ci", s.fill("r6/ci-red.md", LOG=log), 4, resume=name); s.commit(s.run / (name + "ci")); red, log = check(w, "main"); print(name, "CI now:", red, log[:600], flush=True)
        base = h["merged"] if name == "audit" else s.git("rev-parse main"); s.git(f"diff {base} HEAD -- . ':!*lock*' > {s.run}/{name}/change.patch"); s.git(f"diff {base} HEAD -- docs/spec > {s.run}/{name}/spec.patch"); s.git(f"log --format=%h%n%B {base}..HEAD > {s.run}/{name}/log.txt")
        if name in ("1a", "3a", "1b"): s.k = int(name[0]); s.score(name[1], name)
        h[name] = s.git("rev-parse HEAD")
        if not (w / "docs/spec/open.md").exists() and name != "audit": s.git("switch -q main"); s.git("merge -q --ff-only change"); h["merged"] = s.git("rev-parse HEAD")
        f.write_text(json.dumps(h))
        if name in ("1b", "answer"):
            for k, x in ((3, "a"), (1, "b" if name == "1b" else "a")): s.k = k; s.score(x, f"all{k}-{name}")


def chain(*a):
    ur(); c = Chain("r9", "mealie-md/chain/1-1")
    if a[0] == "answer": return c.step(*a)
    for n in a: c.step(n)



def statements(d):
    """(level, file, entry, sentence) of a spec"""
    out = []
    for p in sorted(Path(d).rglob("*.md")):
        if p.name in ("README.md", "open.md"): continue
        lvl = head = ""
        for l in p.read_text().split("\n"):
            if l.startswith("## "): lvl, head = l[3:].strip(), ""
            elif l.startswith("#"): head = l.lstrip("# ") if lvl else ""
            elif l.strip() and lvl and len(l) > 25: out.append((lvl, str(p.relative_to(d)), head, l.strip()))
    return out


def judge(*a):
    """FLOW:STAGE  a fresh agent compares 20 random rules with the code and says whether 10 more entries stand on their level"""
    import random
    def one(x):
        flow, st, *seed = x.split(":"); q = Repo("r9", flow); s = Repo("r9j" + "".join(seed), flow); s.setup = lambda *_: None; o = s.fresh()
        if (s.run / "judge/result.json").exists(): return
        r = sh(f"git clone -q --no-hardlinks {(q.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin; rm -rf .claude/skills/ursus-* docs/spec/open.md", "/"); al = statements(o / "docs/spec"); R = random.Random(flow)
        old = [tuple(z) for z in json.loads((Repo("r9j", flow).run / "list.json").read_text())] if seed else []; al = [z for z in al if z not in old]
        rules = R.sample([z for z in al if z[0] == "Rules"], 20); o2 = [z for z in al if z[0] != "Rules"]; rest = R.sample(o2, min(10, len(o2))); L = rules + rest; (s.run).mkdir(parents=True, exist_ok=True); (s.run / "list.json").write_text(json.dumps(L, indent=1, ensure_ascii=False))
        sh("git config user.name Dev; git config user.email dev@localhost; git config commit.gpgsign false; git add -A; git commit -qm x", o); s.agent("judge", P("judge.md").replace("{LIST}", "\n".join(f"{n}. [{z[1]}, {z[0]}, \"{z[2]}\"] {z[3]}" for n, z in enumerate(L, 1))), 4)
        J = {j["n"]: j for j in json.loads((s.run / "judge/judge.json").read_text())["statements"]}
        for n, z in enumerate(L, 1):
            j = J.get(n, {}); 
            if j.get("verdict") != "true" or not j.get("level_ok"): print(f"{x} {n} {z[0]} {j.get('verdict')} level_ok={j.get('level_ok')} {j.get('level')} | {z[3]} | {j.get('evidence')}", flush=True)
        print(x, {v: sum(J[n]["verdict"] == v for n in range(1, 21) if n in J) for v in ("true", "false", "unclear")}, flush=True)
    many(one, a)


if __name__ == "__main__": globals()[sys.argv[1]](*sys.argv[2:])
