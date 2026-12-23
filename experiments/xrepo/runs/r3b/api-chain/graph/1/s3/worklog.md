# Work log

- **Graph: existing verification commands are not runnable (minor).** POL-ARCHIVED, ARCH-01 and ARCH-03 join several commands with no separator (`cd backend && pytest A cd backend && pytest B`). `check --strict` accepts it. I did not edit them (not part of this task) and ran the whole test suite instead.
- **Request against graph: superusers (guess, major).** DOM-ACCESS treats a superuser as `owner` of every item; the privacy promise forbids that for comments. Added POL-PRIVATE-COMMENTS and a membership check of its own.
- **Request against graph: history (guess, major).** POL-HISTORY wants everything done to an item recorded, and superusers can read the history. Comment events are recorded but hidden and not counted for non-members.
- **Request against graph: POL-CONTENT (guess, minor).** It gives `edit`, let alone `view`, nothing beyond title and description, "also for whatever is added later". Added commenting as a second exception.
- **Gap in the request: self-sharing (major, for the owner).** Superusers can share any item with themselves (MANAGE-01) and then count as "shared with". Left as it is; it shows in the item's history.
- **Request unclear: test mail (guess, minor).** `/utils/test-email/` is a mail "whatever the occasion", but a superuser testing with their own address is also "something they did". It respects the switch and still goes to oneself.
- **Alembic autogenerate (minor).** It wrote `sqlmodel.sql.sqltypes.UTCDateTime()`, unlike earlier migrations; changed to `sa.DateTime(timezone=True)`.
