# Building the server

## Constraints

### It runs on FastAPI Cloud and on one's own server with Docker Compose

### Data is kept in PostgreSQL

### Settings come from the environment

Secrets of a deployment are not stored in the repository.

### Tests cover at least 90 percent of the server's code

## Decisions

### One server delivers both the interface and the built web app

Reason: both are then reached at one address.
