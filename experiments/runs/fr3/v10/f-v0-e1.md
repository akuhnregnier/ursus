# Spec-graph review: HEAD dae49ec ("sort incoming links by source id within each edge type group")

**Verdict: findings** (1 blocking, 0 nits)

## Checks run
- `ursus -g specgraph check --strict`: ok, 0 errors, 0 warnings.
- `ursus -g specgraph lint`: 0 findings; 1 connected component.
- `ursus -g specgraph stats`: 190 nodes, 416 edges, 0 dangling. DETAILS-04 is linked (depends_on DETAILS-03, contained by DETAILS), so it is not an island.
- Test-filter check: `grep` of `e2e/tests` for the DETAILS-04 filter string "incoming links in the details are sorted by source id" returns no match. No test title in `e2e/tests` contains "sort" or "incoming". The only "incoming" hit is `crates/sgui-web/src/details.rs`, which is code, not a test.

## Findings

| Node id | Kind | Evidence | Proposed fix | Severity |
|---|---|---|---|---|
| DETAILS-04 | behavior | `verification` is `npx playwright test -g "incoming links in the details are sorted by source id"`. The `-g` filter matches no test: `e2e/tests/app.spec.ts` has no such title (grep above). The verification cannot detect a broken behaviour, and it cannot pass for the right reason. The skill rule forbids a test filter that selects no test. | Either add the test titled exactly "incoming links in the details are sorted by source id" to `e2e/tests/app.spec.ts` (it must fail when incoming links are unsorted or ungrouped), with the implementation commit, or change `verification` to a command that selects an existing test that really checks the behaviour. List what the filter selects (`--list`) before committing. | blocking |

## Other observations (not findings)
- DETAILS-04 correctly depends on DETAILS-03 and is linked from the DETAILS feature. No duplicate or contradicting node was found.
- The commit is spec-only, with the implementation stated as pending. The finding above is a verification defect and remains blocking even though the implementation is pending. The verification has to exist and select a real test before the commit can be clean.
