# How the server is built

## Constraints

### Python and PostgreSQL

The server is written in Python with FastAPI and keeps its data in PostgreSQL.

### It runs on FastAPI Cloud or with Docker Compose

Both ways of deployment have to keep working, the second on one's own server behind HTTPS.

### Settings come from the environment

A deployment is configured without changing the code, and its secrets are not kept in the repository.

### The web app relies on the interface

The interface lives under `/api/v1` and describes itself, and the web app's client is generated from that description.

## Decisions

### One service serves interface and web app

The server also delivers the built web app.
Reason: both then share one address and are deployed together.

### Sign-ins and reset links are signed tokens that aren't stored

Reason: the server needs no session storage, and any of its processes can check a token.

### Passwords are hashed with Argon2, and older Bcrypt hashes stay valid

A Bcrypt hash is replaced by an Argon2 hash at the next sign-in.
Reason: the hashing was strengthened without forcing anybody to reset their password.

### Signing in checks a password even for an unknown address

Reason: the response time must not tell whether an account exists.

### Records have random identifiers

Accounts and items are identified by UUIDs, not by counting numbers.
Reason: identifiers can't be guessed or counted.

### The database changes only through migrations

Reason: existing installations keep their data when the product is updated.

### Email layouts are generated

The email templates of the server are exported from the React Email components in `packages/react-email/` and are not edited by hand.
Reason: the next export would overwrite the edit.

### Idle connections stay open longer than the proxy keeps them

This applies to the Docker Compose deployment.
Reason: the proxy must not reuse a connection that the server has already closed.
