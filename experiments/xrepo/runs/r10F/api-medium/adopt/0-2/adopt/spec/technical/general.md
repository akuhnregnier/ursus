# The whole server

## Constraints

### It runs on FastAPI Cloud or on one's own server with Docker Compose

On one's own server it is reached over HTTPS under one domain.

### Data is kept in PostgreSQL

The database address may be written the way hosting providers usually give it.

### One server delivers the programming interface and the web app

Both are reached under the same address, the interface under the path /api/v1.
From a browser, the only other web address that is let in is the configured address of the web app.

### No placeholder secrets outside development

A server that isn't in development mode doesn't start while the signing key, the database password or the first administrator's password is "changethis".

## Decisions

### The web app's client is generated from the server's description of its interface

Reason: the two can't drift apart unnoticed.
Renaming or regrouping an operation therefore changes the web app's code.

### Emails are generated from React Email sources

The files the server sends are not edited by hand.
Reason: an edit by hand is lost at the next generation.
