# Work log: spec-graph audit

- **Skill, step 1 (scope)** (minor). "Audit against the whole graph", but the skill and workflow.md speak only of behaviors. The policy, domain and decision nodes have their own claims and verifications. Wanted: say whether they get verdicts. Did: gave every node a verdict.
- **Skill, step 3 (verdicts)** (major). No verdict fits "code follows one node and thereby breaks another" (DEC-SIM-SELECT "frames win" vs SIM-01 "what was selected stays selected"). `check --strict` and `lint` do not see it. Wanted: a "nodes conflict" verdict. Did: reported it as its own verdict.
- **Skill, step 3 (weak verification)** (minor). No method is given for showing that a test "would pass with the behavior broken", and "read-only until step 4" seems to rule out the obvious one. Did: temporarily mutated the source, ran the two test files, restored it.
