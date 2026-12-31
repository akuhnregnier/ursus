# Running the product

## Goals

- As an operator I want to set the product up and see that it runs, so that others can use it safely.

## Rules

### Preparing the database creates the first superuser

The configured email and password are used.
If an account with that email exists already, it is left as it is.

### Outside development mode the server refuses known placeholder secrets

It doesn't start while the signing key, the first superuser's password or the database password is `changethis`.
In development mode it only warns.

### Anybody can ask whether the server is up

The answer doesn't depend on the database being reachable.

### Development mode lets anybody create accounts

A separate address, meant for testing, creates an account without signing in.
It exists only in development mode.

### Errors can be reported to Sentry

They are reported when a Sentry address is configured, except in development mode.
