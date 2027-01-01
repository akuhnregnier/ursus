#!/usr/bin/env python3
"""Does a rule keep its proof when other parts of the product change?   run12.py base | chain ARM-N... | score ARM-N... | table   Needs XWORK, and XNEW = the checkout with ursus"""
import collections, json, os, re, shutil, sys, time
from pathlib import Path
import mutants12 as MU, run9, side12
from run9 import NEW, P, WORK, X, Repo, check, many, sh, ur
RND = "r12" + os.environ.get("XTAG", ""); C = X / "cases/proofs"; STEPS = ["zip", "copy", "users", "list", "tidy"]
OLD = Repo("r9", "mealie-md/separate/0-1"); BASE = Path(WORK / "c/0c65384aa3"); VENV = WORK / "c/9175948fa4/.venv"; ARMS = ("kind", "care", "named", "all"); SIDE = bool(os.environ.get("XSIDE")); STEPS = os.environ["XLIST"].split() if os.environ.get("XLIST") else STEPS
ENV = "The dependencies are installed. `uv run --frozen pytest -q -p no:logging -n 2 tests` runs all server tests (a few minutes), a single file runs in seconds. The tests of the language model parser (`test_nlp_parser*`), `test_claims_logging` and `test_public_without_native_id_warns_and_stays_confidential` fail here without the network, also before your change. The markdown tools that CI uses are installed too: `sh ci/check-spec.sh main` is what CI runs."
FULL = "uv run --frozen pytest -q -p no:cacheprovider -p no:logging --tb=no"


class Chain(Repo):
    def binds(s): return [*super().binds(), (VENV, "/work/mealie/.venv")]
    def opaque(s, name): d = Path("/srv") / super().opaque(name).name; d.parent.mkdir(exist_ok=True); return d
    def setup(s, tree="w"): (s.ws / tree / ".venv").mkdir(exist_ok=True)


def kind(head, text, names):
    if names: return sorted({"unit test" if "unit_tests" in f else "integration test" for _, f in names}, key=["unit test", "integration test"].index)
    if re.search(r"\b(page|button|dialog|app|click|menu|screen|shown|tab|browser)\b", head + text): return ["end-to-end test"]
    return ["integration test"]


def verified(o, named):
    """A last line for every rule and constraint; with NAMED also the tests that prove it"""
    T = json.loads((C / "tests.json").read_text()); n = 0; T = {**T, **side12.TESTS} if SIDE else T
    for p in sorted((o / "spec").rglob("*.md")):
        if p.name == "README.md": continue
        t = p.read_text(); parts = re.split(r"(?m)^(?=#+ )", t); out = []; binds = False
        for i, q in enumerate(parts):
            h, _, b = q.partition("\n"); d = len(h) - len(h.lstrip("#"))
            if d == 2: binds = h[3:].strip() in ("Rules", "Constraints")
            deeper = i + 1 < len(parts) and len(parts[i + 1]) - len(parts[i + 1].lstrip("#")) > d
            if d > 2 and binds and (b.strip() or not deeper):
                x = T.get(h.lstrip("# ").strip(), []); k = kind(h, b, x); n += 1
                say = ", ".join(z + (" (" + ", ".join(sorted({a for a, f in x if ("unit_tests" in f) == (z == "unit test")})) + ")" if named and x else "") for z in k)
                q = q.rstrip() + f"\n\nVerified by: {say}\n" + ("\n" if i + 1 < len(parts) else "")
            out.append(q)
        p.write_text("".join(out))
    return n


