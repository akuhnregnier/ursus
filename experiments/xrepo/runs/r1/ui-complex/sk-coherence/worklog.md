# Work log (ursus-coherence, 016045a8..ad13cac4)

- minor: Skill step 1 takes node ids from the graph diff, `Spec:` trailers and changed tests. Here the graph diff is empty, there are no trailers and the tests name no ids; the ids are only in commit subjects, which the skill does not list. Used the subjects.
- minor: `ursus sync --code packages 016045a8..HEAD` fails both commits, but the skill does not say whether to run it or how to report a missing trailer (none of its finding kinds fits). `--code` paths are not given by the skill or graph; I chose `packages`. Reported as a note.
- minor: Skill step 3 asks before/after against `HEAD^`; for a two-commit range the right base is the range start. Used 016045a8.
- minor: Mutation check "for each property the node states" does not mention equivalent mutants (guards made redundant by the selection helper survive but cannot be observed). Needed extra probes to separate real gaps.
- minor: The skill says "Read-only" but the mutation and before/after checks require editing sources. Edited temporarily and restored.
- minor: The skill gives no rule for the verdict when the only findings are weak verifications, or when two nodes conflict. Chose `unsure`.
- minor (repository, not ursus): files under `.pnpm-store/` are tracked and show as modified, so `git status` is noisy (754 lines). Filtered them; left as they were.
