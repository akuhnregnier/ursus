Commit: 91fd2fa (branch review, not pushed)

Nodes added: DEC-BARNESHUT (stack decision, under LAYOUT, supersedes DEC-FJADRA).
Nodes edited: DEC-FJADRA (verification -> manual "Superseded", as DEC-FJADRA-COLLIDE); DEC-GRIDSEP (depends_on now DEC-BARNESHUT); LAYOUT (contains DEC-BARNESHUT); L-CORE (layout description names Barnes-Hut, not fjadra).

Why: the owner decided to replace fjadra for deterministic f64 layout across platforms. This is a spec-only change; the code follows later.

Review: ursus affected reviewed for DEC-BARNESHUT, DEC-GRIDSEP, L-CORE; reached nodes (LAYOUT-01..05, LOAD-09, PERF-01/02) still hold at the behaviour level, so none edited. Perf nodes must be re-verified when the code lands.
ursus check --strict: ok, 0 errors, 0 warnings; fmt --check clean.
Caveat: DEC-BARNESHUT verification (! grep -q fjadra crates/sgui-core/Cargo.toml) fails until the code lands.
