# Spec-graph review: HEAD f7f875e (DETAILS-04)

**Verdict: findings** (1 blocking, 0 nits)

## Checks run
- `ursus check --strict -g specgraph`: exit 0, 0 errors, 0 warnings.
- `ursus lint --strict -g specgraph`: exit 0, 0 findings, 1 component.
- `ursus stats`: 190 nodes, 416 edges, 0 dangling.
- `ursus show DETAILS-04`: the verification is the only one in the change to check.
- `grep` of `e2e/tests`: no test title contains "incoming links are sorted by source id". The only related test is `links in the details are clickable and select the neighbour` (app.spec.ts:187), which is DETAILS-03's verification.

## Findings

| Node id | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DETAILS-04 | behavior (blocking) | `verification` runs `npx playwright test -g "incoming links are sorted by source id"`. The `-g` filter matches no test in `e2e/tests` (grep: zero hits), so the check selects nothing. `ursus check` still passes, so the graph reports a verified behavior that has no test. The commit message says the test "is to be written with the implementation". | Either write the e2e test with the spec change (same title as the `-g` filter, asserting grouping and ascending source-id order within each group), or keep DETAILS-04 out of this commit until the test exists. Do not merge a behavior whose verification matches no test. |

## Non-findings (checked)
- DETAILS-04 is atomic and its `expectation` states one rule. It restates DETAILS-03's grouping only as a reference, not a second statement.
- `depends_on: DETAILS-03` is needed; `DETAILS` contains DETAILS-04 correctly.
- `graph.json` entry and the node file agree; check passes.
