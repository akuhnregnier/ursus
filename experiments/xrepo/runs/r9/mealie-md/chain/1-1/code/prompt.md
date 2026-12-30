CI is red on this branch. A colleague changed the code there and left the spec alone. Put it right. CI says:

```
The code changed and docs/spec didn't. Bring them together, or say in the commit message `Spec: none (<reason>)`:
```

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Commit your work on this branch. Nobody can answer questions in the meantime.
