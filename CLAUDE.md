# ursus: spec-graph tooling (Rust)

Validate, inspect and edit spec graphs (`graph.json` + `nodes/`); extracted from sgui's spec-graph logic. Plan: `~/wiki/ursus-plan.md`; CLI reference: `~/wiki/ursus-cli-reference.md`; docs in `docs/` (MkDocs, separate owner).

## Hard rules
- No MCP, no UI code, no sgui-specific code. sgui is NOT modified from here (it switches to `ursus-core` later, slice U4).
- Core stays pure and lean: reuse crates (`serde_json` with `preserve_order`, `jsonschema`, `sha2`); add dependencies only when needed.
- Co-located unit tests are fine; integration tests and golden DATA live under `crates/*/tests/`.
- Golden data (`crates/ursus-core/tests/golden/`, README there) is never regenerated: to change behaviour edit the data deliberately and say why in that README. Golden tests run in plain `cargo test` (no node, no network).
- Schema ids: ours are `https://ursus.invalid/schemas/*.schema.json` (never fetched); the legacy `https://sgui.invalid/...` in `$schema` is accepted (`$schema` is any string), so legacy sgui graphs load. Golden changes vs sgui: 70 check cases (U5 added 12, see the golden README), 20 query graphs (examples 08-10 dropped for size), all 409 schema verdicts.
- Writes go through `ursus_core::edit::Dir` only: node file + index entry (`expectedType`, `sha256` if the index uses it) change together; files are 2-space JSON + trailing newline (`ursus fmt --check` is clean on sgui's graph).

## Map
- `crates/ursus-core`: `model` (`Graph::from_dir`/`from_bundle`), `specdir` (dir -> bundle), `schema` (4 embedded schemas in `schemas/`), `check` (integrity, error codes in the golden README), `validate` (schemas + check), `constraints` (effective constraints, layer propagation), `query` (reach, search), `edit` (new/link/unlink/fmt/pin), `lint`.
- `crates/ursus-cli`: `ursus` binary (clap); tests in `tests/cli.rs`.

## Commands
`just test` | `just lint` (fmt check + clippy `-D warnings`) | `just fmt` | `just check [PATH]` (strict) | `just ursus <args>`.
Smoke: `cargo run -q -p ursus-cli -- check --strict -g ../sgui` must print `ok: 0 error(s), 0 warning(s)` (same as sgui's `just check`).
