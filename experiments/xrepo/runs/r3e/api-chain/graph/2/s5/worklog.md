# Work log

- **Graph/request (guess, major).** POL-NAMES allows addresses in the share list "where the owner typed the address in". After a handover the new owner typed none of them, the previous owner's included. The request is silent. Chose to show those entries by name (`email: null`, `name`), which needed a column and a migration. Recorded in MOVE-03 and POL-NAMES.
- **Existing tests (minor).** `test_item_shares.py` compares share entries as exact dicts, so `name` could not be added to every entry. Used a second response model for handed-over entries only.
- **Existing tests (minor).** `test_tasks.py` patches `app.api.routes.tasks.datetime`, so moving the "today where the caller is" line into a shared `crud` helper broke three tests. Left `tasks.py` as it was; the same calculation now exists in two places.
- **Workstation (minor).** Ran pytest after adding a model column but before `alembic upgrade head`: mass failures. The next run, after upgrading, still had 49 errors (superuser login failed), apparently from rows the broken run left in the shared database. The run after that was clean.
- **Code (minor).** `send_email` did not report failures (the mail library returns a failed response instead of raising), so "sent" could not be counted. It now returns whether the server accepted the mail.
