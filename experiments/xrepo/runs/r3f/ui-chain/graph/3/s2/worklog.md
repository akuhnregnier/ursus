# Work log

1. **`ursus edit --replace` across a decision bullet** (minor). `ursus show DRAFT-UI-VIEW` prints the line "- Decided for the owner: Publish acts at once..." directly under the text, so I replaced it together with a preceding newline. Result: `no text contains`, and none of the edits in the call was applied (it is a constraint, not part of the text). Wanted: `show` to mark where the text ends and constraints begin. Did: replaced it without the newline.
2. **`ursus new domain` needs `--verification`** (minor). Ran a batch of `ursus new` without one for a domain node; it was refused and the rest of my `set -e` script did not run. Did: added a check and reran.
3. **POL-DISC-CODE is linked per feature, not to the product** (minor, guess). New features would not have been bound by the codebase conventions. Did: linked CLOSE and TEAM to it.
4. **"Everything that can't be taken back" vs. the create form** (major, guess). The request names publishing a draft; `Submit` on a new discussion also publishes. Did: `Submit` asks too (recorded in POL-CONFIRM and DRAFT-UI-SAVE), and updated the existing tests and the e2e smoke test.
5. **New rule vs. POL-FORM-DISCARD** (minor, guess). `Discard changes?` has `Keep editing`, not `Cancel`. Did: left it as it is and recorded that in POL-CONFIRM.
6. **Playwright** (minor). The installed Chromium had to be given by path; used a temporary config, removed afterwards.
