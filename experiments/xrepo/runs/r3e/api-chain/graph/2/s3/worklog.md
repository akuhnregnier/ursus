# Work log

- **minor**: `ursus check --strict` accepts a verification `command` that cannot run. I wrote two with a doubled `cd backend && pytest` (my shell variable); the graph stayed `ok`, and only running the commands showed it. Wanted: a warning, or a way to run a node's checks in one step. Fixed by editing the two JSON files and running `ursus fmt` (`ursus edit` would have meant dropping and re-adding the checks with their asserts).
