# Building the server

## Constraints

### It runs on a server of one's own and on FastAPI Cloud

One way is Docker Compose with automatic HTTPS, the other the hosted service.

### Data is kept in PostgreSQL

The deployment steps bring an existing database up to date through migrations before a new version runs.
The server doesn't do this by itself when it starts.

### It is configured by settings from the environment

Secrets of a deployment are not stored in the repository.

### Backend tests cover at least 90 percent of the code

CI fails below that.

## Decisions

### The web app's client is generated from the interface description

Operation names in the description are made of the group and the function name.
Reason: the generated client takes its names from them, so renaming either breaks the web app.

### Email layouts are written in React Email

The HTML that the server sends is generated from them and not edited by hand.
Reason: a hand edit is lost at the next export.

### Idle connections stay open longer than the proxy keeps them

In the Docker Compose setup the server's idle timeout is above the proxy's 90 seconds.
Reason: the proxy would otherwise reuse connections that the server has closed.
