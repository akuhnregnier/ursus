An administrator should be able to pause an account without deleting it. Server only, the web app follows in another change.

- `POST /api/admin/users/{id}/pause` and `POST /api/admin/users/{id}/resume`, for administrators only, both answer with the account. Its data gets `paused` (true or false).
- As long as an account is paused, nobody gets in with it in any way, also not with what was handed out before.
- Everything the person made or planned stays and works as before for everybody else.
- After resuming, the person can use the account as before, also with API tokens from before the pause.
