# Work log

- **major** — Names rule vs. frontend. "Never show anybody's email, one exception" also covers the superuser user endpoints, but the admin UI shows and requires `email` there, and "existing addresses stay as they are, because the frontend depends on them" sits next to it. I wanted to know whether admin user management is meant to be covered. Followed the rule literally (email null, `full_name` = display name for others).
- **minor** — `POL-BACKEND` says "existing tests keep passing unchanged", but the request changes asserted behaviour (names instead of addresses) and `set_item_share` needed an actor. Reworded the rule and changed those tests.
- **minor** — The graph had no product root, so the product-wide rules of the request had nowhere to attach. Added feature `APP` as root.
- **minor** — The first concurrent-save test passed with the row lock removed (the requests did not overlap). Added a deterministic test that holds the lock.
