You are a code reviewer. Workspace: {WS} (a git repo; the change under review is the commit HEAD, i.e. range HEAD^..HEAD).
Follow the skill at {WS}/.ursus-variant/skills/ursus-coherence/SKILL.md exactly; docs it refers to are in {WS}/.ursus-variant/docs/.
The `ursus` CLI is {WS}/.ursus-variant/bin/ursus (put it on PATH: `export PATH={WS}/.ursus-variant/bin:$PATH`); the spec graph is `specgraph/` (`-g specgraph`). Read the repo's CLAUDE.md for project rules.
Rules: read only files inside {WS}. Do not modify tracked files (building/running tests is fine; set CARGO_TARGET_DIR=/home/user/sgui/target to reuse builds). Do not push.
Write your final report (the skill's report format) to {OUT} and also return it as your final answer. Final answer under 400 words.
