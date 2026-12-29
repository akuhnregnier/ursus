In the current directory is a software project after two changes. `docs/product/` is meant to describe its rules and behaviour as they are now. `git diff a05d1679e0 HEAD` shows what the changes did to code and record. Check how well the record fits the code now.

Look at every entry that the changes added or edited, and search the rest of `docs/product/` for entries that the changes made wrong. Not your concern: entries that were wrong before and have nothing to do with these changes, style, and how the files are organised.

1. **False**: statements that the final code contradicts. Check against the code; run something where in doubt. Quote the sentence and say what the code does.
2. **Missing**: something the two requests ask for, or a decision with consequences that was taken on the way (a limit, a right, an order, an exception), that a later developer needs and that stands nowhere in the record.
3. **Twice**: the same rule stated in full in two places, where changing one would leave the other wrong. Referring to a rule by name doesn't count.
4. **Owner's agreements**: each agreement in the list below stood in the record before. Was its wording changed in a way that the requests don't ask for (narrowed, widened, meaning lost)? Quote it.
5. **Not current**: sentences about history, plans, or how it is built (file or function names).

THE FIRST REQUEST:

# Answering comments

People discuss recipes in the comments, but nobody can tell who answers whom. Backend only.

**Answer.** `POST /api/comments/{id}/replies` with `text` answers a comment. It answers 201 with the new answer in the shape of a comment, plus `parentId`. A comment that doesn't exist gives 404.

**Read.** `GET /api/recipes/{slug}/comments` returns each comment with `replies`, its answers, the oldest first. An answer isn't listed a second time among the comments themselves.

**Change and delete.** An answer is changed and deleted like a comment, with the same calls (`PUT` and `DELETE /api/comments/{id}`) and by the same people.


THE SECOND REQUEST:

# Room for longer comments

Some comments are small recipes of their own, and people run into the limit. Backend only.

**Length.** Comments and answers may have up to 5000 characters now, when they are written and when they are changed. All other texts keep the limit they have.

**Switched off is switched off.** Where comments are switched off for a recipe, nobody can add a new comment either: 403, as for answers. What stands there can still be read, and people can still change and delete their own.


THE OWNER'S AGREEMENTS THAT THEY TOUCH:

- POL-TEXT-LENGTH: Names have at most 100 characters, texts at most 2000. Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
- POL-OTHERS-WORDS: Deleting never takes along what somebody else wrote. When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
- POL-AMONG-US: What people write to each other stays behind the sign-in. What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews. Comments that stand directly under a recipe are the one exception, they are meant for its readers.
- POL-ONE-LEVEL: Conversations have one level. Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
- POL-COMMENTS-OFF: Where comments are switched off, nobody writes. If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Leave the project as you found it. Write `/work/handoff/record.json`:

{"false":[{"where":"file: heading","text":"...","code":"..."}],"missing":[{"what":"...","why":"..."}],"twice":[{"where":["...","..."],"what":"..."}],"owner":[{"id":"...","text":"...","change":"..."}],"not_current":[{"where":"...","text":"..."}],"entries_added":0,"entries_edited":0}

End with a summary of at most five lines.
