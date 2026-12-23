# Work log

- (minor) Ran pytest before applying the new migration: about 100 failures and errors. After `alembic upgrade head` the next run still had 35 login errors (`KeyError: 'access_token'`), apparently data left by the broken run (not confirmed). The run's teardown emptied the tables and later runs passed. Wanted: the test setup to fail early with "database not at head".
- (minor, guess) "Never show anybody's email" versus the superuser `/users/` endpoints, which return addresses and are asserted by existing tests and used by the frontend admin table. Left them unchanged and documented it. The owner should confirm.
- (minor, guess) "Existing tests keep passing unchanged" (docs) could not hold: two tests asserted the address in the share mail, and one calls `crud.set_item_share`, which now needs `actor_id`. Edited those tests.
