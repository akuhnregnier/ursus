# Work log

1. **Who may set `assignee_id` and `due_on`** (guess, major). The request says they are "set like the title", which people with `edit` can change. `backend/README.md` says everything but title and description, including who is in charge, is up to the owner and superusers. I wanted the request to say which. I followed the README for both fields: an editor who changes them gets 403, sending them back unchanged is accepted.
2. **Deactivated accounts** (guess, minor). "Their account goes" could mean deletion only. I also unassign on deactivation and refuse inactive assignees. Reactivating does not reassign.
3. **History of automatic unassignment** (guess, minor). Recorded as `changed`, by whoever took the access or account away.
4. **Alembic autogenerate** (tool, minor). It rendered the new foreign key without a name, so the downgrade would have failed. I named it `item_assignee_id_fkey` by hand and ran upgrade, downgrade, upgrade.
5. **"Backend only" and the mail** (guess, minor). Mail templates are generated from `packages/react-email/`, so I added the source there and exported it.
6. **Frontend client** (guess, minor). The pre-commit config regenerates it on backend changes. I did not run that: the request is backend only and earlier backend commits left `frontend/` alone.
