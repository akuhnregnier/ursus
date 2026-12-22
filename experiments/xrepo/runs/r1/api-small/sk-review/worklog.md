# ursus-review work log

- **The original request is not in the repo** (major). Nodes cite "the request" (LOAN-07, DEC-STACK, POL-ERRORS, DEC-API). Wanted it in the repo or linked from the graph, to check for missing or misread requirements. Did: reviewed the graph's internal consistency only.
- **Skill step 4 on a spec-only graph** (minor). "List what it selects" and the mutation checks in minimalism.md need code and tests; neither the skill nor the docs say what to do instead. Did: judged the prose "the test must assert" lists against each node's stated properties.
- **Test-gap rule is ambiguous** (minor). Skill step 5 counts a gap only when `verification` "claims to cover it"; minimalism.md counts any stated property the verification does not pin. Did: treated a node's own stated properties as claimed.
- **minimalism.md contradicts cli.md** (minor). minimalism.md says the lint heuristics are "not yet specified here; see the CLI reference"; cli.md does specify them.
- **`ursus context` is very long for this graph** (minor). Every PLATFORM rule is printed in full (and decisions twice), so seven nodes came to 76 KB and were truncated. Wanted a mode listing constraint sources only. Did: cut lines.
- **`ursus stats` step added nothing** (minor). Counts only; it does not show the "behaviors without a feature" that the skill says to look for.
