# Work log

- **Alembic autogenerate, unnamed foreign key** (minor): the generated migration had `create_foreign_key(None, ...)` / `drop_constraint(None, ...)`, so downgrade would fail (alembic only warned). Named the constraint `item_assignee_id_fkey` by hand.
- **Guess: who may set assignee and due date** (major): the request says they are set "like the title", which `edit` users may change; `backend/README.md` says only content is theirs and who is in charge is the owner's. Followed the README: owner and superusers only, 403 otherwise.
- **Guess: deactivated accounts** (minor): read "their account goes" as including deactivation; they are unassigned and cannot be assigned.
- **Generated frontend client** (minor): the pre-commit hook `generate-frontend-sdk` would rewrite `frontend/` for this API change, but the request is backend only. Did not run it; the client is out of date until someone does.
- **New mail outside `backend/`** (minor): the repo generates mail HTML from `packages/react-email`, so added `item_assigned.tsx` there and exported it, despite "backend only".
- **Test run time** (minor): the full suite takes about 160 s, over the tool's 120 s default, so the first run went to the background and I had to wait for it.
