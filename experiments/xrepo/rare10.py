"""Objections by what they mean, per variant.   rare10.py TAG   Needs XWORK"""
import collections, json, os, sys
d = os.environ["XWORK"] + f"/runs/r10rare/levels/x/0-{sys.argv[1]}/"; B = json.load(open(d + "list.json")); J = json.load(open(d + "rare/rare.json")); assert len(B) == len(J)
C = collections.defaultdict(collections.Counter); show = []
for i, b in enumerate(B, 1): g = "seen" if b[1] in ("api", "ui") else "unseen"; C[b[0], g][J[str(i)]] += 1; J[str(i)] == "ordinary" and show.append((b[0], b[1] + b[2], b[3][:110]))
for k in sorted(C): c = C[k]; print(*k, dict(c), "all", sum(c.values()), "ordinary per 20:", round(c["ordinary"] / 8, 2))
for x in sorted(show): print("  ", *x)
