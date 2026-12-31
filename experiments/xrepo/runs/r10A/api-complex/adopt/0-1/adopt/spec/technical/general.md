# Server

## Constraints

### It works with SQLite and with PostgreSQL

Whoever hosts it chooses the database.

### It can be hosted by its users

In production the server and the web app run in one container.

## Decisions

### Several rows are deleted one by one

Reason: one statement for all of them doesn't delete dependent data correctly on PostgreSQL.
