# Spec-graph review: HEAD 1a61053 (DEC-BARNESHUT replaces fjadra)

**Verdict: findings**

Checks run: `ursus check --strict` → ok, 0 errors/warnings. `ursus lint --strict` → 0 findings, 1 component. `ursus stats` → 190 nodes, 416 edges, 0 dangling. `grep -rn fjadra` over specgraph: no stale references outside the superseded/history nodes (DEC-FJADRA, DEC-FJADRA-COLLIDE, DEC-GRIDSEP statement). The `DEC-BARNESHUT` verification currently exits 1 (fails by design, as the commit message says).

| Node id | Kind | Severity | Evidence | Proposed fix |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | blocking | Verification is `! grep -q fjadra crates/sgui-core/Cargo.toml`, a bare grep. The statement claims an in-house Barnes-Hut simulation with deterministic f64 results, but the check only proves fjadra is absent from Cargo.toml. It would pass if fjadra were swapped for another crate, and it would pass with no Barnes-Hut code at all. It also fails on HEAD (exit 1). | Verify the behaviour, not the removal. For example: `! grep -q fjadra crates/sgui-core/Cargo.toml` plus a `cargo test -p sgui-core --test core -- <barnes-hut determinism test>` that selects at least one test (list what it selects). Keep the failing-by-design state explicit in the commit, or land the code change before this node is committed. |
| LAYOUT-01, LAYOUT-02, LAYOUT-03, LAYOUT-04, LAYOUT-05, LOAD-09, PERF-01, PERF-02, DEC-LOCALDRAG (dependents of DEC-BARNESHUT) | behavior / decision | nit | `ursus affected DEC-BARNESHUT` lists these. CLAUDE.md requires reviewing every affected node in the same commit. None of their text or verification mentions fjadra (grep is clean), so no stale text was found. The commit does not show that the review happened. | Run `ursus affected` again, review each listed node, and say in the commit body which were checked and why they stay as they are. |
| DOM-PARAMS | domain | nit | Its verification is `grep -q "charge: -120.0" ... layout.rs`, a bare grep. It is listed for the Barnes-Hut change but was not touched. This was already in the graph before this commit. | Out of scope for this commit. Record it as a follow-up for when the layout code lands. |

Blocking findings: 1 (DEC-BARNESHUT). Nits: 2 rows.
