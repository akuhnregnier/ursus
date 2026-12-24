# Work log

- [major, guessed] "Never show anybody's email" vs. the superuser user endpoints (GET /users/, GET/PATCH /users/{id}), which the frontend admin pages use. Wanted: the owner's word on whether admins are meant. Followed the request literally: `email` is "" for others, new `name` field. The frontend's Edit User form requires a valid email, so it now cannot be saved for another user without typing one; frontend/ is out of scope.
- [minor] POL-BACKEND says "Existing tests keep passing unchanged", but three existing tests asserted addresses that the request forbids. Changed those three and narrowed the rule by one clause.
- [minor] The graph had no root, so there was nowhere to put rules for the whole product. Created feature APP and made it the root.
- [minor] `ursus context --checks` prints some verifications as raw JSON ({"command":..,"cwd":..}) and others as ready commands. Wanted: one form. Read the JSON by hand.
- [minor] My first lock test did not exercise the lock (the ON CONFLICT insert already waits for an open update); noticed by removing the lock, rewrote the test.
