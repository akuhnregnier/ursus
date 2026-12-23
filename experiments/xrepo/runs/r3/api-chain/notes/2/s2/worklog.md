# Work log

- **Existing test assumes there are no archived items** (minor). Ran the full suite; `test_list_items_default_superuser_sees_all` failed because it compares the superuser's list with every row in `item`, and my new tests had left archived rows in the shared database. Wanted existing tests to stay unchanged, so the new test module deletes archived items after each test. The test would still fail against a database that already holds archived items.
- **Guess: recipient leaving an archived item** (minor). The docs say any user may remove their own share; the request says only restore and delete are possible on an archived item. Followed the request: 409.
- **Guess: account deletion** (minor). It removes shares on archived items too, although items are frozen, so that deletion keeps working.
