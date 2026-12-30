# Registration and sign-in

## Goals

- As a visitor I want to create an account and either start a team or join one, so that I can take part at once.

## Rules

### Registration creates a new team or joins an existing one

A person gives first name, last name, email address and password, all of them required.
They either name a new team and become its admin, or pick an existing team and become a member of it.

### Anybody can join any team

The names of all teams are offered to every visitor.
Joining needs no invitation and no approval.

### An email address registers only once

A second registration with the same address is refused.

### Sign-in uses email address and password

A wrong address and a wrong password give the same error, so it doesn't tell which of them was wrong.

### After signing in the user is where they wanted to go

After registration or sign-in the user lands on the page that sent them there, otherwise on the dashboard.
Somebody who is signed in and opens the sign-in or registration page is sent on in the same way.

### The user stays signed in until they sign out

Reloading the page keeps the user signed in.
If the server no longer accepts the sign-in, the user is sent to the sign-in page.
Signing out leads to the sign-in page, which remembers the page the user was on.

### There is no way to change or recover a password
