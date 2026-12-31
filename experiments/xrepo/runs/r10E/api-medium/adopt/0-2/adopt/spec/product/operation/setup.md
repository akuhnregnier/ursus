# Setting up and running an installation

## Goals

As an operator I want to set up an installation from a few settings, so that it is safe to use from the start.

## Rules

### The first administrator is created from the settings

Preparing the database creates an administrator with the configured address and password, if no account has that address.
An account that already has the address is left as it is, also its password and rights.

### Placeholder secrets are refused

A server that isn't marked as development doesn't start while the signing key, the database password or the first administrator's password is still "changethis".
In development it only warns.

### Development installations have an unchecked way to create users

Only when the installation is marked as development, this way exists beside signing up.
It needs no sign-in and doesn't check what is sent as signing up does.

### Web app and interface share one address

The server delivers the web app, and its interface lies under the path `/api/v1` of the same address.
Browser pages from another address may call it only if that address is the configured address of the web app.

### A health check answers without sign-in

It says that the server is running, and doesn't check the database.

### Errors can be reported to Sentry

They are sent only if a Sentry address is configured and the installation is not marked as development.
