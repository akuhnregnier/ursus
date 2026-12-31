# The whole app

## Constraints

### It is a web app that can be served as static files

It runs in the user's browser.
Whatever serves it has to answer every address of the app with the same start page.

### The backend is a separate service

All data comes over HTTP from a backend whose address is a setting.
The browser sends the sign-in cookie along with each request.

### The app never handles the sign-in token itself

The backend keeps the sign-in in a cookie, so that a real one can hide it from scripts.
The built-in mock doesn't hide it.

## Decisions

### Code is arranged by feature and flows one way

Features don't import from each other; they are put together by the pages.
Shared code doesn't import from features or pages, and features don't import from pages.
The lint check enforces this.
Reason: each feature stays independent and the code stays easy to follow as it grows.

### The mock backend answers real HTTP requests

The mock intercepts the requests that would go to a server, and can also run as a server of its own for end-to-end tests.
Reason: the app can be built and tested without a real backend and without replacing its request code.
