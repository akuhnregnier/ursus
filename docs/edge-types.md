# Edge types

There are exactly seven edge types. An edge is stored in the **source** node under `links.<type>` as an array of target ids. Only forward edges are stored; inverses ("contained by", "dependents") are computed by tooling.

```json
{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
```

Any other key under `links` is rejected by the node schema. A `links` list may be empty; nothing requires a node to have links.

## Rules for all edges

The integrity checker applies these to every edge type (codes in [Validation](validation.md)):

- `links` must be an object, each list an array (`links_not_object`, `links_not_array`);
- each entry must be a non-empty string (`invalid_target`);
- no node may link to itself (`self_link`);
- every target must be a node in the graph (`missing_target`).

## The seven types

| Edge | Reads as | Direction | Semantics enforced or used by tooling |
|---|---|---|---|
| `contains` | "A contains B" | grouping or any node to child | Builds the hierarchy. Downward carrier of [constraint propagation](constraints.md). Used by the layer rule to climb to grouping parents. |
| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by the layer rule. |
| `constrains` | "A imposes its rules on B" | constrainer to target | Propagates down `contains` from the target. Never flows over `depends_on`. |
| `implements` | "A realises B" | implementer to specification | Shape and target existence only. |
| `derived_from` | "A was generated from B" | derived to source | With `pins`: a missing pin is `pin_missing`, a stale pin is `pin_mismatch`. |
| `verified_by` | "A is verified by B" | specification to verifier | Shape and target existence only. |
| `supersedes` | "A replaces B" | newer to older | Prunes superseded constraints and decisions from layer propagation (including transitively). |

!!! note "What is not checked"
    `implements` and `verified_by` carry no semantic check in the code ursus inherits: their targets may be of any type. Likewise there is no check that `constrains` targets a particular type, and no cycle check for `contains` or the other edge types (only `depends_on`). A node may have several `contains` parents.

## Choosing between them

- A feature **contains** its behaviors; a layer **contains** the decisions and policies it groups.
- Behavior B **depends_on** behavior A when B cannot work or be built without A.
- A policy **constrains** the smallest grouping that covers everything it applies to.
- A behavior **implements** the domain or API contract it realises; for example `RECIPES-01` implements `DOM-RECIPE-01` and `API-RECIPES-01` in the layered example graph.
- A behavior may be **verified_by** a policy or pipeline node that checks it (`RECIPES-02` is `verified_by` `POL-PERF-01` in the same graph).
- A new decision **supersedes** the one it replaces, which keeps both in history while resolving [ambiguity](layers.md#ambiguous-decisions).

## Checks on `depends_on`

`depends_on` is the one edge type with extra checks:

- **Acyclic.** The first cycle found by depth-first search is reported as `A -> B -> A`, once per graph.
- **Layer rule.** A `layer` must not depend on a `feature`: shared infrastructure may not depend on product features.
- **Foundation rule.** A `foundation` must not depend on a `layer`, `feature` or `behavior`. (The format documentation says a foundation may depend only on decision, policy or foundation nodes; the checker enforces just the three forbidden targets.)
