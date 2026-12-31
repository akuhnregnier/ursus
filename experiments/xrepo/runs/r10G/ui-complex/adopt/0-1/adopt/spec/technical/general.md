# Sharing: what every way of building it has to respect

## Constraints

### The app runs in the browser against separate services

Live sessions need a relay server and a database for their drawings, shared links a storage service for drawings, and both a file storage.
The relay server isn't part of this repository.

### Members don't all run the same version

A session has to work between members on newer and older versions of the app, and through a relay server that only knows the older message format.

## Decisions

### The key stands after the `#` of a link

Reason: that part is not sent to the server.
