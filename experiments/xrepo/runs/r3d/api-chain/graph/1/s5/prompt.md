You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# The morning overview, and handing over

Backend only (`backend/`); all paths are below `/api/v1`.

**Overview.** `GET /overview/` tells people in numbers where they stand:

- `items`: items that belong to me or are shared with me
- `overdue`: items assigned to me that are overdue
- `due_this_week`: items assigned to me that are due today or in the six days after
- `new_comments`: comments that others wrote in the last seven days on items I can open

**Reminders.** `POST /overview/reminders` is called by our scheduler every morning, as a superuser (403 for others). Everyone who has items assigned that are overdue or due today gets one mail that lists their titles and days. The answer is `{"sent": <number of mails>}`. If one address causes trouble, the others still get theirs.

**Handing over.** `POST /items/{id}/transfer` with `email` gives an item to somebody else; the owner and superusers can do that. The new owner is told by mail which item they got and from whom. The previous owner keeps it with `edit`. An address that belongs to nobody gives 404, handing it to the one who already owns it 400. The answer is the item.

