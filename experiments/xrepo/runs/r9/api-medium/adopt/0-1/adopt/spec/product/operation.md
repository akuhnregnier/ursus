# Running the server

## Goals

As whoever runs the product I want to set it up safely with a few settings, so that it isn't open to others by mistake.

## Rules

### The first administrator comes from the settings

Preparing the database creates an administrator with the configured email address and password.
If an account with that address exists, it is left as it is.

### Placeholder secrets are refused

Outside development mode the server doesn't start while the signing key, the database password or the first administrator's password is still the placeholder `changethis`.
In development mode it only warns.

### Development mode allows creating accounts without a sign-in

Anyone who reaches the server can then create a normal user, for automated tests.
Outside development mode this doesn't exist.

### Only the web app's address may call from a browser

Browsers don't let pages from any other address use the interface.

### The server can be asked whether it is up

The check needs no sign-in.

### Errors can be reported to a monitoring service

This happens when one is configured, and never in development mode.
