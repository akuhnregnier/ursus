# Work log

- (guess, major) The request says an archived item allows only restore and delete; DOM-ACCESS/MANAGE-06 say any user may remove their own share. Both cannot hold. Followed the request: 409 for recipients too; DOM-ACCESS and MANAGE-06 reworded, listed under Open decisions.
- (guess, minor) The request does not mention history; POL-HISTORY covers "whatever is added later", so archive/restore record `archived`/`restored`.
- (guess, minor) Open: whether a request that would change nothing on an archived item (same title, same permission) is 409 or 200. Chose 409.
- (guess, minor) Open: account deletion ends shares on archived items. Kept (DATA-02 requires it).
- (repo, minor) The full test run passed although an existing superuser listing test counted all rows: the migration test ran first and reset `archived_at` by dropping the column. Test updated to count unarchived rows; also run without the migration test.
- (tooling, minor) Mutation-testing the migration downgrade left my database stamped one revision back with the column present; fixed with `alembic stamp head`.
- (repo, minor) test_records_share_made_without_actor_as_the_owners failed once in a full run: its helper events_of has no ORDER BY but the test takes the last row. Added order_by(created_at).
