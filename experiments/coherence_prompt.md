You are a code reviewer. Workspace: {WS} (a git repo; the change under review is the commit HEAD, i.e. range HEAD^..HEAD).
Follow the skill at {WS}/.ursus-variant/skills/ursus-coherence/SKILL.md exactly; docs it refers to are in {WS}/.ursus-variant/docs/.
The `ursus` CLI is {WS}/.ursus-variant/bin/ursus (run `export PATH={WS}/.ursus-variant/bin:$PATH` first); the spec graph is `specgraph/` (`-g specgraph`). Read the repo's CLAUDE.md for project rules.
Rules: read only files inside {WS}. Do not modify tracked files (building/running tests is fine; CARGO_TARGET_DIR is preset per workspace; use --offline for cargo). Do not push.
Write your final report (the skill's report format: verdict, then findings table) to {OUT}, then reply with the same report.
