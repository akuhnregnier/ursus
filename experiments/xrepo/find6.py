#!/usr/bin/env python3
"""Round six: who finds the rules that a request doesn't mention?   find6.py run FLOW... | table     FLOW: <way>[@model]/<request>
Only the search, without the work. What has to be found: the owner's agreements that the hidden tests of the request check (rules5.py)."""
import concurrent.futures as cf, json, os, shutil, sys
import run6
from rules5 import A
from run2 import WORK
need = lambda k: {a[3]: a[0] for a in A if f"s{k}_" in a[5]}


def find(x):
    w, k = x.split("/"); s = run6.Flow("fd6", f"mealie-md/{w}/{k}-f"); s.setup = lambda *_: None
    if (s.run / "find/rules.json").exists(): return
    s.begin(); s.agent("find", s.fill("r6/find.md", WHERE=run6.WHERE.get(s.way, "`docs/product/` (`README.md` there says how they work)"), REQUEST=(s.dir / f"{k}a.md").read_text()), 2 if s.model == "sonnet" else 6)
    o = (s.ws / "w").resolve(); (s.ws / "w").unlink(); shutil.rmtree(o)


def table():
    sys.argv[1:] = []; import summary6 as S, re
    n = lambda t: re.sub(r"\W+", " ", t.lower()).strip()
    for d in sorted((WORK / "runs/fd6/mealie-md").glob("*/*-f")):
        f = d / "find/rules.json"; k = d.name[0]
        if not f.exists(): print(d.parent.name, k, "nothing"); continue
        got = [n(r["title"]) for r in json.loads(f.read_text())["rules"]]; want = need(k); hit = [i for t, i in want.items() if any(n(t) in g for g in got)]; r = json.loads((d / "find/result.json").read_text())
        c = S.calls(d / "find"); print(f"{d.parent.name:12} {k}: {len(hit)}/{len(want)} of {len(got)} named, {r['cost_usd']:.2f} USD, {r['minutes']} min, {len(c)} calls, lat {sum('lat ' in json.dumps(i) and n == 'Bash' and bool(re.search(r'(^|[;&|] *)lat (search|section|refs|locate|expand)', i.get('command', ''))) for n, i, _ in c)}; missed: {[i for i in want.values() if i not in hit]}")


if __name__ == "__main__":
    if sys.argv[1] == "table": table()
    else:
        def go(a):
            try: find(a)
            except (Exception, SystemExit) as e: import traceback; traceback.print_exc(); print(a, "FAILED", flush=True)
        with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "4"))) as p: list(p.map(go, sys.argv[2:]))
