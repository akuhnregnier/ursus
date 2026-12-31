# Running the product

## Goals

An operator wants to run the product safely and to notice when something is wrong.

## Rules

### It refuses to start with the placeholder secrets

Outside development mode it doesn't start while the signing key, the database password or the first administrator's password still has the placeholder value `changethis`.
In development mode it only warns.

### Development mode lets anybody create accounts

It adds a way to create an account without signing in and without the checks of sign-up.
Development mode is on only where a setting says so, and the repository's `.env` file says so for whatever is run from a copy of the repository.
The Docker image and the upload to FastAPI Cloud leave that file out.

### Anybody can check that the server is running

The health check answers without a sign-in and doesn't look at the database or the mail server.

### The API description is public

The description of the API and its interactive pages are open to anybody, also in production.

### Errors can be reported to Sentry

This happens only when a Sentry address is set and development mode is off, and performance traces are sent with it.

### Browsers let only the own web app use the API

A page from another address than the server's own can read the API's answers in a browser only if that address is the one set for the web app.
When none is set, it is the local development address of the web app.
