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

# Closing the plan, and what we eat most

Two things. Backend only; all paths are below `/api/households/mealplans`.

**Closing.** Some households settle their food budget by the plan and don't want it to change afterwards. `PUT /closed` with `closedUntil` (a date, or `null` to open everything again) closes the household's plan up to and including that day; that takes the permission to manage the household. `GET /closed` returns the same field, to everybody in the household.

On closed days nothing changes any more, for nobody, not even for those who closed the plan, and whichever way it is tried: no meal is added, changed, removed, accepted, moved there or moved away. Such a request is refused with 409, and none of it is carried out, not even the part that concerns open days. A meal planned for a whole week belongs to the day its week starts.

Closed days can still be read and used: they can be copied from, and their meals can be put on the shopping list.

**What we eat most.** `GET /summary` with `start_date` and `end_date` (both required, both included) returns `recipes`: every recipe planned in that time with `recipeId`, `name` and `count` (how many times it is planned), the most frequent first, and by name where the count is the same.

