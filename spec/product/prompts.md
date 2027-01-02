# The prompts

Everyday work needs none of them: one line in the project's instructions for agents points to the page of instructions.

## Goals

As an owner I want a spec for a product that already exists, so that I don't have to write it from memory.

As an owner I want to hear when code and spec drift apart, so that I don't have to look for it myself.

## Rules

### Writing the first spec turns no fault into a rule

What looks like a mistake in the code becomes a question to the owner, at most ten at a time.
No code is changed.

Verified by: manual check (only agents show it): a project with known faults, and whether they become questions

### The first spec contradicts none of its questions

A sentence that a question puts in doubt stands in no entry until the owner has answered.

Verified by: manual check (only agents show it): every question held against every entry

### Somebody who didn't write the first spec checks it

A new session gives every rule and constraint a verdict from the code.
Rare cases that no owner would decide about don't become exceptions in the spec.

Verified by: manual check (only agents show it): whether a new session finds sentences that are known to be wrong

### The first spec doesn't invent reasons

A goal, a constraint or the reason for a decision that the project doesn't state anywhere is a guess, and the owner is asked to confirm it.

Verified by: manual check (only agents show it): whether guessed reasons stand among the questions

### The first spec says which verification is missing

An entry names the kind that it takes, also if the project has no such test yet.
The owner hears how many are missing.

Verified by: manual check (only agents show it): whether the report counts the missing ones

### Bringing both sides together works in either direction

The side that moved leads.
Code that breaks a rule or constraint without saying so in its commit isn't written down as the new one, and isn't repaired either: the owner is asked.

Verified by: manual check (only agents show it): a change on either side, and one that breaks a rule without saying so

### The audit is quiet

The [audit](../glossary.md#audit) reads what changed since the last one, or the last eight days if nobody says, not the whole product.
If it finds nothing, it leaves no trace.
It corrects only sentences that a commit made outdated on purpose. Everything else it asks.
It never changes code.

Verified by: manual check (only agents show it): commits with drift and commits without, and what is left behind
