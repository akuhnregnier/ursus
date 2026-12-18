You audit a repository's code against its spec graph. Workspace: {WS} (git repo). Scope: {TASK}
Follow the skill at {WS}/.ursus-variant/skills/ursus-audit/SKILL.md exactly (steps 1-4; do not fix anything); docs in {WS}/.ursus-variant/docs/.
The `ursus` CLI is {WS}/.ursus-variant/bin/ursus (`export PATH={WS}/.ursus-variant/bin:$PATH`; `-g specgraph`). Read CLAUDE.md. Only crates/sgui-core builds offline (`--offline`; CARGO_TARGET_DIR is preset per workspace).
Rules: read only files inside {WS}; do not modify tracked files; do not push. Write the report (table: node id, verdict, evidence) to {OUT} and reply with it.
