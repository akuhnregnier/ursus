# The whole application

## Constraints

### It runs in the browser as static files

It can be delivered by any static host or CDN.
Every address of the app has to serve the application.

### Data and permissions belong to a separate server

The application talks to it over an HTTP API, and its address is set when the application is built.
The server has to check every permission itself; what the application hides is convenience and no protection.

## Decisions

### Code flows from shared parts to features to the application

Features don't use each other; the application layer combines them.
Reason: each feature can be understood and changed by itself, also as the project and the team grow.

### The sign-in is kept in a cookie

The browser sends it with every request, and a real server should make it unreadable for scripts.
Reason: a token in the browser's storage can be stolen by injected scripts, and one in memory is lost on reload.
