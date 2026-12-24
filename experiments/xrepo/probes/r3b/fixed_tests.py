"""Four hidden UI tests judged the app wrongly in r3b and r3c; this runs corrected copies on the final code of each chain (the frozen file stays as it is).
- s5x2 no reply to a closed discussion: looked for the button without waiting; now it waits until the button of the open discussion is there.
- s4x1 no message after marking and reporting: stopped at a question before sending; now it answers it, if there is one.
- s1 others learn nothing about a draft: wanted 404 for changing and deleting; the request asks for the same answer as for a discussion that doesn't exist, which in this app was 200 with null before. Now it compares with an unknown id (found in r3c, after the fact).
- s5x1 no message after a reply: a request that the test before had left running failed after the database was emptied, and its error message landed here (alone the test passes). Now the test before waits until its page is loaded (found in r3c, after the fact).
Also s4 reports in the app, for the same reason as s4x1.        python3 probes/r3b/fixed_tests.py ROUND FLOW..."""
import json, pathlib, shutil, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import run3

def fixed(src):
    a, b = "expect(btn(/^Reply/)).not.toBeNull();", "name: 'Send report' }));"
    assert src.count(a) == 1 and src.count(b) >= 2, (src.count(a), src.count(b))
    c = "for (const [m, p] of [['PUT', '/pin'], ['PUT', '/publish'], ['PATCH', '']]) expect((await call(b, m, `/discussions/${d.id}${p}`, m === 'PATCH' ? { title: 'Mine' } : undefined)).status, m + p).toBe(404);"
    e = "expect((await call(b, 'DELETE', `/discussions/${d.id}`)).status).toBe(404); expect((await one(a, d)).title)"
    assert src.count(c) == 1 and src.count(e) == 1
    same = "const as = async (m: string, p: string, body?: any) => { const [x, y] = [await call(b, m, `/discussions/${d.id}${p}`, body), await call(b, m, `/discussions/unknown${p}`, body)]; expect([m + p, x.status, x.text]).toEqual([m + p, y.status, y.text]); }; "
    src = src.replace(c, same + "await as('PUT', '/pin'); await as('PUT', '/publish'); await as('PATCH', '', { title: 'Mine' });").replace(e, "await as('DELETE', ''); expect((await one(a, d)).title)")
    g = "expect(txt()).toContain('99+ comments'), T);"; assert src.count(g) == 1; src = src.replace(g, g + " await settle();")
    return src.replace(a, "await screen.findByRole('button', { name: /^Reply/ }, T);").replace(b, b + " await sure('Send report');")

def one(rnd, flow):
    s = run3.Chain(rnd, flow); acc = pathlib.Path(tempfile.mkdtemp(prefix="acc", dir=s.ws)); shutil.copytree(s.dir / "accept", acc, dirs_exist_ok=True)
    f = acc / "accept.test.tsx"; f.write_text(fixed(f.read_text())); o = s.run / "accept5fixed"; o.mkdir(exist_ok=True)
    s.setup("w"); s.git(f"reset -q --hard {json.loads((s.run / 'heads.json').read_text())[-1]}")
    try: s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K=""), 1000, o / "out.log", [(acc, "/work/accept"), (o, "/work/out")], ursus=False)
    finally: s.git("checkout -q -- ."); s.git("clean -fdq"); s.slim("w"); shutil.rmtree(acc)
    t = [x for x in run3.junit(o / "out.xml") if not x["skipped"]]; (o / "tests.json").write_text(json.dumps(t, indent=1, ensure_ascii=False))
    return f"{rnd} {flow}: {sum(x['ok'] for x in t)}/{len(t)}; failing: " + str([(x["name"], x["error"][:160]) for x in t if not x["ok"]])

with ThreadPoolExecutor(3) as p:
    for r in p.map(lambda f: one(sys.argv[1], f), sys.argv[2:]): print(r, flush=True)
