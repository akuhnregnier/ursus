# Backend

## Decisions

### A stand-in answers in place of a backend

A mock of the backend ships with the app and also checks sign-ins and roles.
It runs inside the browser, or as a small server of its own for end-to-end tests, and keeps its data in the browser or in a file.
Reason: the app can be built, tried and tested without a real backend.

### The sign-in token travels in a cookie

The app never puts it into local storage itself.
Reason: a real backend can then set a cookie that scripts can't read, which protects it from injected code.
