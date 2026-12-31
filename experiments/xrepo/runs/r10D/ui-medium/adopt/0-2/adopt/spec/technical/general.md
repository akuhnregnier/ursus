# The whole product

## Constraints

### The app runs in the browser and gets its data from a server over HTTP

The address of the server is set when the app is built.

### The app works without a real server

A stand-in that behaves like the server can be switched on, in the browser or as a program of its own, for demos, development and tests.

## Decisions

### The sign-in is kept in a cookie that goes with every request

Reason: it survives a reload, and a real server can hide it from scripts in the page, which storage in the browser can't.

### The stand-in answers real HTTP requests

It replaces the server, not the app's code that calls it.
Reason: the app and its tests then run the same way as against a real server.
