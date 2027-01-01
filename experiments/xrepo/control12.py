"""The control: the tests that noticed a fault, in the same selection but without the fault, must pass. control12.py ARM-N:K"""
import collections, json, shutil, sys
import run12, mutants12 as MU
def one(x):
    y, k = x.split(":"); arm, n = y.split("-"); s = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{n}"); H = json.loads((s.run / "heads.json").read_text()); D = json.loads((s.run / f"score-{k}.json").read_text())["killers"]
    q = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{400 + 10 * [*run12.STEPS, 'start'].index(k) + int(n)}"); o = q.fresh(); r = run12.sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode; q.setup(); F = collections.defaultdict(set)
    T = {v for w in D.values() for v in w}; bad = []
    for i, t in enumerate(sorted(T)):  # each alone, as hard as it gets
        f, m = t.split("::"); p = next(o.glob(f"tests/**/{f}.py")).relative_to(o); F[str(p)].add(m)
    def run(a): i, (p, m) = a; q.inside("w", f"PYTEST_XDIST_WORKER=c{i} timeout 600 uv run --frozen pytest -q {' '.join(p + '::' + z for z in m)} -p no:cacheprovider -p no:logging --tb=no -n 0 --junitxml=c{i}.xml >/dev/null 2>&1", 700, binds=q.binds(), ursus=False); return MU.failed(o / f"c{i}.xml")
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(4) as e: R = list(e.map(run, enumerate((p, [m]) for p, ms in F.items() for m in sorted(ms))))
    names = {z.split("[")[0] for b, c in R for z in b}; out = {m: [v for v in w if v.split("::")[1] in names] for m, w in D.items()}; out = {m: v for m, v in out.items() if v and set(v) == set(D[m])}
    (s.run / f"control-{k}.json").write_text(json.dumps({"ran": sum(c for b, c in R), "fails_without_fault": sorted(names), "never_proven": out})); print(x, "ran", sum(c for b, c in R), "fail without a fault:", sorted(names), "faults only 'noticed' so:", out, flush=True); shutil.rmtree(o)
if __name__ == "__main__": run12.ur(); run12.many(one, sys.argv[1:])
