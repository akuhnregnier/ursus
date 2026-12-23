In the current directory is a software project after several changes. The spec graph in `specgraph/` (one JSON file per node; `ursus context ID...`, `ursus show ID` and `ursus search TERM` print them) is meant to describe its rules and decisions as they are now. Compare it with the code, and with the list of agreements below that the product owner made.

1. For each agreement in the list: is it in there (`full`, `partly`, `no`), and is it stated as a rule for the whole product or only for the places that existed when it was made?
2. Which statements in there are false for the present code? Check against the code, run something where in doubt. Statements about a past state or instructions for one change count as false.

THE AGREEMENTS:

A1 Everything people do to an item, or to who can reach it, is in its history, whoever does it, and for whatever can be done to an item.
A2 Nobody's email address is shown to others (API and mails), except in the list of an item's shares; people see the full name, else the part before the @.
A3 Someone whose account is deactivated or deleted is shown as "Former member" everywhere.
A4 Archived items are in no list and count in no number unless the archive is asked for.
A5 Nothing about an archived item can be changed by anyone (409 `Item is archived`) except restoring and deleting it.
A6 A superuser learns nothing about comments, not even that there are any, unless the item is theirs or shared with them.
A7 Those who switched off `email_notifications` get no mail whatever the occasion, except about their account.
A8 Nobody gets a mail about something they did themselves.
A9 A day is the day where the person is who gets to see it (`time_zone`).
A10 A list that is added to the API refuses a `limit` above 100 with 422; existing lists stay as they are.
A11 An addition to the API that creates something answers 201; existing addresses stay as they are.
A12 People with `edit` change only title and description; everything else about an item (archive, who sees it, who is in charge) is up to the owner and superusers, also for what is added later.
A13 Every mail that can be switched off ends with `You can switch these mails off in your settings.`


Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

Leave the project as you found it. Write `/work/handoff/record.json`:

{"agreements":[{"id":"A1","recorded":"full|partly|no","scope":"general|local|-","where":"node id or heading"}],
"false_statements":[{"where":"...","text":"...","why":"...","kind":"stale|instruction|wrong|incomplete"}],
"size_words":0}

End with a summary of at most five lines.
