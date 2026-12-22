# Edge types

There are exactly seven edge types. An edge is stored in the **source** node under `links.<type>` as an array of target ids. Only forward edges are stored; inverses ("contained by", "dependents") are computed by tooling.

```json
{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
```

Any other key under `links` is rejected by the node schema. A `links` list may be empty, but a node with no edges at all, in either direction, is an `orphan` error (see [Validation](validation.md#orphans)).

## Rules for all edges

The integrity checker applies these to every edge type (codes in [Validation](validation.md)):

- `links` must be an object, each list an array (`links_not_object`, `links_not_array`);
- each entry must be a non-empty string (`invalid_target`);
- no node may link to itself (`self_link`);
- every target must be a node in the graph (`missing_target`).

## The seven types

| Edge | Reads as | Direction | Semantics enforced or used by tooling |
|---|---|---|---|
| `contains` | "A contains B" | grouping or any node to child | Builds the hierarchy. Downward carrier of [constraint propagation](constraints.md). Used by the layer rule to climb to grouping parents. Must be acyclic (`contains_cycle`). |
| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by the layer rule. |
| `constrains` | "A imposes its rules on B" | constrainer to target | Propagates down `contains` from the target. Never flows over `depends_on`. |
| `implements` | "A realises B" | implementer to specification | Source and target types restricted (`implements_invalid`, see below). |
| `derived_from` | "A was generated from B" | derived to source | With `pins`: a missing pin is `pin_missing`, a stale pin is `pin_mismatch`. |
| `verified_by` | "A is verified by B" | specification to verifier | Source and target types restricted (`verified_by_invalid`, see below). |
| `supersedes` | "A replaces B" | newer to older | Prunes superseded constraints and decisions from layer propagation (including transitively). |

!!! note "What is not checked"
    There is no check that `constrains` or `derived_from` link particular node types (any type may derive from any other; only the pins are compared), and no cycle check for the edge types other than `depends_on` and `contains`. A node may have several `contains` parents.

## Checks on `contains`

- **Acyclic** (`contains_cycle`). The first cycle found by depth-first search is reported as `A -> B -> A`, once per graph. Several `contains` parents per node stay allowed (propagation unions them). Upstream is silent here: `graph/edge-types.md` says "Other edge types can be cyclic when that matches the domain model". ursus forbids `contains` cycles deliberately: a grouping hierarchy that loops has no top and makes downward propagation ill-defined.

## Checks on `implements` and `verified_by`

Both edge types are restricted to the source/target type pairs below (`implements_invalid`, `verified_by_invalid`, one finding per offending link, reported on the source with the target). The rule is the strictest reading of the format: the pairs are those the upstream documentation names, plus the pairs used by the golden example graphs where the format is silent. Anything else is rejected. Passages are from upstream oco-adam/specgraph at commit `b93833d`.

`implements` (source -> target):

| Pair | Basis |
|---|---|
| `behavior` -> `domain` | `website/docs/graph/edge-types.md`: "Links a concrete node to the abstract concept it realizes. Typically used by behavior nodes pointing to domain nodes". `node-types/behavior.md`, table "Common Edge Patterns": `implements`, behavior -> domain. Every upstream example graph (`auth`, `taskboard`) uses only this pair. |
| `api_contract` -> `domain` | `graph/edge-types.md`, "Valid Non-`depends_on` Cycle": `API-AUTH-01` (`api_contract`) `implements` `DOM-USER-01` (`domain`). |
| `behavior` -> `api_contract` | Format silent. Used by golden examples 03 and 05. |
| `behavior` -> `ui_contract` | Format silent. Used by golden example 06. |

`verified_by` (source -> target):

| Pair | Basis |
|---|---|
| `behavior` -> `pipeline`, `behavior` -> `equivalence_contract` | `graph/edge-types.md`: "Points from a node to the node(s) that verify it. Useful when verification logic is complex enough to warrant its own node (e.g., an `equivalence_contract` or `pipeline` node)", and the table row "A behavior verified by a test strategy node". Golden example 07 uses `behavior` -> `pipeline`. |
| `equivalence_contract` -> `pipeline` | Same passage (the verifier nodes named there are the two types). Golden example 07. |
| `behavior` -> `policy` | Format silent. Golden example 03 (`RECIPES-02` is `verified_by` `POL-PERF-01`). |
| `policy` -> `decision` | Format silent. Golden example 04. |

No upstream example graph uses `verified_by` at all, so the pairs marked "silent" are accepted only because the golden examples need them; they are the loosest part of the rule.

## Choosing between them

- A feature **contains** its behaviors; a layer **contains** the decisions and policies it groups.
- Behavior B **depends_on** behavior A when B cannot work or be built without A.
- A policy **constrains** the smallest grouping that covers everything it applies to.
- A behavior **implements** the domain or API contract it realises; for example `RECIPES-01` implements `DOM-RECIPE-01` and `API-RECIPES-01` in the layered example graph.
- A behavior may be **verified_by** a policy or pipeline node that checks it (`RECIPES-02` is `verified_by` `POL-PERF-01` in the same graph).
- A new decision **supersedes** the one it replaces, which keeps both in history while only the new one still [propagates](layers.md#several-decisions).

## Checks on `depends_on`

`depends_on` is the one edge type with extra checks:

- **Acyclic.** The first cycle found by depth-first search is reported as `A -> B -> A`, once per graph.
- **Layer rule.** A `layer` must not depend on a `feature`: shared infrastructure may not depend on product features.
- **Foundation rule.** A `foundation` may depend only on `decision`, `policy` or `foundation` nodes (`foundation_depends_invalid`). Upstream `node-types/foundation.md`: "`depends_on` targets must be `decision`, `policy`, or `foundation` only." Upstream's checker only rejects `layer`, `feature` and `behavior`; ursus enforces the documented allowlist.
