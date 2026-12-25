# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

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

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. The feature becomes the graph's `root`: the product itself, which [rules for the whole product](constraints.md#rules-for-the-whole-product) constrain. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g specgraph
    ok: 0 error(s), 0 warning(s)
    ```

### `show`

```text
ursus show ID... [--checks | --json] [-g PATH]
```

Prints what each node says (title, text and, below `Constraints:`, its own `constraints`), then `links out` and `linked from`, each as an edge, id and title. Dangling targets are listed. An unknown id exits `2` and prints nothing else.

- `--checks`: Prints instead the checks of each node itself, below its id and title: what to run and what it must prove. For those of the rules that bind it: `ursus context ID --checks`.
- `--json`: Prints `{node, links_out, links_in}` instead, the node with all its fields: also `verification`, `metadata` (rationale) and `pins`. Several ids give a list of these.

### `search`

```text
ursus search TERM... [-g PATH]
```

Nodes that contain every `TERM`, as a case-insensitive substring of id, title, description, expectation, statement, constraints, verification or metadata (rationale, notes, owner, tags, rejected alternatives). Quote a phrase. Prints one `ID<TAB>title` line per match, with `(superseded by ID)` behind a replaced node. When no node contains them all, it says so on stderr and lists those that contain some, the ones with the most terms first, each with `(only TERM, ...)` behind it. The exit code is `0` in any case.

### `context`

```text
ursus context (ID... | --since REV) [--subtree] [--basis] [--rule-titles | --json] [-g PATH]
ursus context (ID... | --since REV) --titles [--subtree] [--json] [-g PATH]
ursus context (ID... | --since REV) --checks [--subtree] [--json] [-g PATH]
ursus context [ID...] --outline [--json] [-g PATH]
```

Everything an agent needs to implement or judge one or more nodes, each node's text exactly once:

- **the requested nodes**: title, text and `constraints`, and the ids they implement, build on and contain. With several nodes also `Rules`, where `the shared ones` stands for those that bind all of them;
- **Binding**: every rule that binds them (constraining nodes, direct, inherited or through a layer, and decisions that arrive through a layer), the contracts and domains they implement, transitively, and the rules on those: a node cannot fulfil a contract and break a rule on it;
- **Built on**: their direct `depends_on` targets with the contracts these fulfil, and what the implemented contracts themselves depend on, such as a data model;
- the **groups** around the nodes with their description, and what else is in them: other work;
- **Named or linked above but not included**: ids and titles of everything one step further (nodes that the text names, dependencies of dependencies or of rules, `verified_by` and `derived_from` targets). `ursus show ID` prints one.

Left out are fields that say nothing about what to build: `verification`, `metadata`, `pins` and the links as such. `ursus show ID --json` has them.

`--checks` prints what to run once the work is done, each check once: first the `verification` of the requested nodes with what it must prove (`asserts`), then that of every rule and contract that binds them. The nodes stand behind `#`, so a line can be run as it is. A check with a `cwd` is printed as `(cd DIR && COMMAND)`, one that is done by hand (`observation`, `manual`) as `# By hand: WHAT TO LOOK AT  (NODES)`, and any other that is more than a command as JSON. In both parts commands that begin alike stand together, and if three or more do, a last line says so: where the tool takes several files or filters, one call can run what they select. ursus doesn't merge them itself, because it knows nothing about the tool. For the checks of the nodes alone: `ursus show ID... --checks`.

`--rule-titles` names the rules by id and title only. It is for a second look, by someone who has just read their text, for example in the outline. Contracts stay in full. `--checks` prints the same with and without it.

