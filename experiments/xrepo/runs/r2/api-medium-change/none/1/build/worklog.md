# Work log

- **JS dependencies not installed** (minor). Tried to export the email template and regenerate the client; there was no `node_modules`, although the workstation notes say dependencies are installed. Ran `bun install --frozen-lockfile` (worked from the local cache).
- **Committed frontend client was stale** (minor). `frontend/src/client` had no item-sharing types or endpoints. The repo's prek hook regenerates it, so this commit's client diff also contains the earlier sharing endpoints.
- **Alembic autogenerate output unusable as is** (minor). It left the new foreign key unnamed (downgrade would fail) and used `sqlmodel...UTCDateTime`, unlike the earlier migrations. Named the constraint, used `sa.DateTime(timezone=True)`, and added deletion of pending rows to the downgrade.
- **No UI for sharing or invitations** (major, open for the owner). The request names API endpoints only and the frontend has no sharing screens, so none were built. The email links to the dashboard, where an invitation cannot yet be seen or accepted.
- **Guesses where the request was silent** (minor). Changing the permission of a pending invitation keeps its expiry and sends no email; `invited_by` falls back to the owner if the inviter's account was deleted; accept/decline return a message; the email shows the deadline in UTC.
