"""Part B. audit13.py build N... | run N-telling N-bare ... | table     N = a seed that chooses which half of the sentences loses its proof"""
import ast, collections, concurrent.futures as cf, json, random, re, shutil, sys
from pathlib import Path
import run13, run12, side12, side13, mutants12 as MU
from run13 import Chain, MU, X, many, ur
AD, SH, CO = side12.AD, side12.SH, side12.CO
S = [*[(k, v[0], v[1]) for k, v in side13.RULES.items()],
 ("onhand", "Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand.", "cooking/foods-units-labels/stored-data-and-api.md"),
 ("order", "A copied stretch of the meal plan keeps the order that the entries had within a day.", "cooking/meal-plan/entries-and-copies.md"),
 ("copyown", "Entries of all members in the source days are copied, and the copies belong to the person who copied.", "cooking/meal-plan/entries-and-copies.md"),
 ("weekend", "Copying moves every entry by the same number of days, a week entry with its end.", "cooking/meal-plan/entries-and-copies.md"),
 ("notif", "Copying a stretch of the meal plan sends at most one notification, however many entries it makes.", "general.md"),
 ("scope", "Copying a stretch of the meal plan takes no entries of another household along.", "general.md"),
 ("checked", "After items change, a recipe that no unchecked item records leaves the list.", "cooking/shopping-lists/recipes-on-lists.md"),
 ("restore", "Unchecking an item brings its recipes back to the list.", "cooking/shopping-lists/recipes-on-lists.md"),
 ("conv", "When items merge, differing standard units are converted.", "cooking/shopping-lists/lists-and-items.md"),
 ("addtwice", "When a recipe is added to a list that has it already, the list adds up the times.", "cooking/shopping-lists/recipes-on-lists.md"),
 ("refscale", "When items merge, the times of the same recipe are added up on the item.", "cooking/shopping-lists/lists-and-items.md"),
 ("meals", "When a recipe is deleted, the meal plan entries that plan it are removed with it.", "cooking/meal-plan/feed-webhooks-and-history.md")]
ID = [k for k, *_ in S]


def faults(o):
    gone = [g for g, _ in MU.plant(o)]; h = (Path(o) / "mealie/_fault.py").read_text(); side13.faults(o); p = Path(o) / "mealie/_fault.py"; p.write_text(h + p.read_text()); assert not set(gone) & set(ID), gone


def tests(q, o, w, short=False):
    q.inside("w", f"PYTEST_XDIST_WORKER=a{w} FAULT={w} timeout 600 uv run --frozen pytest -q {AD} {SH} {CO} -p no:cacheprovider -p no:logging --tb=short -k 'not test_init_superuser' -n 0 --junitxml=a{w}.xml >a{w}.log 2>&1", 700, binds=q.binds(), ursus=False)
    return MU.failed(o / f"a{w}.xml")


def drop(o, w):
    """takes out the assertions that noticed the fault; False if something else than an assertion did"""
    hit = collections.defaultdict(set); log = (o / f"a{w}.log").read_text()
    for f, n in re.findall(r"(?m)^(tests/integration_tests/\S+?\.py):(\d+): in test_", log): hit[f].add(int(n))
    if not hit: return False
    for f, L in hit.items():
        p = o / f; t = p.read_text(); lines = t.splitlines(True); A = [n for n in ast.walk(ast.parse(t)) if isinstance(n, ast.stmt)]; cut = []
        for l in L:
            s = [n for n in A if n.lineno <= l <= n.end_lineno]; s = min(s, key=lambda n: n.end_lineno - n.lineno)
            if not isinstance(s, ast.Assert): return False
            par = next(n for n in A if s in getattr(n, "body", []) + getattr(n, "orelse", []))
            if len(par.body) == 1: cut.append((par.lineno, par.end_lineno))
            else: cut.append((s.lineno, s.end_lineno))
        for a, b in sorted(set(cut), reverse=True): lines[a - 1:b] = []
        p.write_text("".join(lines))
    return True


def truth(q, o, ids=ID):
    with cf.ThreadPoolExecutor(4) as e: R = dict(zip(["", *ids], e.map(lambda w: tests(q, o, w), ["", *ids])))
    c = set(R[""][0]); return {w: sorted(set(b) - c) for w, (b, _) in R.items() if w}, sorted(c), R[""][1]


def build(*seeds):
    def one(n):
        q = Chain("r13b", f"mealie-md/build/0-{n}"); o = run13.start(q, "telling"); q.setup(); q.git("switch -qC probe"); faults(o); weak = set(random.Random(int(n)).sample([i for i in ID if i != "meals"], 9)); stuck = []
        for w in sorted(weak):
            for _ in range(8):
                b, _n = tests(q, o, w)
                if not b: break
                if not drop(o, w): stuck.append(w); break
        T, c, ran = truth(q, o); files = {f: (o / f).read_text() for f in (AD, SH, CO)}; (q.run).mkdir(parents=True, exist_ok=True)
        (q.run / "build.json").write_text(json.dumps({"truth": T, "control": c, "ran": ran, "weak": sorted(weak), "stuck": stuck, "files": files})); print(n, "ran", ran, "control", c, "held", sum(map(bool, T.values())), "of", len(T), "weak", sorted(weak), "but held:", [w for w in weak if T[w]], "stuck", stuck, flush=True)
    ur(); many(one, seeds)


def run(*a):
    def one(x):
        n, v = x.split("-")[:2]; B = json.loads((Chain("r13b", f"mealie-md/build/0-{n}").run / "build.json").read_text()); s = Chain("r13b", f"mealie-md/{v}/0-{n}"); o = run13.start(s, "telling"); ren = {}
        for f, t in B["files"].items():
            if v != "telling":
                t = side13.bare(t); stem = re.search(r"test_(?:admin_|group_)?(.*)\.py", f)[1]
                for i, m in enumerate(re.findall(r"(?m)^def (test_\w+)\(", t), 1): ren[f"test_{stem}_{i}"] = m; t = t.replace(f"def {m}(", f"def test_{stem}_{i}(")
            (o / f).write_text(t)
        if v == "terms": shutil.copy(X / "prompts/r13/glossary.md", o / "spec/glossary.md")
        s.git("commit -qa --amend --no-edit"); s.setup(); order = ID[:]; random.Random(int(n) * 7).shuffle(order); d = {k: (t, f) for k, t, f in S}
        s.agent("audit", (X / "prompts/r13/audit.md").read_text().replace("{LIST}", "\n".join(f"{i}. {d[k][0]} (`{d[k][1]}`)" for i, k in enumerate(order, 1))), 3); A = json.loads((o / "audit.json").read_text())
        R = {k: {"truth": B["truth"][k], "said": A[str(i)]["held"], "test": ren.get(str(A[str(i)].get("test")), A[str(i)].get("test"))} for i, k in enumerate(order, 1)}; (s.run / "audit.json").write_text(json.dumps(R))
        print(x, "missed (held, said no):", [k for k, r in R.items() if r["truth"] and not r["said"]], "false (not held, said yes):", [(k, r["test"]) for k, r in R.items() if not r["truth"] and r["said"]], flush=True)
    ur(); many(one, a)


if __name__ == "__main__": {"build": build, "run": run}[sys.argv[1]](*sys.argv[2:])
