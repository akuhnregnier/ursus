# Work log: copy a cookbook

- [minor] Ran the code generation without `mise`. The type step failed because `json2ts` was not installed. Wanted: the tool on the workstation. Did: installed it with npm into a temporary folder in the repository, ran the step, removed the folder.
- [minor] The type step still failed at the final `pnpm lint --fix` (ESLint could not resolve a module). The files were written but not linted. Unrelated changes appeared in `analytics.ts` and `meal-plan.ts`. Did: reverted those two, kept the three added lines in `cookbook.ts`. ESLint did not check that file.
- [minor] The schema export generator reordered `__all__` in eight unrelated `__init__.py` files. Did: reverted them.
- [minor] The route generator failed on a missing setting. Did: ran it with `TESTING=true PRODUCTION=false`.
- [minor] `pytest -q` output (from `addopts`) ended in log lines with no summary. Did: used `--junitxml` to get the counts.
- [major] The first attempt to write this log and to commit failed with "No space left on device". The disk had 1.3 GB free but 0 free inodes. Did: removed the caches `.mypy_cache`, `.pytest_cache` and `.ruff_cache` in the repository (`.ruff_cache` existed before my work; all can be regenerated). 27 inodes were free after the first two, 46,693 after the third, which held only 60 files, so I do not know what released the rest. It can happen again.
- [guess] Private households, permission, limit, position and name numbering come from `docs/product/`; the request did not name them. A numbered name can exceed 100 characters if the original name is near that length. Did: did not cut it.
