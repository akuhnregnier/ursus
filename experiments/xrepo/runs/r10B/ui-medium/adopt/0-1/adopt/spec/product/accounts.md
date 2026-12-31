# Accounts

## Goals

As a visitor I want an account of my own, so that I can take part in my team.

## Rules

### What registering asks for

First name, last name, email address, a password of at least three characters, and a team (see Teams).
An email address that already has an account is refused if it is written exactly the same, capitals included.
Registering signs the person in at once.

### Logging in

People log in with email address and password.
This works for a password of at least five characters and an address of the usual form (name@domain.tld) that no other account uses.
A wrong address or password is answered with "Invalid username or password", without saying which of the two was wrong.

### Back to where you were headed

A visitor who was sent to log in from an address inside the application gets to that page after logging in or registering, also when switching between the two forms.
What stood after a "?" in the address, such as a page number, is lost.
Without such a page they get to the dashboard.
Somebody who is already signed in and opens the log-in or registration page is sent on in the same way.

### Staying signed in and signing out

Reloading keeps a person signed in.
"Sign Out" in the user menu leads to the log-in page, and logging in there returns to the page that was left.

### A session that the server no longer accepts

As soon as the server answers a request with "not signed in", the log-in page is loaded.

### The profile

A person sees their first name, last name, email address, role and bio.
They can change their names, email address and bio, but no screen lets them change their role or team.
Names and a well-formed email address are required, the bio may be empty.
