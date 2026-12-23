# Work log

- [minor] Ran the Playwright smoke test as a regression check. Its first run failed: "Something went wrong!" after clicking View. It passed on the base code, then passed 5 times in a row with the change, also with `node_modules/.vite` cleared. Cause not found; I suspect the first dev-server start, but have not shown it. The repo's `yarn test-e2e` needs pm2 and a download-free browser path, so I used a temporary Playwright config (removed again).
- [minor] Request vs. graph: "everything that can't be taken back asks first, with a Cancel button" conflicts with FORM-DISCARD (`Keep editing`). Decided: the button is now `Cancel`.
- [minor] Guess: whether `Submit` in the create form (publishes at once, can be deleted) counts as "can't be taken back". Decided no; only publishing a draft asks.
