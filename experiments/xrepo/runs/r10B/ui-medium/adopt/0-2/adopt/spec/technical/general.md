# Building the whole app

## Constraints

### It runs in the browser and is served as static files

The app needs no server of its own to render pages.

### Data comes from a separate HTTP API

The address of that API is a setting of each installation.

## Decisions

### A stand-in for the API is part of the project

It answers in the browser or as a small local server, and the tests run against it.
Reason: the app can be built, shown and tested with real requests although there is no real server.

### The sign-in is carried by a cookie

The app sends it along with every request and keeps no token of its own.
Reason: a real server can then hide the cookie from scripts in the page.

### Features don't depend on each other

Code flows one way, from shared parts to features to the pages that combine them, and the lint rules enforce it.
Reason: each feature can be understood and changed on its own, which is much of what the project wants to show.
