"""Added after the first scores. Taking the cascade away makes the deletion of a user crash as soon as they have a timeline event, so tests that say nothing about events notice. Here the deletion works and what the user added silently goes to somebody else: only an assertion notices. quiet12.py ARM-N:K ..."""
import json, os, shutil, sys
from pathlib import Path
import run12, mutants12 as MU
KEEP = '''

def keep(session, value, what):
    from sqlalchemy import select, update
    from mealie.db.models.recipe.comment import RecipeComment
    from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
    from mealie.db.models.users.users import User
    M = {"comments": RecipeComment, "events": RecipeTimelineEvent}[what]
    other = session.execute(select(User.id).filter(User.id != value)).scalars().first()
    session.execute(update(M).where(M.user_id == value).values(user_id=other)); session.expire_all()
'''
def one(x):
    y, k = x.split(":"); arm, n = y.split("-"); s = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{n}"); f = s.run / f"quiet-{k}.json"
    if f.exists(): return
    H = json.loads((s.run / "heads.json").read_text()); q = run12.Chain(run12.RND, f"mealie-md/{arm}/0-{300 + 10 * [*run12.STEPS, 'start'].index(k) + int(n)}"); o = q.fresh()
    r = run12.sh(f"git -C {(s.ws / 'w').resolve()} archive {H[k]} | tar x -C {o}", "/"); assert not r.returncode, r.stderr; q.setup()
    (o / "mealie/_fault.py").write_text(MU.HELP + KEEP); p = o / "mealie/repos/repository_users.py"; t = p.read_text(); a = "        entry = super().delete(value, match_key)\n"; assert t.count(a) == 1
    p.write_text(t.replace(a, '        import os as _o\n        from mealie._fault import keep as _k\n        if _o.environ.get("QUIET"): _k(self.session, value, _o.environ["QUIET"])\n' + a)); out = {}
    for w in ("", "events", "comments"):  # every file that can delete a user; without a fault first
        q.inside("w", f"PYTEST_XDIST_WORKER=q{w} QUIET={w} timeout 900 uv run --frozen pytest -q $(grep -rlE 'admin_users_item_id|users_item_id|delete_user|users\\.delete' tests --include='test_*.py') -p no:cacheprovider -p no:logging --tb=no -k 'not test_init_superuser' -n 0 --junitxml=q.xml >q.log 2>&1", 1000, binds=q.binds(), ursus=False); out[w or "none"] = MU.failed(o / "q.xml"); (o / "q.xml").unlink(missing_ok=True)
    f.write_text(json.dumps(out)); print(x, out, flush=True); shutil.rmtree(o)
if __name__ == "__main__": run12.ur(); run12.many(one, sys.argv[1:])
