# Layers and supersedes

A `DATA` layer holds two decisions of category `stack`. A feature `NOTES` depends on the layer. Without further structure the graph is ambiguous.

`nodes/layers/DATA.json`:

```json
{
  "id": "DATA",
  "type": "layer",
  "title": "Data Layer",
  "description": "Persistence conventions shared by all features.",
  "links": {
    "contains": ["DEC-DATA-01", "DEC-DATA-02", "FND-REPO-01"],
    "depends_on": ["FND-REPO-01"]
  }
}
```

`nodes/foundations/FND-REPO-01.json`:

```json
{
  "id": "FND-REPO-01",
  "type": "foundation",
  "title": "Repository Scaffolding",
  "statement": "The repository has src/, tests/ and a package.json with a test script.",
  "verification": ["test -d src", "test -d tests", "grep -q test package.json"]
}
```

`nodes/decisions/DEC-DATA-01.json`:

```json
{
  "id": "DEC-DATA-01",
  "type": "decision",
  "category": "stack",
  "title": "SQLite With WAL",
  "statement": "All persistent data lives in one SQLite database in WAL mode.",
  "verification": ["npm test -- --grep DEC-DATA-01"],
  "metadata": { "rationale": "Load is far below SQLite limits and backups become a file copy." },
  "links": { "constrains": ["DATA"] }
}
```

`nodes/decisions/DEC-DATA-02.json` is the same shape (`"title": "Postgres"`, statement "All persistent data lives in one PostgreSQL database.", rationale "Several app servers need concurrent writers.", `constrains: ["DATA"]`).

`nodes/features/NOTES.json` and its behavior `NOTES-01` (see the [minimal example](minimal.md) for the shape):

```json
{
  "id": "NOTES",
  "type": "feature",
  "title": "Notes",
  "description": "Write and search personal notes.",
  "links": { "contains": ["NOTES-01"], "depends_on": ["DATA"] }
}
```

## The problem

`check --strict` fails:

```text
ERROR [ambiguous_propagation] FND-REPO-01 inherits several active decisions of category stack through layers; ...
ERROR [ambiguous_propagation] DEC-DATA-01 inherits several active decisions of category stack through layers; ...
ERROR [ambiguous_propagation] DEC-DATA-02 inherits several active decisions of category stack through layers; ...
ERROR [ambiguous_propagation] NOTES inherits several active decisions of category stack through layers; ...
ERROR [ambiguous_propagation] NOTES-01 inherits several active decisions of category stack through layers; ...
FAIL: 5 error(s), 0 warning(s)
```

One finding per affected node: the nodes inside the layer and every node that reaches it. `NOTES-01` reaches `DATA` at distance 2 (`NOTES-01` -> parent `NOTES` -> `depends_on` `DATA`).

## The fix

State which decision wins. Add to `DEC-DATA-02`:

```json
"links": { "constrains": ["DATA"], "supersedes": ["DEC-DATA-01"] }
```

`check --strict` now reports `0 error(s), 0 warning(s)`.

## Resulting effective constraints on `NOTES-01`

By the [layer rule](../constraints.md#layer-rule-through-dependencies-on-layers):

- `DEC-DATA-02`: origin `layer`, via `DATA`, precedence distance 2, inherited.
- `DEC-DATA-01` is **not** present: it is superseded within the layer-propagated set and pruned.

!!! note
    If you wanted both decisions (for instance one per environment), they would need different categories; two active decisions of one category in reach of the same node are always ambiguous.
