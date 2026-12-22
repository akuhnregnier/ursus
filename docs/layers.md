# Layers and foundations

## Layers

A `layer` is a horizontal grouping shared by many features: a platform, a data layer, a UI kit. It differs from a feature in how [propagation](constraints.md#layer-rule-through-dependencies-on-layers) treats it: a node that (transitively) depends on a layer inherits the constraints and decisions that apply inside that layer.

Typical shape (from the layered example graph from the golden data):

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

### Several decisions

A node inherits every active decision in the layers it reaches; a web framework and a database next to each other are normal, also with the same `category`. When a decision replaces another, say so with `supersedes`: only the new one is then inherited ([worked example](examples/layers.md)). Two decisions that compete without `supersedes` (two databases for the same data) are not reported by `check`, since telling them from unrelated ones takes reading; the `ursus-review` skill looks for them.

## Foundations

A `foundation` is repository scaffolding that must exist before features can be built: directory layout, toolchain, migration tooling, test project. It is contract-shaped (`statement`, `verification[]`).

- A foundation may `depends_on` only a `decision`, `policy` or `foundation`; any other target type is `foundation_depends_invalid`. Upstream (`node-types/foundation.md`): "`depends_on` targets must be `decision`, `policy`, or `foundation` only." The upstream checker only rejects `layer`, `feature` and `behavior`; ursus enforces the documented allowlist, so a foundation depending on a `domain` or an extension type is an error here.
- Foundations typically carry shell-command verifications (`test -d src`, `npm run migrate -- --dry-run`). The documentation asks that they be self-contained; this is a convention, not a check.
- A layer or feature may depend on a foundation to say "needs this scaffolding first" (`DATA` depends on `FND-REPO-01` in the example above).
