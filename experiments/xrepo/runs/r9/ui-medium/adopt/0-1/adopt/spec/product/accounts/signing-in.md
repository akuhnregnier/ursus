# Registering and signing in

## Goals

As a visitor I want to get an account in my team quickly, so that I can take part in its discussions.

## Rules

### The start page leads into the app

"Get started" opens the dashboard for somebody who is signed in and the sign-in page for everybody else.
The start page also links to the project's source code.

### Registering needs a name, an email address, a password and a team

First name, last name, email address and password are required.
The person either names a new team or joins an existing one.

### Creating a team makes its administrator

Whoever registers with a new team is that team's administrator.

### Anybody can join any team

All existing teams are offered by name, also to visitors.
Joining needs no invitation and no approval, and makes the person a member.

### An email address registers only once

A second registration with the same address is refused.

### A failed sign-in doesn't say what was wrong

An unknown address and a wrong password give the same message.

### Signing in leads back to where the person wanted to go

Somebody who opens a page of the app without being signed in gets the sign-in page, and after signing in or registering the page they asked for.
Without such a page they get the dashboard.

### Signed-in people skip the sign-in pages

Somebody who is signed in and opens the sign-in or registration page is sent on into the app.

### A reload keeps the person signed in

Signing in holds until the person signs out.

### Signing out leads to the sign-in page

The next sign-in from there returns to the page that was left.
