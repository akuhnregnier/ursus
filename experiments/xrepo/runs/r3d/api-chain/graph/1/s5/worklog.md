# Work log

- (minor, guess) The request says new_comments counts comments "on items I can open". Superusers can open every item, but POL-COMMENT-PRIVACY says they learn nothing about comments on items they are not members of. Counted member items only.
- (minor, guess) "Last seven days" is open. POL-DAYS points to calendar days of the reader (today and the six before).
- (major, repo) `send_email` cannot tell that a mail failed: the `emails` library fails silently and returns a response that was only logged. A `sent` count built on it would include failures. It now returns True/False; other callers ignore the value, so their behaviour is unchanged.
- (minor, repo) `test_tasks.py` patches `app.api.routes.tasks.datetime`. Moving "today for this user" into crud broke 6 tests; I reverted that and `overview.py` has its own two-line `today_for`.
- (minor, ursus) `ursus edit ID --drop-verification X` refuses to drop the only check, and I wanted to replace it. Added the new one first, then dropped the old one.
- (minor, repo) `-k overview` selects every test in `test_overview.py` because it matches the module name, so it was a poor filter for one of two nodes. Used `-k 'not reminder'`.
- (minor, environment) Two commands reported that the kernel killed a process for lack of memory. Their own output was complete and the later full test run passed; I do not know which process it was.
