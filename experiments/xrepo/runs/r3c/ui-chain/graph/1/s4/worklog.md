# Work log: answers and reports

- `ursus search` with several terms (comment report answer ...) printed "no node contains comment and report and ...": the terms are ANDed. Wanted any-term matches for a first look; used `context --outline` instead. Minor.
- Graph vs request: POL-ACTIVITY wants everything done in a discussion in the activity, the request says nobody else learns of a report. Kept the request, excepted reports from the policy. Major (guess; listed in the commit).
- Graph vs request: POL-CONFIRM makes anything irreversible ask first; the request mentions no question for "Send report" or "Done". Added a confirmation to both. Major (guess).
- Graph silent: whether muting hides a report (POL-MUTED, "anywhere else the app points out what is new"), and whether DOM-CLOSED ("nothing changes") allows reporting. Decided: reports are not hidden; reporting is allowed. Minor to major.
- `prettier --write src` also rewrote src/index.css, which the change does not touch; restored it with git. Minor.
- The mock database outlives the tests of a file and `emptyDb` (src/testing/api-caller.ts) does not know new models: a test found an earlier test's comment by body, and the report tests clear `db.report` themselves. Minor.
- The repository has no Playwright setting for the preinstalled Chromium; ran e2e with a temporary config (removed afterwards). Minor.
