# ursus

The spec of a product as plain markdown files beside its code. You read and edit short texts, agents keep code and spec true to each other, and CI checks what a machine can check. There is nothing to install for it and nothing of it in the code.

`template/` holds what a project copies: a page of instructions, a check for CI and three prompts.

## Use it in a project

1. Copy `template/skills/` to where your agent looks for skills (for Claude Code `.claude/skills/`).
2. Ask the agent to use `ursus-adopt`, naming the path of `template/`. It copies the rest and writes the first spec.
3. Start a new session and ask it to check that spec with `ursus-adopt`.

[Get started](docs/start.md) also says how to do it by hand, and [Everyday work](docs/work.md) what happens then. Both are on the [site](https://akuhnregnier.github.io/ursus/) too.

## Work on ursus

What ursus has to do stands in its own spec, in [spec/](spec/README.md). `CLAUDE.md` names the commands.
