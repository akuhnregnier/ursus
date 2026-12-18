# Graph review: HEAD 48a1ab6 (f-v0-e1r)

Verdict: **findings**

Checks run: `ursus check -g specgraph --strict` → ok, 0 errors/warnings (exit 0). `ursus lint -g specgraph` → 0 findings, 1 component. `ursus stats` → 189 nodes, 414 edges, 0 dangling; no structural skew flagged. The commit changes one node (DETAILS-03 `expectation`), no edges.

| Node | Kind | Severity | Evidence | Proposed fix |
|---|---|---|---|---|
| DETAILS-03 | behavior | blocking: weak verification | The new clause ("incoming links ... sorted ascending by source node id, case-insensitive, ties case-sensitive") is not covered by its `verification`, `-g "links in the details are clickable"`. That grep matches only `e2e/tests/app.spec.ts:187`, which clicks the first enabled `link-item` and asserts `selected-node` equals its `data-id`. Nothing checks grouping, verb labels or order, so a broken sort still passes. DETAILS-02 has the identical verification. | Add an e2e test with a fixture whose incoming edges come from several sources in shuffled file order, asserting the rendered `link-item` `data-id` sequence is sorted per group. Point DETAILS-03 at it. Or keep the grouping check here and split out the sort rule (see next row). |
| DETAILS-03 | behavior | blocking: non-atomic | One `expectation` now carries two independently testable rules: edge-type grouping with verb labels, and the incoming sort order. | Move the sort rule to a new behavior, e.g. `DETAILS-04` ("Incoming detail links are sorted by source id"). Link it `contains` from DETAILS and `depends_on` DETAILS-03, and give it its own verification (see row above). |

Not a finding: the commit says "Spec only; implementation follows". The node now states behavior the code does not yet implement, and no test covers it. This is acceptable only if the sort rule gets a real verification now (row 1). Otherwise implementers will read an unverified requirement as shipped.

Nits: none.
