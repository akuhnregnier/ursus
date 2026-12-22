# Work log: U1 personal pins (mocked API)

- POL-DISC-CODE vs. existing UI test `discussions-pin.test.tsx` "a user sees Pinned but cannot pin or unpin": the policy says tests of the admin-only rule are rewritten, but the web client still hides the button from a USER and DISC-API-PIN says that is specified separately (DISC-PIN-UI, not in this unit). Got it from: DISC-API-PIN constraint. Did: only changed how the test seeds the pin; its button assertion stays for DISC-PIN-UI to replace. Minor.
