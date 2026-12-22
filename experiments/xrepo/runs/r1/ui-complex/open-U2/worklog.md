# Worklog U2

- **SIM-06** (minor): the constraint says to add "selectSimilar" to "its expected list", but tests/contextmenu.test.tsx has three element-menu lists with exact counts. Source: code. Added it to all three.
- **SIM-07** (minor): the verification asks for "absent in view mode" but enabling view mode clears the selection, so the obvious test passes for the wrong reason (nothing selected). Source: observed in the test run. The test selects again after enabling view mode and asserts the selection is still there.
- **Workstation / repo** (minor): `.pnpm-store/` is tracked in git and showed several hundred modified files before any edit of mine. Wanted a clean tree. Left them alone and staged only my own files.
