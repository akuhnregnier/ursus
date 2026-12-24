# Work log

- **Repository, major:** `app.utils.send_email` never raised when the mail server refused a mail or was unreachable (the library fails silently), and returned nothing. Neither the graph nor the docstring says so. Counting `sent` needed to know, so `send_email` now returns whether the server took the mail.
- **Request/graph, minor (guess):** "the last seven days" could mean 168 hours or calendar days. POL-DAYS speaks of days, so: today and the six before, in the reader's time zone.
- **Request, minor (guess):** "from whom" when a superuser hands over somebody else's item: named the person who did it, as the share and assignment mails do.
- **Graph, minor (guess):** HIST-03 read literally would record 'unshared' when the new owner's share turns into ownership, and nobody loses access there. Recorded 'transferred' and 'shared' only, and said so in HIST-03.
