# Work log

- minor: `send_email` never raises when the mail server refuses or is unreachable (the `emails` library fails silently), so "number of mails sent" could not be counted from it. Read the library source; `send_email` now returns whether the server accepted.
- minor: the request did not mention that a hand-over makes the share list show the new owner addresses they never typed, which conflicts with POL-NAMES. Neither `ursus context` nor `affected` points from ownership to MANAGE-04; I found it by reading the rule. Hid those addresses (column `itemshare.address_known`).
- minor: the full test suite takes about 2m45s, past the 120s default tool timeout; the first run moved to the background.
