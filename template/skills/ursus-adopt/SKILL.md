---
name: ursus-adopt
description: Write the first spec (docs/spec/) for a project that has code but no spec, or extend it to a part or a level that has none. Use when asked to adopt ursus, or to describe what an existing product does.
---

# Write the first spec for existing code

`docs/spec/README.md` says how the files work. If it is missing, copy `docs/spec/README.md` and `ci/` from ursus' `template/` first, set up the CI job that `ci/github-workflow.yml` shows, and add this line to the project's instructions for agents (`AGENTS.md`, `CLAUDE.md` or what it uses):

> Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.

## Write it

1. **Look for the parts of the product** as a user would name them, not as the code is arranged. In a large project, propose the list and start with the part that is worked on most; the others can follow one by one.
2. **Read one part to the end** before you write about it: the code, what calls it, its tests, and the documents that exist. Documents and comments say what was meant once; what holds today stands in the code.
3. **Write down the rules** that the owner would want to decide or object to: who may do what, limits, order, defaults, what happens at the edges, what is left out, what others rely on.
4. **Then the other levels,** as the README tells them apart. Goals: one or two for each part. Constraints: what every way of building it has to respect, such as where it has to run. Decisions: only those that would be expensive to change or that somebody would undo for lack of the reason; most of what the code does is none.
5. **Don't invent reasons.** Goals, constraints and the reasons of decisions rarely stand in the code. Take them from documents, comments and commit messages. Where you can only guess, write down your best guess and list all of these in one question in `docs/spec/open.md`, so that the owner can confirm them at once.
6. **Move what binds several files up** into the `general.md` that covers them. Where a part departs from it, the general entry has to say so.
7. **Don't turn faults into rules.** Code is no proof of what was meant. Where something looks like a mistake (two places that differ for no reason, a check that is missing in one of them, a test or document that says otherwise), don't write it down as intended. Put it into `docs/spec/open.md` as a question of its own, at most ten, the most consequential first. Name the others in your report.

## Check it

Take twenty sentences from different files, the most specific ones, and look for each in the code as if somebody else had written it. If one is wrong, correct it and look at its whole file again. Then run `ci/check-spec.sh`: only the open questions may be left.

Change no code. Commit the spec by itself and say `Code: none (first spec)`, and what you set up around it in another commit with `Spec: none (setup)`. Tell the owner in at most eight lines what is described, what isn't yet, and what you weren't sure of.
