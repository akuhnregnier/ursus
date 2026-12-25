You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Cleaning up foods

Imports leave behind hundreds of foods that nobody uses, and they clutter every search. Backend only.

`POST /api/foods/clean-up` deletes the foods of the group that aren't in use. It answers 200 with `removed`, the names of these foods in alphabetical order. It takes the same permission as deleting a single food.


RULES OF THE PRODUCT THAT THIS REQUEST TOUCHES:

- An action that finds nothing to do says so. An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
- What the product picks for removal, it shows first. Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body. Without it, it answers the same as it would with it, and deletes nothing. A person who names one thing and deletes it needs no confirm.
- What the product picks for removal is at least 14 days old. Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
- When a food counts as used. A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
