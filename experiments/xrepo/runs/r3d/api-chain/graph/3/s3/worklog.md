# Work log

- **Guessed, major.** POL-HISTORY (everything is recorded, and superusers can read histories) meets the request's "a superuser learns nothing about comments". Kept both: comment events are recorded, and left out of the history (and its count) for a superuser without ownership or share.
- **Guessed, major.** The request's condition ("unless ... shared with them") leaves open that a superuser shares an item with themselves (MANAGE-01) and then reads its comments. Left as is, noted in POL-COMMENT-PRIVACY and reported.
- **Guessed, minor.** "Nobody gets a mail about something they did themselves" vs. the superuser's test email to their own address: treated as a mail asked for, so sent unless switched off (NOTIFY-02).
- **Repository, minor.** The request says backend only, and POL-BACKEND says so too, but MAIL-01 and the repo keep email template sources in `packages/react-email/`. Edited the sources there and exported, rather than hand-editing the HTML.
- **Repository, minor.** `test_item_history.py::test_migration_leaves_existing_items_without_history` broke because it reloads a user while at an older schema; changed its setup only, as POL-BACKEND allows.
- **Tool, minor.** `ursus context ID... --rule-titles --checks` is refused (the two flags exclude each other). Ran the check commands from the node files instead.
- **Tool, minor.** `typos` (a pre-commit hook) is not installed here, so it was not run.
