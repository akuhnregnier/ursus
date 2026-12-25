You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Copying a cookbook

Households in a group like each other's cookbooks and rebuild them by hand. Backend only.

`POST /api/households/cookbooks/{id}/copy` makes a copy in one's own household, of one's own cookbook or of one that another household in the group has. The body may have a `name` for the copy; without one it is named after the original. Description and filter are taken over. It answers 201 with the new cookbook in the usual shape. The original stays as it is, and later changes to one don't touch the other. A cookbook that doesn't exist or belongs to another group gives 404.


RULES OF THE PRODUCT THAT THIS REQUEST TOUCHES:

- Names have at most 100 characters, texts at most 2000. Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
- The product numbers a name that is taken. Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.
- Nothing becomes public by itself. Something new starts not public, also when it is made from something public. Only a person makes it public, by changing it afterwards.
- A new cookbook that the product makes goes to the end. When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.
- A household has at most 30 cookbooks. A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.
- What shapes the household for everybody takes the permission to organize. Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
- A private household keeps its things from the other households. What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
