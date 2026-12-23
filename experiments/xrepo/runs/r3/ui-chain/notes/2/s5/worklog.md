# Work log

1. **First full test run, lost failure** (minor). I piped `yarn vitest run` through `tail -40`; it reported 2 failed tests but only one was visible (a mistake in my signed-out test). The other was not identified. Wanted: the full output. Did: logged to a file from then on; three full runs passed. My guess is a timing race in my "typed while sending" page test, which I made deterministic (unconfirmed guess).
2. **e2e: browser version mismatch** (minor). `yarn playwright test` wants chromium headless shell 1217; `/opt/pw-browsers` has 1243. Wanted: the repo's e2e command to run as is. Did: ran it with a temporary config setting `executablePath: '/opt/pw-browsers/chromium'` (removed afterwards); 3 passed.
3. **Request left "last comment" open** (minor, guess). "In which somebody else commented most recently" could also mean: any discussion with a recent comment by someone else, even if I replied since. I chose: the last comment is by somebody else.