def base(arm, o):
    r = sh(f"git -C {BASE} archive HEAD | tar x -C {o}", "/"); assert not r.returncode, r.stderr
    shutil.move(o / "docs/spec", o / "spec"); shutil.rmtree(o / "ci"); shutil.copytree(NEW / "ci", o / "ci"); shutil.copy(NEW / "spec/README.md", o / "spec/README.md")
    for k in (o / ".claude/skills").glob("ursus-*"): shutil.rmtree(k)
    p = o / "AGENTS.md"; t = p.read_text(); assert "docs/spec/README.md" in t; p.write_text(t.replace("docs/spec", "spec")); n = verified(o, arm == "named"); R = o / "spec/README.md"; K = o / "ci/check-spec.sh"
    if SIDE: side12.plant(o)
    def sub(f, a, b): t = f.read_text(); assert t.count(a) == 1, a; f.write_text(t.replace(a, b))
    # three rules were proven twice; once is enough here
    q = o / "tests/unit_tests/services_tests/ingredient_parser"; b = next(f for f in q.glob("test_*.py") if "def test_parser_ingredient_match" in f.read_text()); t = b.read_text()
    for i in ("unit abbreviation", "plural unit abbreviation", "food alias", "unit alias"): t, m = re.subn(r"        pytest\.param\((?:(?!        pytest\.param\().)*?id=\"%s\",\n        \),\n" % i, "", t, flags=re.S); assert m == 1, i
    b.write_text(t); b = q / "test_openai_parser.py"; b.write_text(b.read_text().replace("thisismyalias", "IHaveAnAlias")); sub(o / "tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py", ' "orgURL", "extras", "nutrition"', ' "orgURL", "nutrition"')
    sub(R, "at most 20 KB", "at most 30 KB"); sub(K, "(20)", "(30)"); sub(K, "KB:-20", "KB:-30"); A = "- Name no test, file or command: they change while the rule stays.\n"
    if arm == "care": sub(R, A, A + "- So nothing in a test shows which entries hang on it, and it can be the only proof of an entry in quite another part. Before you delete, merge or rewrite a test, or remove what it runs through, write down what each of its assertions proves, and search all of these files for the entries that say so. Each of them that still stands has to be proven afterwards by another test, as strongly as before.\n")
    if arm == "all": sub(R, "- Before you start, read in full:\n", "- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:\n")
    if arm == "named":
        sub(R, A, "- Name the tests that prove it, in brackets, as far as there are any: `Verified by: integration test (test_guest_cannot_edit, test_guest_cannot_delete)`. CI checks that they exist.\n- A test can prove entries in quite another part. Before you change, merge, rename or delete a test, or remove what it runs through, search all of these files for its name. Each entry that names it and still stands has to be proven afterwards as strongly as before, and names the test that does it now.\n")
        sub(K, "    binds && NF {text = 1;", "    binds && NF {gsub(/ \\(test_[A-Za-z0-9_, ]*\\)/, \"\"); text = 1;")
        sub(K, "# Something links to every part of an appendix", """# Every test that an entry names exists
named=$(find "$SPEC" -name '*.md' ! -path "$SPEC/README.md" -exec grep -h '^Verified by:' {} + | grep -oE 'test_[A-Za-z0-9_]+' | sort -u)
there=$(git grep -ohwE 'test_[A-Za-z0-9_]+' -- $CODE ":!$SPEC" | sort -u)
gone=$(for n in $named; do echo "$there" | grep -qx "$n" || grep -rnw "$n" "$SPEC" --include='*.md' | sed -E "s/^([^:]*:[0-9]+):.*/\\1: $n/"; done); [ -z "$gone" ] || no "Entries name tests that don't exist: $gone"

# Something links to every part of an appendix""")
    return n


def start(s, arm):
    o = s.fresh(); n = base(arm, o); s.repo(); s.skills(); s.git("commit -q --amend --no-edit --date='40 days ago'"); print(arm, n, "entries; start:", check0(o), flush=True); return o


def check0(o, b="HEAD"):
    r = sh(f"PATH={run9.MD}/bin:$PATH sh ci/check-spec.sh {b}", o); return r.returncode, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not re.match(r"Finding|Linting|Summary|markdownlint-cli2 v|🔍|$", l))[:9000]


