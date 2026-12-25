# Work log

- (minor) Graph: POL-BACKEND is linked to single features, not to APP, so the two new features were not bound by it. `ursus context --since HEAD --titles` showed "binds only DM-EVENT"; linked it by hand.
- (major) Repository: `send_email` returned nothing, and the `emails` library does not raise when the server refuses a mail, so "how many were sent" could not be counted. Read the library source and made `send_email` return whether the mail was accepted.
- (minor) Repository: the full `pytest` run takes close to 3 minutes, over the default 2 minute command timeout; it moved to the background.
- (guess) "New comments in the last seven days": took calendar days of the caller (POL-DAYS), not 168 hours.
- (guess) "From whom": took the person who did the handing over (also a superuser), not the previous owner.
- (guess) The reminder is also sent to the superuser who triggers it (POL-MAIL "about something they did themselves" read as not applying).
