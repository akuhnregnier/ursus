# Work log

- [major] The new name rule meets the frontend: the admin user table and "Edit user" dialog use other people's `email` (the dialog requires a valid one). The request forbids showing it and the graph (POL-BACKEND) forbids editing `frontend/`. Wanted: a frontend change in the same step. Did: backend returns `email: null` plus `name`; reported it to the owner.
- [minor] POL-BACKEND says existing tests keep passing unchanged, but the request changes what some assert (user emails, sharer in the share mail) and history needs the acting user in `crud.set_item_share`. Did: changed those tests and narrowed that sentence; listed in the commit.
- [minor] "One exception: the list of shares" does not say whether the POST on the same address, which echoes the typed email, counts. Guessed it does.
- [minor] Starlette's TestClient raises UnicodeDecodeError on a latin-1 response header (name with an umlaut in the preview's subject header). Did: header is ASCII with `?` for other characters.
- [minor] My mutation loop over the test suite ran past the 120 s foreground limit and moved to the background; waited for it.
