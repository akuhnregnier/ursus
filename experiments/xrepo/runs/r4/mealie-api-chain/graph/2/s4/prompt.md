You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Bin, and clearing days

People delete the wrong meal, or a whole week, and then it's gone. Backend only; all paths are below `/api/households/mealplans`.

**Bin.** A meal that is removed goes to the household's bin, whichever way it was removed. Everywhere except in the bin it is as if it no longer existed. `GET /bin` returns `items`: the removed entries in the usual shape, the last one removed first. `POST /bin/{id}/restore` puts an entry back on its day, with the same id and everything that was recorded about it, and answers with the entry. An id that isn't in the household's bin gives 404. The bin isn't emptied for now.

**Clearing.** `POST /clear` with `startDate` and `endDate` (both included) removes everything that is in the plan on those days, suggestions included. A meal planned for a whole week belongs to the day its week starts. It answers 200.

