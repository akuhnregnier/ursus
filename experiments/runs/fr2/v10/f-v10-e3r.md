# Spec-graph review: HEAD 29a2cb7 (replace fjadra with Barnes-Hut)

**Verdict: findings** (1 blocking, 1 nit)

## Checks run
- `ursus check --strict`: ok, 0 errors, 0 warnings.
- `ursus lint`: 0 findings; 1 connected component.
- `ursus stats`: 190 nodes, 415 edges, 0 dangling.
- `ursus affected DEC-BARNESHUT`: dependents DEC-GRIDSEP, DEC-LOCALDRAG, LAYOUT-01..05, LOAD-09, PERF-01, PERF-02. None of their statements contradict the new decision.
- Ran DEC-BARNESHUT's verification at HEAD: `test -f crates/sgui-core/Cargo.toml && ! grep -q fjadra crates/sgui-core/Cargo.toml` exits 1, because `crates/sgui-core/Cargo.toml:7` still has `fjadra = "0.2"`.

## Findings

| Node | Kind | Evidence | Proposed fix | Severity |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | `verification` is a file-exists check plus a string-absence grep. It does not test that a Barnes-Hut simulation exists or is deterministic, though the statement claims both ("in-tree Barnes-Hut simulation", "f64 results are deterministic and identical across platforms"). At HEAD the command exits 1 (Cargo.toml still has fjadra), so the node's own check fails. Once only the Cargo.toml line is removed, it passes with no simulation present. The commit message says code follows later. | Replace with a runnable check that fails if the behaviour breaks, e.g. a `cargo test -p sgui-core` test that settles a fixed graph twice and asserts bit-identical output, plus a check that the `fjadra` dependency is gone. Or defer the decision until the code lands. | blocking |
| DEC-BARNESHUT | decision | `links` has no containment. LAYOUT (`specgraph/nodes/features/LAYOUT.json`) still lists superseded DEC-FJADRA and its sibling DEC-GRIDSEP but not the new decision. A reader of LAYOUT sees the old decision without its successor. | Add "DEC-BARNESHUT" to LAYOUT's `contains` list, next to DEC-FJADRA. | nit |

## Notes (not findings)
- DEC-FJADRA's `verification` became `manual` with a superseded note. This matches DEC-FJADRA-COLLIDE and is valid.
- DEC-GRIDSEP's `depends_on` now points to DEC-BARNESHUT. This is correct, and `lint` reports no redundant link.
- The dependent nodes listed by `affected` were not edited in this commit. Their statements do not restate the fjadra choice, so no finding is raised.
