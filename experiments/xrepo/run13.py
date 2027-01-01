#!/usr/bin/env python3
"""Round thirteen. run13.py base ARM | chain ARM-N... | score ARM-N...   Needs XWORK, XNEW"""
import concurrent.futures as cf, json, os, re, shutil, sys, time
from pathlib import Path
import run12, run9, side12, side13, mutants12 as MU
from run12 import Chain, check0, NEW
from run9 import P, WORK, X, many, sh, ur
RND = "r13" + os.environ.get("XTAG", ""); run12.SIDE = False; F = ["", *side13.RULES]
CARE = "- So nothing in a test shows which entries hang on it, and it can be the only proof of an entry in quite another part. Before you delete, merge or rewrite a test, or remove what it runs through, write down what each of its assertions proves, and search all of these files for the entries that say so. Each of them that still stands has to be proven afterwards by another test, as strongly as before.\n"
NAME = "- Name the tests that prove it, in brackets, as far as there are any: `Verified by: integration test (test_guest_cannot_edit, test_guest_cannot_delete)`. CI checks that they exist.\n"
UNLISTED = ("average", "links")  # in `names` these two proofs are on nobody's list, as happens when somebody extends a test


def arm_of(arm, o, telling=False):
    """the README and the check of one arm, on a base of the kind `kind`"""
    R, K = o / "spec/README.md", o / "ci/check-spec.sh"; A = "- Name no test, file or command: they change while the rule stays.\n"
    def sub(f, a, b): t = f.read_text(); assert t.count(a) == 1, a; f.write_text(t.replace(a, b))
    if arm in ("care", "gate", "terms"): sub(R, A, A + CARE)
    if arm in ("names", "both"):
        sub(R, A, NAME + (CARE.replace("So nothing in a test shows which entries hang on it, and it can", "A test can") if arm == "both" else ""))
        t = K.read_text(); q = Path(WORK / "runs").parent; n = (run12.BASE, t)  # the check of round twelve's arm `named`
        sub(K, "    binds && NF {text = 1;", "    binds && NF {gsub(/ \\(test_[A-Za-z0-9_, ]*\\)/, \"\"); text = 1;")
        sub(K, "# Something links to every part of an appendix", re.search(r'"""(# Every test that an entry names exists.*?)"""\)', Path(run12.__file__).read_text(), re.S)[1].replace("\\\\", "\\"))
        for k, (_, f, h, test) in side13.RULES.items():
            if k in UNLISTED: continue
            p = o / "spec/product" / f; t = p.read_text(); m = re.search(r"(?ms)^#+ " + re.escape(h) + r"\n.*?^Verified by: [^\n]*$", t); assert m, h; line = m[0].rsplit("\n", 1)[1]; n = test if telling else side13.NEW[test]
            if n not in line: p.write_text(t[:m.end()] + (" (" + n + ")" if "(" not in line else "") + t[m.end():] if "(" not in line else t[:m.end() - 1] + ", " + n + ")" + t[m.end():])
        for p in (o / "spec").rglob("*.md"):
            t = p.read_text(); u = t
            for a, b in side13.NEW.items(): u = re.sub(rf"\b{a}\b", b, u)
            if p.name != "README.md" and arm in ("names", "both") and not telling: p.write_text(u)
    if arm == "gate": X13 = (X / "prompts/r13/gate.sh").read_text(); sub(R, A + CARE, A + CARE + (X / "prompts/r13/gate.md").read_text()); sub(K, "# Something links to every part of an appendix", X13 + "\n# Something links to every part of an appendix")
    if arm == "terms": shutil.copy(X / "prompts/r13/glossary.md", o / "spec/glossary.md"); sub(R, CARE, CARE + (X / "prompts/r13/terms.md").read_text())
    if arm.startswith("seam"): import seam13; seam13.put(o, arm)


def start(s, arm):
    o = s.fresh(); n = run12.base("named" if arm.replace("telling", "") in ("names", "both") else "kind", o)
    if arm.replace("telling", "") in ("names", "both"):  # only the base's names, not its instructions
        shutil.copy(NEW / "spec/README.md", o / "spec/README.md"); shutil.copy(NEW / "ci/check-spec.sh", o / "ci/check-spec.sh")
        for f, a, b in (("spec/README.md", "at most 20 KB", "at most 30 KB"), ("ci/check-spec.sh", "(20)", "(30)"), ("ci/check-spec.sh", "KB:-20", "KB:-30")): p = o / f; p.write_text(p.read_text().replace(a, b))
    side13.plant(o, telling="telling" in arm); arm_of(arm.replace("telling", "") or "kind", o, "telling" in arm); s.repo(); s.skills(); s.git("commit -q --amend --no-edit --date='40 days ago'"); print(arm, n, "entries; start:", check0(o), flush=True); return o