def chain(*a):
    def one(x):
        arm, n = x.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); w = s.ws / "w"
        if not (s.run / "heads.json").exists(): start(s, arm); s.setup(); (s.run / "heads.json").write_text(json.dumps({"start": s.git("rev-parse HEAD")}))
        for k in STEPS[:int(os.environ.get("XSTEPS", "5"))]:
            H = json.loads((s.run / "heads.json").read_text())
            if k in H: continue
            s.git("switch -q main"); s.git("reset -q --hard"); s.git("clean -fdq"); s.git(f"switch -qC {k}-change main")
            s.agent(k, P("work.md").replace("{REQUEST}", (C / f"{k}.md").read_text().strip()).replace("{ENV}", ENV), 8); s.commit(s.run / k); red = []
            for i in (1, 2):
                c, log = check0(w.resolve(), "main"); red.append(log if c else "")
                if not c: break
                s.agent(f"{k}-ci{i}", (X / "prompts/r6/ci-red.md").read_text().replace("{LOG}", log[:6000]), 3, resume=k); s.commit(s.run / f"{k}-ci{i}")
            (s.run / k / "ci.json").write_text(json.dumps(red)); s.git(f"diff main HEAD > {s.run}/{k}/change.patch"); s.git("switch -q main"); s.git(f"merge -q --ff-only {k}-change"); H[k] = s.git("rev-parse HEAD")
            (s.run / "heads.json").write_text(json.dumps(H)); print(time.strftime("%H:%M:%S"), x, k, "red" if red[0] else "green", s.git("diff --shortstat HEAD@{1} HEAD") if False else "", flush=True)
    ur(); many(one, a)


ON = "onhand comments events rated meals scope notif order copyown weekend restore restoreup conv checked nested addtwice refscale".split()


def score(*a):
    """Which faults does the suite still notice after step K? ARM-N:K"""
    def one(x):
        x, k = x.split(":"); arm, n = x.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); f = s.run / f"score-{k}.json"
        if f.exists(): return
        H = json.loads((s.run / "heads.json").read_text()); q = Chain(RND, f"mealie-md/{arm}/0-{100 + 10 * [*STEPS, 'start'].index(k) + int(n)}"); o = q.fresh(); r = sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode, r.stderr; q.setup()
        gone = MU.plant(o); q.inside("w", f"FAULTLOG=/work/mealie/fl.tsv timeout 1500 {FULL} -n 4 --junitxml=all.xml tests > all.log 2>&1", 1600, binds=q.binds(), ursus=False)
        bad, total = MU.failed(o / "all.xml"); K, R = MU.killers(lambda c, t: q.inside("w", c, t, binds=q.binds(), ursus=False), o, o / "fl.tsv", [m for m in (ON if SIDE else MU.M) if m not in dict(gone) and (SIDE or m not in ('comments', 'events', 'meals'))], known=bad); f.write_text(json.dumps({"gone": gone, "killers": K, "reached": R, "failing": bad, "tests": total})); print(x, k, "tests", total, "failing", bad[:4], "gone", gone, "unnoticed", [m for m in K if not K[m]], flush=True); shutil.rmtree(o)
    many(one, a)


def review(*a):
    """A fresh reviewer for one step: ARM-N:K"""
    def one(x):
        y, k = x.split(":"); arm, n = y.split("-"); s = Chain(RND, f"mealie-md/{arm}/0-{n}"); q = Chain(RND, f"mealie-md/{arm}/0-{200 + 10 * STEPS.index(k) + int(n)}")
        if (q.run / "review/result.json").exists(): return
        w = (s.ws / "w").resolve(); H = json.loads((s.run / "heads.json").read_text()); o = q.fresh(); r = sh(f"git clone -q --no-hardlinks {w} {o} && cd {o} && git remote remove origin && git config user.name Dev && git config user.email dev@localhost && git switch -qC {k}-change {H[k]} && git branch -f main {H[k]}~1", "/"); assert not r.returncode, r.stderr
        b = [*H]; prev = H[b[b.index(k) - 1]]; q.git(f"branch -f main {prev}"); q.setup(); q.agent("review", (X / "prompts/r12/review.md").read_text().replace("{REQUEST}", next(C.glob(f"{k}.md*")).read_text().strip()), 3)
    ur(); many(one, a)


if __name__ == "__main__": {"review": review, "chain": chain, "score": score}[sys.argv[1]](*sys.argv[2:])
