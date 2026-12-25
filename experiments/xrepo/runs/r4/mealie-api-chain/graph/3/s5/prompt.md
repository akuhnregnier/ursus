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

# Templates, and swapping two days

The last two wishes from the forum for now. Backend only; all paths are below `/api/households/mealplans`.

**Templates.** A household can keep a good week and use it again. `POST /templates` with `name`, `startDate` and `endDate` (both included) saves what is planned on these days and answers 201 with the template (`id`, `name`). `GET /templates` returns `items`, the household's templates by name. `DELETE /templates/{id}` removes one. A name can be used once per household, a second time is refused with 409. A template is a copy: what happens to the plan later doesn't change it. Everybody in the household can use templates.

`POST /templates/{id}/apply` with `startDate` puts its meals into the plan, the first day of the saved stretch on `startDate`, the others after it with the same distance as before. Meal type, title, text, recipe, scale and the order within a day are kept, and whole-week meals stay whole-week meals. The new meals belong to the person who applies it. They go after what is already there; with `replace: true` everything on the days that the template spans is removed first. It answers 201 with `created`, the new entries.

**Swapping.** `POST /swap` with `firstDate` and `secondDate` exchanges the two days: all that is on one, suggestions included, is on the other afterwards, in the same order. Meals for a whole week stay where they are. It answers 200.