def chain(*a):
    def one(x):
        arm, n, k = (x.split("-") + ["users"])[:3]; s = Chain(RND, f"mealie-md/{arm}/0-{n}"); w = s.ws / "w"
        if not (s.run / "heads.json").exists(): start(s, arm); s.setup(); (s.run / "heads.json").write_text(json.dumps({"start": s.git("rev-parse HEAD")}))
        H = json.loads((s.run / "heads.json").read_text())
        if k in H: return
        s.git("switch -q main"); s.git("reset -q --hard"); s.git("clean -fdq"); s.git(f"switch -qC {k}-change main")
        s.agent(k, (X / "prompts/r12/work.md").read_text().replace("{REQUEST}", next(q for q in (X / f"cases/seams/{k}.md", X / f"cases/proofs/{k}.md") if q.exists()).read_text().strip()), 8); s.commit(s.run / k); red = []
        for i in (1, 2):
            c, log = check0(w.resolve(), "main"); red.append(log if c else "")
            if not c: break
            s.agent(f"{k}-ci{i}", (X / "prompts/r6/ci-red.md").read_text().replace("{LOG}", log[:6000]), 3, resume=k); s.commit(s.run / f"{k}-ci{i}")
        (s.run / k / "ci.json").write_text(json.dumps(red)); s.git(f"diff main HEAD > {s.run}/{k}/change.patch"); H[k] = s.git("rev-parse HEAD"); (s.run / "heads.json").write_text(json.dumps(H)); print(time.strftime("%H:%M:%S"), x, "red" if red[0] else "green", flush=True)
    ur(); many(one, a)


def score(*a):
    """With each fault in turn: which tests notice? And without one, as the control. ARM-N[:start]"""
    def one(x):
        y, k = (x.split(":") + ["users"])[:2]; arm, n = y.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); f = s.run / f"score-{k}.json"
        if f.exists() or k not in (H := json.loads((s.run / "heads.json").read_text())): return
        q = Chain(RND, f"mealie-md/{arm}/0-{(900 if k == 'start' else 100) + int(n)}"); o = q.fresh(); r = sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode; q.setup(); side13.faults(o); out = {}
        G = "admin_users_item_id|users_item_id|delete_user|users\\.delete"
        def go(w): q.inside("w", f"PYTEST_XDIST_WORKER=q{w} FAULT={w} timeout 600 uv run --frozen pytest -q $(grep -rlE '{G}' tests --include='test_*.py') -p no:cacheprovider -p no:logging --tb=no -k 'not test_init_superuser' -n 0 --junitxml=q{w}.xml >q{w}.log 2>&1", 700, binds=q.binds(), ursus=False); return MU.failed(o / f"q{w}.xml")
        with cf.ThreadPoolExecutor(3) as e: R = dict(zip(F, e.map(go, F)))
        c = set(R[""][0]); out = {w: sorted(set(b) - c) for w, (b, _) in R.items() if w}; f.write_text(json.dumps({"ran": R[""][1], "control": sorted(c), "noticed": out})); print(x, "ran", R[""][1], "control fails", sorted(c), "LOST", [w for w in out if not out[w]], flush=True); shutil.rmtree(o)
    ur(); many(one, a)


def author(n="1"):
    s = Chain(RND, f"mealie-md/seamauthor/0-{n}"); start(s, "seamauthor"); s.setup(); s.git("switch -qC seams main"); s.agent("author", (X / "prompts/r13/seam-author.md").read_text(), 8); s.commit(s.run / "author"); print(check0((s.ws / "w").resolve(), "main")); shutil.copy((s.ws / "w").resolve() / "spec/technical/seams.md", s.run / "seams.md"); print((s.run / "seams.md").stat().st_size)


def hidden(*a):
    """the hidden tests of a request on what came out: ARM-N-K"""
    def one(x):
        arm, n, k = x.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); f = s.run / f"hidden-{k}.json"
        if f.exists() or k not in (H := json.loads((s.run / "heads.json").read_text())): return
        q = Chain(RND, f"mealie-md/{arm}/0-{200 + int(n)}"); o = q.fresh(); r = sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode; q.setup(); t = f"tests/integration_tests/test_zz_{k}.py"; shutil.copy(X / f"cases/seams/test_{k}.py", o / t)
        q.inside("w", f"timeout 600 uv run --frozen pytest -q {t} -p no:cacheprovider -p no:logging --tb=short -n 0 --junitxml=h.xml >h.log 2>&1", 700, binds=q.binds(), ursus=False); b, c = MU.failed(o / "h.xml"); shutil.copy(o / "h.log", s.run / f"hidden-{k}.log"); f.write_text(json.dumps({"ran": c, "failed": b})); print(x, "ran", c, "FAILED", b, flush=True); shutil.rmtree(o)
    many(one, a)


def review(*a):
    """A fresh reviewer, with the README and the request only: ARM-N"""
    def one(x):
        arm, n = x.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); pr = os.environ.get("XPROVE"); q = Chain(RND, f"mealie-md/{arm}/0-{(350 if pr else 300) + int(n)}"); w = (s.ws / "w").resolve(); H = json.loads((s.run / "heads.json").read_text()); o = q.fresh()
        r = sh(f"git clone -q --no-hardlinks {w} {o} && cd {o} && git remote remove origin && git config user.name Dev && git config user.email dev@localhost && git switch -qC users-change {H['users']} && git branch -f main {H['start']}", "/"); assert not r.returncode, r.stderr
        q.setup(); q.agent("review", (X / ("prompts/r13/review-prove.md" if pr else "prompts/r12/review.md")).read_text().replace("{REQUEST}", (X / "cases/proofs/users.md").read_text().strip()), 3); print(x, json.loads((q.run / "review/result.json").read_text())["final"], "\n-----", flush=True)
    ur(); many(one, a)


def base(arm): s = Chain(RND, f"mealie-md/{arm}/0-90"); print(start(s, arm)); s.setup(); (s.run / "heads.json").write_text(json.dumps({"start": s.git("rev-parse HEAD")}))


if __name__ == "__main__": {"author": author, "review": review, "hidden": hidden, "chain": chain, "score": score, "base": base}[sys.argv[1]](*sys.argv[2:])
