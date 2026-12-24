# Work log: answers and reports

- **Request vs. POL-ACTIVITY-COMPLETE** (major). The policy puts everything done in a discussion into the team's activity; the request says reports are confidential. Both cannot hold. Added an exception for reporting and "Done", listed it as an open decision.
- **Request vs. POL-ASK-IRREVERSIBLE** (major). The request describes "Send report" as the sending button; the policy says whatever cannot be taken back asks first, and a sender cannot withdraw a report. Kept both: "Send report" opens a Cancel / Send report dialog. "Done" asks too. The owner may not expect the extra step.
- **POL-CLOSED-FROZEN** (minor). Its list of what stays possible did not say whether reporting in a closed discussion is allowed. Decided yes (it changes nothing in the discussion) and added it to the list.
- **Mock database is not reset between tests of one file** (minor). My first API tests counted all rows and failed; scoped the assertions to each test's own records.
- **`prettier --write src`** (minor). It also reformatted the untouched `src/index.css`; reverted it.
- **Register form** (minor, only for my browser walkthrough). The team select could not be found by its label "Team"; used the `select` element.
- **Existing comment list** (minor, not changed). Date and author of a comment are shown only to those who may delete it, so members do not see who wrote others' comments, including the one they report. Looks like a bug in the existing code; left as it was.
- **Existing `POST /comments` mock** (minor, fixed). It spread the whole request body into the record, so a client could set `authorId` (or the new `isAnswer`). Now only `body` and `discussionId` are taken.
