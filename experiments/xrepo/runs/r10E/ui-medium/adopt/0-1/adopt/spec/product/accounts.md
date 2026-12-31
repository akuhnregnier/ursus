# Registration and sign-in

## Goals

As a visitor I want my own account in a team, so that I can take part in its discussions.

## Rules

### Registering asks for a person and a team

First name, last name, email address, password and a team are required.
The visitor names a new team, or switches to joining and chooses one of the existing teams once their list has appeared.
Anyone can join any existing team, without invitation or approval.
The names of all teams can be read without signing in.

### An email address can be registered once

Registering with exactly the same address as an existing account is refused.

### Signing in takes email address and password

A wrong address and a wrong password give the same message.

### A session lasts across reloads

After registering or signing in, the user is signed in, also after reloading the page.
Signing out ends the session; other open tabs may go on showing pages until they ask the server for something or are reloaded.

### Pages of the app need a session

A visitor who loads a page under the app area without a session is sent to sign-in.
After signing in or registering they arrive at that page, or else at the dashboard; a list starts at its first page again.
Somebody who is signed in and opens sign-in or registration is sent on in the same way.
After signing out, the sign-in page leads back to the page that was left.
