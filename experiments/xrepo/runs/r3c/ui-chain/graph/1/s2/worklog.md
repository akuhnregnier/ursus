# Work log

(Entries written together before the commit, not at the moment each happened.)

- **ursus new domain / api_contract (minor).** Tried `--description` as for `ursus new feature`; rejected ("statement is a required property", "False schema does not allow ..."). Wanted a message naming the right flag. Used `--statement` with `--verification`.
- **Guess: what "cannot be taken back" covers (major for the owner).** The request names publishing as an example. Decided that `Submit` in Create Discussion publishes too and asks; reversible actions and text edits ask nothing.
- **Existing comment header (minor).** `comments-list.tsx` hid a comment's date and author from anyone who could not delete it; hiding Delete on closed discussions the same way would have removed all names from the record. Only the button is now conditional.
- **Seen, not changed (major).** The mocked API does not check the team on `DELETE /discussions/:id`, `DELETE /comments/:id` or `GET /comments`, and `PATCH /users/profile` accepts `role` and `teamId`. Outside this request.
- **Playwright (minor).** The global install does not match the repo's `@playwright/test`; ran it through a temporary config pointing at /opt/pw-browsers/chromium, then removed the config.
