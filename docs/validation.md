# Validation and error codes

Validation has two levels, both run by a full check:

1. **Schema validation** of `graph.json`, every node file, and (if present) `graph.index.json` and `manifest.lock.json`, against ursus' own JSON Schemas (JSON Schema 2020-12; `$id` URLs are identifiers and are never fetched). A violation is reported with code `schema`, the file and the JSON pointer.
2. **Integrity checks** on the graph as a whole. Each finding has a stable `code`, the `node` it is about (empty for the index as a whole) and sometimes a `target`.

Findings are errors, except missing pins (see below). The golden test data pins both levels: integrity cases (including the orphan, `contains` cycle, `implements` and `verified_by` rules) in both modes and 409 schema verdicts.

## Modes and exit status

| | Default | `--strict` |
|---|---|---|
| `pin_missing` | warning | error |
| all other findings | error | error |

`ursus check` exits `0` when there are no errors, `1` when there are findings, `2` when the input cannot be read. The ursus CLI follows this; see the [CLI reference](cli.md).

## Integrity codes

| Code | Raised when | Node | Target |
|---|---|---|---|
| `invalid_ref` | a `graph.json` entry is not an object or has no valid id | none | |
| `duplicate_id` | an id appears twice in `graph.json` | the id | |
| `missing_path` | an entry has no valid `path` | the id | |
| `root_missing` | `root` names a node that is not listed | the root id | |
| `missing_file` | the node file does not exist, or its index `path` is absolute or contains `..` (never read) | the id | |
| `parse_error` | the file is not valid JSON | the id | |
| `not_object` | the file holds JSON that is not an object (a JSON array counts as `not_object` here) | the id | |
| `id_mismatch` | the id in `graph.json` differs from the `id` inside the file | the index id | the file's id |
| `expected_type_mismatch` | `expectedType` in the index differs from the node's `type` | the id | |
| `sha256_mismatch` | `sha256` in the index differs from the sha256 of the file's bytes (hex compared case-insensitively) | the id | |
| `links_not_object` | `links` is not an object | the node | |
| `links_not_array` | `links.<edge>` is not an array | the node | |
| `invalid_target` | an entry in a link list is not a non-empty string | the node | |
| `self_link` | a node links to itself | the node | itself |
| `missing_target` | a link points at an id that is not in the graph | the node | the missing id |
| `layer_depends_feature` | a `layer` `depends_on` a `feature` | the layer | the feature |
| `foundation_depends_invalid` | a `foundation` `depends_on` anything but a `decision`, `policy` or `foundation` | the foundation | the target |
| `depends_on_cycle` | the `depends_on` graph has a cycle (first one found, `A -> B -> A`) | first id in the cycle | |
| `contains_cycle` | `contains` graph has a cycle (first one found, `A -> B -> A`) | first id in cycle | |
| `implements_invalid` | `implements` link whose source/target type pair is not allowed, see [edge types](edge-types.md#checks-on-implements-and-verified_by) | source | target |
| `verified_by_invalid` | `verified_by` link whose source/target type pair is not allowed | source | target |
| `orphan` | node has no edges in or out (see [Orphans](#orphans)) | node | |
| `ambiguous_propagation` | a node inherits several active decisions of one category through layers | the node | the category |
| `pin_missing` | a node has `derived_from` X but no pin for X (warning, error with `--strict`) | the node | X |
| `pin_mismatch` | the pinned sha256 differs from the current hash of X | the node | X |
| `schema` | a document violates its schema | the node id, empty for index files | |

!!! info "Message texts"
    The code is the stable part. Message wording is the implementation's; the golden data records the upstream wording alongside the code.

### Orphans

An `orphan` is a node with no edge in either direction. Only links to an existing node other than the node itself count; a node whose only links are dangling or malformed gets that finding instead, not an orphan on top. It is an error in default and `--strict` mode alike. The one exception is a graph with exactly one node.

### How hashes are computed

- `sha256_mismatch`: sha256 of the **raw bytes** of the node file. Reformatting a file changes its hash.
- `pin_mismatch`: the current hash of the source X is its `artifact.sha256` if X has type `artifact`, otherwise the sha256 of its file bytes. If X does not exist, the missing target is reported by `missing_target` and no pin comparison is made.
- A pin with an empty sha256 counts as missing.

## Typical schema failures

Examples of what the node schema rejects:

- unknown field anywhere (`additionalProperties: false`), including `severity` on a behavior or `category` on a non-decision;
- `behavior` without `expectation` or `verification`, or `verification` as an array (it must be a string);
- contract-shaped node with `verification` as a string, or an empty array;
- `decision` without `category` or with `metadata.rationale` shorter than 10 characters;
- `policy` without `severity`; `artifact` without the `artifact` object;
- `feature` or `layer` with an id longer than 20 characters, or with `constraints` or `verification`;
- an id that is not upper case letters, digits and hyphens starting with a letter.

## A failing run

A behavior given a `severity`, a link to a missing node and a link to itself:

```text
ERROR [missing_target] TODO-01.links.contains -> NOPE: no such node
ERROR [self_link] TODO-01.links.depends_on points at itself
ERROR [depends_on_cycle] depends_on cycle: TODO-01 -> TODO-01
ERROR [schema] nodes/behaviors/TODO-01.json: /severity: False schema does not allow "hard"
FAIL: ...
```

The output format above is that of `ursus check`; one fix can clear several findings (a self link is also a cycle).

## The other documents

- `graph.index.json`: `{specgraphVersion, generatedFrom: {graphPath, graphSha256?}, edges: [{from, type, to}]}`. Derived and optional; the node files stay the truth.
- `manifest.lock.json`: requires `specgraphVersion`, `graph: {path, sha256}` and `manifestedAt` (UTC timestamp `YYYY-MM-DDThh:mm:ss[.fff]Z`, checked by pattern only); optional `equivalenceContractId`, `toolchain`, `artifacts[]`, `checks[]` (`status` is `pass`, `fail` or `skipped`).
