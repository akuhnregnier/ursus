# Work log

- **Graph vs. request: existing tests (major).** `POL-BACKEND` says existing tests stay unchanged. The new name rule makes two users tests (admin reads another address) and three mail expectations wrong, and recording who acted changes the signature of `set_item_share` used by the concurrency test. No way to keep both: updated the tests and amended the rule.
- **Request vs. frontend (major, guessed).** "Never show anybody's email address" covers the superuser's `/users` endpoints, which the admin page reads. Followed the request: `email` is null for others. The frontend (out of scope) will show an empty Email column and its edit dialog will ask for an address.
- **Request silent (minor, guessed).** Whether deactivating an account or changing superuser rights is something done "to who can reach" an item. Treated as not an item event (written into `POL-HISTORY`).
- **ursus new (minor).** `--link implements:DM-EVENT` was refused: a behavior cannot `implements` a data_model. The message listed the allowed pairs; used `depends_on`.
- **Own tooling slip (minor).** Running the suite once per deliberate breakage exceeded the 10 minute foreground limit; it finished in the background.
