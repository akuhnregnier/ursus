# Spec-graph review: HEAD e382bd0 (DEC-BARNESHUT replaces DEC-FJADRA)

**Verdict: clean** (no blocking findings; nits below)

Tool checks: `ursus check --strict` ok (0 errors, 0 warnings); `ursus lint` 0 findings, 1 component; `ursus fmt --check` exit 0. `ursus affected DEC-BARNESHUT` matches the commit message's reviewed list (DEC-GRIDSEP, DEC-LOCALDRAG, LAYOUT-01..05, LOAD-09, PERF-01/02). No behavior expectation names fjadra.

| Node | Kind | Evidence | Proposed fix |
|---|---|---|---|
| DEC-BARNESHUT | decision (nit) | Verification fails at HEAD: `grep -rn barnes crates/` finds no `barnes_hut_settle_is_bitwise_deterministic`, so `cargo test ... --exact` yields 0 passed. Commit message says this is intended, but `check` does not run verifications, so nothing flags it. | Land the test in the next commit; no graph change needed. |
| DEC-BARNESHUT | decision (nit) | Statement claims "deterministic f64 across platforms"; the verification tests bitwise determinism of one build. Nothing checks that fjadra is removed from `crates/sgui-core/Cargo.toml`. | Narrow the statement to run-to-run determinism, or add `! grep -q fjadra crates/sgui-core/Cargo.toml` to the verification. |
| DEC-FJADRA | decision, superseded (nit) | Still `contains` LAYOUT (`LAYOUT.json` line 19), and its verification `grep -q fjadra crates/sgui-core/Cargo.toml` is a bare grep that turns false once fjadra is removed. | Keep the node as history, but drop its `contains` from LAYOUT or retire its verification. |
| L-CORE | layer (nit) | Description now restates DEC-BARNESHUT's content ("link/charge/center"), so the rule is written twice and can drift. | Shorten to "own Barnes-Hut simulation (DEC-BARNESHUT)". |
| DEC-BARNESHUT | decision (nit) | Verification is a bare string; DEC-FJADRA and DEC-GRIDSEP use command objects/arrays. Accepted by check. | Optional: match the form used by neighbouring decisions. |
| DEC-GRIDSEP | decision (pre-existing nit) | Statement says "fjadra Collide is not used" twice. Not changed by this commit. | Remove the duplicate sentence. |

Rationale: the blocking criteria are met by none of these. The superseding relation is recorded, no rule is stated in two places that conflict, and no check passes with the behavior broken.
