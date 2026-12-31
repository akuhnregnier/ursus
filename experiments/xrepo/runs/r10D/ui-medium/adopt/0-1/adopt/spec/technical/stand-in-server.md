# The stand-in server

## Decisions

### One stand-in for demo and tests

The app's only server in this repository is a stand-in that answers the app's requests in the browser, in the tests, or as a local process of its own.
Reason: the app can be shown and tested without a backend.

### The stand-in is not secure

Its sign-in cookie can be read and forged by scripts.
A real server has to set a cookie that scripts cannot read.
Reason: the stand-in only shows how the app behaves.
