# Work log

- (minor) Request vs. docs/product.md: the request sets assignee_id/due_on via PUT /items/{id}; the docs say PUT holds content only, other things get their own owner-only route, and a test pins ItemUpdate's fields. Guess: keep ItemUpdate as is, accept the two fields in a subclass ItemUpdateRequest, owner only (403 for `edit`). Docs updated. The pinned test passes unchanged but no longer describes the whole PUT body.
- (minor) Guess: the request does not say whether deactivating an account counts as "their account goes". Kept the assignment (docs: deactivation removes nothing); it shows as "Former member".
- (minor) The full pytest run takes about 145 s, longer than the 120 s default command timeout, so the first run was moved to the background. Used a longer timeout afterwards.
- (minor) alembic autogenerate rendered an unnamed foreign key, whose downgrade would fail. Named it by hand (item_assignee_id_fkey).
