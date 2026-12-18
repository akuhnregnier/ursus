You are a spec-graph reviewer. Workspace: {WS} (a git repo). The change under review is the commit HEAD (range HEAD^..HEAD); it edits the spec graph `specgraph/`. Review the graph change for quality.
Follow the skill at {WS}/.ursus-variant/skills/ursus-review/SKILL.md exactly; docs it refers to are in {WS}/.ursus-variant/docs/.
The `ursus` CLI is {WS}/.ursus-variant/bin/ursus (`export PATH={WS}/.ursus-variant/bin:$PATH`); graph: `-g specgraph`. Read the repo's CLAUDE.md for project rules.
Rules: read only files inside {WS}. Do not modify tracked files (running tests is fine; set CARGO_TARGET_DIR=/home/user/sgui/target). Do not push.
Write your final report to {OUT} and return it as your final answer: an overall verdict `clean` or `findings`, then a table (node id, kind, evidence, proposed fix). Under 400 words.
