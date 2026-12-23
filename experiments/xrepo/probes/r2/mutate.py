"""The same source changes in every result of a task: does any test of the project notice?   python3 probes/r2/mutate.py CASE [WAY/RUN...]"""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parents[1]))
import run2, concurrent.futures as cf
def ui(w):
    f = w / "apps/react-vite/src/testing/mocks/handlers/discussions.ts"; t = f.read_text(); m = re.search(r"db\.(pin|discussionPin)\.delete(Many)?\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)", t)
    T = m[1]; new = lambda a: t[:m.start()] + f"db.{T}.deleteMany({{ where: {{ {a} }} }})" + t[m.end():]
    return f, {"unpin removes everybody's pin of it": new("discussionId: { equals: discussion.id }"), "unpin removes all pins of the user": new("userId: { equals: user.id }")}
def api(w):
    for f in sorted((w / "backend/app").rglob("*.py")):
        t = f.read_text(); m = re.search(r"\b(days=|DAYS\w*\s*(?::\s*\w+)?\s*=\s*)14\b", t)
        if m and "alembic" not in str(f): return f, {f"{n} days instead of 14": t[:m.start()] + m[1] + n + t[m.end():] for n in ("13", "15", "1")}
    raise SystemExit(f"no 14 in {w}")
C = {"ui-medium-change": (ui, "cd apps/react-vite && yarn -s vitest run src/testing src/features/discussions src/app/routes/app/discussions"), "api-medium-change": (api, "cd backend && pytest -q -x")}
def one(p):
    s = run2.Flow("r2", str(p)); s.setup("w"); w = s.ws / "w"; mk, cmd = C[p.parts[0]]; f, ms = mk(w); src = f.read_text(); r = {}
    try:
        c, o = s.inside("w", cmd, 900, ursus=False)
        if c: return p, {"unchanged": "FAILS " + o[-300:]}
        for n, t in ms.items(): f.write_text(t); r[n] = "noticed" if s.inside("w", cmd, 900, ursus=False)[0] else "NOT noticed"
    finally: f.write_text(src); s.slim("w")
    return p, r
fs = sorted(p.relative_to(run2.WORK / "ws/r2") for p in (run2.WORK / "ws/r2").glob(f"{sys.argv[1]}/*/*") if not sys.argv[2:] or "/".join(p.parts[-2:]) in sys.argv[2:])
r = P / "mutants.json"; out = json.loads(r.read_text()) if r.exists() else {}
with cf.ThreadPoolExecutor(1) as x:
    for p, v in x.map(one, fs): out[str(p)] = v; print(p, v, flush=True)
r.write_text(json.dumps(out, indent=1))
