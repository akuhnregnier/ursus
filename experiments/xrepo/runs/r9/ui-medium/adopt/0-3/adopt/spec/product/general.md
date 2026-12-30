# The whole product

A collaboration platform on which the members of a team discuss topics.

## Goals

As a team I want one shared place for our discussions, so that what we say about a topic stays together.

## Rules

### A person is a member of one team and is an admin or a user

Who starts a team is its admin.
Who joins an existing team is a user.
The product offers no way to change a role or to move to another team.

### Discussions and members stay within their team

Nothing of another team's discussions or member list is shown to them.

### Without an account only the public pages and the list of team names are open

The public pages are the start page, registration, login and the page for unknown addresses.
The list of teams is needed to join one.
Everything under the application itself asks for a login first.

### The server decides what somebody may do

Hiding a button is a convenience and protects nothing.
The server refuses what a person may not do, also when the request doesn't come from this application.

### What people write is shown as formatted text without anything that runs

The text of discussions and comments may use Markdown.
Scripts and other active content in it are removed before it is shown.

### Every failed request is reported with the server's message

A notice with the title "Error" shows what the server said, or what went wrong with the connection.

### A successful change is confirmed with a notice

This holds for creating, changing and deleting discussions, comments, members and one's own profile.
Notices stay until the person closes them or the page is loaded anew.

### Deleting asks for confirmation first

This holds for discussions, comments and members.
A deletion can't be undone.
