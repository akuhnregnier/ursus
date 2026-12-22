# U1 selectSimilar

- DEC-SIM-SELECT vs SIM-01: SIM-01 says every similar element is added and what was selected stays selected. getSelectionStateForElements never selects a frame together with its children, so with a frame in the selection (or pulled in by a match's group) matches/previous selection inside that frame are dropped. Source: code (App.selection.ts). Followed DEC-SIM-SELECT.
- DEC-SIM-SELECT: the helper computes selectedLinearElement before the locked elements are filtered out, so if filtering leaves a lone line/arrow (grouped with a locked element) it gets no line editor. Not covered by the spec; source: code. Left as the decision describes it.
- SIM-05: toggling view mode clears the selection, so "view mode with a selection" only arises if something selects afterwards. Source: found by a failing test. The test selects after enabling view mode.
- Workstation (minor): `git status` shows ~750 modified tracked files under .pnpm-store/ before any work, which buries the real changes and breaks "run prettier on changed files". Left them untouched and out of the commit.
