# Work log

- **ursus new, type-specific flags** (minor). Tried `ursus new policy ... --rule` and `ursus new domain ... --definition`; both rejected as unknown arguments. The `ursus-author` skill shows only the behavior example; the flag (`--statement`, plus `--verification` for every type) is listed at the end of `ursus new --help`, which I had not read. Read it and reran.
- **ursus edit --replace on a constraint** (minor). Passed the line as `ursus show` prints it, with the leading `- `; got "no text contains" without a hint that the bullet is not part of the text. Used `--drop-constraint` + `--constraint`.
- **Mock database in tests** (minor). It keeps records across tests of one file, so counts over all comments were wrong, and one of my tests passed for the wrong reason (it deleted an earlier test's comment in a closed discussion; a mutation check showed it). Filtered by discussion id.
- **Playwright** (minor). The repo config does not point at the preinstalled Chromium; ran the e2e specs with a temporary config (executablePath, longer web server timeout) that is not committed.
- **Guess: what "cannot be taken back" covers** (major). The request names Publish. `Submit` in Create Discussion also publishes and has no way back to a draft, but the discussion can be deleted. I did not add a dialog there or to edits; recorded in POL-CONFIRM.
