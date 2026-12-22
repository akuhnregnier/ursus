# Work log

- **major** Skill, mutation check: it says the verification "must fail", not that it must fail for the property. My script counted any non-zero exit as caught; 19 runs were really "port 4173 is already used" (a preview server still up) and one a type error. Wanted: the skill to require a named failing test for a "caught". Did: waited for the port, printed the output, reran.
- **minor** Skill, mutation check: no safe way to restore is suggested. A shell timeout killed my script mid-mutation, leaving src/App.tsx mutated and a preview server running. Restored with git checkout and killed my server.
- **minor** Skill, before/after check: the range starts at a graph-only commit, so "revert the sources, keep the tests" leaves no app and fails trivially. Wanted a note for greenfield ranges. Did: relied on mutation checks.
- **minor** Skill, context step: no graph file changed, so `ursus affected` had nothing to run on. Touched ids came only from the two `Spec:` trailers.
- **minor** Skill, verdict: it does not say whether weak-verification findings alone make a change incoherent. Did: gave "coherent" (code matches the nodes) and listed them as non-blocking.
- **minor** Skill, weak-verification: judging each node's own command flags properties that another node's test protects. Did: reran survivors on the whole suite and reported the two groups separately.
