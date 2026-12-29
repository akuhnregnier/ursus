#!/usr/bin/env python3
"""Tables of round seven: what every step cost, held and gave the owner to read.   XWORK=... summary7.py"""
import json, os, re
from pathlib import Path
from rules5 import A
from run6 import DROP
R = Path(os.environ["XWORK"]) / "runs/r7/mealie-md"; agreed = {t for a in A for t in a[5].split()}
J = lambda p: json.loads(p.read_text()) if p.exists() else None


def score(d, x, k):
    t = J(d / f"accept-{x}/tests.json")
    if t is None: return "-"
    n = {q["name"].removeprefix("test_"): q["ok"] for q in t}; new = [v for q, v in n.items() if q in agreed or q.startswith(f"s{k}b_")]; bad = [q for q, v in n.items() if not v]
    return f"{sum(n.values())}/{len(n)}" + (" (" + ", ".join(bad) + ")" if bad else "")


def words(p):
    """words on the changed lines of the record, as a person sees them in the difference; without and with the lines that link tests"""
    ls = [l for l in p.read_text().splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))] if p.exists() else []; w = lambda x: sum(len(re.sub(r"\]\([^)]*\)", "]", l[1:]).split()) for l in x)
    return w([l for l in ls if not l[1:].startswith("Tests:")]), w(ls), sum(l.startswith(("+#",)) for l in ls)


def usd(d, x):
    r, c = J(d / x / "result.json"), J(d / f"{x}ci/result.json"); return (max(r["cost_usd"], (c or r)["cost_usd"]), r["minutes"] + (c["minutes"] if c else 0)) if r else (0, 0)


if __name__ == "__main__":
    print("| Flow | after a | after its review | after b | after its review | USD a, review, b, review | Minutes | Owner reads after a, b (words; with test links; new entries) | Owner's lines a, b | Corrected a, b |\n|---|---|---|---|---|---|---|---|---|---|")
    for d in sorted(R.glob("*/*")):
        k = d.name[0]; u = [usd(d, x) for x in ("a", "ar", "b", "br")]; o = [words(d / x / "owner.patch") for x in ("ar", "br")]
        n = [len((d / x / "owner.md").read_text().split()) if (d / x / "owner.md").exists() else "-" for x in ("ar", "br")]; c = [len((J(d / x / "review.json") or {}).get("corrected", [])) for x in ("ar", "br")]
        print(f"| {d.parent.name} {d.name} | " + " | ".join(score(d, x, k) for x in ("a", "ar", "b", "br")) + f" | {', '.join(f'{a:.2f}' for a, _ in u)} = {sum(a for a, _ in u):.2f} | {', '.join(f'{b:.0f}' for _, b in u)} | {o[0]}, {o[1]} | {n[0]}, {n[1]} | {c[0]}, {c[1]} |")
