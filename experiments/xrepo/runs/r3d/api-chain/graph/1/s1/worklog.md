# Work log

- **major** — Request vs. existing tests and POL-BACKEND ("existing tests keep passing unchanged"). The names rule changes behaviour that tests assert (`Name (email)` in the share mail; a superuser reading another account's address). Changed those assertions, added `actor_id` to one direct call of `set_item_share`, reworded the policy.
- **major** — Request vs. frontend (guessed). "Never show anybody's email, one exception" also covers the superuser user administration, which the frontend's admin page reads. Followed the request: `email` is null for other accounts. Consequence: that page shows an empty email column, and "Edit user" demands the address be typed in before it saves. Deactivated accounts show no name there either.
- **minor** — The graph had no root, so a rule "for everything from now on" had nowhere to sit that would bind later features. Created feature `APP` and ran `ursus root APP`; moved POL-BACKEND from SHARE to APP.
- **minor** — `ursus show` prints a node's constraints as `- ...` bullets; `ursus edit --replace` with the bullet included fails ("no text contains"). Repeated the edit without it.
- **minor** — `typos` (a pre-commit hook of the repo) is not installed; that check was not run.
