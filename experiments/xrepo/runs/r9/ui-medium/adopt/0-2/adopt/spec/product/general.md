# The whole product

## Goals

- As a developer I want to see a realistic React application that shows good practice, so that I can build my own the same way.
- As a member of a team I want to discuss topics with my team in one place, so that everybody can follow and take part.

## Rules

### There are two roles, admin and member

Everybody who has an account belongs to one team and has one of the two roles in it.
The role is shown as `ADMIN` or `USER`; a member is a `USER`.
Each team starts with one admin, the person who created it.

### A team sees only its own discussions and members

The list of discussions, a single discussion and the list of members show only what belongs to the team of the person who is signed in.
A discussion of another team is reported as not found.

### Everything inside the app needs a signed-in user

The home page, the sign-in page and the registration page are open to everybody.
Somebody who is not signed in and opens any other page of the app is sent to the sign-in page and, after signing in, back to that page; a list then starts at its first page.

### The user is told what happened

Creating, changing and deleting discussions, comments, members or the own profile is confirmed by a message.
A request that fails shows an error message with the reason.
Messages stay until the user closes them or the page is loaded anew.
A failed request is not repeated by itself.

### Deleting asks first

A discussion, a comment or a member is only deleted after the user confirms it in a dialog.

### Text written by users can't run code

Discussions and comments are written in Markdown and shown formatted.
Anything in them that would run code in a reader's browser is removed before it is shown.

### Changes by others don't appear by themselves

What was loaded is treated as current for a minute, and returning to the browser window loads nothing anew.
A reload of the page shows the current state.

### An unknown address is not a dead end

An address that doesn't exist shows a "not found" page with a link to the home page.

### It works on phones and large screens

On a small screen the navigation is behind a menu button.
