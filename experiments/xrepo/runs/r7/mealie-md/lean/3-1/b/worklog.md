# Work log

- (minor) Ran the relevant tests with `pytest -n 3`. Five tests in `test_recipe_crud.py` failed with 404, because later tests need recipes that earlier tests in the same file create. Wanted: tests that pass in any distribution. Did: ran the file serially, then the whole selection with `--dist loadfile`; both passed.
