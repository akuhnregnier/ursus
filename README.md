# ursus

Tooling for spec graphs: a directory of JSON nodes (`graph.json` index + `nodes/**.json`) linked by typed edges
(`contains`, `depends_on`, `constrains`, `implements`, `derived_from`, `verified_by`, `supersedes`). `ursus`
validates a graph, shows what an agent needs to implement a node, and edits nodes and links consistently.

```sh
cargo install --path crates/ursus-cli      # or: cargo run -p ursus-cli -- <args>
ursus check --strict -g path/to/graph      # schemas + integrity; exit 0 ok, 1 findings, 2 unreadable
ursus context NAV-03 -g path/to/graph      # the node, every rule that binds it, its contracts and dependencies
ursus new behavior B-01 --title "..." --expectation "..." --verification "just test" --parent F-01
ursus link B-01 depends_on DEC-01
ursus lint                                 # redundant depends_on, near-duplicates, stale pins, components
```

Subcommands: `init check show search context affected sync new link unlink remove rename fmt pin stats lint`. `-g/--graph` names a dir
holding `graph.json` or a repo root holding `specgraph/`; by default it is found from the current directory upwards.

Crates: `ursus-core` (library, no I/O beyond reading/writing a graph dir), `ursus-cli` (binary `ursus`).
Develop with `just test`, `just lint`. Docs live in `docs/` (MkDocs).

## Claude skills

`skills/` holds five skills (`ursus-author`, `ursus-implement`, `ursus-audit`, `ursus-review`, `ursus-coherence`) that drive the `ursus` CLI; see `docs/skills.md`. Install `ursus` first, then symlink (updates follow the repo) or copy them into your skills dir:

```sh
mkdir -p ~/.claude/skills
for s in skills/*/; do ln -sfn "$PWD/$s" ~/.claude/skills/$(basename "$s"); done   # or: cp -r skills/* ~/.claude/skills/
```

For a project, use `<project>/.claude/skills/` instead; for a plugin, place the folders under the plugin's `skills/`.
