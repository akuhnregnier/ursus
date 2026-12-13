# ursus: spec-graph tooling. `just --list`.

# Validate a spec graph (schemas + integrity): `just check` (ursus' own specgraph/), `just check ../other-graph`.
check path="specgraph":
    cargo run -q -p ursus-cli -- check --strict -g {{path}}

# Run the CLI: `just ursus show NAV-03 -g ../other-graph`.
ursus *args:
    cargo run -q -p ursus-cli -- {{args}}

test:
    cargo test --workspace

lint:
    cargo fmt --all --check
    cargo clippy --workspace --all-targets -- -D warnings

fmt:
    cargo fmt --all
