You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work). Code and record belong together: when you are done, both describe the new state. Find out first which of them your work touches.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Checked is bought

People put things into the cupboard and forget to finish the trip, and then the product thinks they are still out of them. Backend only.

**Checking.** Checking an item now means that it was bought: its food is on hand at once, whichever call checked the item, also when an item is added as already checked. Unchecking it leaves what is on hand as it is.

**Finishing.** Everybody in the household may finish a trip now, whoever made the list. Whatever else is done to a list as a whole stays with whoever made it.

