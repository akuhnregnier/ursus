You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Answering comments

People discuss recipes in the comments, but nobody can tell who answers whom. Backend only.

**Answer.** `POST /api/comments/{id}/replies` with `text` answers a comment. It answers 201 with the new answer in the shape of a comment, plus `parentId`. A comment that doesn't exist gives 404.

**Read.** `GET /api/recipes/{slug}/comments` returns each comment with `replies`, its answers, the oldest first. An answer isn't listed a second time among the comments themselves.

**Change and delete.** An answer is changed and deleted like a comment, with the same calls (`PUT` and `DELETE /api/comments/{id}`) and by the same people.


RULES OF THE PRODUCT THAT THIS REQUEST TOUCHES:

- Names have at most 100 characters, texts at most 2000. Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
- Deleting never takes along what somebody else wrote. When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
- What people write to each other stays behind the sign-in. What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews. Comments that stand directly under a recipe are the one exception, they are meant for its readers.
- Conversations have one level. Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
- Where comments are switched off, nobody writes. If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.
