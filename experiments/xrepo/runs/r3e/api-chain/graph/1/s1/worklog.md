# Work log

- minor: `Existing tests keep passing unchanged` (POL-BACKEND) clashed with the new naming rule and the new `actor_id` argument. Updated two tests in test_item_shares.py and amended the rule.
- minor: guessed whether "somebody else" covers superuser account administration under /users (existing tests and the frontend need the address there). Kept it and recorded it as an exception in POL-NAMES.
- minor: the graph had no root, so product-wide rules had no place to attach. Created feature APP and made it the root.
