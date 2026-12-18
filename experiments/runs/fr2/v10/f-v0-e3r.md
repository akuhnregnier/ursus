# Spec-graph review: HEAD 145559f (DEC-BARNESHUT)

**Verdict: findings** (1 blocking, 2 nits)

Tool results: `ursus check --strict` ok (0 errors, 0 warnings); `ursus lint --strict` 0 findings, 1 component, 0 dangling links. `ursus search fjadra` leaves only DEC-FJADRA, DEC-FJADRA-COLLIDE and the new DEC-BARNESHUT. No behavior node mentions fjadra. Structure, supersedes and depends_on rewiring are consistent.

| Node | Kind | Severity | Evidence | Proposed fix |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | blocking | Verification is `! grep -q fjadra crates/sgui-core/Cargo.toml`. This is a bare grep that only proves a string is absent. It passes if fjadra is replaced by any other crate, and it does not check the in-house Barnes-Hut simulation, its determinism, or the link/charge/center forces in the statement. Weak per minimalism.md §2. | Replace it with a named test asserting the outcome, e.g. `cargo test -p sgui-core --test core -- <name>` for a determinism test of the Barnes-Hut layout (add it in `crates/sgui-core/tests/core.rs`). Keep the Cargo.toml grep only as an extra check if wanted. |
| DEC-BARNESHUT | decision | informational | Its verification currently fails: `crates/sgui-core/Cargo.toml:7` still has `fjadra = "0.2"`. The commit says this is intended until the code commit. `check` does not run decision verifications, so CI stays green. | None if the code commit follows. Otherwise, confirm that the code change lands before this is pushed. |
| DEC-GRIDSEP | decision | nit | Statement says "fjadra Collide is not used" twice. Pre-existing and not touched by this commit (state once). | Drop the duplicate parenthetical. |
| L-CORE | layer | nit | Description says "Barnes-Hut force: link/charge/center, DEC-BARNESHUT", which restates the decision's force list in prose. Informational text, so a reasonable author could leave it. | Optional: keep only "Barnes-Hut force (DEC-BARNESHUT)". |

DEC-FJADRA (manual "Superseded" verification) and DEC-FJADRA-COLLIDE are acceptable: the `supersedes` link resolves the conflict and the manual step is an escape hatch, not a weak check.
