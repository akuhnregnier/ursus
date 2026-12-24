# Work log

- (minor, repo) Reminders must count sent mails and survive a bad address, but `app.utils.send_email` returned nothing and the `emails` library swallows SMTP errors. Read the library source; `send_email` now returns whether the server accepted the mail.
- (minor, guess) "The last seven days" of new comments: chose calendar days in the reader's time zone (POL-DAYS) over a rolling 168 hours.
- (minor, guess) POL-MAIL only knew mails with an actor (and the test mail). Decided the reminder has no actor, so the calling superuser gets their own; edited the policy.
- (minor, repo) `test_names.py` lists every request schema with an `email` field by hand; the graph does not point to it, so it showed up only in the full test run. Added `ItemTransfer`.
