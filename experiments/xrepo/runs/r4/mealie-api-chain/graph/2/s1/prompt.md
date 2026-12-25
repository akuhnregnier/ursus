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

# Suggested meals

In many households one person plans and the others call out wishes across the kitchen. They should be able to put a wish into the plan itself. Backend only; all paths are below `/api/households/mealplans`.

**Suggesting.** `POST` on the plan takes `suggested` (default `false`), and every entry that the API returns has the field. Everybody in the household can suggest. `POST /{id}/accept` turns a suggestion into a planned meal and answers with the entry; that takes the permission to manage the household. Accepting something that isn't a suggestion is refused with 409. Suggesting notifies nobody; accepting sends the notification for a new meal.

**A suggestion is not planned.** Until someone accepts it, it counts for nothing: wherever the meal plan is read or used, it is treated as if it weren't there. Today that is the list, `/today`, the calendar feed, the webhooks, the nightly job that notes recipes as made, and copying. Only the list shows suggestions, and only to those who ask for them with `include_suggestions=true`.

**Other people's meals.** With more people writing into the plan, we need this: whoever may not manage the household changes, moves to another day or removes only meals that they entered themselves, whichever way they do it. Otherwise 403, and nothing at all has changed. Those who may manage the household can do it with every meal.

**When we refuse.** The app shows people the text in `detail.message` of the answer and nothing else, so without it they just see that nothing happened. Whenever something about the meal plan is refused with 403, 404 or 409, there has to be a sentence for people in there. Answers that already exist can stay as they are.

