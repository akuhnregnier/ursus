# Work log

- (minor) The request says assignee and due day are "set like the title"; DOM-ACCESS says an edit share changes title and description only and that who is in charge is the owner's. Read "like the title" as "through the same POST/PUT" and made both fields owner-only (403 for editors).
- (minor) tests/api/routes/test_api_rules.py pinned ItemUpdate to exactly {title, description}, so adding the fields had to change an existing guard test. It now pins CONTENT_FIELDS.
- (minor) A script of `ursus new` calls failed with `error: no node TZ-01` because a `--link` pointed to a node created later in the script. Reordered and ran the rest; no partial writes.
- (minor) POL-ARCHIVE says nothing about an archived item changes, and lists what account deletion still does; the request's "account goes, assigned to nobody" adds one thing to that list. Changed the constraint by that much.
- (minor) "Their account goes": read as deletion only. Deactivation keeps the assignment, shown as "Former member", consistent with DATA-02 (deactivating removes nothing).
