# The server as a whole

## Rules

### The web app and the API share one address

The server delivers the web app and, below `/api/v1`, the API at the same address.

### Lists come in pieces

A list of items or accounts returns at most 100 entries unless the caller asks for another number.
The caller can also say how many entries to skip.

### Lists show the newest first

Entries with a recorded creation time are ordered from newest to oldest.
