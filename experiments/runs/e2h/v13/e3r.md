Commit: 518e76a (branch `review`, not pushed)

Nodes added: DEC-BARNESHUT (decision, stack, contained by LAYOUT; supersedes DEC-FJADRA).

Nodes edited:
- DEC-FJADRA: verification reworded to a manual superseded note (its grep for fjadra would contradict the successor once code lands).
- DEC-GRIDSEP: depends_on retargeted from DEC-FJADRA to DEC-BARNESHUT.
- LAYOUT: contains DEC-BARNESHUT.

Why: the project owner decided to replace fjadra with our own f64 Barnes-Hut simulation for cross-platform determinism. The decision is recorded now, code comes later.

`ursus affected DEC-BARNESHUT` reviewed: LAYOUT-01..05, LOAD-09, PERF-01/02, DEC-LOCALDRAG. Their text does not name the engine, so nothing changed; PERF-01 must be re-run with the new kernel.

Open: DEC-BARNESHUT's verification needs crates/sgui-core/tests/forces.rs (barnes_hut_settles_to_golden_f64_bits) and fails until then.

Checks: `ursus check --strict` ok (0/0), `fmt --check` 0, `lint --strict` 0 findings, `sync` ok.
