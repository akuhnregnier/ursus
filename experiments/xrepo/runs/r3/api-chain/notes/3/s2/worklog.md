# Work log: archive

- (minor) Ran the full test suite: the existing `test_list_items_default_superuser_sees_all` failed. The database is shared by the whole run and the test expects the superuser's count to equal every row in `item`, so archived items left by my new tests broke it. Wanted: per-test isolation. The new module now deletes its archived items after each test. The same test will also fail against a database that already holds archived items.
- (minor) `alembic revision --autogenerate` wrote `sqlmodel.sql.sqltypes.UTCDateTime()`, unlike the earlier migrations. Changed by hand to `sa.DateTime(timezone=True)`.
- (minor) Full test run plus checks in one command exceeded the 120 s foreground limit and moved to the background. Waited for it.
- (minor) `typos` (a pre-commit hook) is not installed, so the spelling check did not run.
