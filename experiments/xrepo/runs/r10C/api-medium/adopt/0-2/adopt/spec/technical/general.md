# How it is built

## Constraints

### It runs on FastAPI Cloud or on the operator's own server

On an own server it runs with Docker Compose, and browsers are sent to HTTPS.

### Data is kept in PostgreSQL

The connection is given as one URL.

### Secrets and settings come from the environment

Deployment secrets are not kept in the repository.

## Decisions

### One application serves the programming interface and the web app

In a deployment both have the same address.
Reason: there is only one thing to deploy.

### The database changes only through migrations

Reason: existing data has to survive a new version.

### Records are identified by random UUIDs

Reason: an identifier can't be guessed from another one, and doesn't show how many records there are.

### Passwords are stored as Argon2 hashes

Older bcrypt hashes are still accepted, and replaced on the next sign-in.
Reason: nobody has to set a new password because the method changed.

### Tokens are signed and not stored

Sign-in and recovery tokens are checked by their signature with the one signing key.
Reason: the server needs no store of sessions.

### Emails are designed in React Email and sent from the exported files

The files that the server sends are exported from `packages/react-email` and not edited by hand.
Reason: an edit would be lost with the next export.