`--since REV` takes the nodes that are new or say something else than at git revision `REV`, uncommitted edits included: what `affected --since REV` lists as `Changed`. 
`--titles` repeats no text. It lists the nodes with their links, the rules that bind them, each with the nodes it binds or misses, and the rules of the graph that bind none of them. Rules seldom bind each other, so that one misses another is not said. `ursus context --since HEAD --titles` is the look at nodes just written, before any code: a rule that should bind a new node but has no link to it or its group shows only here. A policy that binds nothing is marked, and so is a rule that is linked to several features one by one, and to at least half of all: if it holds for the [whole product](constraints.md#rules-for-the-whole-product), one link to the root does it, also for features added later.

`--subtree` takes each ID with everything it contains, for example a whole feature.

`--basis` also prints everything the nodes transitively depend on in full, with its own rules and contracts, under the heading `Basis`. The graph does not record what the code already has, so use it when some of that may be missing, for example when only some features of a new product are built.

`--outline` is for finding your way in a feature or a whole product. It prints each ID with everything it contains as an indented list of ids, types and titles, and below it every rule that binds something there, with its text and what it binds. Without an ID it starts at the graph's `root`, or, if there is none, at every node that is in no group. Read the nodes you work on with a plain `context` afterwards.

A node that another one replaces carries `(superseded by ID)`. A replaced rule appears only where its successor does not reach (see [constraints](constraints.md#superseded-guidance-is-dropped)); the successor is then printed too.

With `--json` it returns `nodes` (each with its text, `basis`, `rules`, `implements`, `depends_on`, `within`, `contains`), `shared`, `binding`, `relied`, `groups` and `named`. Each entry of `rules` has an `origin` (`direct`, `inherited`, `layer`, `direct+layer`, `layer-decision`, or `contract` for a rule on something the node implements) and the `path` it took. With `--outline` it returns `nodes` (with `depth`) and `rules` (with `binds`), with `--titles` `nodes`, `rules` (with `binds` and `misses`) and `elsewhere`, with `--checks` a list of `run`, `by_hand` (nothing to run: `run` says what to look at), `own` (whether a requested node has it), `nodes` and `asserts`.

### `affected`

```text
ursus affected ID... [--json] [-g PATH]
ursus affected --since REV [--json] [-g PATH]
```

What to revisit after a change to the nodes `ID...`; the reverse of `context`, except that a rule on a contract lists the contract and not each of its implementers. Prints one `GROUP<TAB>ID<TAB>hops<TAB>title` line per node, nearest first within each group, or `nothing reached`:

- `constrained`: nodes on which `ID` is an effective constraint (through `constrains`, inherited down `contains`, or a layer), with the constraint distance;
- `decided`: nodes that receive `ID` as a decision propagated through layers;
- `implementers`: transitive `implements` sources, what realises a contract or domain;
- `dependents`: transitive `depends_on` dependents (not `contains` children), with the dependency depth.

`hops` is a constraint or layer distance for `constrained` and `decided`, and a number of links for `implementers` and `dependents`. A decision that also constrains shows up in both `decided` and `constrained`.

`derived_from` and `verified_by` are not followed: `check` reports stale pins. With `--json` it returns one list per group. Run the changed node's `verification` once for the whole codebase, then review only the violations it finds and the nodes listed here whose own `verification` touches the same area.

**`--since REV`** finds the changed nodes itself. It compares the graph directory as it is now (uncommitted edits included) with the one at git revision `REV`, and lists only what the edits reach and nobody edited:

- `Changed`: new nodes, and nodes whose text, `constraints`, `severity` or `category` differ. `Changed, but not in what they say`: only verification, title, metadata or links differ. `Removed`: judged by what they reached before.
- nodes *built on* a change (they implement or depend on it), each with the changed nodes it hangs on: read each one;
- *changed or removed rules*, each with the unedited nodes it binds or bound: run the rule's verification and read the nodes it concerns;
- *rules that say the same* but bind other nodes than before, because a link was added or removed somewhere: only the nodes that it `now binds` or `no longer binds`. Read these against the rule.

The last line names the command that shows which rules bind the changed nodes: [`context --since REV --titles`](#context).

Up to ten nodes are named per rule, more are counted. For a new or changed rule that binds more, the other rules on the same nodes are listed by title: rather than with one of the nodes, such a rule is in conflict with another rule. `--json` names all: `changed`, `minor`, `removed`, `built_on` (`id`, `title`, `nodes`) and `rules` (`id`, `title`, `changed`, `binds`, `released`, `meets`).

Before a commit that is `ursus affected --since HEAD`; for a branch, `--since` its base.

### `sync`

```text
ursus sync [RANGE] --code PATH... [--staged MSGFILE] [-g PATH]
ursus sync main..HEAD --code src lib      # several paths; the range comes first
```

Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (relative to the root of the repository, a file or directory) must also touch the graph directory, or carry a trailer in its message:

- `Spec: none (<reason>)`: the change alters no behaviour. The reason is required.
- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph as of that commit, so removing or renaming a node later does not break older commits.

With `--staged MSGFILE` it checks the staged change against that message file instead (lines starting with `#` ignored), so it can run as a `commit-msg` hook. Exit `0` ok, `1` with each offending commit and the reason on stderr, `2` on usage or git errors, also for a `--code` path that the repository does not have and never had: a misspelled path would check nothing. Which paths are code is the project's call; ursus only checks that touching them is accompanied by the graph.

### `new`

```text
ursus new TYPE ID --title T --text TEXT|- [--category C] [--severity hard|soft]
          [--verification COMMAND [--assert P]...]...
          [--rationale R] [--constraint RULE]... [--parent P] [--link EDGE:TARGET]... [-g PATH]
```

Creates `ID.json` in the folder that already holds most nodes of this type, or in `nodes/<plural of TYPE>/` when there are none, and adds its index entry. With `--parent P` it also adds `P contains ID`; `--link EDGE:TARGET` adds a link of the new node, `--constraint` a rule for it alone. TARGET may be a node that you create later: a note on stderr names it, `check` fails until it exists, and its type is checked against the link when it is created. When the graph has a `root` feature that does not contain the new feature or behavior, a note says so.

The node is validated against the node schema before anything is written. An invalid node writes nothing, exits `2`, and lists the violations and the flags that the type needs: every type except `feature` and `layer` needs a `--verification`.

| type | required fields |
|---|---|
| `feature`, `layer` | `text` (stored as `description`) |
| `behavior` | `text` (stored as `expectation`), `verification` |
| `decision` | `text` (stored as `statement`), `category`, `verification`, `rationale` |
| `policy` | `text` (stored as `statement`), `severity`, `verification` |
| `artifact` | cannot be made with `new`: it needs an `artifact` field |
| other contract types | `text` (stored as `statement`), `verification` |

`--text` is what the node says; `-` reads it from stdin. `--description`, `--expectation` and `--statement` are other names for it, and any of them fits every type.

Each `--verification` becomes one [check](node-types.md#verification-entries). `--assert` (repeatable) states a property that the `--verification` before it must prove. The id matches `^[A-Z][A-Z0-9-]*`. Features and layers are limited to 20 characters.

!!! note
    The index entry gets a `sha256` only when the index already uses one.

### `edit`

```text
ursus edit ID [--title T] [--text TEXT|-] [--replace OLD NEW]... [--constraint RULE]... [--drop-constraint TEXT]...
           [--verification COMMAND [--assert P]...]... [--drop-verification TEXT]... [--drop-assert TEXT]...
           [--category C] [--severity hard|soft] [--rationale R] [-g PATH]
```

Changes what a node says without opening its file. Prints `edited` or `no change`. The result is validated before anything is written: if one part cannot be done, none is (exit `2`).

- `--replace OLD NEW` is for small changes. `OLD` has to stand exactly once in the node's title, text, constraints, checks, asserts and metadata. It also changes the command of a check, which keeps its asserts, and the description or steps of a check that is done by hand. A passage lies within the text or within one constraint, not across: one `--replace` for each. An `OLD` with `- ` in front, as `show` and `context` print it, also means a constraint or assert that starts with it.
- `--text` sets the `expectation`, `statement` or `description`, whichever the node has. `--text -` reads it from stdin, for text with quotes and backticks. The `constraints` stay as they are, which `show` prints below the text; a note on stderr lists them unless the same call adds or drops some.
- `--drop-constraint`, `--drop-verification` and `--drop-assert` take the whole entry, or a part of it that no other entry contains. When several checks have the assert, the `--verification` before `--drop-assert` names the check: `--verification "pytest tests/test_mail.py" --drop-assert "the mail has no address"`.
- `--verification` adds a check. If the node already has that command, it only gets the `--assert` entries it does not have. `--assert` belongs to the `--verification` before it. Without one before it, it belongs to the node's only check, and the edit is refused if the node has several, those of the same call included.
- The last check can only be replaced: `--drop-verification TEXT --verification COMMAND`.
- Drops come first, then replacements, then what is set or added: a check is replaced by dropping and adding it in one call.
- Links are changed with `link` and `unlink`, the id with `rename`. What `edit` does not cover (adding a check of another kind than a command, `artifact`, rejected alternatives) is edited in the file, followed by [`fmt`](#fmt).

!!! example
    ```bash
    ursus edit MAIL-01 --replace "name and address" "name" --verification "pytest tests/test_mail.py" --assert "the mail has no address"
    ```

### `link` and `unlink`

```text
ursus link FROM EDGE TO [-g PATH]
ursus unlink FROM EDGE TO [-g PATH]
```

Edits `FROM`'s `links.EDGE`. `EDGE` is one of `contains`, `depends_on`, `constrains`, `implements`, `derived_from`, `verified_by`, `supersedes`.

- Both nodes must exist, and self links are refused. So are links between types that `check` rejects ([edge types](edge-types.md)): the message names the allowed pairs. `unlink` takes back any link, also one to a node that does not exist.
- Both commands are idempotent. Linking twice prints `already linked`; unlinking a missing link prints `no such link`.
- `unlink` removes empty link lists and an empty `links` object.
- The index `sha256` follows the change.

### `root`

```text
ursus root ID [-g PATH]
```

Makes the feature `ID` the graph's `root`: the product itself, which [rules for the whole product](constraints.md#rules-for-the-whole-product) constrain. `ursus init` sets it for a new graph; this is for a graph without one, or to change it. A note names each feature or behavior that `ID` does not contain, and another the rules that bind single features: one that holds for the whole product belongs on `ID`. Any other type of node is refused.

### `remove`

```text
ursus remove ID [--unlink] [-g PATH]
```

Deletes the node file, its index entry, its own links and the `contains` links to it.

- While any other link points to the node, it refuses (exit `2`, nothing written) and lists those links: each is a statement of the linking node, which has to be changed first. `--unlink` drops them, and pins on the node, instead.
- It refuses for the graph's `root` (name another one with [`root`](#root) first) and for the last node.
- It prints the links that went, members that are in no group any more, and `text still names ID: NODE FIELD` for every text that mentions the id.

When to remove and when to supersede: [workflow](workflow.md#remove-or-rename-a-node).

### `rename`

```text
ursus rename OLD NEW [-g PATH]
```

Changes the id in the node, the index, every link and pin, and the graph's `root`. The file moves along when it is named after the id. Refuses when `NEW` exists or is not a valid id for the type.

- Text is not rewritten, since an id in it can be part of a command or a test name. Each place is printed as `text still names OLD: NODE FIELD`.
- Pins on the renamed node, and on nodes whose links changed, become stale, because those files changed: run [`pin`](#pin) if they were current before.

### `fmt`

```text
ursus fmt [--check] [-g PATH]
```

Rewrites every node file and `graph.json` as 2-space JSON with a trailing newline, keeping key order, and refreshes the index `sha256` values.

- `--check`: Dry run (writes nothing) that lists `would change PATH` for each file that differs. Exits `1` if any file would change.

!!! warning
    Formatters differ on JSON: Prettier, for one, puts short arrays on one line, `fmt` never does. If the repository formats its JSON files, exclude the graph directory there (for Prettier in `.prettierignore`).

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
| `outside_root` | the graph's `root` is a feature and does not contain this feature or behavior, so [rules for the whole product](constraints.md#rules-for-the-whole-product) miss it. What is inside a reported feature is not reported again |
| `binds_nothing` | a policy has no `constrains` link. Being in a group (`--parent`) only files it there. `context --titles` marks it too |
| `stale_pin` | a pin is missing or differs from its source (`pin_missing` or `pin_mismatch`) |

- `--strict`: Exits `1` when there are findings. Without it, `lint` always exits `0`. The components report below never affects the exit status.

Orphans are not a lint finding: [`check`](#check) reports them as errors.

After the findings, `lint` prints the graph's root, or that it has none, and the weakly connected components (edge direction ignored; dangling links connect nothing):

```text
root: APP
components: 3 (largest 180 node(s))
island (2 node(s)): ZED ZED-01
island (1 node(s)): LONE
```

`components: N (largest M node(s))` gives the count and the size of the largest component. Every other component is listed as an `island`, biggest first, with its node ids in graph order. Both are informational only: a graph without a root or with several components is not an error, but set a [root](#root) when there are rules for the whole product, and islands are worth a look.

## Decisions

!!! info "Schema ids"
    ursus uses its own ids, `https://ursus.invalid/schemas/{graph,node,graph-index,manifest-lock}.schema.json`, which are never fetched. `$schema` is optional; when present it must be exactly the id of the document's kind, any other value is a schema error.

!!! info "Golden data"
    The golden data was recorded against upstream specgraph, with paths made relative. The suite covers check cases (70 after the U5 rules),  in both modes, 20 query graphs, and 410 schema verdicts.

!!! info "Constraint semantics"
    Constraint and propagation rules use the fixed specgraph defaults: `contains`, `constrains`, `depends_on`, `supersedes`, layer type `layer`, grouping types `feature` and `layer`, and decision type `decision`. There is no mapping layer.

Not in this release: `--json` for `check` and `lint`, a configurable mapping, and MCP support.
