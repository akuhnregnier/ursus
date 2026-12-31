# The server as a whole

## Constraints

### Data is kept in PostgreSQL

### It runs on FastAPI Cloud and on one's own server

On one's own server it runs with Docker Compose and is reached over HTTPS.

### A new version takes over the existing data

### Each installation brings its own settings and secrets

They come from the environment, and no secret of a deployment is stored in the repository.

## Decisions

### The database is changed only through migrations

Every change to what is stored comes with a migration, which the setup step applies.
Reason: installations that hold data can be brought to the new version.

### Accounts and items are identified by random UUIDs

Reason: they can't be guessed or counted.
