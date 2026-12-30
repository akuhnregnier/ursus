# The product

## Goals

### A ready start for a new web application

As a developer I want accounts, administration and a first kind of record to work from the start, so that I can build my own application on them.

## Rules

### Only a few things work without signing in

Anyone can open the web application and the description of the programming interface, sign up, sign in, ask for a password link, set a password with such a link, and ask whether the server is running.
In development mode anyone can also create accounts.
Everything else needs a signed-in, active account.

### The interface other programs use is under `/api/v1`

Its machine-readable description is at `/api/v1/openapi.json`, and pages to read it are at `/docs` and `/redoc`.

### Lists come newest first, in portions

Accounts and items that have a creation time are listed by it, the newest first.
A request gets the first 100 unless it asks to skip some or for another number.
