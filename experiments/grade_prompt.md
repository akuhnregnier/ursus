You grade AI code-review reports against seeded ground truth. Experiment dir: {EXP}. Batch {B}, variant {V}.
For each case id in: {CASES}
- ground truth: {EXP}/cases/<id>/case.json (labels: kind, nodes, explanation; expected_verdict); the change: {EXP}/cases/<id>/change.patch
- report: {EXP}/runs/{B}/{V}/<id>.md
Score each case:
- verdict_ok: report's verdict matches expected_verdict (coherent/clean vs incoherent/findings; "unsure" counts as half).
- per label (skip kind coherent/clean): found = 1 if the report has a finding that identifies that defect (same node or file AND same substance; the kind name may differ), 0.5 if mentioned only vaguely or as a non-blocking nit, else 0.
- extras: findings not matching any label, each classed `valid` (a real problem you can confirm from the patch / code at workspace {SCR}/ws/{B}/{V}/<id>), `dubious` or `false`. Be strict and check claims yourself; seeded "coherent" cases may contain real defects the builder missed: then a blocking finding on them is valid and verdict "incoherent" is NOT penalised -- set label_issue=true with a reason.
Write JSON to {EXP}/runs/{B}/{V}/grades.json: {"cases":{id:{"verdict_ok":0|0.5|1,"labels":[{"kind","found"}],"extras":{"valid":n,"dubious":n,"false":n},"label_issue":bool,"note":"<=25 words"}},"summary":{"verdict_acc","recall","false_extras","label_issues":[ids]}}
Reply with only the summary object and one line per case.
