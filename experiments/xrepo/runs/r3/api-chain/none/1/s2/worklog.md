# Work log

- **Existing test counts all rows** (minor). Ran the full `pytest`; `test_list_items_default_superuser_sees_all` failed because it compares the superuser's list with every row in `item`, and the test database is shared, so archived items left by other tests were included. Wanted: a test that holds with archived items around. Did: count only unarchived items in that test.
