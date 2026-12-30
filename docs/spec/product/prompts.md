# The prompts

Everyday work needs none of them: one line in the project's instructions for agents points to the page of instructions.

## Goals

As an owner I want a spec for a product that already exists, so that I don't have to write it from memory.

As an owner I want to hear when code and spec drift apart, so that I don't have to look for it myself.

## Rules

### Writing the first spec turns no fault into a rule

What looks like a mistake in the code becomes a question to the owner, at most ten at a time.
No code is changed.

### The first spec doesn't invent reasons

A goal, a constraint or the reason for a decision that the project doesn't state anywhere is a guess, and the owner is asked to confirm it.

### Bringing both sides together works in either direction

The side that moved leads.
Code that breaks a rule or constraint without saying so in its commit isn't written down as the new one, and isn't repaired either: the owner is asked.

### The audit is quiet

It reads what changed since the last one, or the last eight days if nobody says, not the whole product.
If it finds nothing, it leaves no trace.
It corrects only sentences that a commit made outdated on purpose. Everything else it asks.
It never changes code.
