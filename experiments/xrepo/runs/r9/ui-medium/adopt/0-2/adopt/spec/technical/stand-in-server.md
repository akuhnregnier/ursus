# The stand-in server

## Constraints

### The app can be tried and tested without a real server

A stand-in can answer inside the browser, which then keeps the data itself, or run as a small server on the developer's machine.
Automated tests use it too.

## Decisions

### The stand-in answers real HTTP requests and keeps the same rules as the product

Reason: the application and its tests work as they would with a real server, so nothing in them has to be faked.

### The stand-in is not secure enough for real use

Its sign-in token can be forged and its cookie is readable by scripts.
Reason: it only stands in for the server during development, tests and the demo.
