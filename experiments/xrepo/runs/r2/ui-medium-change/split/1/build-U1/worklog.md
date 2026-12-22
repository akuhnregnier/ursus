# Work log: U1 (personal pins in the mocked API)

- **minor** | POL-DISC-CODE, DISC-API-PIN and DISC-PIN-DELETE tests (`yarn vitest run`).
  Wanted: a note that the mock database outlives a test (setup-tests.ts clears only localStorage),
  which matters now that assertions count all `discussionPin` records.
  Got it from: code, after a failing run.
  Did: `drop(db)` in `afterEach` of the pin, pin-delete, write and migration tests.
