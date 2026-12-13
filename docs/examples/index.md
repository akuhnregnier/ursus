# Examples

Four small graphs, each complete enough to validate. They were checked with the sgui checker (`check --strict`) while writing these pages; the failing variants show the stated error.

| Example | Shows |
|---|---|
| [A minimal graph](minimal.md) | the three-node smallest useful graph, `graph.json`, `contains`, `depends_on` |
| [A policy constrains a feature](policy.md) | `constrains` and downward propagation, own constraints |
| [Layers and supersedes](layers.md) | layer propagation, `ambiguous_propagation`, fixing it with `supersedes`, a decision and a foundation |
| [Pinned artifacts](pins.md) | `artifact`, `derived_from`, `pins`, `pin_missing` and `pin_mismatch` |

Larger real examples: the ten generated graphs in the sgui repository (`example-graphs/`), and sgui's own specification in `specgraph/`.
