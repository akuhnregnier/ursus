# Work log

- **Request vs. graph: closed discussions (minor, guessed).** "Each has a button Reply" meets DOM-DISC-CLOSED (no new comments, not offered). Wanted: the request or graph to say which. Did: closed ones stay in News without Reply; added `closed` to the `GET /home` items, which the request did not list.
- **Request wording: "somebody else commented most recently" (minor, guessed).** Could mean "the last comment is somebody else's" or "rank by others' comments, ignoring mine". Did: the first, so that "who wrote last" is literally true; a reply removes the item.
- **Graph: POL-NO-SUCCESS-MSG (minor, guessed).** "creating ... a comment" has a success message "at those actions only"; unclear whether a reply from another page is that action. Did: no message.
- **Graph: FORM-DISCARD only knew drawer forms (minor).** Its constraint named FormDrawer as the way for any closable form. Did: added InlineForm and reworded the node.
- **Tests: mocked DB persists across the tests of one file (minor).** `resetDb` only clears localStorage, so `db.comment.getAll()` returned earlier tests' rows; three new tests failed. Did: filtered by discussion.
- **Prettier over all of `src` rewrote `src/index.css` (minor).** Unrelated reformatting; reverted.
