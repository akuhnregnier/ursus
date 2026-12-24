# Work log

- **Graph rule vs. request (minor).** POL-FORMER says the API names a removed person as `{ firstName, lastName }`, but the request's `actorName` is a single string. Reworded the rule to cover a text-only name; listed under Open decisions.
- **Graph rule vs. request (minor).** POL-CLOSED-FROZEN ("nothing in it changes", lists the exceptions) did not say whether a closed discussion can be muted. Decided yes, a mute is personal and not part of the discussion; added one sentence to the rule.
- **Request is open (minor, guessed).** "Whatever anybody does in a discussion" vs. pinning, which is not among the listed types. Left pin/unpin out, following how the graph already treats pinning (not a change in the discussion).
- **Playwright (minor).** `yarn playwright test` fails: the repo's Playwright wants `chromium_headless_shell-1217`, which is not in /opt/pw-browsers. Ran with a temporary config setting `executablePath: /opt/pw-browsers/chromium`, then removed it.
- **Prettier (minor).** `prettier --write src` also rewrote the untouched `src/index.css`; reverted it.
- **Existing pagination (minor, not changed).** `TablePagination`'s "Next" link goes to the last page, not the next one. The activity page uses the same component, as the other lists do.
- **Existing API gap (minor, not changed).** `DELETE /comments/:id` does not check the caller's team. Such a deletion is now recorded, with the outsider shown as "Former member".
