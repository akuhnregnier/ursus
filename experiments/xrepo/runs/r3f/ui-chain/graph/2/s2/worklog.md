# Work log

- (minor) e2e: ran `playwright test`; the project's @playwright/test wants browser build 1217, the workstation has 1243, so launch failed. Wanted matching versions. Ran with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (removed afterwards); 3/3 passed.
- (minor, guess) Request says irreversible actions ask with "Cancel" + action name; POL-DISCARD gives the discard dialog "Keep editing". Left the discard dialog as it was and wrote that into POL-CONFIRM.
- (minor, guess) Whether "Submit" of a new discussion (which publishes) is "something that can't be taken back". Decided no (deleting restores the state before); recorded in POL-CONFIRM.
- (minor) Graph: DISC-PIN-UI held a constraint that was an instruction for an earlier change (expected row name in discussions.test.tsx) and is now wrong. Removed it.
