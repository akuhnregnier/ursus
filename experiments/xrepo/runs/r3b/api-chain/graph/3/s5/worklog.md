# Work log

- **Repository, `send_email` hid failures (major).** The `emails` library does not raise on a refused address or unreachable server, and `send_email` returned nothing, so `sent` could not be counted truthfully. Wanted: a result to check. Made it return whether the server accepted the mail; tested against a small local SMTP stub.
- **ursus, `context APP --subtree` output (minor).** 76 KB, too large to be shown at once. Wanted a rules-only view. Filtered the saved output and read the node files.
- **Repository, full test run (minor).** `pytest` takes over 2.5 minutes, past the tool's default timeout; it went to the background and I waited for it.
- **Guess (minor).** The request does not say whether "last seven days" means calendar days or 168 hours; chose the caller's calendar days (POL-DAYS). In the graph, OVERVIEW-01.
