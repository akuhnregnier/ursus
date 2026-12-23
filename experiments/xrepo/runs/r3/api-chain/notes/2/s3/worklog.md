# Work log

- **Test database is shared by the whole run** (minor). My archive test left an archived item behind, and the existing `test_list_items_default_superuser_sees_all` failed because it counts every row in `item`. Wanted: tests that don't depend on leftovers from other files. Did: added the same `empty_archive` cleanup fixture that `test_item_archive.py` uses.
