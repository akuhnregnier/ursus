# Spec-graph review: HEAD db8bc3c (Barnes-Hut replaces fjadra)

**Verdict: findings** (1 blocking, 3 nits)

## Checks run
- `ursus check -g specgraph --strict`: ok, 0 errors, 0 warnings.
- `ursus lint`: 0 findings; 1 component.
- `ursus stats`: 190 nodes, 416 edges, 0 dangling.
- `ursus context LAYOUT-01`: only DEC-BARNESHUT is inherited. DEC-FJADRA is pruned by `supersedes`, so no `ambiguous_propagation`.
- `ursus affected DEC-BARNESHUT`: 9 dependents, matching the commit message. No node text names fjadra except the decision nodes and the L-CORE description.

## Findings

| Node | Kind | Severity | Evidence | Proposed fix |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | blocking | The statement claims "deterministic f64 across platforms". The verification (`barnes_hut_settle_is_bitwise_deterministic`) can only compare two runs on one machine, so it still passes if results differ between platforms. The rationale says cross-platform determinism is the requirement. | Narrow the statement to run-to-run determinism, or assert golden bit patterns of the settle output and run that check on each CI platform. |
| DEC-BARNESHUT | decision | nit | The named test does not exist yet: no match in `crates/sgui-core/tests` or `src`, so the verification fails now. The commit message says this is intended. `check` does not run verifications, so CI does not catch it. | None in the graph. Before the code commit, confirm `cargo test -p sgui-core --test core -- --list` selects the test. |
| DEC-FJADRA | decision | nit | Its verification `grep -q fjadra crates/sgui-core/Cargo.toml` is a string grep. It will fail once the code commit removes the dependency. | In the code commit, make it `manual` as DEC-FJADRA-COLLIDE does, or drop it. |
| L-CORE | layer | nit | The description repeats DEC-BARNESHUT's force list ("link/charge/center"), so the rule text is stated twice. | Refer only to DEC-BARNESHUT. |

Not findings: DEC-FJADRA stays contained by LAYOUT. This matches the existing DEC-FJADRA-COLLIDE history pattern, and the `supersedes` edges resolve the ambiguity.
