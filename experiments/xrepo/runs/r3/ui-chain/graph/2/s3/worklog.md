# Work log

- **Guess: which deeds count** (major). The request lists six types "so far" but asks for completeness; pin and unpin are things done to a discussion and had none. Added `discussion_pinned` / `discussion_unpinned`.
- **Guess: drafts vs. completeness** (major). "Whatever anybody does" conflicts with DOM-DISC-DRAFT (nobody may learn of a draft). Nothing done to a draft is recorded; publishing records `discussion_created`.
- **Guess: "anywhere else the app points out what is new"** (minor). Searched the app and found no badge or unread marker besides the new activity page. Wrote it as policy POL-MUTE-QUIET for later places.
- **Repo: mock db survives between tests of one file** (minor). `resetDb` only clears localStorage, and the auth cookie stays. My "nothing was recorded" and "401" tests failed; filtered by id and removed the cookie.
- **Repo: `prettier --write src` also rewrites `src/index.css`** (minor). Reverted it and limited prettier to ts/tsx.
- **ursus: `affected --since` output for a new rule** (minor). A policy constraining a feature lists every bound node id once per rule, so ten near-identical long lines bury the short "built on a change" list. Wanted them grouped by identical node set. Read the first list in full.
- **Workstation: e2e browser** (minor). The repository's Playwright needed `executablePath` for the preinstalled Chromium; used a temporary config, not committed.
- **My own slip: committed on a red check** (minor). I chained the final test and type run with the commit without stopping on failure. One new test was flaky (it did not wait for the page to unmount) and had a type error. Fixed and amended the same commit.
