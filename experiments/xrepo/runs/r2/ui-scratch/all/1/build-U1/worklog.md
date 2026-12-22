# Work log, U1

- POL-PHONE verification (`--grep "PHONE-01:"`): selects no test in this unit, PHONE-01 is a later behavior. Wanted a check for the rule itself. Added `POL-PHONE:` e2e tests and a second verification entry on the node. Minor.
- SAVE-02: "the day of an open form no longer exists (… trip replaced by import)" does not say when a day of a replaced trip "no longer exists" (days have no identity). Own assumption: a trip with another name, first day or day count is another trip; written into SAVE-02. Minor.
- SAVE-04 / DEC-STORE: "unreadable" is not defined (JSON only, shape, or all DOM-TRIP invariants?), nor what happens to an older `tripboard.unreadable` copy. Own assumption: shape check, newest copy wins; written into SAVE-04. Minor.
- Repository conventions: the start commit has no code, linter or formatter, so "lint" is only `tsc --noEmit` (`npm run typecheck`). Minor.
- `ursus sync --code src tests index.html` (the skill says `sync --code PATH...`): rejected, the flag has to be repeated (`--code src --code tests`). Got it from the usage error. Minor.
