# Get started

You need a project in git, an agent that reads files and runs commands, and CI that can run a shell script on Linux.

## With an agent

1. Get a copy of [ursus](https://github.com/akuhnregnier/ursus) and copy `template/skills/` to where your agent looks for skills. For Claude Code that is `.claude/skills/` in your project.
2. Ask the agent to use `ursus-adopt`, and name the path of `template/`. It copies the other files, sets up the CI job and writes the first spec from your code, documents and commit messages.
3. Start a **new session** and ask it to check that spec with `ursus-adopt`. Somebody who didn't write it finds more.
4. Answer the questions in `spec/open.md`, at most ten at a time. They are about what looks like a mistake in the code, and about reasons that stand nowhere. Then ask the agent to use `ursus-sync`, which carries the answers out and deletes the file.

Read the first spec before you merge it. It says what the code does today, and that isn't always what you want.

## By hand

1. Copy `template/spec/` and `template/ci/` into your project.
2. Set up the CI job that `ci/github-workflow.yml` shows. It fetches the full history, because the check looks at every commit.
3. Add this line to the project's instructions for agents, such as `AGENTS.md` or `CLAUDE.md`:

    > Before you change anything, read `spec/README.md`: it says what the product has to do and how code and spec are kept together.

4. Write files in `spec/product/` and `spec/technical/` as you touch the parts they are about. The spec needn't be complete to be useful.

## Settings

If your project uses `spec/` for something else, such as tests, take another folder and name it in that line. The check has three settings, as environment variables of the CI job:

| Setting | Says | If not set |
|---|---|---|
| `SPEC` | the folder of the spec | `spec` |
| `CODE` | what counts as code | everything but markdown |
| `KB` | the largest size of a file | 20 |

## Later

The files are yours, so change them as you like. Improvements to ursus don't arrive by themselves: copy the files again and look at the difference.
