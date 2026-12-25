# Work log

- **Guess (major): do superuser user endpoints count as "showing an address to somebody else"?** The request says never, with one exception; the frontend admin page and an existing test rely on `email` there. Followed the request: `email` is null for other users unless typed in that request. Changed one assertion in `test_get_existing_user_as_superuser`.
- **Guess (minor):** POST /items/{id}/shares still returns the address the caller just typed (not literally "the list"; an existing test and the response model expect it).
- **Guess (minor):** deactivating an account is not a history event; deleting one records `unshared` per share.
- **Graph (minor):** POL-BACKEND said "Existing tests keep passing unchanged", which this request cannot satisfy (names instead of addresses, a new required argument on `set_item_share`). Reworded.
- **Graph (minor):** the graph had no root, so there was nowhere to hang rules for the whole product. Added feature APP and made it the root.
- **Repo (minor):** `mypy` and `ty` need different ignore comments for the narrowed `UserPublic.email` override.
