# The server

## Constraints

### It is a Python server with a PostgreSQL database

It needs Python 3.14 or newer.

### It runs on FastAPI Cloud or on one's own server with Docker Compose

On one's own server it is reached over HTTPS, with certificates obtained automatically.

### Settings come from the environment

Secrets and addresses of a deployment are not written into the code.
The `.env` file in the repository is meant for local development, and secrets of a deployment are never put into it.

### Existing data survives an update

Changes to the database are applied by migrations before the new version runs.

### Tests cover at least 90 percent of the server code

The build on GitHub fails below that.

## Decisions

### One application serves the API and the web app

Both are on one address, the API under `/api/v1`.
Reason: one thing to deploy, and the web app needs no second origin.

### The web app's client is generated from the API description

Operations are named after their group and function, and the generated client uses these names, so renaming one changes the web app.
Reason: server and web app can't drift apart unnoticed.
