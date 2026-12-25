# Work log

- **Repository: `send_email` hides refused mails** (major). The reminders answer needs the number of mails sent, but `app.utils.send_email` returned nothing and the `emails` library fails silently, so a refused address looked like success. Wanted: a result or an exception. Did: `send_email` now returns whether the server accepted the mail; tested against a small local SMTP stub.
- **Graph: backend rule not inherited from the root** (minor). The new features HANDOVER and OVERVIEW were not bound by POL-BACKEND, because it is linked feature by feature instead of to the root APP. `ursus context --since HEAD --titles` showed it; linked both.
- **Tooling: full test run takes about 140 s** (minor), more than the default 120 s command timeout; it moved to the background.
