# Work log

- (minor) The request speaks of a limit people run into. Comments had no limit (record and code); only answers stopped at 2000. Guess: apply 5000 to both as written, so comments are newly capped. Told the owner.
- (minor) `test_recipe_crud.py::test_read_update` answered 404 under `pytest -n 3`; it needs a recipe made by an earlier test. Wanted: a self-contained test. Ran that file again without xdist.
- (minor) pytest output is buried under migration logs, so the result line was cut off. Reran with `-p no:logging` into a file.
