# Work log

- **major, repository vs request.** The names rule ("never show anybody's address to somebody else") reaches the superuser user-admin responses, which the frontend admin page reads and edits. The request also says existing addresses stay because the frontend depends on them. Wanted: a word on user administration. Did: followed the names rule (`email` is null for other users, new `name` field). The admin table will show an empty email column, and its edit dialog requires an address, so it needs a frontend change.
- **minor, graph vs request.** POL-BACKEND said existing tests keep passing unchanged. One test asserted that a superuser sees another user's address, two asserted the address in the share mail, and one calls `crud.set_item_share`, which now needs an actor. Did: changed those assertions and that call, and reworded the rule.
- **minor, graph.** The graph had no root, so a rule for "everything we add" had nothing to hang on. Did: added feature APP, made it the root, and moved POL-BACKEND to it.
- **minor, ursus.** `context --checks` prints the DEC-ACCESS check as a raw JSON "observation" object, not as readable text. Read it and checked by eye.
- **minor, tooling.** `alembic revision --autogenerate` wrote `sqlmodel...UTCDateTime()`, unlike the earlier migration. Replaced it by hand with `sa.DateTime(timezone=True)`; `alembic check` is clean.
