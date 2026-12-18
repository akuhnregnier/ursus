# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global, default `.`): A directory holding `graph.json`, or a repo root holding `specgraph/`.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `ambiguous_propagation`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g specgraph
    ok: 0 error(s), 0 warning(s)
    ```

### `show`

```text
ursus show ID [--json] [-g PATH]
```

Prints the node as JSON (with `$schema` stripped), then `links out` and `linked from`, each as an edge, id and title. Dangling targets are listed. Unknown ids exit `2`.

- `--json`: Prints `{node, links_out, links_in}` instead.

### `search`

```text
ursus search TERM... [-g PATH]
```

Case-insensitive substring search over id, title, description, expectation, statement, verification and metadata (rationale, notes, owner, tags, rejected alternatives). Prints one `ID<TAB>title` line per match.

### `context`

```text
ursus context ID [--json] [-g PATH]
```

Everything an agent needs to implement a node:

- the node body;
- the effective constraints, from its own `constraints[]` strings and from constraining nodes, each with its origin (`own`, `direct`, `inherited`, `layer`, or `direct+layer`), its source `path`, its `via` layers, and its constraint text;
- the contains-ancestors;
- the transitive `depends_on` dependencies, with hop count and text;
- decisions propagated through layers.

With `--json` it returns `constraints`, `ancestors`, `dependencies` and `layer_decisions`.

### `affected`

```text
ursus affected ID [--json] [-g PATH]
```

What to revisit after a change to node `ID`; the reverse of `context`. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group:

- `constrained`: nodes on which `ID` is an effective constraint (through `constrains`, inherited down `contains`, or a layer), with the constraint distance;
- `decided`: nodes that receive `ID` as a decision propagated through layers;
- `dependents`: transitive `depends_on` dependents (not `contains` children), with the dependency depth.

`hops` is a constraint or layer distance for `constrained` and `decided`, and a dependency depth for `dependents`. A decision that also constrains shows up in both `decided` and `constrained`.

With `--json` it returns `constrained`, `decided` and `dependents`. Run the changed node's `verification` once for the whole codebase, then review only the violations it finds and the nodes listed here whose own `verification` touches the same area.

### `review`

```text
ursus review RANGE [--code PATH]... [-g PATH]
```

Everything a reviewer of a code+spec change needs about the spec side, for a git range `A..B` (a single commit `C` means `C^..C`). The graph is read from the working tree, so run it with the range end checked out. Plain text, five sections:

- `changed nodes`: nodes added / modified / removed in the graph directory between `A` and `B`; for modified ones the changed top-level fields, and `old -> new` (truncated) for `expectation`, `statement`, `constraints`, `verification`.
- `trailer nodes`: ids named in `Spec:` trailers of the commits in the range (same parsing as `sync`); `UNKNOWN` marks ids that are not nodes.
- `affected`: the deduplicated `affected` set of every changed or trailer node, with why (`constrained|decided|dependents by SUBJECT,...`), marked `reviewed: changed` when the node itself changed in the range, else `unchanged: review it`.
- `verification hits`: nodes anywhere in the graph whose `verification` text mentions a changed file path or a changed `fn NAME` / `test("...")` name in files under `--code` or in test dirs (`tests`, `test`, `e2e`). Heuristic: links a test edited under `Spec: none` back to the nodes it verifies.
- `code files`: changed files under `--code` paths.

Always exits `0` (it reports, it does not judge); `2` on usage or git errors.

### `sync`

```text
ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
```

Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also touch the graph directory, or carry a trailer in its message:

- `Spec: none (<reason>)`: the change alters no behaviour. The reason is required.
- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph.

With `--staged MSGFILE` it checks the staged change against that message file instead (lines starting with `#` ignored), so it can run as a `commit-msg` hook. Exit `0` ok, `1` with each offending commit and the reason on stderr, `2` on usage or git errors. Which paths are code is the project's call; ursus only checks that touching them is accompanied by the graph.

### `new`

```text
ursus new TYPE ID --title T [--description D] [--expectation E] [--statement S]
          [--category C] [--severity hard|soft] [--verification V]...
          [--rationale R] [--parent P] [-g PATH]
```

Creates `nodes/<plural of TYPE>/ID.json` and adds its index entry. With `--parent P` it also adds `P contains ID`.

