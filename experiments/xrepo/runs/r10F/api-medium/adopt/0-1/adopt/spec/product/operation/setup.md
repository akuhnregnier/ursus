# Setting up and running

## Goals

As somebody who runs the product I want it to start safely and to tell me when something is wrong, so that I can leave it running.

## Rules

### Preparing an installation creates the first administrator

The setup command brings the database up to date and creates an administrator with the configured address and password.
If an account with that address exists already, it is left as it is.

### Unchanged example secrets are refused outside development mode

The server and its setup command don't start while the signing key, the database password or the first administrator's password is still "changethis".
In development mode they only warn.

### Development mode lets anybody create accounts

An extra way to create accounts, without signing in, exists only in development mode.

### Anybody can ask whether the server is running

The answer doesn't say whether the database can be reached.

### Anybody can read the description of the interface

This includes the interactive documentation pages.

### Browser pages from elsewhere are kept out

Of the pages that come from another address than the server's own, a browser lets only those of the configured web app read the server's answers.

### On one's own server, visitors are sent to the encrypted connection

This holds for the deployment with Docker Compose, which gets its certificates by itself.

### On one's own server, the database can be administered in a browser

The Docker Compose deployment publishes an administration page at the subdomain "adminer", which asks for the database's sign-in.

### Errors are reported to Sentry when an address for it is configured

Nothing is reported in development mode.
