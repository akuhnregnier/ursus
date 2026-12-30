# Running the server

## Goals

As the person who runs the product I want the server to set itself up and to refuse unsafe settings, so that a new installation is usable and not open to strangers.

## Rules

### Preparing the server updates the database and makes the first administrator

The administrator gets the address and password from the settings.
If an account with that address exists, it is left as it is.
The password has to have 8 to 128 characters.

### A new version keeps the stored accounts and items

Preparing the server brings an existing database up to date.

### The server refuses to start with the sample secrets

This holds for the signing key, the database password and the first administrator's password while they are still "changethis".
In development mode it only warns.

### Development mode can create accounts without signing in

Only in development mode, anyone can create an ordinary account through a separate address, for tests.

### A health check says that the server answers

It doesn't look at the database or at email.

### The description of the programming interface is public

Interactive pages that show it are open to anyone.

### The web app comes from the same server

A browser that opens an address of the web app gets the web app, also after a reload.

### Other websites can't use the server from a browser

A browser lets only the configured web app address, besides the server's own, read its answers.

### Errors are reported to Sentry only if set up

This needs a Sentry address, and never happens in development mode.