The node is validated against the node schema before anything is written. An invalid node writes nothing, exits `2`, and lists the violations.

| type | required fields |
|---|---|
| `feature`, `layer` | `description` |
| `behavior` | `expectation` and `verification` |
| `decision` | `statement`, `category`, `verification`, `rationale` |
| `policy` | `statement`, `severity`, `verification` |
| other contract types | `statement` and `verification` |

Several `--verification` values are joined with `; ` for a behavior. The id matches `^[A-Z][A-Z0-9-]*`. Features and layers are limited to 20 characters.

!!! note
    The index entry gets a `sha256` only when the index already uses one.

### `link` and `unlink`

```text
ursus link FROM EDGE TO [-g PATH]
ursus unlink FROM EDGE TO [-g PATH]
```

Edits `FROM`'s `links.EDGE`. `EDGE` is one of `contains`, `depends_on`, `constrains`, `implements`, `derived_from`, `verified_by`, `supersedes`.

- Both nodes must exist, and self links are refused.
- Both commands are idempotent. Linking twice prints `already linked`; unlinking a missing link prints `no such link`.
- `unlink` removes empty link lists and an empty `links` object.
- The index `sha256` follows the change.

### `fmt`

```text
ursus fmt [--check] [-g PATH]
```

Rewrites every node file and `graph.json` as 2-space JSON with a trailing newline, keeping key order, and refreshes the index `sha256` values.

- `--check`: Dry run (writes nothing) that lists `would change PATH` for each file that differs. Exits `1` if any file would change.

!!! warning
    `fmt` does not refresh pins. Run [`pin`](#pin) after formatting when derived sources changed.

### `pin`

```text
ursus pin [ID] [-g PATH]
```

For nodes with `derived_from` links (all of them, or just `ID`), sets `pins[]` to the current source hash. The source hash is the file's sha256, or for `artifact` nodes the `artifact.sha256`. It repeats until stable and prints `NODE: pin SRC old -> new` for each change.

### `stats`

```text
ursus stats [--json] [-g PATH]
```

Prints node, edge and dangling-link counts, then counts per node type and per edge type.

```text
$ ursus stats -g specgraph
nodes 184  edges 402  dangling 0
node types:
  behavior	106
  ...
```

- `--json`: Prints the same counts as one JSON object.

### `lint`

```text
ursus lint [--strict] [-g PATH]
```

Advisory minimalism and vetting heuristics. Each finding is printed as `[code] node: message`.

| code | meaning |
|---|---|
| `redundant_edge` | a `depends_on` is implied by a longer `depends_on` path |
| `near_duplicate` | two nodes of the same type have a Jaccard similarity of at least 0.8 on title and text tokens |
| `stale_pin` | a pin is missing or differs from its source (`pin_missing` or `pin_mismatch`) |

- `--strict`: Exits `1` when there are findings. Without it, `lint` always exits `0`. The components report below never affects the exit status.

Orphans are not a lint finding: [`check`](#check) reports them as errors.

After the findings, `lint` prints the weakly connected components (edge direction ignored; dangling links connect nothing):

```text
components: 3 (largest 180 node(s))
island (2 node(s)): ZED ZED-01
island (1 node(s)): LONE
```

`components: N (largest M node(s))` gives the count and the size of the largest component. Every other component is listed as an `island`, biggest first, with its node ids in graph order. Informational only: a graph with several components is not an error, but islands are worth a look.

## Decisions

!!! info "Schema ids"
    ursus uses its own ids, `https://ursus.invalid/schemas/{graph,node,graph-index,manifest-lock}.schema.json`, which are never fetched. `$schema` is optional; when present it must be exactly the id of the document's kind, any other value is a schema error.

!!! info "Golden data"
    The golden data was recorded against upstream specgraph, with paths made relative. The suite covers check cases (70 after the U5 rules),  in both modes, 20 query graphs, and 410 schema verdicts.

!!! info "Constraint semantics"
    Constraint and propagation rules use the fixed specgraph defaults: `contains`, `constrains`, `depends_on`, `supersedes`, layer type `layer`, grouping types `feature` and `layer`, and decision type `decision`. There is no mapping layer.

Not in this release: `--json` for `check` and `lint`, a configurable mapping, and MCP support.
