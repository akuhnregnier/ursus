# The whole server

## Constraints

### It runs on FastAPI Cloud and on one's own server with Docker Compose

### Data is kept in PostgreSQL

### Operators configure it through environment variables, without changing code

### On one's own server it is reached over HTTPS only

Requests over plain HTTP are redirected.

## Decisions

### One server delivers both the interface and the web app

Reason: both then have the same address, and there is one thing to deploy.

### The database changes only through migrations, run before the new version starts

Reason: data that exists is carried over in a known way.

### Records are identified by random UUIDs

Reason: identifiers can't be guessed or counted.

### Each operation is named after its group and its function

Reason: the web app's generated client takes its function names from these.

### Emails are written as React Email components, and the HTML the server sends is generated from them

Reason: an edit to the generated HTML would be lost at the next generation.
