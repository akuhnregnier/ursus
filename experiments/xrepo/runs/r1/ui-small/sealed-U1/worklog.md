# Worklog (U1)

- U1 / DEC-UI: the page structure includes a filter ("Show": All/Unread/Read), an undo area and "Nothing here", but their behaviors (QUEUE-06, REMOVE-01) are only dependency text or named, not part of this unit. Source: own assumption. Did: left out filter, undo area and "Nothing here"; a later unit adds them.
- U1 / QUEUE-01: checkbox and remove button have no behavior here ("only the controls themselves are built"). Did: the checkbox shows the saved read state and cannot be changed; the button does nothing.
- U1 / DEC-LAYOUT: lists "restore" and "filtering" among the domain functions, but no node in this unit says how they behave (REMOVE-01/undo is absent). Source: nowhere. Did: not implemented. Toggle read and remove are implemented in src/domain/queue.ts (DOM-QUEUE tests need them), not wired to the UI.
- U1 / QUEUE-03: expects state to survive after marking read/unread and removing, which the UI cannot do yet. Did: the reload test seeds a read entry into localStorage; removal after reload is not tested end to end.
- U1 / brief rules: asks to run "the repository's own lint and type checks", but the repository was empty and FND-APP defines no lint. Source: nowhere. Did: added `npm run typecheck` (also part of build); no linter.
- U1 / FND-APP: @playwright/test pinned to the globally installed 1.63.0 did not type-check with @axe-core/playwright (which resolved playwright-core 1.66.1). Source: code. Did: used @playwright/test 1.66.1 with executablePath /opt/pw-browsers/chromium.
- U1 / FND-APP: the first `npm run test:e2e` failed because port 4173 was already held by a process not visible from this workspace. Did: left it alone, reran once the port was free.
- U1 / FND-APP: one rerun of test:e2e right after a passing-port check failed on Vite's preview lock (PID 721, later defunct; started during my own test runs, so probably a leftover preview). Did: reran after it had exited; all 20 tests passed on the committed code.
