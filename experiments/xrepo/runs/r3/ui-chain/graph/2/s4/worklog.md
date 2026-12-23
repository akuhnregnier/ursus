# Work log

- (minor) Ran `yarn playwright test` for the e2e tests. Playwright 1.217-build browsers are not installed, only /opt/pw-browsers/chromium (1243). Wanted: the preinstalled browser to be picked up. Did: ran once with a temporary config setting `executablePath`, deleted it afterwards.
- (minor) The mocked DB (@mswjs/data) is not reset between tests of one file (`resetDb` only clears localStorage). New report tests that counted all rows failed. Did: filter by the ids of the test.
- (minor) Graph: POL-ACT-COMPLETE ("every way anybody changes a discussion or something in it records an entry") can be read to cover reports, which the request wants confidential. Guessed that reports are no change to a discussion; wrote that into the policy, DOM-ACT and DOM-REPORT.
- (minor) Graph: POL-MUTE-QUIET says "wherever the app points out what is new"; unclear whether the admins' report list counts. Decided it does not and wrote that into the policy.
- (minor) Graph: POL-NO-SUCCESS-NOTE forbids a success message "because the user sees the result anyway", which is not true for sending a report (the drawer just closes). Followed the policy.
- (minor) `ursus affected --since HEAD` after adding a feature to the `constrains` links of shared policies lists almost every node of the graph under "bound by a changed rule", although no rule text changed for them. Wanted: added links told apart from changed statements. Did: read the list, edited only what the change reaches.
- (minor) `comments-list.tsx` shows a comment's date and author only to those who may delete it (the header is inside the delete `Authorization`). Unclear whether intended; left as it was.
- (minor) `npx prettier --write src` also reformats src/index.css, which was already unformatted; reverted.
