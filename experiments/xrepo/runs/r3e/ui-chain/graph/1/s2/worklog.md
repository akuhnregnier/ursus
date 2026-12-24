# Work log

- **Guess: does "Submit" in the create form ask?** The request names publishing a draft; Submit publishes too, so it now asks. The e2e smoke test needed one more click. Major (changes an everyday flow).
- **Guess: what "can't be taken back" covers.** Saving edits, posting comments, pin, close and sign-up do not ask. Recorded in POL-ASK-FIRST. Major.
- **Conflict: "Cancel + action name" vs. the existing `Discard changes?` dialog** (POL-FORM-DISCARD fixes `Keep editing`/`Discard`). Kept the older dialog and named it in POL-ASK-FIRST. Minor.
- **Conflict: DRAFT-UI said "Publish asks no confirmation"** (an earlier "decided for the owner"). Replaced, as the request says otherwise. Minor.
- **Repository: e2e needs a browser build the local @playwright/test does not have preinstalled here.** Ran with a temporary config pointing at /opt/pw-browsers/chromium, then removed it. `yarn test-e2e` (pm2 + mock server) not used. Minor.
- **Repository: `prettier --check src` warns about `src/index.css`**, which I did not touch. Left it. Minor.
- **Repository: pre-existing gaps in the mocked API found on the way, not fixed** (outside the request): comment DELETE and GET are not limited to the caller's team; `PATCH /users/profile` accepts any field (also `role`, `teamId`) and answers with the password hash. Major for a real backend.
- **Repository: a USER sees no name or date on other people's comments** (the header sits inside the delete permission check). Left as is, so "Former member" shows there only to admins and on own comments. Minor to major, owner's call.
