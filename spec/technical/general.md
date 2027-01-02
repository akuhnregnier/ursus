# How ursus is built

## Constraints

### Ordinary tools come before our own

What a prompt or a common markdown tool can do gets no program of ours.
There is no command line to install, no server and no user interface.

Verified by: manual check (only reading shows it): the template holds no program but the check

### What a machine can check is checked in CI

An agent doesn't have to remember it, and nobody has to look for it in a review.

Verified by: manual check (only reading shows it): whether the instructions ask agents for something that a machine could check

### The check runs on Linux

Other systems aren't supported.

Verified by: integration test

## Decisions

### The check starts its tools inside the folder of the spec

Reason: started at the top of the project they pick up its settings for other markdown, and a list of files to ignore there would hide the spec without a word.

### The spec doesn't stand in `docs/`

Reason: what stands there is published by documentation tools and taken for background, but the spec binds the code.

### The levels are fixed headings

Reason: then a search for headings can check them, and a move between levels shows.

### ursus' own copy of the instructions is compared with the one that projects get

Reason: a link between the two files would be shown as a path instead of a page.
