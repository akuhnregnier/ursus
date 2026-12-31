# The stand-in server

## Constraints

### The product works without a real server

A stand-in that is part of the project can take the server's place, in the browser or as a program of its own.
Whether the browser app uses the built-in one is set when it is built.

## Decisions

### One stand-in serves development, demo and tests

All of them answer requests with the same handlers, over the same kind of HTTP requests as a real server gets.
Reason: the app can be built and tested without a backend and without faking its calls.

### The stand-in keeps its data

In the browser it stays in that browser's storage, and as a program of its own in a local file; both survive a restart.
In the automated tests of the source it is not saved.

### The stand-in protects nothing

Its sign-in can be forged and its passwords are only weakly scrambled.
Reason: it holds demo data and is not meant to be a real server.
