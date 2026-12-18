Commit: c546055 (branch `review`, not pushed)

Nodes added: DEC-BARNESHUT (decision, stack; supersedes DEC-FJADRA; verification checks fjadra is gone from sgui-core/Cargo.toml, which fails until the code lands).

Nodes edited:
- DEC-FJADRA: verification changed to a manual "Superseded" note (same pattern as DEC-FJADRA-COLLIDE).
- DEC-GRIDSEP: depends_on moved from DEC-FJADRA to DEC-BARNESHUT.

Why: the owner decided on deterministic f64 layout across platforms, so the fjadra crate is replaced by an in-tree Barnes-Hut simulation. A new decision with `supersedes` keeps history and avoids an ambiguous-decision finding.

`affected` review: DEC-LOCALDRAG, LAYOUT-01..05, LOAD-09, PERF-01/02 needed no change; their expectations are behaviour-level and do not name the library.

Checks: `ursus check --strict`, `lint --strict`, `fmt --check` all pass. Code and cross-platform determinism tests are still to come.
