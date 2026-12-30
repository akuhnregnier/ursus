# How the product is built

## Constraints

### It runs in the browser without a server of its own

The app is delivered as static files, and every address has to answer with the app.

### Data and permissions belong to a separate server

The app keeps no data of its own and talks to an API whose address is set for each installation.
The server has to enforce who may do what; what the app hides or shows is only for convenience.

### Features stay independent

The code of one feature uses no code of another.
Shared code uses neither features nor the application that puts them together, and features don't use that application.

## Decisions

### A stand-in API takes the place of the server

It runs in the browser or as a small local server, keeps the data there, and enforces the permissions as a real server would have to.
Reason: the application can be tried, tested and shown without a backend.

### Sign-in travels in a cookie

The app sends it along with every request and doesn't put it in browser storage itself.
Reason: a real server can make the cookie unreadable to scripts.
