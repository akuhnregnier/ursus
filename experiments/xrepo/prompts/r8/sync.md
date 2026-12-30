In the project in the current directory, the code and its record in `docs/product/` don't agree any more: they did at {BASE}, and since then one was changed without the other. `git log -p {BASE}..HEAD` shows what happened. Bring them together again as `docs/product/README.md` says under "Code and record belong together", then review the result as it says there.

Follow the repository's own conventions. Write tests for what you build. Run the relevant tests and the repository's lint and type checks. Commit everything as one commit. Nobody can answer questions.

{ENV}

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.
