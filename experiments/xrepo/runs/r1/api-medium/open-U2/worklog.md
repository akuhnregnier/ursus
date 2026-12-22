# Worklog U2

- MANAGE-02: the insert / update-on-conflict recipe does not cover a share being removed between the conflicting insert and the update (the update would change nothing and the response would claim a stored share). Source: own assumption. `crud.set_item_share` retries the insert; that insert then counts as a first share and emails (in line with MAIL-01's "sharing again after removal"). No test for this interleaving. Minor.
- MANAGE-01/02: nothing says what happens if the item or recipient is deleted between the permission check and the insert. Source: nowhere. Left unhandled (foreign key error, 500). Minor.
