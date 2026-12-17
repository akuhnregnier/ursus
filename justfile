# ursus: spec-graph tooling. `just --list`.

# Validate a spec graph (schemas + integrity): `just check` (ursus' own specgraph/), `just check ../other-graph`.
check path="specgraph":
    cargo run -q -p ursus-cli -- check --strict -g {{path}}

# Run the CLI: `just ursus show NAV-03 -g ../other-graph`.
ursus *args:
    cargo run -q -p ursus-cli -- {{args}}

# Every commit in RANGE (default: the last one) that touches crates/*/src must also touch specgraph/ or carry `Spec: none (<reason>)` / `Spec: ID...` (dogfooding `ursus sync`).
sync range="HEAD^..HEAD":
    cargo run -q -p ursus-cli -- sync {{range}} --code crates/ursus-core/src --code crates/ursus-cli/src -g specgraph

# Nodes to revisit after changing node ID (`ursus affected`).
affected id:
    cargo run -q -p ursus-cli -- affected {{id}} -g specgraph

test:
    cargo test --workspace

lint:
    cargo fmt --all --check
    cargo clippy --workspace --all-targets -- -D warnings

fmt:
    cargo fmt --all
