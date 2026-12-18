# Spec-graph review: HEAD 414f684 (DETAILS-04)

**Verdict: findings** (1 blocking, 0 nits)

## Checks run
- `ursus -g specgraph check --strict`: ok, 0 errors, 0 warnings.
- `ursus -g specgraph lint`: 0 findings; 1 connected component. No orphans, no dangling edges.
- `ursus -g specgraph stats`: 190 nodes, 416 edges, 0 dangling; behaviors 108.
- Manual review of DETAILS-04 against DETAILS-03 and the e2e suite (`e2e/tests/app.spec.ts`).
- Not run: `playwright --list`, because `e2e/` has no installed `@playwright/test` (module not found). Source grep used instead.

## Findings

| Node id | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DETAILS-04 | behavior (blocking: weak/non-matching `verification`) | `verification` is `npx playwright test -g "incoming links are sorted by source id"`. `grep -rn "incoming links are sorted" e2e/tests` finds nothing; the only details-links test is `app.spec.ts:187` "links in the details are clickable and select the neighbour". The filter therefore selects no test, so the check passes with the behavior absent. The commit message confirms the test is not yet written. | Either write the e2e test with the title "incoming links are sorted by source id" in the same commit (it must fail on unsorted or ungrouped links), or keep the node out of the graph until the test exists. Do not merge the node with a verification that selects nothing. |

## Non-blocking observations
- None that a reasonable author would not leave as is. The `DETAILS-04` expectation and its `depends_on: DETAILS-03` link are consistent with DETAILS-03's grouping behavior, and the `DETAILS` feature `contains` entry is correct.

Verdict basis: the only blocking item is the weak verification, per the ursus-review skill, step 6.
