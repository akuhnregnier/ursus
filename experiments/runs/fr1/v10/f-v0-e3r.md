# Spec-graph review: HEAD ae4a415 (DEC-BARNESHUT replaces fjadra)

**Verdict: findings** (1 blocking, 1 nit)

Mechanical checks: `ursus check -g specgraph --strict` → ok, 0 errors/warnings. `ursus lint` → 0 findings, 1 component. `ursus stats` → 190 nodes, 416 edges, 0 dangling. Diff reviewed: DEC-BARNESHUT (new), DEC-FJADRA, DEC-GRIDSEP, LAYOUT, L-CORE, graph.json. Supersedes, depends_on and contains links are consistent; no stale `fjadra` references in behaviours or other decisions.

| Node | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DEC-BARNESHUT | decision, **blocking** | Verification is a bare negated grep: `! grep -q fjadra crates/sgui-core/Cargo.toml`. It passes if the dependency is dropped and nothing replaces it, so it does not check the stated behaviour (in-house Barnes-Hut link/charge/center). It also currently fails at HEAD (`Cargo.toml:7` still has `fjadra = "0.2"`), as the commit message says it will until the code lands. | Replace with a runnable check that exercises the simulation, e.g. `! grep -q fjadra crates/sgui-core/Cargo.toml && cargo test -p sgui-core --test core -- barnes_hut`, plus a determinism test. Confirm the filter selects at least one test once it exists. |
| DOM-PARAMS | domain, nit (pre-existing, outside this diff) | Statement still lists `collide true`, while DEC-GRIDSEP says fjadra Collide is not used. | Check whether `collide` still means something in Params; if not, drop it. Not required for this change. |

Notes (not findings):
- DEC-FJADRA's verification moved to `manual`, matching DEC-FJADRA-COLLIDE. Acceptable for a superseded node.
- DEC-GRIDSEP's statement repeats "(fjadra Collide is not used)" twice. Pre-existing and untouched by this diff.
- `just spec-check` will not catch the failing DEC-BARNESHUT verification, because `ursus check` does not run verifications. HEAD is therefore knowingly red on that node until the code commit lands.
