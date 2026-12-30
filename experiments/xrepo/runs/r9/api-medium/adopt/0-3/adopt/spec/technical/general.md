# Building the server

## Constraints

### Data is kept in PostgreSQL

### It runs in a managed cloud and on one's own server

Both FastAPI Cloud and a server with Docker Compose are supported, the latter with HTTPS.

### Settings come from outside the program

Whoever runs it gives addresses, secrets and durations as environment variables or in a settings file, without changing code.
Secrets of a deployment are not stored in the repository.

## Decisions

### The server also delivers the web application

The built web application is served from the same address as the interface.
Reason: there is only one thing to deploy and one address to secure.

### The web application's client is generated from the interface description

The name of each operation there is made of its group and its function name, so renaming either changes the client.
Reason: client and server can't drift apart unnoticed.

### What only development needs hangs on one setting that is off by default

Reason: a deployment where nobody thought about it stays closed.

### Emails are designed as React Email components

The HTML the server sends is generated from them, stored with the server and not edited by hand.
Reason: the server needs no JavaScript tools to send an email.
