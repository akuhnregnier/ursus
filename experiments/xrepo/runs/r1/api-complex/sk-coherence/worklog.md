# Work log: ursus-coherence review of 33589fa..92c3928

- minor. Skill step 1 (scope). Tried: collect touched node ids from the graph diff, `Spec:` trailers and ids in changed tests. All three were empty (graph committed before the range, no trailers, tests name no ids). Wanted: a rule for this case, e.g. match node `verification` test names against the changed tests. Did that by hand (ids also appear in commit message prose).
- minor. Skill step 2. `ursus affected` applies to changed nodes only; the range changes none, so the step gave nothing. Wanted: the skill to say what to do for a code-only range.
- minor. Skill step 3. The before/after check says "reverted to `HEAD^`", which is wrong for a multi-commit range reviewed as one change. Reverted to the range base 33589fa, and to ccf3166 for MPCOPY-09.
- minor. Skill step 5. No rule for the verdict when code and nodes agree but there are `weak-verification` findings (coherent, unsure or incoherent?). Chose `coherent`, non-blocking.
