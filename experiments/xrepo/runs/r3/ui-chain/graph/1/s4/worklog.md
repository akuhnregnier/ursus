# Work log

- **minor, guess:** "Done" removes a report for good; the request does not mention a question, but POL-CONFIRM requires one for anything irreversible. Added the dialog. "Send report" does not ask again.
- **minor, guess:** POL-SUCCESS-MSG forbids a new success message, so a sent report is confirmed only by the form closing.
- **minor, guess:** the request is silent on closed discussions. DOM-DISC-CLOSED ("nothing in it changes") made marking an answer a 409; reporting stays possible.
- **minor, guess:** POL-MUTE-QUIET could be read as hiding reports from an admin who muted the discussion. Decided it does not and wrote that into DOM-REPORT.
- **minor, repo:** `PATCH /users/profile` stored any field (also `role`, `teamId`), and `POST /comments` spread the whole body (author could be forged). Both would undermine the new rules; restricted both.
- **minor, repo:** the graph (DISC-PIN-UI) stated an accessible row name that already did not hold for rows marked `Closed`. Reworded.
- **minor, ursus:** `ursus new behavior` refused for a missing `--expectation`; the skill points to `ursus new --help` for per-type required flags, but the help does not mark any. Wanted: the required flags per type in the help. Added the flag and reran.
- **minor, ursus:** linking existing policies to a new feature makes `ursus affected` list every node each policy binds (dozens), which buries the two nodes that needed reading.
- **minor, repo:** `prettier --write src` rewrites the already unformatted `src/index.css`; restored it.
- **minor, repo:** the auth cookie survives between tests of one file, so "signed out" tests have to remove it.
