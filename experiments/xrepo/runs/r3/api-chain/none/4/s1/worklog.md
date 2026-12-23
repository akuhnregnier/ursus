# Work log

- **Guess, major.** "Never show anybody's email address to somebody else" versus the superuser user-management endpoints, which the frontend uses to list and edit accounts by email. The request names one exception only, so I applied the rule there too (`email: null` for other users). The frontend (out of scope) needs a follow-up.
- **Guess, minor.** The answer to `POST /items/{id}/shares` still carries the address: the caller just typed it, and it is an entry of the share list.
- **Guess, minor.** Deactivating an account or making someone superuser is not an item history event; removing shares by deleting an account is (`unshared`).
- **Tooling, minor.** `ty` rejects making the inherited `email` optional in `UserPublic`; mypy's ignore comment does not cover it. Wanted one suppression; added a second, `ty`-specific one.
