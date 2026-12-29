# Work log

- **Minor: semgrep is not installed.** Tried the `py:semgrep` commands (`semgrep`, `uv run --frozen semgrep`). Both failed: no such program. Wanted to run the authz/XSS rules. Skipped them.
- **Minor: pytest shows no result summary.** The `-q` output ended in migration logs, with no pass/fail count. Used `--junitxml` to get the counts.
- **Minor: old comment tests depend on chance.** Test registrations switch comments off at random, so tests that post comments would fail now and then with the new 403. Made the recipe fixture switch comments on.
- **Minor (guess): record and timeline events.** "Where comments are switched off, nobody writes" says nothing people write can be added, but adding a timeline event does not check the switch. The request names comments only. Left the behaviour and noted the gap in the entry.
