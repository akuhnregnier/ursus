# The check

One command compares a branch with the one it is merged into, and fails if one of these rules is broken.

## Goals

As a reviewer I want everything mechanical to be settled before I look, so that I only judge what needs judgement.

## Rules

### A link leads somewhere

A link in the spec to a file or heading that doesn't exist is an error.
Addresses on the web aren't visited.

### Every part of an appendix is linked

A part that no [entry](../glossary.md#entry) links to is an error, because nobody would find it.

### The markdown is well formed

A heading stands only once in a file.
Matters of taste, such as the length of lines or how a table is written, are no error.

### A file has at most 20 KB

A project can set another size.

### Every entry stands under a level

Files with goals and rules may have no other main headings, and neither may files with constraints and decisions.
The exception is an appendix, which has to come last.
The glossary has only its terms, and an appendix if it needs one.
What looks like a heading in a block of code is none.
A file that belongs to neither side is an error.
Whether an entry stands under the right one is judged by the review.

### Code and spec change together

A branch that changes the code but not the spec fails, and so does one that changes the spec but not the code.
It doesn't matter which came first, or whether they are in one commit.
The page of instructions counts as neither.

### A commit can say that the other side has nothing to do

`Spec: none (<reason>)` or `Code: none (<reason>)` in its message leaves out this one commit and no other.
The reason is required. Whether it is true is judged by the review and the audit.

### Everything but markdown counts as code

A project can set it differently, for example if its product is made of markdown or if a file changes by itself.

### Open questions stop the merge

As long as `open.md` exists, the check fails.

### A move changes no sentence

A commit that says `Spec: moved` fails if a sentence, the heading of an entry or its level is different afterwards.
Only the headings that open a file and the paths in links may change.
That a link leads to an entry with another name, or that a sentence goes to an appendix, is a change.

### When the check can't tell, it fails

A missing tool, an unknown starting commit, an incomplete history, a missing spec, or a setting under which nothing counts as code is an error and never a pass.
Settings that a project has for its other markdown don't apply to the spec.
What was changed only while resolving a merge isn't noticed.
