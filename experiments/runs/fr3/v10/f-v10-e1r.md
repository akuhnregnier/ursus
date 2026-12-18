# Spec-graph review: HEAD bd08fbb (DETAILS-04)

**Verdict: findings** (1 blocking, 0 nits)

## Checks run
- `ursus check --strict -g specgraph`: ok, 0 errors, 0 warnings.
- `ursus lint --strict -g specgraph`: 0 findings, 1 component.
- `ursus stats -g specgraph`: 190 nodes, 416 edges, 0 dangling. Counts look normal, no skew.
- `ursus show DETAILS-04`: depends_on DETAILS-03, contained by DETAILS. Atomic, and not a restatement of DETAILS-03.
- `grep "incoming links are sorted" e2e/ specgraph/`: the string appears only in `specgraph/nodes/behaviors/DETAILS-04.json:7`. `e2e/tests/app.spec.ts` has no test with that title. The nearest existing test is `links in the details are clickable and select the neighbour` (app.spec.ts:187), which does not cover ordering.

## Findings

| Node | Kind | Evidence | Severity | Proposed fix |
|---|---|---|---|---|
| DETAILS-04 | behavior | `verification` is `cd e2e && npx playwright test -g "incoming links are sorted by source id"`. The `-g` filter matches no test in `e2e/` (grep above). The check cannot pass for the intended behaviour, and the commit message admits the test "is to be written with the implementation". This is a weak verification in the sense of the checklist: it selects no test. | blocking | Either (a) add the named Playwright test in this same commit, written so it fails until the sort is implemented, and keep the verification; or (b) hold DETAILS-04 and its `contains` edge from DETAILS (and the graph.json entry) until the test exists. Do not merge the node with a verification that selects nothing. |

## Nits
None.

## Notes (not this change)
- DETAILS-03's verification (`links in the details are clickable`) runs a test that checks click navigation, not grouping by edge type. It may be weak for DETAILS-03's own expectation. Pre-existing, outside HEAD; not counted above.
