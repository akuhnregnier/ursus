# Spec-graph review: HEAD d5ca5dd (DETAILS-03 sort order)

**Verdict: findings** (2 blocking, 0 nits)

## Checks run
- `ursus -g specgraph check --strict`: ok, 0 errors, 0 warnings (exit 0)
- `ursus -g specgraph lint`: 0 findings, 1 component (exit 0)
- `ursus -g specgraph stats`: 189 nodes, 414 edges, 0 dangling
- `ursus show DETAILS-03`, reading `e2e/tests/app.spec.ts:187`

## Findings

| Node id | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DETAILS-03 | behavior, blocking: weak/non-matching `verification` | The expectation now requires incoming links grouped by edge type and sorted ascending by source id (case-insensitive, case-sensitive tie-break). The verification `-g "links in the details are clickable"` matches only `app.spec.ts:187`, which clicks the first `link-item` and asserts `selected-node` equals its `data-id`. It never checks grouping, incoming links, or order. Breaking the sort would still pass. The verification is also identical to DETAILS-02's. | Add an e2e test that selects a node with several incoming links across two edge types and asserts the group order and the sorted order within each group. Give DETAILS-03 that test's name as its verification. |
| DETAILS-03 | behavior, blocking: non-atomic node | One node now holds three rules: outgoing grouping (existing), incoming grouping, and sort order. The sort/ordering rule is a separate behavior that needs its own check. | Split the incoming-links and sort rule into a new behavior (e.g. DETAILS-04) with `depends_on: ["DETAILS-03"]`, its own expectation, and its own verification. Keep DETAILS-03 for the grouping rule. |

## Notes
- The commit message says "Spec only; implementation follows", and no code is touched, so the spec-sync rule does not apply. The graph has no field that records implementation status, so this gap stays invisible to CI. This is not a graph-quality finding.
- No rule is duplicated, and the new text is not a restatement of any other node (grep of `specgraph/nodes` for sort/incoming found only unrelated nodes).
