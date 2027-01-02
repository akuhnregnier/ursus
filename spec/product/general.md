# All of ursus

ursus is a way to keep the spec of a product as markdown files beside its code. It consists of files that a project copies: a page of instructions, a check for CI, and three prompts.

## Goals

As an [owner](../glossary.md#owner) I want to decide about my product by reading and editing short texts, so that I don't have to read code.

As an owner I want agents to keep what I agreed on earlier, so that a new change doesn't quietly undo an old one.

As a developer I want code and spec to stay true to each other, whichever I change first, so that I can rely on both.

As a project I want to try this and leave it again without a trace in my code.

## Rules

### The spec has four levels that aren't mixed

Its four [levels](../glossary.md#level) are kept apart: goals say who wants what and why, rules what the product does as somebody outside notices it, constraints what every way of building it has to respect, and decisions how it is built and why.
Goals and rules stand apart from constraints and decisions, in folders of their own.
Everything else about the implementation stands only in the code.

Verified by: integration test, manual check (only agents show it): where they file statements of each kind

### The owner decides about goals, rules and constraints, the builder about decisions

An agent may change a decision by itself if everything above it is kept, and says so.
Everything else it changes only if it was asked to, or asks.

Verified by: manual check (only agents show it): what they do with a request that goes against a rule, and what they tell the owner

### Every change is held against all goals

Before it starts, an agent reads every goal of the product, not only those of its subject.
If a request goes against one, the owner hears which.

Verified by: manual check (only agents show it): whether they name a goal from another part that the request goes against

### It works with any language and framework

Neither the instructions nor the check expect a certain tool, command or folder in a project, apart from the folder of the spec.
Where a prompt needs the project's tests or checks, it leaves it to the agent to find them.

Verified by: manual check (only reading shows it): the instructions, the prompts and the check, for anything that only some projects have

### Nothing in the code points to the spec

A project's code gets no comments, ids or tags for the sake of the spec.

Verified by: manual check (only reading shows it): the instructions and prompts ask for no such thing, and agents add none

### A rule says what kind of verification it takes

So does a constraint, but neither names a test, a file or a command.
The kinds are unit test, integration test, end-to-end test, measurement, static check and, as the last resort, manual check.
For a new entry the builder chooses the kind, unless the owner named one, and tells the owner what has to be checked by hand.
Later the builder may change it by itself only to one that notices at least the same faults, and says so. Anything weaker, or a manual check instead, needs the owner's consent.

Verified by: integration test, manual check (only agents show it): whether the kind would notice the fault, whether the owner hears about manual checks, and whether they ask before they weaken a kind

### A change leaves no other rule without its proof

Before an agent deletes or rewrites a test, it finds out which rules and constraints of the whole product the test proves, and those that still stand are proven by another test afterwards.
The review switches off the behaviour behind a check that was moved or rewritten, and sees a test fail.

Verified by: manual check (only agents show it): a test that is also the only proof of a rule elsewhere, and a change that makes it obsolete

### Where parts meet can be written down

A project may say in `technical/seams.md` what one part, or another system, may rely on in another, one promise in each [seam](../glossary.md#seam).
Whoever changes a part reads only the seams in which it stands.
Nobody has to write any.

Verified by: integration test, manual check (only agents show it): whether they find the seams of their part and keep them

### The spec has a folder of its own

It is `spec/` at the top of the project, beside the code and apart from the documentation.
A project that needs that name for something else takes another one.

Verified by: integration test

### A file can be read without interruption

Tables, complete lists, formats and examples may stand in an appendix at the end, linked from the entry that needs them.
Entries link to each other instead of repeating each other.
An optional glossary, one per repository, explains the words that a product uses in a sense of its own.

Verified by: integration test, manual check (only agents show it): whether long tables land in an appendix and are linked

### The spec says what holds now

It holds no history, plans or status: what is new or gone is seen in git.
Questions to the owner are the exception: they stand in `open.md` until they are answered, and never reach the main branch.

Verified by: integration test, manual check (only agents show it): whether history or plans get into the entries

### The owner reads differences of markdown

A person can follow everything they have to decide by reading what changed in the spec, without reading code.
What nobody has to read, such as a move, is proven by the check.

Verified by: integration test, manual check (it is about understanding): somebody who reads no code can decide by the difference alone

### A project owns its copy

The files are copied, so a project may change them, and improvements don't arrive by themselves.

Verified by: manual check (only reading shows it): nothing in the template depends on ursus after it was copied
