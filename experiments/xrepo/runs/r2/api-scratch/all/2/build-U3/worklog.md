# Work log, U3 (swapping shifts)

- **SWAPS-PROPOSE / DEC-API, DEC-ERRORS** (first request bodies that carry ids). Wanted: what an id holding an unpaired surrogate answers. The nodes only say unknown ids are 404; passed to SQLite as is, it gave 500 `internal`. Source: own assumption, following the surrogate rule DEC-API has for names and titles. Did: 422 invalid, added to SWAPS-PROPOSE constraints. Minor.
- **SWAPS-PROPOSE / ACCEPT / DECLINE**. Wanted: what a caller gets who is deactivated while their request waits for the write lock. Not in the graph (SIGNUP-TAKE's node does not say either). Source: code (`signups.sign_up` answers 401). Did: same for the three swap writes. Minor.
- **ursus sync** (skill step 6, docs cli.md). The docs write `--code PATH...`; `ursus sync --code shiftbook tests` takes `tests` as the git range and fails with git's usage text. Source: `ursus sync --help` (the option is repeated per path). Did: `--code shiftbook --code tests`. Minor.
