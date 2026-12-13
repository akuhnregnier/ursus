# ursus

Tooling for spec graphs: a directory of JSON nodes (`graph.json` index + `nodes/**.json`) linked by typed edges
(`contains`, `depends_on`, `constrains`, `implements`, `derived_from`, `verified_by`, `supersedes`). `ursus`
validates a graph, shows what an agent needs to implement a node, and edits nodes and links consistently.

```sh
cargo install --path crates/ursus-cli      # or: cargo run -p ursus-cli -- <args>
ursus check --strict -g path/to/graph      # schemas + integrity; exit 0 ok, 1 findings, 2 unreadable
ursus context NAV-03 -g path/to/graph      # effective constraints, ancestors, transitive dependencies
ursus new behavior B-01 --title "..." --expectation "..." --verification "just test" --parent F-01
ursus link B-01 depends_on DEC-01
ursus lint                                 # orphans, redundant depends_on, near-duplicates, stale pins
```

Subcommands: `check show search context new link unlink fmt pin stats lint`. `-g/--graph` defaults to `.`
(a dir holding `graph.json`, or a repo root holding `specgraph/`).

Crates: `ursus-core` (library, no I/O beyond reading/writing a graph dir), `ursus-cli` (binary `ursus`).
Develop with `just test`, `just lint`. Docs live in `docs/` (MkDocs).
