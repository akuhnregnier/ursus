# Work log: coherence review of a9d39bc..HEAD

- **Before/after check (skill step 3), minor.** Tried to plan reverting the sources and keeping the new tests. All nodes' tests share one module, which imports the new `GroupMealPlanCopy` at the top, so a revert gives an import error for every node, including the changed ones (MPCOPY-02..05, 07, 08). Wanted: advice for this case. Did mutation checks only.
- **Mutation check cost, minor.** "For each property the node states" meant about 45 mutants here. Neither the skill nor `ursus` helps run them. Wrote a throwaway script (removed afterwards).
- **Prose verification on decisions, minor.** Decisions say "Covered by the tests of MPCOPY-..". Step 3 says to judge "what it runs", but nothing runs. Judged each decision's statement against the tests of the nodes it names.
- **`ursus affected` with no result, minor.** For MPCOPY-02 it prints nothing at all, which looks like a failed call. Wanted a "nothing affected" line.
