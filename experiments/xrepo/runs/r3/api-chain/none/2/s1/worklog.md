# Work log

- **major** (guess): The request says nobody's email is shown to others, with one exception (share list). The admin user endpoints return emails, and the frontend admin table and edit form use them. Wanted: a statement on whether superuser user management is covered. Did: followed the rule literally (`email` is null for others, `name` added; `full_name` is null for deactivated others). The admin Email column will be empty and the edit form asks for an email before saving.
- **minor**: `alembic revision --autogenerate` wrote `sqlmodel.sql.sqltypes.UTCDateTime()`; earlier migrations use `sa.DateTime(timezone=True)`. Edited the generated file to match; `alembic check` is clean.
- **minor**: A single command running the migration round trip, checks and pytest passed the 120 s tool timeout and went to the background. Waited for it.
