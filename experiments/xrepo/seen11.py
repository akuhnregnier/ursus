"""Did the agent see the far story, and how many stories in all?   seen11.py ROUND...   Needs XWORK"""
import json, gzip, os, sys, collections
from pathlib import Path
X = Path(os.environ["XWORK"]) / "runs"; C = Path(__file__).parent / "cases/stories"; P = json.load(open(C / "planted.json")); S = [s for v in json.load(open(C / "stories.json")).values() for s in v]
def look(d):
    out, cmd = [], []
    for l in gzip.open(d / "stream.jsonl.gz", "rt"):
        try: m = json.loads(l).get("message") or {}
        except ValueError: continue
        for c in m.get("content") if isinstance(m, dict) and isinstance(m.get("content"), list) else []:
            if c.get("type") == "tool_result": out.append(json.dumps(c.get("content"), ensure_ascii=False))
            if c.get("type") == "tool_use": cmd.append(json.dumps(c["input"], ensure_ascii=False))
    return " ".join(out), cmd
if __name__ == "__main__":
    for r in sys.argv[1:]:
        V = {}
        for p in (X / (r.replace("r11", "r11j", 1)) / "levels").glob("x_*/0-1"):
            k = json.load(open(p / "key.json")); J = json.load(open(p / "judge/judge.json"))
            for q, w in k.items(): V[w, p.parent.name[2:]] = J[q]["2"][0]
        T = collections.Counter(); N = []
        for (w, t), v in sorted(V.items()):
            way, n = w.split("-"); o, c = look(X / r / f"levels/{way}_{t}/0-{n}/do"); f = P["requests"][t]["far"][1][:70] in o; a = sum(s[:70] in o for s in S); N.append(a); T[way, "seen" if f else "not seen", v] += 1; print(r, w, t, "seen" if f else "-", v, "stories seen", a)
        print(r, dict(T))
