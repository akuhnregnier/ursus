# A policy constrains a feature

One policy states a rule once; it applies to everything the feature contains. Behavior `NOTES-02` also has a rule of its own.

`nodes/features/NOTES.json`:

```json
{
  "id": "NOTES",
  "type": "feature",
  "title": "Notes",
  "description": "Write and search personal notes.",
  "links": { "contains": ["NOTES-01", "NOTES-02"] }
}
```

`nodes/behaviors/NOTES-02.json`:

```json
{
  "id": "NOTES-02",
  "type": "behavior",
  "title": "Search Notes",
  "expectation": "When the user types a query, notes containing the words are listed.",
  "constraints": ["Results appear within 200 ms for 10000 notes"],
  "verification": [{ "command": "npm test -- --grep NOTES-02" }],
  "links": { "depends_on": ["NOTES-01"] }
}
```

`nodes/policies/POL-PRIV-01.json`:

```json
{
  "id": "POL-PRIV-01",
  "type": "policy",
  "severity": "hard",
  "title": "No Third-Party Telemetry",
  "statement": "No note content or metadata leaves the device.",
  "verification": [{ "kind": "command", "command": "npm run test:no-egress" }],
  "links": { "constrains": ["NOTES"] }
}
```

(`NOTES-01` is a plain behavior like in the [minimal example](minimal.md).) `check --strict` passes.

## Effective constraints

By the [direct rule](../constraints.md#direct-rule-down-through-contains):

| Node | Effective constraints |
|---|---|
| `NOTES` | `POL-PRIV-01` (attached here, not inherited) |
| `NOTES-01` | `POL-PRIV-01`, inherited via `NOTES`; path `POL-PRIV-01 -> NOTES -> NOTES-01` |
| `NOTES-02` | its own string "Results appear within 200 ms ..." (first), then `POL-PRIV-01`, inherited |

`NOTES-02`'s own string does not reach `NOTES-01` or `NOTES`: own constraints apply to the node only. And although `NOTES-02` `depends_on` `NOTES-01`, nothing flows over `depends_on`.

!!! tip
    Had the policy instead been listed in a `constrains` of `NOTES-01`, only `NOTES-01` would be affected: propagation goes down, never up or sideways.
