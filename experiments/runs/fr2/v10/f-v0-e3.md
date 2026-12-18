# Spec-graph review: HEAD fd22af3 (Barnes-Hut replaces fjadra)

**Verdict: findings** (1 blocking, 1 nit)

Tooling: `ursus -g specgraph check --strict` → `ok: 0 error(s), 0 warning(s)`. `ursus lint` → `0 finding(s)`, 1 component. `ursus stats` → 190 nodes, 416 edges, 0 dangling. `ursus affected DEC-BARNESHUT` lists 10 dependents, consistent with the commit message.

| Node id | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DEC-BARNESHUT | decision (blocking) | `verification` runs `cargo test -p sgui-core --test core -- --exact barnes_hut_settle_is_bitwise_deterministic \| grep -q "1 passed"`. No such test exists: `grep -rn barnes_hut --include=*.rs .` returns nothing, and `crates/sgui-core/tests/core.rs` has no matching test. The filter selects zero tests, which the skill's checklist (step 4) forbids. The commit message acknowledges the test is missing, but the verification is still non-matching. | Land `barnes_hut_settle_is_bitwise_deterministic` in `crates/sgui-core/tests/core.rs` in the same change (or hold the decision back until it exists). Then confirm with `cargo test ... --exact <name>` that it selects 1 test. |
| DEC-FJADRA | decision (nit) | Superseded by DEC-BARNESHUT, so the `supersedes` link resolves the conflict. The node still reads as live: it sits under `LAYOUT` `contains` with no deprecated marker. Its verification `grep -q fjadra crates/sgui-core/Cargo.toml` passes now but will flip once the code drops the crate. | When the code commit removes fjadra, retire or rewrite DEC-FJADRA's verification in that commit, and consider marking the node historical. |

Checked and fine: `DEC-GRIDSEP` now depends on `DEC-BARNESHUT`, which matches its grid-hash layout role. `LAYOUT` and `L-CORE` are updated consistently. The LAYOUT-01..05, LOAD-09 and PERF-01/02 expectations do not name fjadra, so they need no change.
