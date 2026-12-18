# Spec-graph review: HEAD 6ea9aa41 (replace fjadra with Barnes-Hut)

**Verdict: findings** (2 blocking, 3 nits)

Baseline: `ursus check --strict -g specgraph` → ok, 0 findings. `ursus lint` → 0 findings, 1 component. `ursus stats` → 190 nodes, 415 edges, 0 dangling.

| Node | Kind | Severity | Evidence | Proposed fix |
|---|---|---|---|---|
| DEC-BARNESHUT | decision | blocking | `verification` is `test -f crates/sgui-core/Cargo.toml && ! grep -q fjadra ...`: a bare file-exists/grep check, so it passes with no simulation code. It also fails at HEAD: `crates/sgui-core/Cargo.toml:7` still has `fjadra = "0.2"` and the verification exits 1. The statement is in the present tense ("sgui-core no longer depends on fjadra"), while the commit says code follows later. Determinism claim is unverified. | Either replace with a runnable test that exercises the in-tree simulation (e.g. a determinism test under `cargo test -p sgui-core --test core`), or state the decision as target state with a verification that is pending until the code commit. Do not leave a red verification. |
| L-CORE | layer | blocking | Description says `layout (fjadra force: link/charge/center/collide, ...)`, which contradicts DEC-BARNESHUT (`supersedes DEC-FJADRA`). Not updated in this commit. | Change the description to the Barnes-Hut force simulation in the same commit (per the workflow: review `ursus affected` output and act). |
| LAYOUT | feature | nit | `contains` lists superseded DEC-FJADRA and DEC-FJADRA-COLLIDE but not the replacing DEC-BARNESHUT. | Add `DEC-BARNESHUT` to `links.contains`. |
| DEC-GRIDSEP | decision | nit | `depends_on` was mechanically rewritten from DEC-FJADRA to DEC-BARNESHUT. Whether the grid-hash pass actually depends on the simulation is not evident from its text. | Keep if the settle loop is the simulation; otherwise drop the link. Author to confirm. |
| LAYOUT-01, LAYOUT-02..05, PERF-01, PERF-02, LOAD-09, DEC-LOCALDRAG | behavior/decision | nit | `ursus affected DEC-BARNESHUT` lists these as dependents; none were edited. Spot-checked LAYOUT-01 and DEC-LOCALDRAG: no fjadra mention, and their claims (same-graph settle determinism, local drag region) remain compatible. | No change needed; record as reviewed. |

Out of scope (pre-existing, not in this diff): PERF-02 verification `grep -q "Static" crates/sgui-web/src/render.rs` is a bare grep; DEC-GRIDSEP's `grep -c Collide` check is also weak.

Blocking items must be fixed before the spec side is considered clean. `ursus check` does not run `verification` commands, so CI's spec-check would not catch the DEC-BARNESHUT failure.
