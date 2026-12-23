# Work log

- **In-memory mock DB is not reset between tests of one file** (minor). My new tests counted all records and failed, as `resetDb` only clears localStorage. Wanted a clean DB per test. Scoped the assertions by id instead.
- **Playwright config does not use the preinstalled Chromium** (minor). Wanted to run e2e without touching the repo. Used a temporary config with `executablePath`, plus a temporary spec for the new flows; deleted both afterwards.
- **Guess: "everything that can't be taken back"** (major). Only publishing lacked a question (deleting discussions, comments and users already ask). Left alone: "Discard changes?" already asks, but its cancel button is "Keep editing"; "Submit" in "Create Discussion" (the discussion can be deleted again); edits; close/reopen and pin/unpin (reversible).
- **Guess: closing drafts** (minor). Refused with 400, as a closed draft could never be published.
- **Guess: a regular user sees no author or date on other people's comments** (major). This is existing behaviour (the permission check wraps the whole comment header), so "Former member" is not visible to them there either. Left unchanged.
- **Comment deletion had no team check** (major). An admin of another team could delete comments of a closed discussion. Deleting now answers 404 for comments of discussions the caller cannot see.
