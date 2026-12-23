# Work log

1. **`send_email` hides delivery failures** (major)
   - Tried: counting reminder mails by the `send_email` calls that did not raise.
   - Happened: the `emails` library fails silently; a refused address or an unreachable server only shows in the response, which `send_email` just logged.
   - Wanted: an exception or a return value.
   - Did: `send_email` now returns whether the server took the mail; `sent` counts those. Covered by a test with a local stub SMTP server. Other callers ignore the value, as before.

2. **Mail templates live outside `backend/`** (minor)
   - Tried: keeping to "backend only".
   - Happened: the backend's HTML templates are generated from `packages/react-email/`, and its Node packages were not installed.
   - Did: added two `.tsx` sources there, ran `bun install --frozen-lockfile --filter emails` (lockfile unchanged) and `bun run email:export`.

3. **Full test run is slower than the default command timeout** (minor)
   - Happened: `pytest` took 4m24s; the command was moved to the background after 120s.
   - Did: waited for it.

4. **Guess: frontend client not regenerated** (minor)
   - The pre-commit config regenerates `frontend/` when `backend/app` changes, but the request is backend only and no git hook is installed here.
   - Did: left `frontend/` alone. The client needs `scripts/generate-client.sh` before the frontend can use the new endpoints.
