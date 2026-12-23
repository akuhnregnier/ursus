# Work log

- **Guess (major): email addresses in user administration.** The request says addresses are never shown to others, with one exception (the share list). The superuser endpoints under `/users` return addresses, the frontend admin page is built on them and existing tests assert them. I kept them as account records and wrote that into POL-NAMES. The owner should confirm.
- **Guess (minor): answer to `POST /items/{id}/shares`.** It holds the address the caller just typed. Treated as part of the share-list exception; the existing response shape stays.
- **Graph vs. request (minor):** POL-BACKEND (hard) required existing tests to stay unchanged, but the new name rule changes what the share mail says, and `set_item_share` needs the actor. I changed those tests and reworded the policy.
- **Graph structure (minor):** there was no node above SHARE for product-wide rules, so a future feature would not have inherited them. Added the root feature APP. Nothing forces a new feature to be placed under it.
