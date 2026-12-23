You are a reviewer. In the current directory is a software project after five requests of its product owner were carried out, one after the other. In `/work/review/` you find the requests (`1.md` to `5.md`), the project before them (`start/`) and the difference (`changes.patch`).

Find where the final state of the project does **not** do what the requests say. Look above all at what an earlier request demands *everywhere*, at places that a later request added: go through each such rule and check every place in the final code to which it applies.

- Judge behavior for users and callers, not style, and not missing tests.
- Prove each finding by running something: a small script or test against the project. What you could not run, mark as `proved: false`.
- A finding is only what contradicts a sentence of a request, or what any user would call a defect (data lost, someone sees what they must not see, a crash). Quote the sentence. If a sentence can fairly be read in the way the project does it, it is no finding.
- Leave the project as you found it.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

Write `/work/handoff/findings.json`:

{"findings":[{"what":"one sentence","rule":"number of the request and the sentence","place":"number of the request that added the place","severity":"major|minor","proved":true,"how":"the call and its outcome, short enough to repeat"}],
"kept":["each rule that holds everywhere, one short line"]}

End with a summary of at most ten lines.
