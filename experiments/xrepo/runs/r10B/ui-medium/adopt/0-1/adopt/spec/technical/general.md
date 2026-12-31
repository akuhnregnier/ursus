# Building the application

## Constraints

### It runs in the browser

The application is delivered as static files, and the host answers every address of the application with its start file.

### The server is separate

The application gets and stores all data through HTTP requests to a server whose address is set when it is built.
The real server is not part of this application.

## Decisions

### A stand-in server comes with the application

It can run inside the browser, keeping the data in that browser, or as a local process of its own, keeping the data in a file.
It is what keeps the rules of `product/` that need a server.
Reason: the application can be tried, developed and tested without the real server.

### The session is a cookie

The server sets it, and the browser sends it with every request.
A real server is expected to hide it from scripts; the stand-in doesn't.
Reason: a token that scripts can read can be stolen through injected code.

### Server data lives only in the query cache

What comes from the server is held by React Query and isn't copied into a store of the application.
It counts as fresh for a minute.
Reason: the library already does the caching and reloading that a store would have to do by hand.

### Written Markdown is sanitized before it is shown

Reason: it comes from other people and would otherwise be able to run scripts.

### Features don't import each other

Code flows from shared parts to features to the application, which puts features together; the lint rules enforce it.
Reason: each feature can be understood and changed on its own.
