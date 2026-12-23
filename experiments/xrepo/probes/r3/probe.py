"""Runs api-probe.py / ui-probe.tsx on the final state of chains.   python3 probes/r3/probe.py [FLOW...]  -> probe.json"""
import concurrent.futures as cf, json, os, shutil, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1])); os.chdir(H.parents[1])
import run3
def one(f):
    s = run3.Chain("r3", f); api = f.startswith("api"); a = s.dir / "accept" / ("test_accept.py" if api else "accept.test.tsx"); t = a.read_text(); t = t[:t.index("# ---- step 1" if api else "// ---- step 1")]
    s.git(f"reset -q --hard {json.loads((s.run / 'heads.json').read_text())[-1]}"); s.fresh_db("w"); s.setup("w")
    with tempfile.TemporaryDirectory(dir=run3.WORK) as d:
        d = Path(d); (d / "a").mkdir(); (d / "o").mkdir(); (d / "a" / a.name).write_text(t + (H / ("api-probe.py" if api else "ui-probe.tsx")).read_text())
        out = s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K=""), 1000, d / "o/out.log", [(d / "a", "/work/accept"), (d / "o", "/work/out")], ursus=False)[1]
        r = {x["name"].split(" > ")[-1]: "ok" if x["ok"] else (x["error"] or "")[:300] for x in run3.junit(d / "o/out.xml")} if (d / "o/out.xml").exists() else {"": out[-800:]}
    s.git("checkout -q -- ."); s.git("clean -fdq"); s.slim("w"); print(f, {k: v[:90] for k, v in r.items()}, flush=True); return f, r
flows = sys.argv[1:] or [str(p.relative_to(run3.WORK / "runs/r3")) for p in sorted((run3.WORK / "runs/r3").glob("*-chain/*/[1-4]")) if (p / "accept5").exists()]
with cf.ThreadPoolExecutor(3) as p: r = dict(p.map(one, flows))
f = H / "probe.json"; old = json.loads(f.read_text()) if f.exists() else {}; f.write_text(json.dumps({**old, **r}, indent=1, ensure_ascii=False, sort_keys=True))
