# ursus-review work log

- **minor**: Tried to apply the weak-verification checks (minimalism.md §2: mutation check, stash check, listing selected tests) to a spec-only graph. There is no code or test to run, and neither the skill nor the docs say how to judge `verification` text that names future tests. Wanted a rule for spec-only reviews (e.g. "every stated property must be named in the assertion list"). Applied that rule myself and said so in the report.
- **minor**: `ursus check --strict`, `lint` and `stats` were all clean, and the skill's checklist has no item for `depends_on` order or for whether a `constrains` edge reaches every node that needs the rule. Wanted both listed. Found them by reading the nodes and running `ursus context` per node.
