## Work log
- Ran `npx prettier --write src`; it also reformatted the untouched src/index.css (the repo's own file is not prettier-clean). Restored it with git checkout. minor.
- A new test counted all comments and got other tests' rows too: the mocked db keeps data between tests of one file (resetDb only clears localStorage). Counted relative to before instead. minor.
