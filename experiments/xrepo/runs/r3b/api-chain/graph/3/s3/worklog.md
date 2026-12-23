# Work log

- minor: `bun run email:export` failed with `email: command not found` although dependencies were said to be installed. `bun install --frozen-lockfile` (437 packages, lockfile unchanged) fixed it. Wanted: node_modules present.
- minor: POL-OWNER, POL-HISTORY and DOM-ACCESS ("superuser counts as owner") all collide with the new comment privacy rule. Nobody to ask; added the narrowest exceptions I could and listed them under Open decisions in the commit.
- minor: a mutation run over three test files exceeded the 600 s foreground limit and finished in the background.
