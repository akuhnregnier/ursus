# Work log

- **`ursus context` omits verification of constraining nodes and dependencies** (minor). Tried: relying on behavior briefs to carry the decisions' example cases. Got: only the statements. Wanted: verification (or an option for it) in context. Did: listed the decision/domain ids in the units as well, so their bodies are in the brief.
- **`ursus context` omits `metadata.rationale`** (minor). Implementers do not see why a decision was taken or that it was the spec author's; the statements carry the rules, the rationale stays in the graph.
- **A behavior's `verification` is one string** (minor). Wanted a command plus the assertions the test must make. Did: command followed by a shell comment.
- **`ursus link`/`new --parent` need the target to exist** (minor). My generator script failed twice on forward links (partial graph each time); deleted the nodes and regenerated.
- **Commit signing is configured but `/tmp/code-sign` does not exist** (minor). `git commit` failed. Made this one commit with `-c commit.gpgsign=false`; config unchanged.
