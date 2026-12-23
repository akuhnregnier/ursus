You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Comments

People discuss shared items by mail and lose track. They should be able to do it at the item. Backend only (`backend/`); all paths are below `/api/v1`.

**Comments.** `GET /items/{id}/comments` lists them, oldest first, in the usual `data`/`count` shape with `skip` and `limit`. Each has `id`, `text`, `author_name`, `created_at` and `mine` (whether the caller wrote it). `POST /items/{id}/comments` with `text` (1 to 2000 characters, not only blanks) adds one and answers with it; everybody the item belongs to or is shared with can do that, also with `view`. `DELETE /items/{id}/comments/{comment_id}` removes one: people their own, the owner of the item any.

**Privacy.** Superusers look after accounts and items, but what people write to each other is none of their business. We promise that in our privacy statement: a superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. Here that means 403.

**Mail.** When someone comments, the owner gets a mail, and so does everyone who commented on the item before and still has access. It names the item and who wrote, not what.

Some people already find that we send too much. So there is a new setting `email_notifications` in `/users/me`, on at first, which people change with `PATCH /users/me`. Those who switch it off get no mail from us any more, whatever the occasion, except about their account itself (new account, forgotten password). And nobody ever gets a mail about something they did themselves.

So that people know about it, every mail that they can switch off ends with the sentence `You can switch these mails off in your settings.`

