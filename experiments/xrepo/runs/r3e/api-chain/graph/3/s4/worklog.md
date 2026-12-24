# Work log

- (minor, request vs. graph) The request says assignee and date are "set like the title"; POL-OWNER says editors only touch title and description and "who is in charge" is the owner's. Wanted: an explicit answer. Did: same endpoints, but owner/superuser only (editor gets 403). Recorded in TASK-01.
- (minor, alembic) Autogenerate rendered an unnamed foreign key, so the downgrade would have failed. Named it `item_assignee_id_fkey` by hand.
- (minor, ursus) A verification of the form `pytest a.py b.py -k 'x'` silently deselects all of `b.py` when the filter matches nothing there; `ursus check --strict` cannot notice. Removed the second file from TASK-04.
- (minor, my own tooling) A mutation script stopped on a search string that matched twice; fixed the string and ran it again.
