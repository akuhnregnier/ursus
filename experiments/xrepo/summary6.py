#!/usr/bin/env python3
"""Tables of round six.   XWORK=... summary6.py [ROUND]"""
import collections, gzip, json, os, re, statistics as st, sys
from pathlib import Path
from rules5 import A
from run6 import DROP, ways
R = Path(os.environ["XWORK"]) / "runs" / (sys.argv[1] if len(sys.argv) > 1 else "r6") / "mealie-md"; ORDER = ["lat", "comments", "links", "plain", "bare", "rules"]
W = sorted((d.name for d in R.iterdir() if d.is_dir()), key=lambda w: (("@" in w), ORDER.index(w.split("@")[0]) if w.split("@")[0] in ORDER else 9, w)); agreed = {t for a in A for t in a[5].split()}
J = lambda p: json.loads(p.read_text()) if p.exists() else None
frac = lambda v: f"{sum(v)}/{len(v)}" if v else "-"


def calls(f):
    """(tool, input, size of the result) of a session"""
    p = f / "stream.jsonl.gz"; p = p if p.exists() else f / "stream.jsonl"
    if not p.exists(): return []
    use, out = {}, []
    for l in (gzip.open(p, "rt", errors="replace") if p.suffix == ".gz" else p.open(errors="replace")):
        try: d = json.loads(l)
        except ValueError: continue
        m = d.get("message") if isinstance(d.get("message"), dict) else {}
        for b in [b for b in m["content"] if isinstance(b, dict)] if isinstance(m.get("content"), list) else []:
            if b.get("type") == "tool_use": use[b["id"]] = (b["name"], b["input"])
            if b.get("type") == "tool_result" and b["tool_use_id"] in use:
                c = b.get("content"); t = c if isinstance(c, str) else "".join(x.get("text", "") for x in c or []); out.append((*use[b["tool_use_id"]], t))
    return out


def reading(w, f):
    """KB of the record that came into the session, and calls of lat"""
    d = ways(w.split("@")[0])["dir"]; kb = n = 0; lat = collections.Counter()
    for name, i, t in calls(f):
        s = json.dumps(i)
        if re.search(r"\blat (search|section|refs|check|locate)\b", i.get("command", "") if name == "Bash" else ""):
            for m in re.findall(r"\blat (search|section|refs|check|locate)\b", i["command"]): lat[m] += 1
            kb += len(t) / 1000; continue
        if d in s and name in ("Read", "Grep", "Bash") and not re.search(r"git (add|commit|diff|status)", s): kb += len(t) / 1000; n += 1
    return kb, n, lat


if __name__ == "__main__":
    rows = collections.defaultdict(dict)
    for w in W:
        for d in sorted((R / w).glob("*-*")):
            for x in "ab":  # the cost of a continued session includes what went before
                t = J(d / f"accept-{x}/tests.json"); r = J(d / x / "result.json")
                if t is None or r is None: continue
                c = J(d / f"{x}ci/result.json"); c = c and {**c, "cost_usd": max(0, c["cost_usd"] - r["cost_usd"])}; ci = (d / x / "ci.txt").read_text().split("\n")[0] if (d / x / "ci.txt").exists() else "-"
                rows[w][d.name, x] = dict(t={q["name"].removeprefix("test_"): q["ok"] for q in t}, r=r, c=c, ci=ci, read=reading(w, d / x))
    print("| Way | Sessions a, b | Agreements after a | Request a | Request b | Rest after b | USD a, b | of it CI | Minutes a, b | KB of the record read a, b | CI red, remarks |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for w in W:
        q = rows[w]; a = [v for (k, x), v in q.items() if x == "a"]; b = [v for (k, x), v in q.items() if x == "b"]
        if not a: continue
        pick = lambda vs, fn: [o for v in vs for n, o in v["t"].items() if fn(n)]; usd = lambda vs: st.mean(v["r"]["cost_usd"] + (v["c"] or {"cost_usd": 0})["cost_usd"] for v in vs) if vs else 0; mn = lambda vs: st.mean(v["r"]["minutes"] + (v["c"] or {"minutes": 0})["minutes"] for v in vs) if vs else 0
        cis = [v["ci"] for v in a + b]
        print(f"| {w} | {len(a)}, {len(b)} | **{frac(pick(a, lambda n: n in agreed))}** | {frac(pick(a, lambda n: '_ok_' in n))} | **{frac(pick(b, lambda n: re.match('s.b_', n)))}** | {frac(pick(b, lambda n: not re.match('s.b_', n)))} | {usd(a):.2f}, {usd(b):.2f} | {sum((v['c'] or {'cost_usd': 0})['cost_usd'] for v in a + b) / len(a + b):.2f} | {mn(a):.0f}, {mn(b):.0f} | {st.mean(v['read'][0] for v in a):.0f}, {st.mean([v['read'][0] for v in b] or [0]):.0f} | {cis.count('RED')}, {cis.count('REMARKS')} |")
    print("\nFailed:", {w: [f"{k}{x}:{n}" for (k, x), v in rows[w].items() for n, o in v["t"].items() if not o] for w in W})
    print("\nCalls of lat:", {f"{k}{x}": dict(v["read"][2]) for w in W if w.startswith("lat") for (k, x), v in rows[w].items()})
    print("\n| Record after b | Flows | False | Missing | Twice | Owner's agreement changed | Not current | added, edited |\n|---|---|---|---|---|---|---|---|")
    for w in W:
        js = [j for d in sorted((R / w).glob("*-*")) if (j := J(d / "record/record.json"))]
        if js: print(f"| {w} | {len(js)} | " + " | ".join(str(sum(len(j[k]) for j in js)) for k in ("false", "missing", "twice", "owner", "not_current")) + f" | {sum(j.get('entries_added') or 0 for j in js)}, {sum(j.get('entries_edited') or 0 for j in js)} |")
