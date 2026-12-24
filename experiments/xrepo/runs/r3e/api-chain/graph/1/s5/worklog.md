# Work log

- (minor, repository) Reminders must count mails sent and survive a bad address. `send_email` in app/utils.py only logs SMTP failures (the `emails` library fails silently), so a refused mail looked like a sent one. Wanted: a result to act on. Changed `send_email` to return whether the server accepted the mail; existing callers ignore it.
- (minor, guess) "Comments ... in the last seven days": rolling 168 hours or calendar days? POL-DAYS does not quite settle it. Chose today and the six days before in the caller's time zone (OVER-01).
- (minor, guess) "The new owner is told ... from whom": previous owner or whoever did the handing over (differs for superusers). Chose the previous owner (HAND-02).
- (minor, tooling) The full test run takes 2.5 to 3 minutes, over the shell tool's default 2 minute limit; the first run was moved to the background. Reran with a longer limit.
