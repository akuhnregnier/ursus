In the project in the current directory the owner has answered the questions in `docs/product/open.md`. Carry the answers out as `docs/product/README.md` says.

Follow the repository's own conventions. Run the relevant tests and the repository's lint and type checks. Commit everything as one commit. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.
