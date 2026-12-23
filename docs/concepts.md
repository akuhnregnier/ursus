# Concepts

## The pieces

| Term | Meaning |
|---|---|
| **Spec graph** | A directory with a `graph.json` index and one JSON file per node. |
| **Node** | One atomic specification unit with an `id`, a `type` and a `title`. |
| **Edge** | A typed, directed link from one node to another, stored in the source node under `links`. |
| **Grouping node** | A `feature` or `layer`. Carries a `description`, no normative content. |
| **Contract-shaped node** | A node with a `statement` and a list of `verification` checks (decision, domain, policy, foundation and the extension types). |
| **Behavior** | A node with an `expectation` (one trigger, one behavior, one outcome) and a list of `verification` checks: what to run and what it must prove. |
| **Constraint** | A requirement that applies to a node: either an own `constraints[]` string, or the content of a node that `constrains` it, possibly through ancestors or layers. |
| **Pin** | A `{id, sha256}` record in a node's `pins`, fixing the version of a source it was `derived_from`. |

## File layout

```text
specgraph/
  graph.json              # index, required
  graph.index.json        # optional, derived flat edge list
  manifest.lock.json      # optional lockfile of one manifestation
  nodes/
    features/AUTH.json
    behaviors/AUTH-01.json
    decisions/DEC-AUTH-01.json
    ...
```

- `graph.json` is canonical for where each node lives. Each entry is `{id, path}` with optional `sha256` and `expectedType`. Paths are relative POSIX paths ending in `.json` with no leading slash and no `..`.
- The directory names under `nodes/` are convention. The checker follows the paths in `graph.json`, so subdirectories (for example one per feature) are fine.
- One file per node; the node's own `id` must equal the id in `graph.json` (`id_mismatch` otherwise).
- Optional top-level `graph.json` fields: `root` (must name an existing node, else `root_missing`): the feature that stands for the product, see [rules for the whole product](constraints.md#rules-for-the-whole-product). `nodeSearchPaths` and `defaults` are not used by the checker.

## Identifiers

An id matches `^[A-Z][A-Z0-9-]{0,79}$`: upper case, digits and hyphens, starting with a letter, at most 80 characters. `feature` and `layer` ids are limited to 20 characters (`^[A-Z][A-Z0-9-]{0,19}$`).

Common conventions (not enforced): `AUTH` for a feature, `AUTH-01` for a behavior in it, `DEC-AUTH-01` decision, `DOM-USER-01` domain, `POL-PERF-01` policy, `FND-...` foundation.

## Structure: three relations

- **Containment** (`contains`) builds the hierarchy: features contain behaviors, layers contain decisions. A node may have several parents.
- **Dependency** (`depends_on`) orders work. It must be acyclic.
- **Constraint** (`constrains`) attaches a rule to a node and, through containment, to everything below it.

The other four edge types (`implements`, `derived_from`, `verified_by`, `supersedes`) record provenance and traceability. See [Edge types](edge-types.md).

## Two levels of validation

1. **Schema**: each document alone has the right shape ([node types](node-types.md)).
2. **Integrity**: the graph as a whole is consistent: targets exist, no cycles, hashes match ([validation](validation.md)).
