In the project in the current directory, the code and its record in `docs/product/` don't agree any more: they did at 674992dcb1, and since then one was changed without the other. `git log -p 674992dcb1..HEAD` shows what happened. Bring them together again as `docs/product/README.md` says under "Code and record belong together", then review the result as it says there.

Follow the repository's own conventions. Write tests for what you build. Run the relevant tests and the repository's lint and type checks. Commit everything as one commit. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.
