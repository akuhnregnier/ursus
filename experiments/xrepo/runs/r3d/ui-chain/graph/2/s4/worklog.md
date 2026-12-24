# Work log

- [minor] `ursus context ... --rule-titles --checks` is rejected (the two flags cannot be combined). Wanted a short context with the checks. Ran it without `--rule-titles`.
- [minor] Graph: verification commands are inconsistent about the working directory (ACT-UI starts with `cd apps/react-vite &&`, API-CLOSE and others do not). I added an assert to ACT-UI with the command without `cd`, which created a second check for the same file.
- [minor] `ursus edit --drop-verification TEXT` matches by substring, and the duplicate command was a substring of the original, so it could not be dropped on its own. Removed it in the JSON file and ran `ursus fmt`.
- [minor] `prettier --write src` also rewrites `src/index.css`, unrelated to the change. Reverted it.
- [minor] The mock database is not reset between tests of one file, so absolute counts failed. Scoped the counts to each test's own records.
- [minor] Guess: `POL-MUTE` ("nor anywhere else where the app points out what is new") could cover the Reports page, which the request says shows all open reports. Listed muted discussions too and said so in the rule.
- [minor] Guess: `POL-ASK-IRREVERSIBLE` applies to "Send report" (the sender cannot withdraw it) and to "Done", so both ask first. The request mentions no question.
- [minor] One full `yarn vitest run` had one failure in the existing `discussions.test.tsx` ("should create, render and delete discussions"). It passed 3 times alone and in 2 further full runs. Likely cause (not reproduced): the expected row name uses the minute of the test's own timestamp, the row uses the minute of creation. Left the test unchanged. My commit command did not stop on the failure, so the commit was made before these reruns.
