# Spec-graph review: HEAD 442470d (Spec: sort incoming links by source id)

Verdict: **findings**

## Checks run
- `ursus check -g specgraph --strict`: ok, 0 errors, 0 warnings (exit 0).
- `ursus lint -g specgraph`: 0 findings (1 component).
- `ursus stats -g specgraph`: 190 nodes, 416 edges, 0 dangling.
- Verification grep: `grep -rn "sorted by source id" e2e` returns nothing. The only `sort` tests in `e2e/tests/app.spec.ts` are unrelated (lines 127, 232, 1611, 1662, 1678).

## Findings

| Node | Kind | Evidence | Proposed fix | Severity |
|---|---|---|---|---|
| DETAILS-04 | behavior, `verification` | `verification` is `npx playwright test -g "incoming links in the details are sorted by source id"`. No test in `e2e/` has that title (grep above). The filter selects no test, so the check cannot fail when the sort breaks. | Add an e2e test with that exact title that asserts the incoming-link order within each edge-type group, or point `verification` at an existing test that does. Do this before implementation lands, or mark the node so the gap is explicit. | blocking |
| DETAILS-04 | behavior, `expectation` | The expectation restates the grouping by edge type that DETAILS-03 already states. It cites "(see DETAILS-03)" and adds the sort rule, so the restatement is small. | Optional: shorten to "within each edge-type group (DETAILS-03), incoming links are sorted ascending by source id". | nit |

## Not findings
- `DETAILS` feature `contains` DETAILS-04 is correct, and `depends_on` DETAILS-03 resolves.
- The graph.json entry is in order, and `expectedType` matches the node type.
- The commit touches only `specgraph/`, so the spec-sync rule is satisfied.
