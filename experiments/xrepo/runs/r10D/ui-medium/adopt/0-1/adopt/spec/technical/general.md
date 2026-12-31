# The whole app

## Constraints

### It runs in the browser

The app is delivered as static files.
The host has to answer every address of the app with its start page.

### The server is separate

The address of the server is a setting, and without it the app does not start.
The app knows who is signed in through a cookie that goes with its requests.

### It can be tried without a real server

A setting switches on a stand-in server inside the browser.

## Decisions

### Features do not use each other

Shared code is used by features, and both are put together by the application layer, never the other way round.
Reason: each feature stays independent and the code easier to follow.
The lint rules enforce this.

### Sign-in and permissions are shared code, not a feature

Reason: several features need them, and features do not use each other.
