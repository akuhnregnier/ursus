# Work log

- minor (my tooling): the mutation-check script was killed by the 10 min timeout and left one mutation in app/crud.py (the is_active check removed). Its `finally` does not run on SIGTERM. Found it before committing, restored it, re-ran the suite. Run long mutation batches in smaller chunks.
- minor (ursus docs/skills): ursus-implement asks to see new tests fail on the base revision; for a new feature that only yields import/404 failures, so I relied on the per-property mutations.
- minor (graph/request, guessed): DOM-HISTORY ("every action on an item is in its history", superusers can read it) collides with the privacy promise. Resolved by hiding comment entries from superusers without access.
- minor (graph/request, guessed): DOM-ACCESS says "view may only read" and superusers count as owner; the request contradicts both for comments. Changed the rule narrowly.
