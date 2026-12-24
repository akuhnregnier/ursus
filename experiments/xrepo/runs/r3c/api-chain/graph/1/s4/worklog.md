# Work log

- (minor, guess) "Set like the title" vs. POL-OWNER (editors change title and description only). Followed both: same routes, but assignee_id/due_on are owner and superuser only; an editor sending either gets 403.
- (minor, guess) POL-ARCHIVE let account deletion end shares on archived items, but said nothing about assignments. "When their account goes ... assigned to nobody" needs it, so the rule now names assignments too.
- (minor, guess) The request does not say whether a deactivated account "goes". Treated only deletion that way.
- (minor) `alembic revision --autogenerate` rendered an unnamed foreign key, so its downgrade would fail (no naming convention in the models). Named the constraint by hand.
- (minor) The full `pytest` run takes about 2.5 minutes, past my tool's 2-minute default; it moved to the background and `| tail` hid progress.
- (minor) test_editor_can_change_nothing_but_content asserted the exact field set of ItemUpdate, so any new item field fails it. Rewrote that line to try every non-content field as an editor and expect 403.
