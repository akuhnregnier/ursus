# Building it

## Constraints

### The app is served as static files and runs in the browser

Everything it keeps for more than one reader goes through a server that it reaches over HTTP.
The address of that server is set when the app is built.

### Features don't use each other

Shared code is used by features, and features are put together by the application layer, never the other way round.

## Decisions

### The server keeps users signed in with a cookie

The app sends it along with every request and doesn't keep a token of its own.
Reason: a real server can hide such a cookie from scripts, which protects it from injected code.

### One simulated server serves the demo, development and the tests

It runs inside the browser, inside the tests or as a process of its own.
Reason: the app can be tried and tested without a real backend, with real requests.
