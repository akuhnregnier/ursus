# Work log

- **Mail failures are invisible (repository), major.** The reminders must count sent mails and survive a bad address. `send_email` returned nothing, and the `emails` library reports a refused recipient in its response instead of raising, so a try/except alone would have counted refused mails as sent. Changed `send_email` to return whether the server took the mail; checked against a throwaway local SMTP server that refuses one address.
- **Guess: "items I can open" for superusers, minor.** A superuser can open every item, but POL-COMMENT-PRIVACY forbids counting others' comments. Counted own and shared only.
- **Guess: "last seven days", minor.** Read as seven calendar days in the caller's time zone (POL-DAYS), not the last 168 hours.
- **Guess: "from whom" when a superuser hands over, minor.** The mail names both the previous owner and who did it.
- **Guess: POL-MAIL and reminders, minor.** "Nobody gets a mail about something they did themselves": the superuser running the reminders still gets their own.
- **Graph context for new features, minor.** POL-BACKEND, DOM-ACCESS and DEC-ACCESS are linked to individual features, not the root, so new features are not bound by them until linked. Linked them by hand.
- **Existing route guard, minor.** `test_frozen_covers_the_writing_routes` failed on the new transfer route, as intended. Added the route to it and to the frozen-item test.
