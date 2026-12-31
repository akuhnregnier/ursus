# How it is built

## Constraints

### Data is kept in PostgreSQL

The operator gives its address, which may come from a hosting provider.

### It runs on FastAPI Cloud and with Docker Compose on one's own server

In both, the database is brought up to date before the new version starts.

### Settings come from the environment

A local `.env` file supplies defaults for development and holds no secrets of a deployment.

## Decisions

### One server delivers the web app and the interface

Reason: one address and one deployment for both.

### Changes to the database layout are migrations

Reason: an existing installation is upgraded and keeps its data.

### Accounts and items are identified by random UUIDs

Reason: identifiers that can't be guessed or counted.
