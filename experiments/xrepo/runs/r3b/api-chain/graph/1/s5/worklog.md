# Work log

- minor, repo: `send_email` only logged SMTP failures and returned nothing, so "how many mails were sent" could not be answered. It now returns whether the server took the mail; other callers ignore it as before.
- minor, guess (graph vs request): "comments on items I can open" versus POL-PRIVATE-COMMENTS (superusers can open every item but learn nothing about comments). Followed the policy; recorded in OVER-01.
- minor, repo: the test helper `Person(..., email_notifications=False)` is accepted and silently ignored (UserCreate has no such field). Two new tests failed for that reason; added `switch_mails_off` in tests/utils/user.py.
- minor, tooling: the full test suite takes about 150 s, longer than the shell tool's default 120 s limit, and looked like a hang at first.
