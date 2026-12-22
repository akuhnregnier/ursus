# ursus: spec-graph tooling (Rust)

Validate, inspect and edit spec graphs (`graph.json` + `nodes/`); Plan: `~/wiki/ursus-plan.md`; CLI reference: `~/wiki/ursus-cli-reference.md`; docs in `docs/` (MkDocs, separate owner).

## Hard rules
- No MCP, no UI code, no consumer-specific code. Consumers use `ursus-core` by pinned git rev: never edit them from here. ursus owns the behaviour (its golden data is the truth).
- Core stays pure and lean: reuse crates (`serde_json` with `preserve_order`, `jsonschema`, `sha2`); add dependencies only when needed.
- Co-located unit tests are fine; integration tests and golden DATA live under `crates/*/tests/`.
- Golden data (`crates/ursus-core/tests/golden/`, README there) is never regenerated: to change behaviour edit the data deliberately and say why in that README. Golden tests run in plain `cargo test` (no node, no network).
- Schema ids: ours are `https://ursus.invalid/schemas/*.schema.json` (never fetched); A behavior's `verification` is a list of checks (`command`, `asserts`), never a string. `$schema`, when present, must be exactly the ursus id of its document kind, any other id (also the former legacy ones) is a schema error, no backwards compatibility. Golden data: see the golden README (counts live there, not here).
- Writes go through `ursus_core::edit::Dir` only: node file + index entry (`expectedType`, `sha256` if the index uses it) change together; files are 2-space JSON + trailing newline (`ursus fmt --check`).

## Map
- `crates/ursus-core`: `model` (`Graph::from_dir`/`from_spec`/`from_bundle`, `induced` (subgraph by node mask)), `vocab` (node/edge types, dirs, allowed pairs: the one home; a test ties it to the node schema), `specdir` (`SpecDir`: one open of a specgraph dir, the seam for loader, check, validate, lint, edit; `safe_rel` path guard), `schema` (4 embedded schemas in `schemas/`), `check` (integrity, error codes in the golden README), `validate` (schemas + check), `constraints` (effective constraints, layer propagation), `query` (reach, search, and the typed `show`/`context` (a `Brief` for several nodes)/`stats` the CLI prints), `edit` (init/new/link/unlink/remove/rename/fmt/`fmt_plan` dry run/pin), `lint`.
- `crates/ursus-cli`: `ursus` binary (clap); tests in `tests/cli.rs`.

## Commands
`just test` | `just lint` (fmt check + clippy `-D warnings`) | `just fmt` | `just check [PATH]` (strict; default = ursus' own `specgraph/`, which describes ursus itself, kept tiny, edit it with the `ursus` CLI) | `just ursus <args>`.
Smoke: `cargo run -q -p ursus-cli -- check --strict -g specgraph` must print `ok: 0 error(s), 0 warning(s)` (same as `just check`).

The CLI holds no graph logic: add queries to `ursus-core` (`query`) and only format them in `ursus-cli`.
