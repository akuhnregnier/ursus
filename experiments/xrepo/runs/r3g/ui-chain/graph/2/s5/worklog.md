# Work log

- **Test database is not reset between tests** (minor). Tried: asserting on all comments of `db`. Happened: comments of earlier tests in the same file were there; `resetDb` in `setup-tests.ts` only clears localStorage. Wanted: an empty db per test. Did: filtered by discussion id.
- **A loading button changes its accessible name** (minor). Tried: waiting until the button 'Send' is gone. Happened: it passed while the request was still running, because the spinner adds to the name; a mutation run exposed the weak test. Did: match `/Send/` and wait for the refusal message first.
- **e2e tests cannot run here** (minor). Tried: `yarn playwright test`. Happened: the repo's Playwright wants chromium_headless_shell-1217, which is not installed; `pm2`, used by `yarn test-e2e`, is not on PATH either. Wanted: the smoke test. Did: drove the preinstalled Chromium against `yarn dev` with a throwaway script (register, seed, reply, leave guard).
