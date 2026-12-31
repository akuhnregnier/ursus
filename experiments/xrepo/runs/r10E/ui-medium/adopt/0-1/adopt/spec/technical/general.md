# The whole app

## Constraints

### It runs entirely in the browser

The app is a set of static files that a web host or CDN can deliver.
It gets and changes data only through an HTTP interface whose address is set when it is built.

### It is built with React and strictly checked TypeScript

### Code flows from shared parts to features to the app

Features don't import from each other.
Reason: the app is an example of this structure.

### Users' texts never run as code

What one user wrote is made harmless before another user's browser shows it.

## Decisions

### A mock server stands in for the backend

The repository has no real backend.
The same imitation runs inside the browser, for the demo, or as a local server, for end-to-end tests.
Reason: the app can be tried and tested without one.

### The session travels in a cookie

The app itself neither reads nor stores the session token.
Reason: a real server can then keep the cookie out of reach of scripts, which the mock server doesn't.
