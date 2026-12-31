# Technical

## Constraints

### Data lives in PostgreSQL

The server works with a PostgreSQL database that is given to it by its connection address.

### It runs on FastAPI Cloud and on an own server

The same code has to run on FastAPI Cloud and with Docker Compose on a server of one's own.

### Settings come from outside the code

An installation is configured through environment variables.
Secrets of a deployment are not stored in the repository.

## Decisions

### The server delivers the web app

The built web app is part of the server, not a service of its own.
Reason: web app and API are then on one domain.

### A sign-in is a signed token that the server does not store

Reason: any server process can check it with the signing key alone.

### Passwords are stored as Argon2 hashes

A hash of the earlier method is replaced at the next sign-in.
Reason: moving to the newer method without making anybody reset a password.

### Records are identified by random UUIDs

Reason: identifiers that others can't guess or count.

### The database structure changes only through migrations

Reason: existing installations keep their data when the structure changes.

### Email layouts are generated

The HTML that the server sends is built from the React Email components in `packages/react-email` and is not edited by hand.
Reason: a manual edit is lost at the next build.
