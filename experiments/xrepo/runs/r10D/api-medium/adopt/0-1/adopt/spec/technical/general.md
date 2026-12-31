# Technical frame

## Constraints

### Data is kept in PostgreSQL

### It runs on FastAPI Cloud and on an own server with Docker Compose

### One application serves both the API and the built web app

## Decisions

### The database changes only through migrations

Every change to the stored data's structure comes with a migration that the preparation step applies.
Reason: existing deployments keep their data.

### Database addresses in the common `postgres://` form are accepted

The server rewrites them for its database driver.
Reason: hosting providers hand out addresses in that form.

### Behind Docker Compose, idle connections stay open for 100 seconds by default

Reason: this is longer than the proxy's 90 seconds.
