# Spec-graph review: HEAD 5e93274 (Spec: sort incoming links by source id)

**Verdict: findings** (1 blocking, 1 nit)

Checks run: `ursus check --strict` → ok, 0 errors/0 warnings. `ursus lint --strict` → 0 findings (1 component). `ursus stats` → 190 nodes, 416 edges, 0 dangling. `ursus fmt --check` → clean. Node diff reviewed against `e2e/tests/*.spec.ts` and `specgraph/nodes/layers/L-WEB.json`.

| Node | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DETAILS-04 | behavior, **blocking** (weak verification) | `verification` runs `playwright test -g "incoming links in the details are sorted by source id"`. `grep -rn "sorted" e2e/tests/` returns nothing, and no test in `app.spec.ts`, `server.spec.ts` or `release.spec.ts` has that name. The filter selects zero tests, so the check cannot fail if the sort breaks. | Add a Playwright test with exactly that title to `e2e/tests/app.spec.ts` that asserts the incoming-link order within each edge-type group, or change the `-g` string to match the test that is added. The test will fail until the feature is implemented, which is the intended spec-first state. |
| L-WEB | layer, nit (incomplete module map) | L-WEB `contains` lists `DETAILS-03` (line 64) but not `DETAILS-04`. DETAILS-04 is a web-layer behavior and is reachable only through the DETAILS feature. | Add `"DETAILS-04"` to L-WEB `contains`, next to `DETAILS-03`. |

Not flagged: `depends_on: DETAILS-03` is not redundant (lint is clean). The `graph.json` append at the end matches how `ursus new` appends. `ursus affected DETAILS-04` printed no nodes. The sync rule is not triggered because this commit changes no `crates/` code.
