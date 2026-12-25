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

# Shopping for the plan

People go through the week's plan and put every recipe on the shopping list by hand. One call should do it. Backend only; all paths are below `/api/households/mealplans`.

**Onto the list.** `POST /shopping` with `startDate`, `endDate` (both included) and `shoppingListId` puts the ingredients of all recipes planned for these days on that shopping list, each as often as the entry's recipe scale says. A meal planned for a whole week belongs to the day its week starts, as with copying. Entries without a recipe are passed over. It answers 200 with `mealCount`, see below. A shopping list that doesn't exist or belongs to another household gives 404.

**Nothing is bought twice.** An entry whose ingredients went on a list this way is `bought` from then on (a new field on every entry), and later calls leave it out, for whichever list. Only this sets the field; clients can't, and changing an entry in some other way doesn't lose it. A meal that is newly put into the plan hasn't been bought yet, however it got there, so copies of bought meals aren't bought.

**Long periods.** Copying takes at most 31 days at once, because longer ones have brought small servers to their knees. The same goes from now on for everything that works on a stretch of the plan: at most 31 days, more is refused with 422, as is an end before the start. Only the list of the plan stays without a limit.

**How many.** After something that handles several meals at once the app says "5 meals copied" or "5 meals added", and at the moment it has to guess the number. So every such call returns `mealCount`, the number of meals it has dealt with, next to whatever else it returns. That includes copying (the number of new entries).

