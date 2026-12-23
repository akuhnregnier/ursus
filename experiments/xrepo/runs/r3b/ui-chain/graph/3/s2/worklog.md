# Work log

- minor. Request "everything that can't be taken back asks first ... a dialog with a `Cancel` button" meets POL-UNSAVED, whose `Discard changes?` dialog has `Keep editing`. Kept that dialog as the one exception and wrote it into POL-CONFIRM.
- minor. The graph said "Only the `Submit` button publishes ... publishing cannot be undone" (DRAFT-UI) and the request speaks of publishing a draft. Guessed that `Submit` of Create Discussion must ask too. This changes what e2e/tests/smoke.spec.ts clicks and the text of POL-DISC-CODE.
- minor. Existing behaviour found while reading: `DELETE /comments/:id` lets an admin of another team delete any comment; only closed discussions are now protected. Also, a USER sees no date or author on other people's comments (the header sits inside the delete permission check). Left both unchanged, outside this task.
- minor. A new UI test navigated while the comment drawer was still open (the unsaved-changes guard blocked it) and, once fixed, `findByText('Closed')` matched the badge of the page being left, so a broken invalidation went unnoticed until a mutation check. Now asserts inside the list row.
