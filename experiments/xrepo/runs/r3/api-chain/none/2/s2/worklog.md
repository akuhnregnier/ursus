# Work log

- **Migration column type (minor).** Ran `alembic revision --autogenerate`. It wrote `sqlmodel.sql.sqltypes.UTCDateTime()`, while the earlier itemevent migration uses `sa.DateTime(timezone=True)`. Wanted the same style. Edited it by hand; `alembic check` reports no difference.
- **Existing test assumed every item is listed (minor).** `test_list_items_default_superuser_sees_all` compared the list count with all rows in `item`. It failed once archive tests left archived rows in the shared test database. Changed its expected total to non-archived items.
- **Frontend client not regenerated (minor, guess).** `.pre-commit-config.yaml` regenerates the frontend SDK when `backend/app` changes. No git hook is installed here and the request says backend only, so I did not run it. The generated client does not yet know the new field, endpoints, parameter or history actions.
- **Open points decided (minor, guess).** Recipients cannot remove their own share of an archived item (409). Missing permission gives 403 before the 409. Archive and restore are recorded in the item's history. Deleting an account still removes its shares on archived items.
