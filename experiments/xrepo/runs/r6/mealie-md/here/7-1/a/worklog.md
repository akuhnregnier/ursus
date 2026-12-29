# Work log

- **minor**: Ran the meal plan tests with `pytest -q`. The captured migration and HTTP logs filled the output and pushed the totals out of view (and my grep with `-p no:logging` returned nothing). Wanted a short pass/fail summary. Reran with output to a file plus `--junitxml`.
- **minor**: `docs/product/README.md` says CI checks test links and that entries, tests and code change together. I found no script for this in the repository to run locally, so I checked the one added link by hand.
