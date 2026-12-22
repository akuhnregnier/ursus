## U2

- QUEUE-07 / POL-A11Y: back/forward can hide the focused entry; no node says where focus goes. Source: own assumption. Moved it to the pressed filter button (tested under QUEUE-07). Minor.
- REMOVE-03: "former position in the shown list" does not say what happens if the filter changed after the removal. Source: own assumption. The index recorded at removal is applied to the list shown at expiry. Minor.
- FND-APP scaffold (U1): @axe-core/playwright pulled playwright-core 1.66.1 next to @playwright/test 1.63.0, so the first test using axe failed the type check. Source: code. Added an npm override pinning playwright-core to @playwright/test's version. Minor.
- Tooling: after some e2e runs, the next run failed with "Found another Vite preview process" (vite:command-lock). The killed server stayed a zombie in this container, so Vite thought it alive. Removed node_modules/.vite/lock and set webServer.gracefulShutdown (SIGTERM) in playwright.config.ts. Major until found.
- LOOK-01 verification: axe hangs under a paused page.clock (needs timers), and the undo offer must stay during the scan. The test suppresses only the 5000 ms timer instead. Minor.
