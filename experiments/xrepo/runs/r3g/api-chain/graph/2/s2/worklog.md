# Work log: archive

- (major) HIST-04's check ran `alembic downgrade -1`. With any newer migration it only undoes that one, so the check passes without testing the itemevent downgrade. Wanted: a fixed target revision. Changed it to `downgrade c7da77eb8a43`; the new ARCH-03 names its target the same way.
- (minor) `test_list_items_default_superuser_sees_all` counts every row of `item`. It passed alone and failed in the full run, because the session-wide test database then holds archived items. The request contradicts that count, so the test (and the matching assert of ITEM-05) now counts unarchived items.
- (minor) `alembic revision --autogenerate` wrote `sqlmodel.sql.sqltypes.UTCDateTime()`, unlike the earlier migrations. Replaced it by `sa.DateTime(timezone=True)`; `alembic check` is clean.
- (minor) POL-BACKEND and DEC-ACCESS do not reach a new feature under the root (POL-BACKEND reads "for the sharing work"). `ursus context --since HEAD --titles` showed it; linked both to ARCHIVE by hand.
- (minor, guess) POL-NEW-API wants new parts of the API to cap lists at 100. Read `GET /items/?archived=true` as the existing address, which keeps its limit handling; written into ARCH-02.
