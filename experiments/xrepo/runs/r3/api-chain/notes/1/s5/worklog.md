# Work log

- **minor**: Tried to count sent reminders through `send_email`. The `emails` library does not raise on SMTP failure and `send_email` only logs the response, so failed mails would have counted. Wanted a result or an error. Added an opt-in `raise_on_failure` argument; other callers behave as before.
- **minor**: The full `pytest` run takes just over 120 s, the tool's default timeout, so it was moved to the background. Waited for it; later runs get a longer timeout.
