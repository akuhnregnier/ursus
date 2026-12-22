# Work log, U3 (COST-01 to COST-05)

- **COST-03 vs POL-UI** (minor): POL-UI (hard) says invalid input keeps what was typed; COST-03 says an unfocused rate field shows the stored rate, and invalid text leaves none. Wanted: one rule. Got: own assumption (the specific node wins, the field empties on blur). Recorded in COST-03 and as an exception in POL-UI.
- **COST-02** (minor): amount syntax left open (".5", "12.", "1.230", "100.0 JPY"). Own assumption; recorded in COST-02.
- **COST-02** (minor): nothing on a chosen payer or sharer disappearing while the form is open (Undo, other tab). Own assumption; recorded in COST-02.
- **Existing e2e tests vs TRIP-02/COST** (minor): older tests counted every `form` and every region on the page, which the new sections break. Got from code; narrowed them to the entry form and the day regions.
- **`ursus show`** (minor): takes one id only, while `context` takes several; `ursus show A B` errors. Ran it on one node.
- **`ursus sync --code PATH...`** (minor): the skill writes it as taking several paths, but each needs its own `--code`; `--code src tests` fails with a `git rev-list` usage dump. Got from `ursus sync --help`; repeated the flag.
