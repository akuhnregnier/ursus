# Work log: ursus audit of shiftbook

- **minor** (ursus context): asked for the context of whole features in two calls to cover all 33 nodes; each output (31-36 KB) was too large to show inline in my harness. Wanted a more compact or paged form. Read the node JSON files directly instead.
- **minor** (skill step 3): "run the node's verification" for 33 nodes has no ursus command (wanted e.g. `ursus verify ID...` with per-node results). Wrote a throwaway script.
- **minor** (skill step 3 / minimalism.md): "weak" does not say how to grade a property that the node's own command misses but another test in the suite catches, or an order test that fails only some of the time. I graded both as weak and said which in the report.
