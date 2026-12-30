# Technical ground

## Constraints

### The application runs entirely in the browser and is served as static files

Every address of the application has to deliver the same start file.

### The data lives behind a separate HTTP API whose address is set at build time

### The login is a cookie that the server sets

With a real server it is out of reach of scripts and only sent over encrypted connections.
The application sends it with every request and never stores a login token itself.

## Decisions

### Features don't use each other, and code depends in one direction only

Shared parts may be used by features and the application, features only by the application, which is where features are combined.
Reason: each feature stays independent and the code stays predictable as it grows; the linter enforces it.

### A mock API stands in for the server

It answers the same requests in development, in the demo and in the tests, and keeps its data in the browser or, run on its own, in a file.
Reason: the application can be built and tested without a backend, over real HTTP calls.
It is not a secure server: what it accepts is no statement of what a real server may accept.
