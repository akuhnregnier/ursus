You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Notices for the household

"Don't touch the cake in the fridge" ends up on paper. Households get a notice board. Backend only; all paths are below `/api/households/notices`.

**Post.** `POST` with `title`, `text` and optionally `until` (a date, the last day on which the notice is shown) puts up a notice. It answers 201 with the notice: `id`, `title`, `text`, `until`. Every member of the household can post.

**Read.** `GET` returns `items`: the notices of the household that are still shown, the newest first. Other households never see them.

**Change and take down.** `PUT /{id}` with the same fields changes a notice and answers with it, `DELETE /{id}` takes it down (200). An id that isn't on the household's board gives 404.


RULES OF THE PRODUCT THAT THIS REQUEST TOUCHES:

- Names have at most 100 characters, texts at most 2000. Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
- Whoever did something is shown with id and full name. Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
- Members change and remove what they entered themselves. In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
- What runs out runs out after 14 days, at most after 180. Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.
