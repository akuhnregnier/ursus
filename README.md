# ursus

**ursus is turning from a graph into plain markdown.** The new form is in [template/](template): the spec of a product as markdown files beside its code, with a page of instructions, a check for CI and three prompts. It keeps four levels apart: goals, rules, constraints and decisions. The graph below stays until the new form has proven itself.

To try it in a project, copy `template/skills/` to where your agent looks for skills (for Claude Code `.claude/skills/`) and ask it to use `ursus-adopt`, naming the path of `template/`. It copies the rest and writes the first spec. Then start a new session and ask it to check that spec with `ursus-adopt`. By hand: copy `template/docs/` and `template/ci/`, set up the job that [github-workflow.yml](template/ci/github-workflow.yml) shows, and point to `docs/spec/README.md` in the project's instructions for agents. What the check does stands in [check.md](docs/spec/product/check.md), its settings at the top of [check-spec.sh](template/ci/check-spec.sh).

## The graph

Tooling for spec graphs: a directory of JSON nodes (`graph.json` index + `nodes/**.json`) linked by typed edges
(`contains`, `depends_on`, `constrains`, `implements`, `derived_from`, `verified_by`, `supersedes`). `ursus`
validates a graph, shows what an agent needs to implement a node, and edits nodes and links consistently.

```sh
cargo install --path crates/ursus-cli      # or: cargo run -p ursus-cli -- <args>
ursus check --strict -g path/to/graph      # schemas + integrity; exit 0 ok, 1 findings, 2 unreadable
ursus context NAV-03 -g path/to/graph      # effective constraints, ancestors, transitive dependencies
ursus new behavior B-01 --title "..." --expectation "..." --verification "just test" --parent F-01
ursus link B-01 depends_on DEC-01
ursus lint                                 # redundant depends_on, near-duplicates, stale pins, components
```

Subcommands: `check show search context affected sync new link unlink fmt pin stats lint`. `-g/--graph` defaults to `.`
(a dir holding `graph.json`, or a repo root holding `specgraph/`).

Crates: `ursus-core` (library, no I/O beyond reading/writing a graph dir), `ursus-cli` (binary `ursus`).
Develop with `just test`, `just lint`. Docs live in `docs/` (MkDocs).

## Claude skills

`skills/` holds five skills (`ursus-author`, `ursus-implement`, `ursus-audit`, `ursus-review`, `ursus-coherence`) that drive the `ursus` CLI; see `docs/skills.md`. Install `ursus` first, then symlink (updates follow the repo) or copy them into your skills dir:

```sh
mkdir -p ~/.claude/skills
for s in skills/*/; do ln -sfn "$PWD/$s" ~/.claude/skills/$(basename "$s"); done   # or: cp -r skills/* ~/.claude/skills/
```

For a project, use `<project>/.claude/skills/` instead; for a plugin, place the folders under the plugin's `skills/`.
