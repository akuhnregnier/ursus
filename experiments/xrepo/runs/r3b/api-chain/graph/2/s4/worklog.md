# Work log

- **Guess (major).** The request says assignee and due date are "set like the title". Editors may set the title, but DOM-ACCESS says who is in charge of an item is up to the owner and superusers, and an existing test fails any new item field that editors can change. I read "like the title" as "through the same requests" and limited both fields to owner access. Due date is my extension of that rule: it is not title or description. Recorded in TASK-01.
- **Guess (minor).** The request does not say whether a deactivated account counts as "goes". It keeps its assignments (as it keeps its shares) and cannot be newly assigned. Recorded in DOM-ASSIGNEE.
- **alembic (minor).** Autogenerate left the new foreign key unnamed, so the generated downgrade would have failed. I named the constraint by hand.
- **ursus new (minor).** `--link depends_on:X` fails when X is not created yet, which stopped my batch script halfway. I reordered the nodes and ran the rest.
- **My mutation script (minor).** A 590 s timeout killed it while a mutation was applied, leaving `limit` default 50 in `routes/tasks.py`. A `finally` does not run on SIGTERM. I found it by inspecting the file, restored it and ran the remaining mutations.
