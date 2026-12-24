# Work log

- (major, guess) The request says assignee_id/due_on are "set like the title"; edit shares may set the title, but POL-OWNER says who is in charge of an item and anything added to items is the owner's. Wanted: an explicit answer on who may set them. Did: owner and superusers only; "like the title" read as same requests and null/unsent handling.
- (minor, guess) "Their account goes" does not say whether deactivation counts. Did: only deletion unassigns.
- (minor) `test_owner_only_beyond_title_and_description` pins the exact fields of ItemUpdate, so it failed on the new fields. Did: extended it to prove edit users cannot set them.
- (minor) The full test suite takes about 2 minutes, longer than the shell's default timeout; the first run was cut off with no output (piped to tail). Did: reran to a log file with a longer timeout.
- (minor) `email export` rewrites every mail template. Did: exported to a temporary directory and copied only item_assigned.html.
