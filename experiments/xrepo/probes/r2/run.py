"""Every defect that an evaluator reported for one result, checked in all results of that task.   XWORK=... python3 probes/r2/run.py   -> results.json"""
import json, sys, re
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parents[1]))
import run2; from run import junit
D = "/work/probe"
CMD = {"api-complex-change": f"cp {D}/api-complex.py tests/integration_tests/test_xprobe.py && uv run --frozen pytest -q --junitxml=/work/out/p.xml tests/integration_tests/test_xprobe.py; rm -f tests/integration_tests/test_xprobe.py",
       "ui-complex-change": f"T=packages/excalidraw/tests/xprobe.test.tsx; cp {D}/ui-complex.test.tsx $T && pnpm vitest run $T --reporter=default --reporter=junit --outputFile.junit=/work/out/p.xml; rm -f $T",
       "api-scratch": f"uv run --with pytest --with httpx python -m pytest -q -c /dev/null --rootdir=/work/out -p no:cacheprovider --junitxml=/work/out/p.xml {D}/api-scratch.py",
       "ui-scratch": f"npm run build && NODE_PATH=/opt/node22/lib/node_modules node {D}/ui-scratch.spec.js dist"}
out = {}
for f in sorted(p.relative_to(run2.WORK / "ws/r2") for p in (run2.WORK / "ws/r2").glob("*/*/*")):
    case, way, rep = f.parts
    if case not in CMD or way == "graph" or (sys.argv[1:] and case not in sys.argv[1:]): continue
    s = run2.Flow("r2", str(f)); s.setup("w"); o = s.run / "probe"; o.mkdir(exist_ok=True)
    _, log = s.inside("w", CMD[case] + (" -m some" if way == "some" and case == "api-scratch" else ""), 900, o / "out.log", [(P, D), (o, "/work/out")], ursus=False)
    t = junit(o / "p.xml") if (o / "p.xml").exists() else [x for x in map(json.loads, (l for l in log.splitlines() if l.startswith('{"name"'))) if way != "some" or x["name"].startswith("some")]
    s.slim("w"); out[str(f)] = t; bad = {x["name"].split(" > ")[-1]: (x.get("error") or "")[:110] for x in t if not x["ok"]}
    print(f, f"{len(t) - len(bad)}/{len(t)}", json.dumps(bad), flush=True)
r = P / "results.json"; old = json.loads(r.read_text()) if r.exists() else {}
r.write_text(json.dumps({**old, **{k: {x["name"]: "skipped" if x.get("skipped") else x["ok"] for x in v} for k, v in out.items()}}, indent=1))
