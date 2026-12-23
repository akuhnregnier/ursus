# Work log

- **minor, repo:** `send_email` returned nothing, and the `emails` library reports SMTP failures in its response without raising. `{"sent": n}` could not be counted. Changed `send_email` to return whether the server accepted the mail.
- **minor, graph:** "items I can open" would include every item for a superuser, against POL-COMMENT-PRIVACY. Counted own and shared items only.
- **minor, guess:** "last seven days" (took 168 hours, not calendar days) and "from whom" (took the previous owner, not the superuser who made the transfer).
- **minor, repo:** `test_concurrent_first_shares_insert_once` calls `crud.set_item_share` with the recipient as actor, which no route allows. My first access re-check under the lock broke it. Now the re-check only runs when the owner changed since the route's check.
- **minor, tool:** `ursus new` has no flag for `constraints`, so I added them by editing the node JSON with a script.
