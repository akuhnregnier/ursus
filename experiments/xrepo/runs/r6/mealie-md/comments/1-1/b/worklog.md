# Work log

- (minor) `ruff check mealie tests` reported 137 line-length errors in test files I had not touched. Wanted a clean baseline. Checked my changed files and `mealie/` instead; those pass.
- (minor) `mise run py:semgrep` is not available. Ran the scan with `uvx --offline semgrep` over `mealie/` (0 findings); did not run the rule self-tests, as no rule changed.
- (minor) `test_recipe_crud.py` fails under `-n 3` (5 tests in one run, 1 in the next) and passes when run alone. `test_read_update` also fails under `-n 3` without my change. Wanted a stable run; left it.
- (minor, guess) The request does not say whether saving an already-checked item counts as checking it. Decided it does not, so a food marked as used up is not put back by a reorder or rename.
- (minor, guess) Finishing does not mark foods itself. Items checked before this change are therefore not marked when their trip is finished.
