# The product as a whole

## Goals

- As a developer I want to see a realistic React application built well, so that I can take over its practices.
- As a member of a team I want to discuss topics with my team, so that what we say about them stays in one place.

## Rules

### There are two roles, admin and user

Whoever founds a team when registering is an admin, and whoever joins an existing team is a user.
The app offers no way to change a role or to move to another team.

### Signed-in users move between the dashboard, the discussions and their profile

The dashboard greets the user by name and says their role and what it allows with discussions and comments.
Admins also have a Users page in the menu.
A user who opens its address without being an admin is told that only admins can view it.
An address that leads nowhere shows a "not found" page with a way to the start page.

### Deleting asks first

Before a discussion, a comment or a member is deleted, the user has to confirm.

### The user is told how an action went

Creating, changing or deleting a discussion, comment, member or profile is confirmed with a notice.
A request to the server that fails shows an error notice, with the server's reason if it gives one, unless it sends the user to sign in.
A notice stays until the user closes it or the page is loaded anew.

### Text of discussions and comments is shown as Markdown

Anything in it that would run code in the reader's browser is removed.

### With the simulated server, everything stays in the reader's browser

The app can run with a simulated server inside the browser.
Then, used in one tab, accounts, teams, discussions and comments survive a reload, and other browsers don't see them.
