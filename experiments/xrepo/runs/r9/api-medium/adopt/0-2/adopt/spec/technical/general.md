# Technical: all of the server

## Constraints

### Data is kept in PostgreSQL

Any provider of a PostgreSQL database will do.

### It can be deployed to FastAPI Cloud or with Docker Compose on an own server

On an own server, visitors reach it over HTTPS with automatically obtained certificates.

### The programming interface lives under /api/v1

Programs that use the server rely on these addresses.
The web app and the server share one address.

## Decisions

### The web app's calls are generated from the server's interface description

Operation names are built from the area and the name of each operation.
Reason: the web app's generated functions get stable, readable names.

### Changes to the database structure are migrations

Reason: existing installations keep their data.

### Accounts and items have random identifiers

Reason: numbers in sequence can be guessed and tell how many there are.
