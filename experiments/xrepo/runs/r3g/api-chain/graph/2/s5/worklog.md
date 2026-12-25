# Work log

- minor: `send_email` never raised on an SMTP refusal (the `emails` library fails silently), so "number of mails sent" could not be counted. Read the library source; `send_email` now returns whether the server took the mail.
- minor: `ty check app` together with the test run exceeded the 120 s default tool timeout; it finished in the background.
- minor (guess): "comments in the last seven days", "from whom", and what archived items mean for comment counts were open; decisions are in the commit body and in OVER-01 / XFER-02.
