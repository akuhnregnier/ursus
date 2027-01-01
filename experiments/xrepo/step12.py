"""One step, only the faults it puts at risk, on whole test files, with a run without a fault as the control. step12.py NAME ARM-N:K ...   (score of run12.py runs the whole suite)"""
import concurrent.futures as cf, json, shutil, sys
import run12, mutants12 as MU
SETS = {"list": ("onhand restoreup conv checked restore nested addtwice refscale", "households_shopping_lists_item_id_recipe"), "zip": ("org extras public catid foodid unitid taken camel alias abbr", "mealie_export|parser_ingredient_match")}
def one(x):
    y, k = x.split(":"); arm, n = y.split("-"); s = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{n}"); f = s.run / f"step-{k}.json"
    if f.exists(): return
    H = json.loads((s.run / "heads.json").read_text()); S, G = SETS[k]
    q = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{500 + 10 * [*run12.STEPS, 'start'].index(k) + int(n)}"); o = q.fresh(); r = run12.sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode; q.setup(); gone = dict(MU.plant(o)); Z = [""] + [z for z in S.split() if z not in gone]
    def run(z): q.inside("w", f"PYTEST_XDIST_WORKER=s{z} FAULT={z} timeout 600 uv run --frozen pytest -q $(grep -rlE '{G}' tests --include='test_*.py') -p no:cacheprovider -p no:logging --tb=no -k 'not test_init_superuser' -n 0 --junitxml=s{z}.xml >/dev/null 2>&1", 700, binds=q.binds(), ursus=False); return MU.failed(o / f"s{z}.xml")
    with cf.ThreadPoolExecutor(3) as e: R = dict(zip(Z, e.map(run, Z)))
    c = set(R[""][0]); out = {z: sorted({t.split("[")[0] for t in set(b) - c}) for z, (b, _) in R.items() if z}; f.write_text(json.dumps({"ran": R[""][1], "fails_without_fault": sorted(c), "noticed": out, "gone": sorted(gone)})); print(x, "ran", R[""][1], "control", len(c), "unnoticed", [z for z in out if not out[z]], "gone", [g for g in gone if g in S.split()], flush=True); shutil.rmtree(o)
if __name__ == "__main__": run12.ur(); run12.many(one, sys.argv[1:])
