# A minimal graph

A feature with two behaviors, one depending on the other.

```text
specgraph/
  graph.json
  nodes/features/TODO.json
  nodes/behaviors/TODO-01.json
  nodes/behaviors/TODO-02.json
```

`graph.json`:

```json
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    { "id": "TODO", "path": "nodes/features/TODO.json", "expectedType": "feature" },
    { "id": "TODO-01", "path": "nodes/behaviors/TODO-01.json", "expectedType": "behavior" },
    { "id": "TODO-02", "path": "nodes/behaviors/TODO-02.json", "expectedType": "behavior" }
  ]
}
```

`nodes/features/TODO.json`:

```json
{
  "id": "TODO",
  "type": "feature",
  "title": "Todo List",
  "description": "Create and complete todo items.",
  "links": { "contains": ["TODO-01", "TODO-02"] }
}
```

`nodes/behaviors/TODO-01.json`:

```json
{
  "id": "TODO-01",
  "type": "behavior",
  "title": "Add Todo Item",
  "expectation": "When the user submits a non-empty title, the item appears at the end of the list.",
  "verification": [{ "command": "npm test -- --grep TODO-01" }]
}
```

`nodes/behaviors/TODO-02.json`:

```json
{
  "id": "TODO-02",
  "type": "behavior",
  "title": "Complete Todo Item",
  "expectation": "When the user clicks the checkbox of an item, the item is marked as complete.",
  "constraints": ["Completed items remain in the list"],
  "verification": [
    {
      "command": "npm test -- --grep TODO-02",
      "asserts": ["the item is shown as complete", "it is still in the list"]
    }
  ],
  "links": { "depends_on": ["TODO-01"] }
}
```

Result: `check --strict` reports `0 error(s), 0 warning(s)`.

??? example "Things to try"
    - Change `TODO-02`'s `links.depends_on` to `["TODO-02"]`: `self_link` and `depends_on_cycle`.
    - Change it to `["TODO-09"]`: `missing_target`.
    - Delete `verification` from `TODO-01`: a `schema` error.
    - Rename the `id` inside `TODO-01.json`: `id_mismatch`.
