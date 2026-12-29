# Work log

- (minor) `uv run --frozen ruff check .` (the `py:lint` task) already fails on a clean tree with 145 E501 errors, all seen in tests (long `# @lat:` lines). Wanted a clean baseline. Compared with `git stash`; my change adds one such line (146). `ruff check mealie` is clean.
- (minor) `ruff format --check .` flags AGENTS.md, CLAUDE.md and a lat SKILL.md, files I did not touch. Checked `mealie tests` only.
- (minor, guess) "Comments may have up to 5000 characters" also caps comments, which had no limit before. Applied to new and changed texts; longer stored ones stay readable.
- (minor, guess) lat.md/recipes.md says nothing people write can be added where comments are off. The request names only comments, so timeline events are unchanged.
