# The product as a whole

## Goals

- As a developer I want to see a small but complete team discussion app built well, so that I can take over its practices for my own React app.

## Rules

### There are two roles: admin and member

Whoever founds a team when registering is its admin, and whoever joins an existing team is a member.
The app offers no way to change a role or to move to another team.

### Deleting asks for confirmation

Before a discussion, a comment or a user is deleted, the app asks whether it should be.

### A form beside the page closes itself once saving worked

Once the change is saved, the form closes and a success message appears.
If saving fails, the form stays open with what was typed.

### Refusals and failures are reported

A request that the server refuses or that fails shows an error message, with the server's explanation if it sends one.
Error and success messages don't disappear by themselves; loading the page anew clears them.

### Discussions and comments are written in Markdown

Their text is shown formatted.
Anything in it that could run code in the reader's browser is removed.

### With the built-in demo server, data stays in the visitor's browser

Whoever runs the app can switch on a demo server that lives inside the app.
Accounts, teams, discussions and comments are then kept in that browser only, and nobody on another device sees them.
While only one tab is in use, they are still there after a reload.
