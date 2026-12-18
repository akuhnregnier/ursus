# Spec-graph review: HEAD 9199601 "spec: replace fjadra with Barnes-Hut force simulation"

**Verdict: findings** (2 blocking, 2 nit)

Checks run: `ursus check --strict` (ok, 0 errors), `ursus lint` (0 findings, 1 component), `ursus stats`, `ursus fmt --check` (clean), `ursus show` and `ursus affected` for DEC-BARNESHUT, DEC-FJADRA, DEC-GRIDSEP. Ran the DEC-BARNESHUT verification command directly: exit 1.

| Node | Kind | Evidence | Proposed fix | Severity |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | Verification is `test -f Cargo.toml && ! grep -q fjadra Cargo.toml`, a file-exists/grep check (minimalism §2). It passes a broken or non-deterministic simulation. It also fails at HEAD: Cargo.toml:7 still has `fjadra = "0.2"`, so the node asserts a state the repo does not have yet. The statement's "identical across platforms" has no verification. | Replace with a targeted test asserting deterministic output (list it first with `cargo test -p sgui-core -- --list`), or land this node in the same commit as the code, as CLAUDE.md's spec-sync rule expects. Confirm it fails before the code change. | blocking |
| PERF-02 | behavior | In `affected DEC-BARNESHUT` (pre-existing). Verification is `grep -q "Static" crates/sgui-web/src/render.rs`, a string grep. The node's own notes say "NO test of the cache itself." | Add a test that asserts the frozen scene is served from the cache, or mark the node as an observation rather than a weak command. | blocking (pre-existing) |
| DEC-GRIDSEP | decision | Second verification `test "$(grep -c Collide …layout.rs)" -le 2` is a count check. It passes with up to two reintroduced `Collide` uses. `depends_on` changed in this diff. The statement says "fjadra Collide is not used" twice. | Drop the grep line; the cargo test covers overlap. State the sentence once. | nit |
| DEC-BARNESHUT → LAYOUT | feature | LAYOUT `contains` still lists superseded DEC-FJADRA, and not DEC-BARNESHUT. | `ursus link LAYOUT contains DEC-BARNESHUT`, and consider dropping DEC-FJADRA from `contains`. | nit |

Not checked: the cargo test filters in affected nodes (LAYOUT-01..05, DEC-LOCALDRAG) and the Playwright filters (`perf: 2500`, `perf:`, `drag pulls neighbours`) were not list-checked, and no tests were run. The affected nodes contain no `fjadra`/`d3`/simulation-specific text that goes stale, by grep.

Notes: `DEC-FJADRA` now has a manual superseded verification, matching DEC-FJADRA-COLLIDE. That is acceptable. `just spec-check` runs `check` and `lint` only, not verifications, so the failing DEC-BARNESHUT verification would not be caught by CI.
