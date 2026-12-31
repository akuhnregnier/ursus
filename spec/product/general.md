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

### The owner decides about goals, rules and constraints, the builder about decisions

An agent may change a decision by itself if everything above it is kept, and says so.
Everything else it changes only if it was asked to, or asks.

### Every change is held against all goals

Before it starts, an agent reads every goal of the product, not only those of its subject.
If a request goes against one, the owner hears which.

### It works with any language and framework

Neither the instructions nor the check expect a certain tool, command or folder in a project, apart from the folder of the spec.
Where a prompt needs the project's tests or checks, it leaves it to the agent to find them.

### Nothing in the code points to the spec

A project's code gets no comments, ids or tags for the sake of the spec.

### The spec has a folder of its own

It is `spec/` at the top of the project, beside the code and apart from the documentation.
A project that needs that name for something else takes another one.

### A file can be read without interruption

Tables, complete lists, formats and examples may stand in an appendix at the end, linked from the entry that needs them.
Entries link to each other instead of repeating each other.
An optional glossary, one per repository, explains the words that a product uses in a sense of its own.

### The spec says what holds now

It holds no history, plans or status: what is new or gone is seen in git.
Questions to the owner are the exception: they stand in `open.md` until they are answered, and never reach the main branch.

### The owner reads differences of markdown

A person can follow everything they have to decide by reading what changed in the spec, without reading code.
What nobody has to read, such as a move, is proven by the check.

### A project owns its copy

The files are copied, so a project may change them, and improvements don't arrive by themselves.
