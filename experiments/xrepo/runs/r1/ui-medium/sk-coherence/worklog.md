# Work log: ursus-coherence on 5bb0b76..1fa9bb4

- **Before/after check says `HEAD^`** (minor). The review covered three commits, so `HEAD^` would revert only the last one. Wanted "the base of the reviewed range". Used 5bb0b76.
- **No finding kind for "the code violates a node"** (minor). `stale-node` is the closest ("the code now does something the node contradicts"), but the name says the node is outdated, when here the code is wrong. `code-beyond-spec` doesn't fit either. Used `stale-node` and said so in the report.
- **`ursus sync` failures have no place in the skill** (minor). The skill mentions `sync` only as a mechanical check and reads `Spec:` trailers in step 1; two commits lack them. Unclear whether that affects the verdict. Reported it separately.
- **Before/after check is uninformative for the UI tests** (minor). The shared test helper waits for the new search box, so at the base nearly every UI test fails in setup, whatever it asserts. Relied on the mutation checks for anything finer.
- **Project Playwright (1.59.1) did not find its browser** (minor). It wanted chromium_headless_shell-1217. Ran the smoke test with a temporary config setting `executablePath` to the preinstalled Chromium, then removed it.
- **Scratch files outside the work directory** (minor, my slip). I put a mutation script and Playwright output in /tmp despite the instruction; both deleted.
