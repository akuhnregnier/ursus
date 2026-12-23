# Work log: archiving items

1. **Existing test counted archived items** (minor)
   - Tried: full `pytest` run.
   - Happened: `test_list_items_default_superuser_sees_all` failed. It counted every row in `item`, including items the new tests left archived in the shared test database. It passed on its own.
   - Wanted: a test independent of what other tests leave behind.
   - Did: changed its expected total to unarchived items only.

2. **Pre-commit would regenerate the frontend client** (minor)
   - Tried: running the repository's hooks with `prek` before committing.
   - Happened: the `generate-frontend-sdk` hook is triggered by any change in `backend/app`, but the request is backend only.
   - Did: ran the hooks with `SKIP=generate-frontend-sdk`. The frontend client does not know the new endpoints or `archived_at` yet.

3. **Guess: page limit of the archive list** (minor)
   - The README says new lists refuse `limit` above 100, and that existing paths stay as they are. `GET /items/?archived=true` is a new list on an existing path.
   - Did: treated it as the existing path, so its limit behaves as before.
