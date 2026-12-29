#!/usr/bin/env python3
"""What do the two checkers notice? The same faults planted into the record in both forms, each at N random places.   XWORK=... faults.py WORKDIR [N]"""
import collections, os, random, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import speccheck
W = Path(os.environ["XWORK"]); T = Path(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
LAT = W / "c/opt/lat/node_modules/.bin/lat"; REV = "210623eec28c25e32cde9381ddffc55d18bc6281"; FORMS = {"links": "docs/product", "lat": "lat.md"}
sh = lambda c, d: subprocess.run(["bash", "-c", c], cwd=d, capture_output=True, text=True)
G = "git -c user.name=t -c user.email=t@example.invalid -c commit.gpgsign=false"


def tree(form):
    d = T / form; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    sh(f"git -C {W}/src/mealie archive {REV} tests mealie | tar x; git init -q; git apply --include='tests/**' --include='mealie/**' {Path(__file__).resolve().parents[2]}/bases/mealie-plan.patch", d)
    if form == "lat": print(sh(f"git apply {W}/record6/tests.patch", d).stderr[:300], end="")
    shutil.copytree(W / "record6" / form, d / FORMS[form]); sh(f"git add -A; {G} commit -qm base", d); return d


def entries(d, form):
    """title -> [file, first line, last line]; titles that stand once in the whole record"""
    out, twice = {}, set()
    for f in sorted((d / FORMS[form]).glob("*.md")):
        if f.stem in ("README", "lat", "general"): continue
        ls = f.read_text().split("\n"); h = [i for i, l in enumerate(ls) if re.match(r"#{2,6} ", l)]
        for a, b in zip(h, h[1:] + [len(ls)]):
            t = ls[a].lstrip("#").strip(); twice |= {t} & set(out); out[t] = (f, a, b, len(ls[a]) - len(ls[a].lstrip("#")))
    return {t: v for t, v in out.items() if t not in twice}


def edit(v, fn):
    f, a, b, _ = v; ls = f.read_text().split("\n"); ls[a:b] = fn(ls[a:b]); f.write_text("\n".join(ls))


CHANGE = lambda ls: [ls[0], "", "This holds only for people who may manage the household; for everybody else nothing happens."] + [""] + [l for l in ls[3:]]
def test_of(d, form, v, t):
    """(file, name) of the first test of an entry, in both forms"""
    if form == "links":
        x = re.search(r"^Tests: \[(\w+)\]\(\.\./\.\./(\S+?)\)", "\n".join(v[0].read_text().split("\n")[v[1]:v[2]]), re.M); return (d / x[2], x[1])
    g = subprocess.run(["grep", "-rlF", "--", f"#{t}]]", "tests"], cwd=d, capture_output=True, text=True).stdout.split(); s = (d / g[0]).read_text(); return d / g[0], re.search(r"def (test_\w+)", s[s.index(f"#{t}]]"):])[1]


def rename_test(d, form, v, t): f, n = test_of(d, form, v, t); f.write_text(re.sub(rf"\b{n}\b", n + "_works", f.read_text()))
def drop_test(d, form, v, t):
    f, n = test_of(d, form, v, t); ls = f.read_text().split("\n"); i = next(i for i, l in enumerate(ls) if re.search(rf"def {n}\b", l)); a = i
    while a and ls[a - 1].strip() and not ls[a - 1].startswith((" ", ")")): a -= 1
    j = next((j for j in range(i + 1, len(ls)) if ls[j].strip() and not ls[j].startswith((" ", ")"))), len(ls)); del ls[a:j]; f.write_text("\n".join(ls))
def gut_test(d, form, v, t):
    f, n = test_of(d, form, v, t); s = f.read_text(); i = s.index(f"def {n}("); j = s.index(":\n", i); e = re.search(r"\n(?=\S)", s[j + 1:]); e = j + 1 + e.start() if e else len(s); f.write_text(s[:j + 2] + "    assert True\n" + s[e:])
def move_test(d, form, v, t): f, _ = test_of(d, form, v, t); f.rename(f.with_name("test_moved_" + f.name[5:]))
def new_entry(d, form, v, t): edit(v, lambda ls: ls + ["#" * v[3] + " Lists close by themselves", "", "A list that nobody touched for a year is closed.", ""])
def contradiction(d, form, v, t):
    f, n = test_of(d, form, v, t); tie = f"Tests: [{n}](../../{f.relative_to(d)})" if form == "links" else ""
    edit(v, lambda ls: ls + ["#" * v[3] + " Refused after all", "", f"What \"{t}\" allows is always refused.", "", tie, ""])
    if form == "lat": s = f.read_text(); h = str(v[0].stem); f.write_text(s)
def code(d, form, v, t): f = next((d / "mealie/routes/households").glob("controller_shopping*.py")); f.write_text(f.read_text() + "\n\nLIMIT = 5\n")


FAULTS = {  # name: (needs incoming links, needs a test, what is done)
    "heading renamed, references left": (1, 0, lambda d, form, v, t: edit(v, lambda ls: [ls[0] + " again"] + ls[1:])),
    "entry deleted, references left": (1, 0, lambda d, form, v, t: edit(v, lambda ls: [])),
    "heading lost by accident, text runs into the entry before": (1, 0, lambda d, form, v, t: edit(v, lambda ls: ls[1:])),
    "test renamed": (0, 1, rename_test), "test deleted": (0, 1, drop_test), "test file moved": (0, 1, move_test), "test emptied, still there": (0, 1, gut_test),
    "new entry without a test": (0, 0, new_entry), "same heading twice in a file": (0, 0, lambda d, form, v, t: edit(v, lambda ls: ls + [ls[0], "", "Something else holds here as well.", ""])),
    "entry's meaning changed, its test not": (0, 1, lambda d, form, v, t: edit(v, CHANGE)), "entry's meaning changed, entries that refer to it not": (1, 0, lambda d, form, v, t: edit(v, CHANGE)),
    "code changed, record not": (0, 0, code), "new file missing in the index": (0, 0, lambda d, form, v, t: (d / FORMS[form] / "guests.md").write_text("# Guests\n\nPeople without an account.\n")), "two entries contradict each other": (0, 1, contradiction)}


def one(form):
    d = tree(form); es = entries(d, form); base = sh("git rev-parse HEAD", d).stdout.strip(); rows = collections.defaultdict(list); ex = {}
    body = {f: f.read_text() for f in (d / FORMS[form]).glob("*.md")}
    def incoming(t): return sum((f"#{speccheck.slug(t)})" in s) if form == "links" else bool(re.search(rf"#{re.escape(t)}[|\]]", s)) for s in body.values())
    comments = sh("grep -rhF '@lat:' tests", d).stdout
    tested = [t for t, v in es.items() if (("Tests: [test_" in "\n".join(body[v[0]].split("\n")[v[1]:v[2]])) if form == "links" else f"#{t}]]" in comments)]; linked = [t for t in es if incoming(t)]
    def run(): return subprocess.run([sys.executable, str(Path(speccheck.__file__)), str(d), base], capture_output=True, text=True).stdout if form == "links" else sh(f"NO_COLOR=1 {LAT} check", d)
    o = run(); print(form, len(es), "entries,", len(tested), "with tests,", len(linked), "linked; unchanged:", (o if form == "links" else o.stdout + o.stderr).strip().splitlines()[-1], flush=True)
    for name, (inc, tst, fn) in FAULTS.items():
        for t in random.Random(name).sample(sorted(set(tested if tst else linked if inc else es) & COMMON[tst, inc]), N):
            fn(d, form, es[t], t); sh(f"git add -A; {G} commit -qm change", d); o = run()
            if form == "links": r = "red" if "ERROR" in o else "remark" if "CHECK" in o else "-"
            else: r = "red" if o.returncode else "-"; o = o.stdout + o.stderr
            rows[name].append(r); ex.setdefault((name, r), o.strip()[:700]); sh(f"git reset -q --hard {base}; git clean -fdq", d)
    return rows, ex


if __name__ == "__main__":
    # the same places in both forms: entries that are tested (or linked) in both
    class All(set):
        def __rand__(s, o): return o
    COMMON = collections.defaultdict(All)
    with ThreadPoolExecutor(2) as p: R = dict(zip(FORMS, p.map(one, FORMS)))
    print("\n| Fault | speccheck.py | lat check |\n|---|---|---|")
    for n in FAULTS: print(f"| {n} | " + " | ".join(", ".join(f"{c} {k}" for k, c in collections.Counter(R[f][0][n]).most_common()) for f in ("links", "lat")) + " |")
    if "-v" in sys.argv:
        for f in R:
            for k, o in R[f][1].items(): print("\n##", f, k, "\n" + o)
