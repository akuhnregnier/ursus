# Accounts, teams and signing in

## Goals

- As a visitor I want to set up a team or join one with little effort, so that I can start discussing.

## Rules

### Registering asks for name, email, password and a team

First name, last name, email address, password and a team are required.
The team is either a new one, given by its name, or an existing one, picked from a list.
The password needs at least 3 characters.
Registering signs the new user in, if the details are short and use only Western European characters.

### An email address can be registered once

Registering with the address of an existing account, written exactly the same, is refused.

### Anyone can join any team

No invitation or approval is needed.
The names of all teams can be seen without signing in.
Two teams may have the same name.

### Signing in takes email and password

The sign-in form accepts only a well-formed email address and a password of at least 5 characters.
A wrong password and an unknown address give the same answer.

### A sign-in lasts over a reload

A signed-in user stays signed in when the page is loaded again, until they sign out.

### The pages of the app need a sign-in

A visitor who isn't signed in and opens one of them is sent to the sign-in page.
After signing in or registering they arrive at the page they wanted, without anything that followed a "?" in its address, or else at the dashboard.
A request that the server rejects as not signed in leads to the sign-in page too.

### Signed-in users skip the sign-in and registration pages

They are sent on into the app.

### The start page leads into the app

"Get started" opens the dashboard for a signed-in user and the sign-in page for everyone else.
An address that doesn't exist shows a "Not Found" page with a way back to the start page.

### The dashboard greets the user

It shows their name, their role and what that role can do.
