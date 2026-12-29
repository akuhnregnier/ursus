# Work log: room for longer comments

- (minor) Ran `pytest ... | tail -15` to see the result. The command went past 120 s into the background, and app log lines filled the tail, so no test summary showed. Wanted: a pass/fail summary. Did: ran again into a file and checked the exit code.
- (minor) `py:check` includes `py:semgrep`, but semgrep is not installed. Did: skipped it.
- (minor) Six old tests in `test_recipe_comments.py` posted comments on recipes that had comments switched off (the test household's default). Did: the fixture now switches comments on.
- (minor, guess) `docs/product/recipes.md` says nothing that people write can be added where comments are off. Timeline events with a message are still accepted, and the record also says "Made this" stays. The request names comments only. Did: left timeline events and that sentence as they are.
