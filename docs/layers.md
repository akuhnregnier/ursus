# Layers and foundations

## Layers

A `layer` is a horizontal grouping shared by many features: a platform, a data layer, a UI kit. It differs from a feature in how [propagation](constraints.md#layer-rule-through-dependencies-on-layers) treats it: a node that (transitively) depends on a layer inherits the constraints and decisions that apply inside that layer.

Typical shape (from the layered example graph shipped with sgui):

```json
{
  "id": "DATA",
  "type": "layer",
  "title": "Data Layer",
  "description": "Persistence and storage conventions shared by all features.",
  "links": {
    "contains": ["DEC-DATA-01", "FND-DB-01", "POL-DATA-01"],
    "depends_on": ["FND-DB-01", "FND-REPO-01"]
  }
}
```

and a feature using it:

```json
{ "id": "RECIPES", "type": "feature",
  "links": { "contains": ["RECIPES-01"], "depends_on": ["PLATFORM", "DATA", "UI-KIT"] } }
```

`RECIPES-01` and its siblings reach `DATA` by climbing to their grouping parent `RECIPES` (1 hop) and following its `depends_on` (2 hops): `DATA` is a layer dependency at distance 2.

Rules:

- A layer must not `depends_on` a feature (`layer_depends_feature`). Layers are lower than features.
- Layer ids are at most 20 characters; layers carry a `description` and no normative fields.
- Layers may depend on other layers or foundations, and on any node type other than `feature`.

### Ambiguous decisions

Each `decision` has a `category` (`architecture`, `stack`, `pattern`, `interface`). A node may inherit at most one active decision per category through layers. Two decisions in the same category inside the layers a node reaches make `ambiguous_propagation`; the finding is reported for every node that inherits both (including the layer's own contained nodes), not just once. Fix it with `supersedes`; see the [worked example](examples/layers.md).

## Foundations

A `foundation` is repository scaffolding that must exist before features can be built: directory layout, toolchain, migration tooling, test project. It is contract-shaped (`statement`, `verification[]`).

- A foundation must not `depends_on` a `layer`, `feature` or `behavior` (`foundation_depends_invalid`).
- By the format documentation a foundation should depend only on decisions, policies and other foundations; the checker enforces just the three forbidden target types, so for instance depending on a `domain` is accepted.
- Foundations typically carry shell-command verifications (`test -d src`, `npm run migrate -- --dry-run`). The documentation asks that they be self-contained; this is a convention, not a check.
- A layer or feature may depend on a foundation to say "needs this scaffolding first" (`DATA` depends on `FND-REPO-01` in the example above).
