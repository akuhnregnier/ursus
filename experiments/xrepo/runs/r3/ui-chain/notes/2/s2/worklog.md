# Work log

1. **Stray `cat` hung a command (my mistake)** — minor. A long heredoc script of mine contained `cat > file` with no input; it waited on stdin for 10 minutes until the shell moved it to the background. Stopped it, wrote the remaining test file separately, ran later commands with `</dev/null`.
2. **E2E browser mismatch** — minor. `yarn test-e2e` failed: the project's Playwright (1.59.1) expects `chromium_headless_shell-1217`, the machine has 1243. Wanted the script to run as is. Ran `npx playwright test` with a temporary config pointing `executablePath` at `/opt/pw-browsers/chromium`, then removed it. `test-e2e` also leaves a pm2 mock server running; I deleted it.
3. **Open: does publishing via `Submit` need a dialog?** — minor (guess). The request names publishing as irreversible, but the e2e smoke test (which must keep working) expects `Submit` to create at once. Only publishing a draft asks.
4. **Open: the discard dialog** — minor (guess). The notes named its buttons `Discard`/`Keep editing`; the request wants `Cancel` and the action's name for everything irreversible. Renamed `Keep editing` to `Cancel`.
