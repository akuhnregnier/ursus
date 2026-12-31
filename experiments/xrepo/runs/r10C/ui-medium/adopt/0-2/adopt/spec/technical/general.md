# How it is built

## Constraints

### The app runs entirely in the browser

It is delivered as static files, so any static host can serve it.
The host has to answer every address of the app with its start page.

### Everything shared goes through an HTTP API

The address of the API is set when the app is built.
The sign-in travels with each request as a cookie.

## Decisions

### One demo server stands in for the API

The same request handlers answer inside the browser, as a separate local server for end-to-end tests, and in the other tests.
Reason: the app can be run, shown and tested without a real backend.

### The sign-in token is kept in a cookie

Reason: a real API can then keep it out of reach of scripts, which browser storage can't.
The demo server doesn't do that.

### Hiding something in the app protects nothing

The app hides what a role may not do for convenience only.
Reason: whoever uses the browser can get around it, so the API has to check.

### Features don't import from each other

Shared code is used by features, and features are put together by the application layer, never the other way round.
The linter enforces it.
Reason: each feature can be understood and changed by itself.
