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

# Who does what by when

Items turn into tasks: someone should be responsible for them, by a certain day. Backend only (`backend/`); all paths are below `/api/v1`.

- Items get `assignee_id` and `due_on` (a date). Both are `null` at first and are set like the title, with `POST /items/` and `PUT /items/{id}`; `null` clears them. In answers there is also `assignee_name`.
- An item can be assigned to its owner or to somebody who has it shared with `edit`. Anyone else is refused with 400. When the assignee loses that access, or their account goes, the item is assigned to nobody.
- Someone who gets an item assigned is told by mail, with its title and the day it is due.
- `GET /tasks/` lists the items assigned to me, in the usual `data`/`count` shape with `skip` and `limit`, the earliest due first and those without a date last. Each entry is the item as elsewhere, plus `overdue`.

**Days.** Our people sit between Honolulu and Auckland, and a day doesn't start everywhere at once. There is a new setting `time_zone` in `/users/me` (a name such as `Pacific/Auckland`, `UTC` at first; an unknown one is refused with 422). When we speak of a day, we mean the day where the person is who gets to see it: an item is `overdue` when its `due_on` is before today over there.

