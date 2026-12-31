# The server as a whole

## Rules

### Other programs can use everything through one interface

The interface is found under `/api/v1`.
Its description and the pages that document it can be read without signing in, also in production.

### A web page from another address can't use the interface

A browser lets pages call it only if they come from the server's own address or from the one address that the operator names for the web app.

### Lists come in pages, the newest first

A list of accounts or items gives up to 100 entries unless the caller asks for another number, and the caller can skip entries to get the following ones.
The product sets no highest number.
Entries are ordered by the time they were made, the newest first.
Entries without a recorded time come before them.
