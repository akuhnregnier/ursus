# Work log

- (minor) Ran `prettier --write src` to format my edits; it also rewrote the untouched `src/index.css`. Wanted: repo format-clean, or a format script. Reverted that file and formatted only changed files.
- (minor) `ursus context DISC APP --subtree` output (35 KB) exceeded the tool's inline limit; had to open the saved file. No compact/summary mode found. No effect on the result.
- (minor) The graph gave no rule on whether `Submit` in the create form counts as "cannot be taken back" (the post can be deleted, but DISC-DRAFT-UI already said "publishing cannot be undone"). Guessed: it asks first. Affects the e2e smoke test and several tests.
- (minor) New request ("Cancel" plus action-named button) vs POL-FORM-DISCARD (`Discard` / `Keep editing`): kept the old buttons and named the exception in POL-CONFIRM-FINAL.
