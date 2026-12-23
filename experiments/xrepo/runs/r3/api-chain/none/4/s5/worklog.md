# Work log

- **`send_email` hid delivery failures** (major). Tried: counting sent reminders as calls that did not raise. Happened: the `emails` library fails silently, so a refused address or unreachable server only shows in the returned response, which `send_email` logged and dropped. Wanted: an error or a result. Did: `send_email` now returns whether the server took the mail.
- **Client generation versus "backend only"** (minor). `.pre-commit-config.yaml` regenerates `frontend/src/client` on backend changes (no hook is installed here). Did: left the frontend alone, as the request and the previous commit do. The client needs regenerating when the frontend picks these endpoints up.
- **Email templates live outside `backend/`** (minor). The request says backend only, but the HTML in `backend/app/email-templates` is generated from `packages/react-email`. Did: added the two sources there and ran `bun run email:export`.
- **Guess: "items I can open" for superusers** (minor). They can open every item but, per the note on `Comment`, may not learn about others' comments. Did: count only comments on own and shared items.
- **Guess: "from whom" on a handover** (minor). When a superuser hands over somebody else's item, this could mean the superuser or the previous owner. Did: name whoever did it, as share mails do.
