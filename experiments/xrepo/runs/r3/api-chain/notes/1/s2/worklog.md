# Work log

- **Guess (major):** the request does not say whether a recipient may still remove their own share on an archived item, or what account deletion does to its shares. Decided: removing one's own share is a change, so 409; account deletion still works and removes the shares (recorded as `unshared`).
- **Guess (minor):** `GET /items/?archived=true` could count as a new list (cap of 100 required). Treated it as the existing endpoint with a filter, so no cap.
- **Tooling (minor):** the full `pytest` run takes about 2.5 minutes, past the shell's default 120 s timeout; it was moved to the background. Ran later runs with a longer timeout.
- **Repo (minor):** `alembic revision --autogenerate` emitted `sqlmodel.sql.sqltypes.UTCDateTime()` where earlier migrations use `sa.DateTime(timezone=True)`. Edited by hand; `alembic check` passes.
