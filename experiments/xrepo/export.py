#!/usr/bin/env python3
"""export.py ROUND: copy the readable records of a round from $XWORK/runs into runs/ROUND here, scrubbed for a public repository.
Left out: raw event streams, dependency setup logs. Exits 1 if something that looks private is still in the copy."""
import os, re, shutil, sys
from pathlib import Path

X, rnd = Path(__file__).resolve().parent, sys.argv[1]
W = Path(os.environ["XWORK"]); src, dst = W / "runs" / rnd, X / "runs" / rnd
SKIP = shutil.ignore_patterns("stream.jsonl*", "setup-*.log", "stderr.log", "__pycache__", *(("record",) if rnd == "r6" else ()), *(("out.xml", "out.log") if rnd in ("r3", "r3b", "r3c", "r3d", "r3e", "r3f", "r3g", "r4", "r5", "r5big") or rnd.startswith(("r7", "r8", "r9", "r10", "r11", "r12", "r13")) else ()))  # r3: what the tests printed is in tests.json
SUB = [(re.compile(p), r) for p, r in [
    (r"eyJ[\w-]{20,}\.eyJ[\w-]{20,}[\w.-]*", "<token of a local test login>"),
    (re.escape(str(W)), "$XWORK"), (r"(?im)^\s*Co-Authored-By: .*\n?", ""), (r"(?im)^\s*Claude-Session: .*\n?", ""),
    (r"https://claude\.ai/code/session_\w+", "<session>"), (r"\bsession_01\w+", "<session>"),
    (r"(?i)\b(claude[- ])?(sonnet|opus|haiku|fable)[- ]\d[\w.\-]*", "<model>"),
    (r"--model (sonnet|opus|haiku|fable)\b", "--model <model>")]]
BAD = re.compile("|".join([r"ghp_\w{20,}", r"gh[sour]_\w{20,}", r"github_pat_\w+", r"sk-ant-[\w-]+", r"-----BEGIN [A-Z ]*PRIVATE KEY", r"eyJ[\w-]{20,}\.eyJ[\w-]{20,}",
                           r"claude\.ai/code/session", r"[\w.+-]+@gmail\.com", *filter(None, [os.environ.get("XPRIVATE")])]), re.I)
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst, ignore=SKIP)
if rnd in ("r3", "r3b", "r3c", "r3d", "r3e", "r3f", "r3g", "r4", "r5", "r5big"):
    for p in dst.glob("*/graph/*/s[1-4]/graph"): shutil.rmtree(p)  # only the last graph; the others are in change.patch
bad = n = 0
for p in (p for p in dst.rglob("*") if p.is_file()):
    t = p.read_text(errors="replace"); u = t
    for a, b in SUB: u = a.sub(b, u)
    if p.name.endswith("log.txt"): u = re.sub(r"(?s)(\n== \w+ Initial commit\n).*", r"\1", u)  # its file list is the original repository
    if u != t: p.write_text(u)
    n += len(u)
    for m in BAD.finditer(u): bad += 1; print(f"{p.relative_to(X)}: {m.group(0)[:60]}")
print(f"{dst}: {n/1e6:.1f} MB, {bad} suspicious"); sys.exit(bad > 0)
