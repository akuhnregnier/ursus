# Signing in and out

## Goals

As a member I want to get back to my team with my email address and password, so that nobody else acts in my name.

## Rules

### A wrong address and a wrong password look the same

Both are answered with "Invalid username or password".

### Signing in returns you to where you were

A visitor who was sent to sign-in from a page of the app gets back to that page afterwards, without page number or other additions to its address.
This also holds when they register instead.
Otherwise they land on the dashboard.

### Signed-in users skip sign-in

Opening sign-in or registration while signed in leads on into the app.

### You stay signed in

Reloading the page keeps you signed in, and the sign-in does not run out while the browser stays open.

### Signing out

Signing out leads to sign-in, which remembers the page you were on and returns the next one who signs in there to it.
