---
name: ursus-adopt
description: Write the first spec (spec/) for a project that has code but no spec, extend it to a part or a level that has none, or check such a first spec in a new session. Use when asked to adopt ursus, or to describe what an existing product does.
---

# Write the first spec for existing code

`spec/README.md` says how the files work. If it is missing, copy `spec/README.md` and `ci/` from ursus' `template/` first, set up the CI job that `ci/github-workflow.yml` shows, and add this line to the project's instructions for agents (`AGENTS.md`, `CLAUDE.md` or what it uses):

> Before you change anything, read `spec/README.md`: it says what the product has to do and how code and spec are kept together.

If the project already uses `spec/` for something else, such as its tests, take another folder, such as `specs/`: set `SPEC` to it in the CI job and name it in that line.

## Write it

1. **Look for the parts of the product** as a user would name them, not as the code is arranged. In a large project, propose the list and start with the part that is worked on most; the others can follow one by one.
2. **Read one part to the end** before you write about it: the code, what calls it, its tests, and the documents that exist. Documents and comments say what was meant once; what holds today stands in the code.
3. **Write down the rules** that the owner would want to decide or object to: who may do what, limits, order, defaults, what happens at the edges, what is left out, what others rely on.
4. **Then the other levels,** as the README tells them apart. Goals: one or two for each part. Constraints: what every way of building it has to respect, such as where it has to run. Decisions: only those that would be expensive to change or that somebody would undo for lack of the reason; most of what the code does is none.
5. **Don't invent reasons.** Goals, constraints and the reasons of decisions rarely stand in the code. Take them from documents, comments and commit messages. Where you can only guess, write down your best guess and list all of these in one question in `spec/open.md`, so that the owner can confirm them at once.
6. **Move what binds several files up** into the `general.md` that covers them. Where a part departs from it, the general entry has to say so.
7. **Say how each rule and constraint is verified,** as the README describes: the kind that it takes, also where the project has no such test yet. Count those for your report.
8. **Keep it readable.** Long tables, complete lists, formats and examples go into the appendix of their file, and the entry says the main thing and links there. If the product uses words in a sense of its own, or several words for the same thing, start `spec/glossary.md`. Link entries that belong together.
9. **Write down only what holds today.** Where you know a case in which the code does something else, narrow the sentence until it is true or leave it out, even if it is plain what was meant. The spec promises nothing that the code doesn't keep.
10. **Don't turn faults into rules either.** Code is no proof of what was meant. Where something looks like a mistake (two places that differ for no reason, a check that is missing in one of them, a test or document that says otherwise), keep it out of the entries and put it into `spec/open.md` as a question of its own, at most ten, the most consequential first. Say for each answer which sentence will then stand in the spec. Name the others in your report.

## Check it

Now read the spec as if somebody else had written it, and try to prove it wrong. Take twenty sentences from different files, the most specific ones and those that say "always", "never" or "only". For each, open the code again, down to the small helpers that show, store or send the value; what you remember from writing doesn't count. Look for a case in which the sentence doesn't hold: a setting that is missing, a reload, another way in.

Where the code does something else, narrow the sentence or take it out, and ask about it if it looks like a fault. After a wrong sentence, check the rest of its file too.

Last, take the questions in `open.md` one by one, also after you added one here, and go through all entries for each: which sentences aren't true as long as this fault is there? One fault often touches several, such as a rounding mistake every entry that names a sum. Take them out or narrow them, whatever the entry is about; they come back with the owner's answer. Nothing in the spec may contradict a question.

Then run `ci/check-spec.sh`: only the open questions may be left.

Change no code. Commit the spec by itself and say `Code: none (first spec)`, and what you set up around it in another commit with `Spec: none (setup)`. Tell the owner in at most eight lines what is described, what isn't yet, how many of the twenty sentences were wrong, how many rules lack the verification that they name, and what you weren't sure of. Then tell them that the check in a new session comes next.

## Check it again in a new session

Whoever wrote the spec reads into it what they know. So the owner starts a new session for this and says: "Check the first spec with ursus-adopt." If that is what you were asked, skip everything above and do this:

1. Go through the spec file by file and number every sentence under `## Rules` and `## Constraints`, and in the appendix, in a list outside the repository.
2. Give each its verdict: open the code that decides it, read it to the end, also what calls it, and note path and line and whether it holds. A sentence without a line has no verdict yet. Where you can run something small to find out, do.
3. Where a sentence is wrong in ordinary use, correct it, or ask in `open.md` if the code looks like the fault, still at most ten questions. Where only a rare case breaks it that no owner would decide about, leave the sentence plain: a spec full of exceptions is read by nobody.
4. Give the sentences that you changed a verdict too, and go through all entries once more for each question in `open.md`.

Commit it with `Code: none (check of the first spec)`. Report how many sentences you checked, how many were wrong, and the most consequential of them.
