An administrator should be able to pause an account without deleting it. Server only, the web app follows in another change.

- `POST /api/admin/users/{id}/pause` and `POST /api/admin/users/{id}/resume`, for administrators only, both answer with the account. Its data gets `paused` (true or false).
- As long as an account is paused, nobody gets in with it in any way, also not with what was handed out before.
- Everything the person made or planned stays and works as before for everybody else.
- After resuming, the person can use the account as before, also with API tokens from before the pause.

The dependencies are installed for the server, none for the web app. `uv run --frozen pytest -q -p no:logging -n 2 <files>` runs tests, a single file takes seconds. All 4000 tests take more than ten minutes on this machine and CI runs them anyway, so run only the files that matter for your change. The tests of the language model parser (`test_nlp_parser*`), `test_claims_logging` and `test_public_without_native_id_warns_and_stays_confidential` fail here without the network, also before your change. The markdown tools that CI uses are installed too: `sh ci/check-spec.sh main` is what CI runs for the spec.

Commit your work on this branch. Nobody can answer questions in the meantime.
