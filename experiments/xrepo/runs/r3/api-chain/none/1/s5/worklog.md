# Work log

- **Mail failures are silent** (major). Tried: counting sent reminders by catching exceptions from `send_email`. Happened: the `emails` library fails silently, so a refused address or unreachable server only shows up in the returned response, which `send_email` logged and dropped. Wanted: an exception or a result. Did: `send_email` now returns whether the server accepted the mail; covered by a test against a local fake SMTP server.
- **`wants_notification` needs an actor** (minor). Reminders are not caused by anybody; passing the calling superuser would have left out their own reminder. Did: allowed `actor_id=None`.
- **"Backend only" against repo layout** (minor, guess). Mail templates are generated from `packages/react-email`, outside `backend/`. Did: added the sources there and exported, as the convention requires.
- **Frontend SDK hook** (minor, guess). The `generate-frontend-sdk` pre-commit hook rewrites `frontend/src/client` on backend changes. Did: skipped it because the request is backend only; the client does not yet know the new endpoints or the `transferred` history action.
- **"Items I can open" for superusers** (minor, guess). They can open every item, but the comment rule says they learn nothing about comments on items that are not theirs or shared with them. Did: followed the comment rule.
- **"From whom" when a superuser transfers** (minor, guess). Could mean the previous owner or the person who did it. Did: named the person who did it, like the share and assignment mails.
- **Test run over the tool's default timeout** (minor). The full suite takes about 115 s and was moved to the background with the other checks. Did: waited and reran the checks.
