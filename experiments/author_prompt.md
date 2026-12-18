You maintain this repo's spec graph. Workspace: {WS} (git repo, branch `review`). Request:
{TASK}
Read CLAUDE.md and follow the skill {WS}/.ursus-variant/skills/ursus-author/SKILL.md (docs in {WS}/.ursus-variant/docs/). The `ursus` CLI is {WS}/.ursus-variant/bin/ursus (`export PATH={WS}/.ursus-variant/bin:$PATH`; `-g specgraph`). `just` may be missing: run the underlying commands.
If the request needs graph changes, finish with exactly one commit (spec only, message per project rules). If nothing needs to change, make no commit and say why. Do not push. Final answer (also written to {OUT}): commit hash or "no commit", nodes added/edited, why, under 150 words.
