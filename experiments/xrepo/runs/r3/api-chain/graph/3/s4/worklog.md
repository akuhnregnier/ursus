# Work log

- **Request vs. graph: who sets assignee and due date** (major, guess). The request says both are "set like the title"; `DOM-ACCESS` says `edit` covers title and description only, and names "who is in charge of it" and anything added later as owner-only. I followed the graph: owner/superuser only; an edit recipient gets 403. To reverse: the check in `crud.update_item`, `TASK-01`, `DOM-ACCESS`.
- **"Their account goes"** (minor, guess). Unclear whether deactivation counts. Only deletion unassigns (deactivation ends no share either); a deactivated account cannot be newly assigned.
- **`ursus new` required flags** (minor). The ursus-author skill points to `ursus new --help` for per-type required flags; the help does not say which types require what. `data_model` was refused for a missing `--verification`; my script stopped half way and I reran the rest.
- **`ursus affected` after a graph-wide policy** (minor). A new policy constraining `APP` lists every node as "not edited, but bound"; I relied on the full test run instead of reading each one.
- **Full test suite runtime** (minor). The first run took about 4 minutes, over the shell's default 2 minute timeout, and went to the background.
- **Alembic autogenerate** (minor). Rendered the new foreign key without a name, so the downgrade would fail; named it by hand.
- **Time zone data** (minor, guess). Zone names come from the system's zone database via `zoneinfo`; I did not add the `tzdata` package and could not check the Docker image (no Docker).
