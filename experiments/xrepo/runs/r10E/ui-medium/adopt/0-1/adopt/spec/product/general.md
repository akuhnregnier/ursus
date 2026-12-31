# The whole app

Bulletproof React, the app in `apps/react-vite`: people in a team discuss topics with each other.

## Goals

As a React developer I want to see a realistic app built with recommended practices, so that I can apply them to my own.

## Rules

### Every account has one team and one of two roles

The roles are admin and user (a member).
Who creates a team when registering is its admin, who joins an existing team is a member.
The app offers no way to change a role or to move to another team.

### Discussions and people are shown by team

The list of discussions and the list of users hold only those of your own team.
A discussion of another team can't be opened.

### Actions are confirmed and failures reported

Creating, changing and deleting discussions, comments, accounts of others and one's own profile show a success notice.
A request that the server refuses or that fails shows an error notice with the server's message.
Where the session is gone, the app goes to sign-in instead, and the notice may vanish with the page.
Notices don't disappear by themselves.

### Written texts can be formatted

The bodies of discussions and comments are read as Markdown.

### The demo keeps its data in the visitor's browser

In the demo that runs without a server, accounts, teams, discussions and comments are stored in that browser only.
With one open tab, they are still there after a reload.
