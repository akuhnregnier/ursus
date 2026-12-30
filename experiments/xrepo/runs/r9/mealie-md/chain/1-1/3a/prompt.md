The owner has written into the spec how copying cookbooks should work; it is the last commit on this branch. Build it. Backend only.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Commit your work on this branch. Nobody can answer questions in the meantime.
