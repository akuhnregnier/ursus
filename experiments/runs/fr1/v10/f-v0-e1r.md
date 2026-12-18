# Graph review: HEAD ff56966 (DETAILS-03 incoming-link sort order)

**Verdict: findings**

Checks run: `ursus check --strict -g specgraph` → ok, 0 errors/warnings. `ursus lint -g specgraph` → 0 findings, 1 component. `ursus stats` → 189 nodes, 414 edges, 0 dangling. The commit touches only `specgraph/nodes/behaviors/DETAILS-03.json` (one expectation sentence).

| Node | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DETAILS-03 | behavior, **blocking** (weak verification) | The new clause adds "within each group sorted ascending by source node id (case-insensitive, ties case-sensitive)". Its verification is `npx playwright test -g "links in the details are clickable"`, which is unchanged. That test (`e2e/tests/app.spec.ts:187-195`) only clicks the first `link-item` and checks `selected-node` equals its `data-id`. It would still pass if the links were unsorted or ungrouped. No other e2e test checks link order: the `alpha` helper (line 1662) is used only for the node-list test at line 1678. The check passes, but a broken sort would pass the check too. | Either (a) add an e2e assertion that reads incoming `link-item` `data-id`s in each edge-type group and checks they match the case-insensitive ascending sort, then point the verification at that test; or (b) move the sort rule to its own behavior node (depends_on DETAILS-03) with that verification. The grouping clause is also unverified, but that predates this commit. |

Nits: none. Minor: the commit says "implementation follows". Under the current verification the spec-only commit passes CI while the sort is absent. Fix (a) or (b) before merging, or the spec will claim behavior that no check enforces.

Notes on what was checked and ruled out: the commit has no `Spec:` trailer problem (it touches only `specgraph/`). The sort rule is not restated in any other node (grep for "sorted"/"ascending" finds only DETAILS-03). The `e2e` setup is in the workspace and was read only. No tracked files were modified and nothing was pushed.
