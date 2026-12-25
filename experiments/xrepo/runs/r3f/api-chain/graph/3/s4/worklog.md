# Work log

- (minor) I guessed the newest migration from the files in `alembic/versions` and chose the wrong `down_revision`, which gave two heads. Wanted: check `alembic heads` first. Fixed by rebasing on 8e4c27b5d913.
- (minor) The request's new fields contradict `test_editor_alters_only_content`, which asserted that `ItemUpdate` has only title and description. Updated that assertion; editors being unable to change the new fields is tested in `test_tasks.py`.
- (minor) POL-BACKEND is titled "for the sharing work" but is applied to later features too; `ursus context --since HEAD --titles` showed it did not bind the new nodes. Linked it to TASKS by hand.
- (minor) The pre-commit `typos` check could not be run: `typos` is not installed.
