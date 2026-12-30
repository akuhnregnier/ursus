# Running the application

## Goals

### Put it online safely

As an operator I want to set the application up with my own settings, so that it does not run in public with the example secrets.

## Rules

### Example secrets are refused

Outside development mode the server does not start while the signing key, the database password or the first administrator's password is `changethis`.
In development mode it only warns.

### Development mode is off unless switched on

In it, anyone can create accounts without signing in and without the usual checks, for automated tests.
No error reports are sent.
The settings file that comes with the project for local work switches it on.

### Setting up creates the first administrator

Preparing a new installation brings the database up to date and creates an administrator with the configured address and password.

### One address serves the application and its interface

Web pages from other addresses may call the server from a browser only if they are at the configured address of the web application.

### Anyone can ask whether the server is running

The answer does not say whether the database can be reached.

### Errors can be reported to Sentry

This happens outside development mode when the operator gives a Sentry address.
