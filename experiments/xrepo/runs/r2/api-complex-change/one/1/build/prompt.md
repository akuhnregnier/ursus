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

# Meal plan copy: meal by meal, and undo

Copying the meal plan is in use, and two things keep coming up: `skip` and `replace` are too coarse, and people want to take a copy back.

**Meal by meal.** On a target day it is now the meal type that decides, not the whole day.

- `skip`: if the target day already has a dinner, the copied dinners for that day are left out, but a copied breakfast still goes in. The answer's `skippedDays` is replaced by `skipped`: a list of `{"date", "entryType"}` of the meals that were left out, by date. A meal that had nothing to copy is not listed.
- `replace`: only entries of a meal type that is being copied to that day are removed. If the copy brings a dinner, the dinner there goes and the breakfast there stays. Days that receive nothing stay as they are.
- Whole-week entries are compared in the same way, but only with whole-week entries starting on the same day.
- `append` stays as it is.

**Undo.** The answer to a copy contains a `copyId`. `POST /api/households/mealplans/copy/{copyId}/undo` takes the copy back, for 24 hours.

- It answers 200, removes the entries the copy created and brings back those that `replace` had removed, with all their content and where they were in their day.
- An entry that someone has changed since the copy stays.
- Only the person who made the copy can undo it (403 for others of the household; for everyone else, and for unknown ids, 404). A second time: 409. Later than 24 hours: 410.
- Like the copy it is all or nothing.

Everything else about copying stays: order within the day, the limits, overlapping stretches, the single notification.

