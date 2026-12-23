# Work log

- (minor) Repository: `app.utils.send_email` returned nothing, and the mail library does not raise when the server refuses a mail, so failures could not be counted for `{"sent": n}`. Wanted a result; made it return whether the server took the mail.
- (minor) Repository: the full `pytest` run takes about 3 minutes, longer than my shell's default timeout of 2 minutes; the first run moved to the background. Reran with a longer timeout.
- (minor) Guess: "from whom" in the handover mail could be the previous owner or whoever did the handover (they differ for superusers). Chose the previous owner; MAIL-01 names the caller for shares.
- (minor) Guess: "the last seven days" read as seven calendar days in the reader's zone (DOM-DAYS), not 168 hours.
