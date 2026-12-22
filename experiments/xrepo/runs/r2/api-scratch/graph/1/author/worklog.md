# Work log (written at the end of the session, from what happened during it)

1. **No flag for `constraints` or `metadata.notes` on `ursus new`.** Most nodes needed constraints, so I created them with the CLI and then edited the JSON, followed by `ursus fmt`. Wanted a repeatable `--constraint`. Minor.
2. **No batch or transactional create.** My generator script linked `depends_on` to a node it had not created yet. `ursus link` refused (correctly, with a clear message), leaving a half-built graph. I deleted `specgraph/`, moved the dependency links to the end and reran. Wanted a way to apply many nodes and links at once, all or nothing. Minor.
3. **A shared rule's tests can depend on a later unit.** Policies such as POL-ATOMIC and POL-TIME reach every unit, the first included, but some of their asserted tests need signing up, which comes in the second. A check has no way to say "once node X exists", so I wrote that in prose in the assert or constraint. Minor.
