# The whole app

## Constraints

### The app runs in the browser and talks to a separate server

It reaches the server only over HTTP, at an address that is set when the app is built.

### Features stay independent

No feature uses another one.
Features and shared code use nothing from the app layer above them, and shared code uses no feature; test helpers are the exception.
The pages put features together.

### The source is TypeScript in strict mode

## Decisions

### Data from the server lives in the query cache only

It is not copied into a global store, which holds only the messages shown to the user.
Reason: a cache built for server data handles loading and refreshing better than a general store.

### The sign-in is a cookie that the app doesn't handle

The browser sends it with each request, and the app never stores or attaches a token itself.
Reason: a real server can then keep the token where scripts can't read it.

### Each page's code is loaded when the page is first opened

Reason: the first visit loads less.
