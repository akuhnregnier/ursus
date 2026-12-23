# Work log

- **Archived-item guard test** (minor): `test_no_route_changes_an_archived_item` failed for the new comment routes because its shared body had no `text` and it did not fill `{comment_id}`, so they answered 422. I wanted it to pick up new routes by itself. Added both to the test; its assertions are unchanged.
- **History rule vs. privacy** (minor, guess): the README says everything done to an item is recorded in its history, which superusers can read; the request says they must not learn of comments. I record comment events and hide them from superusers outside the item.
- **Email templates** (minor): "backend only", but the templates in `backend/app/email-templates` are generated from `packages/react-email`, so I edited the sources there (after `bun install`) and re-exported.
- **typos hook** (minor): the pre-commit config runs `typos`, but it is not installed (`uv run typos`: No such file or directory). That check was not run.
