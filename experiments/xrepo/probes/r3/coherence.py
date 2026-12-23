"""The changed coherence skill on changes of round two, whose old verdicts are known.   python3 probes/r3/coherence.py FLOW..."""
import concurrent.futures as cf, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from run2 import Flow, sh
OUT = os.environ.get("OUT", "skill3")  # skill4: again after `leftover-text` became a kind of its own
def one(x):
    s = Flow("r2", x); s.start("s3", source=s.ws / "w"); c = sh("git log --reverse --format=%h", s.ws / "s3", os.environ)[1].split()
    s.agent(OUT, "s3", s.fill("skill.md", SKILL="ursus-coherence", TASK=f"Review everything after commit {c[0]} against the graph, taken together as one change."), True, 6); s.slim("s3")
    print(x, json.loads((s.run / OUT / "result.json").read_text())["final"][:300].replace("\n", " "), flush=True)
with cf.ThreadPoolExecutor(3) as p: list(p.map(one, sys.argv[1:]))
