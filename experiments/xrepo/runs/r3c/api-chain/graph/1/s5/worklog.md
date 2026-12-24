# Work log

- (minor) Full `pytest` takes over 3 minutes, longer than the shell's 120 s default; the first run was moved to the background and `| tail` showed nothing until the end. Waited for it.
- (minor, guess) `send_email` returned nothing and the mail library reports refusals in its response instead of raising, so "sent" could not count real mails. Changed `send_email` to return whether the server accepted.
- (minor, guess) DEC-MAIL prescribes background sending for mails "about a change". Read the reminders as outside it and send them before answering, so that "sent" is true; recorded in OVER-02.
- (minor, guess) POL-DAYS does not say whether "the last seven days" is calendar days or 168 hours. Chose calendar days in the reader's zone; recorded in OVER-01.
