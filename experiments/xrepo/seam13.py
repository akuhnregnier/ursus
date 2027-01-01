"""puts the form for seams, and what a blind author wrote in it, into a base"""
import shutil
from pathlib import Path
X = Path(__file__).resolve().parent / "prompts/r13"
def put(o, arm):
    o = Path(o); R, K = o / "spec/README.md", o / "ci/check-spec.sh"; t = R.read_text(); a = "## How a rule or constraint is verified\n"; assert t.count(a) == 1; R.write_text(t.replace(a, (X / "seam-readme.md").read_text() + a))
    t = K.read_text(); a = "# Something links to every part of an appendix"; assert t.count(a) == 1; K.write_text(t.replace(a, (X / "seam-check.sh").read_text() + "\n" + a))
    if arm != "seamauthor": shutil.copy(X / "seams.md", o / "spec/technical/seams.md")
