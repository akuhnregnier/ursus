# Setting up and running

## Goals

- As an operator I want to put the product on the internet with little work and without unsafe defaults, so that I can trust it with accounts.

## Rules

### Preparing the database creates the first administrator

The operator names address and password.
If an account with that address exists already, preparing leaves it as it is.

### The server does not start with the example secrets

Outside development mode, it refuses to start while the signing key, the database password or the first administrator's password is still `changethis`.
In development mode it only warns.

### In development mode, accounts can be created without signing in

This exists for automated tests, and outside development mode it is not there at all.

### On one's own server a database administration page comes with it

It is reached at the address `adminer` in front of the product's domain, and it asks for the database's own sign-in.

### A health check answers without signing in

It says that the server is running, not that the database or email work.

### Errors can be reported to Sentry

This happens only if the operator gives an address for it, and never in development mode.
