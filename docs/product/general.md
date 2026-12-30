# Rules for all of ursus

ursus is a way to keep the spec of a product as markdown files beside its code. It consists of files that a project copies: a page of instructions, a check for CI, and three prompts.

## ursus works with any language and framework

Neither the instructions nor the check expect a certain tool, command or folder in a project, apart from the folder of the spec.
Where a prompt needs the project's tests or checks, it leaves it to the agent to find them.

## Ordinary tools come before our own

What a prompt or a common markdown tool can do gets no program of ours.
There is no command line to install, no server and no user interface.

## What a machine can check is checked in CI

An agent doesn't have to remember it, and nobody has to look for it in a review.

## Nothing in the code points to the spec

A project's code gets no comments, ids or tags for the sake of the spec.

## The spec says what holds now

It holds no history, plans or status.
Questions to the owner are the exception: they stand in `open.md` until they are answered, and never reach the main branch.

## The owner reads differences of markdown

A person can follow every decision by reading what changed in the spec, without reading code.
What nobody has to read, such as a move, is proven by the check.

## A project owns its copy

The files are copied, so a project may change them, and improvements don't arrive by themselves.
