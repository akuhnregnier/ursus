# Work log, U3 (deactivation and swaps)

- POL-ERRORS vs SWAP-03: POL-ERRORS orders errors "forbidden, invalid, not_found"; SWAP-03 checks "not_found, forbidden". Wanted one order. Source: own assumption (the role 403 comes first; a 403 that depends on the addressed object comes after invalid and not_found). Wrote that into POL-ERRORS. Minor.
- PEOPLE-03, SWAP-03, SWAP-04: nothing says what a request body on deactivate/accept/decline does. Source: elsewhere in the graph (SIGNUP-01's rule). Wrote it into DEC-SHAPES. Minor.
- SWAP-01: silent on making the same proposal twice. Source: own assumption (allowed, a second proposal). Wrote it into SWAP-01. Minor.
- SWAP-04: silent on declining once a shift has started. Source: own assumption from its expectation, which sets no condition (allowed). Wrote it into SWAP-04. Minor.
- Skill ursus-implement step 6 writes `ursus sync --code PATH...`; a second path is read as a git range and fails with a git usage dump. Wanted the right syntax. Source: `ursus sync --help` (repeat `--code`). Minor.
