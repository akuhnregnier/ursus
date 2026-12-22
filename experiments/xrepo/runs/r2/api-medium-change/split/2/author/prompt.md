You are the spec author for the project in the current directory. The product owner wrote the request below. Change the existing spec graph so that it describes the state after the request. You write no product code and no tests; other developers implement what you specify.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- The developers do not talk to you or to the product owner. Each gets a brief that ursus generates, the output of `ursus context ID...` for the nodes of one unit, nothing else from you. The graph has to carry everything they need.
- Nobody can answer questions. Where the request leaves something open or contradicts itself, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one or two units. The units are implemented one after the other by different developers in the same working tree. `nodes` holds behaviors, features and foundations only: the rules, decisions, domains and contracts that a unit needs reach it through the links of the graph.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you added, changed and removed, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Sharing becomes an invitation

People complain that items of others appear in their list without being asked. From now on, sharing an item is an invitation, and it takes effect only when the invited person accepts.

- The owner shares as today with `POST /items/{id}/shares` (`email`, `permission`). The answer and the entries of `GET /items/{id}/shares` say in `status` whether the share is `pending` or `accepted`, and in `expires_at` until when a pending one can be accepted (`null` once accepted).
- The invited person sees their open invitations with `GET /invitations/`: `data` and `count`, each entry with `item_id`, `item_title`, `permission`, `invited_by` (the email of whoever shared it) and `expires_at`. They answer with `POST /invitations/{item_id}/accept` or `POST /invitations/{item_id}/decline`, both 200. If there is no open invitation for them: 404.
- Until they accept, they have no access whatsoever: the item is in none of their lists and they can neither read nor change it.
- An invitation lapses after 14 days. A lapsed one is treated as if it had never been sent: it can't be accepted, and the owner can invite the same person again, with a new 14 days. The same after a decline.
- The owner can withdraw an invitation the same way they end a share.
- The email now says that it is an invitation and until when it can be accepted. One email per invitation.
- Everything that is shared today stays shared, nobody has to accept anything afterwards.

Changing the permission of an accepted share works as today and needs no new consent.

