# Work log

- **Scope vs. dependencies** (`ursus context` for ENTRY, MOVE, COST; MOVE-02, COST-01, ENTRY-01). Wanted: a unit of work that stands alone. The features need TRIP-01 and TRIP-02 (no trip, no days), MOVE-02 depends on UNDO-01, COST asserts Undo, and DEC-STORE's verification selects `SYNC-` tests. From: elsewhere in the graph. Did: also built TRIP-01, TRIP-02, UNDO-01 and SYNC-01; nothing else (no Ctrl+Z, search, packing, files, print). Major.
- **TRIP-01**: says refusals have "a message" but gives no texts, and no upper limit on the date. From: own assumption. Did: chose three messages, refuse trips ending after 9999; recorded in the node. Minor.
- **COST-01**: no message for a blank traveller name. Own assumption: `Please enter a traveller name`; recorded. Minor.
- **COST-02**: "if the chosen payer no longer exists at Save, refuse" has no message; nothing on ticked sharers who no longer exist, or on `.5` / `12.`. Own assumption: `Choose who paid`, drop vanished sharers, refuse both forms; recorded. Minor.
- **ENTRY-01**: silent on a partly typed time, which the browser reports as empty. Own assumption: refuse with a message; recorded. Minor.
- **DEC-FORMS**: silent on where Escape applies, pressing "Add entry" while its form is open, and where the form sits once its entry is removed elsewhere. Own assumption; recorded. Minor.
- **COST-03**: silent on `.9`, `1.`, and a visit that ends where it began. Own assumption; recorded. Minor.
- **`ursus sync --code PATH...`** (skill ursus-implement step 6, docs): `--code src tests` reads `tests` as a git range and prints a `git rev-list` usage error. Wanted the form as written to work. From: `ursus sync --help`. Did: `--code src --code tests`, ok. Minor.
