# Examples

Four small graphs, each complete enough to validate. They were checked with the ursus checker (`check --strict`) while writing these pages; the failing variants show the stated error.

| Example | Shows |
|---|---|
| [A minimal graph](minimal.md) | the three-node smallest useful graph, `graph.json`, `contains`, `depends_on` |
| [A policy constrains a feature](policy.md) | `constrains` and downward propagation, own constraints |
| [Layers and supersedes](layers.md) | layer propagation, two competing decisions, settling them with `supersedes`, a decision and a foundation |
| [Pinned artifacts](pins.md) | `artifact`, `derived_from`, `pins`, `pin_missing` and `pin_mismatch` |

Larger real example: ursus' own specification in `specgraph/`.
