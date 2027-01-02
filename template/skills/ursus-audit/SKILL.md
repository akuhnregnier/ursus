---
name: ursus-audit
description: Look for places where code and spec (spec/) quietly drifted apart. Use for a regular audit, such as once a week, or when asked whether the spec is still true.
---

# Look for quiet drift

The files in `spec/`, or in the folder that the project's instructions for agents name, say what the product does and has to do; `README.md` there says how they work. Changes keep them up to date, but some slip through.

**What to look at:** the commits on the main branch since the last audit. If nobody says since when, those of the last eight days. Read each one with its whole difference, whatever its message claims: "refactoring" and `Spec: none (<reason>)` are exactly what to check. Only if asked for a full audit, go through all files of the spec instead, folder by folder.

- A disagreement is a sentence that the code contradicts, or a new behaviour that a user would notice and that no sentence states. That a sentence says less than the code is none. Neither is a rule for what is added from now on, as long as nothing was added.
- Constraints and decisions count too, and so does what stands in an appendix or the glossary: a commit may have left one, or taken one that the README wants written down.
- A rule that lost its verification counts too: a commit deleted, skipped or hollowed out the test that showed it.
- Look at each one again from the other side before you report it: read the code to the end, also what calls it, and the entries nearby. Report only what you could show to somebody who doubts it. An empty report is a good result.
- `git log -S` or `git blame` show which side moved last, and what its commit message says about it.

**What to change:** only sentences that are certainly outdated, because a commit changed the behaviour on purpose and says so. Everything else is for the owner to decide and goes into `spec/open.md`, as the README says. Change no code.

**If you found something,** commit it on a branch of its own with `Code: none (audit)`, and open a pull request if you are allowed to. Tell the owner in at most twelve lines what you found, the most consequential first, without code. **If you found nothing,** say so in one line and leave no trace.
