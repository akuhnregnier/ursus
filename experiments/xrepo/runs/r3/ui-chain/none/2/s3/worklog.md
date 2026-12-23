# Work log

- **Mock DB persists between tests in one file** (minor). A test expected `db.activity.count()` to be 0 after a delete and got 33, because `resetDb` only clears localStorage. Changed the test to count per discussion.
- **Unexplained browser failure** (minor). Two runs of my throwaway browser script against the first dev server showed "No Entries Found" under the Activity heading after muting, instead of "No activity yet". That text belongs to the shared table, which the activity page does not use. I did not find the cause; 17 later runs on a freshly started server passed.
- **E2E browser mismatch** (minor). `yarn playwright test` wanted `chromium_headless_shell-1217`, which is not installed. Ran it with a temporary config pointing at `/opt/pw-browsers/chromium`, it also needed a `baseURL`, which `playwright.config.ts` has commented out. All 3 then passed; removed the config.
- **Guess: pin and unpin** (major). They are not among the listed types, but the request says everything anybody does must show up. Added `discussion_pinned` and `discussion_unpinned`.
- **Guess: "anywhere else where the app points out what is new"** (minor). I found no such place besides the new Activity page, so muting only affects that. Comment counts stay, as the muted discussion stays in the list like any other.
