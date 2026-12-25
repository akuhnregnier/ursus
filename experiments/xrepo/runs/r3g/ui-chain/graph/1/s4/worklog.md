# Work log: answers and reports
(Written up at the end of the work, not entry by entry as each thing happened.)

- minor: `ursus context --outline` was too long for the tool output and arrived as a 2 KB preview. Wanted it inline; read the saved file.
- minor (guess): POL-DISC-CODE ("conventions for the discussions work") does not reach a new feature under APP, since it is linked node by node. `context --titles` showed it binding only DOM-ACT and API-ACT. Linked it to ANSWER and REPORT.
- major (guess): POL-APP-ACTIVITY (everything done in a discussion is in the activity) meets the request's "nobody else learns about" a report. Kept both: report entries exist, shown only to admins and to the person who acted.
- major (guess): POL-APP-CLOSED says nothing in a closed discussion changes. Read reporting and "Done" as not changing it, and added that sentence to the policy.
- minor (guess): POL-APP-MUTED, "wherever the app points out what is new": decided the Reports page is a list of work, so muted discussions are listed. Written into DOM-REPORT.
- minor: the mock DB is not emptied between tests of one file (`resetDb` only clears localStorage). 11 new tests failed on leftover rows; added `deleteMany` in `beforeEach` in the new files.
- minor: `discussions-count.test.tsx` "current after adding and deleting a comment" failed once in a full run. It also failed 1 of 4 runs on the untouched base (stash -u), so it was flaky before. Left as is.
- minor: `yarn playwright test` wants browser build 1217, installed is 1243. Used a temporary config with `executablePath=/opt/pw-browsers/chromium` (removed afterwards).
- minor: `src/index.css` fails `prettier --check` on the base; `prettier --write src` rewrote it, restored with git.
