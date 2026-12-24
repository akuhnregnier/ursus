# Work log

- **Request vs. graph (guess, major).** The request says `assignee_id` and `due_on` are "set like the title"; editors can set the title, but `POL-OWNER` says who is in charge is up to the owner and superusers. Read "like the title" as the same endpoints, not the same rights: owner/superuser only, `due_on` included. Recorded in `TASK-01`.
- **Request silent (guess, minor).** Deactivated assignees: cannot be newly assigned, existing assignments stay (as shares do). "Their account goes" read as deletion.
- **Tool timeout (minor).** The full `pytest` run takes over 2 minutes, past the default command timeout, and ran on in the background. Waited for it.
- **Shared test state (minor).** The suite shares one database and superuser, so a "superuser has no tasks" assertion passed alone and failed in the full run. The test now promotes a fresh user.
