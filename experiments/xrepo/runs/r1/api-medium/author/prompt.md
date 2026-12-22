You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Share items with other users

Today an item is visible only to its owner (and to superusers). Owners want to share single items with colleagues. Backend only (`backend/`); the frontend follows later. All paths are below `/api/v1`.

- `POST /items/{id}/shares` with `email` and `permission` (`view` or `edit`) shares the item with the user who has that email and returns the share (`item_id`, `user_id`, `email`, `permission`). Sharing again with the same person changes their permission instead of adding a second share. Sharing with the item's owner is refused (400). An email that belongs to nobody, or to a deactivated account, gives 404.
- `GET /items/{id}/shares` lists an item's shares in the usual `data`/`count` shape.
- `DELETE /items/{id}/shares/{user_id}` ends a share.
- Only the owner and superusers manage shares. The one exception: people can remove themselves from an item that was shared with them.

People with `view` can read the item. People with `edit` can also change it. Neither can delete it or share it on.

`GET /items/` must keep behaving exactly as it does now for existing clients. A new `scope` parameter widens it: `shared` returns only items others shared with me, `all` returns my own and the shared ones together. Paging and `count` have to be right for every scope.

Every item the API returns says what the caller may do with it, in a new field `access`: `owner`, `edit` or `view`.

When an item is shared with someone for the first time they get an email naming the item and who shared it. Changing the permission later sends nothing. A mail problem must never make the sharing itself fail.

Shares disappear together with the item or with either person's account. Existing databases have to be migrated, and the migration must be reversible.

