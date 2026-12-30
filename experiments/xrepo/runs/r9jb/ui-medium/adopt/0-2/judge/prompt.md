The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/discussions.md, Rules, "The list shows the team's discussions, ten per page"] They stand in the order in which they were created, the oldest first, each with title and date.
2. [product/general.md, Rules, "It works on phones and large screens"] On a small screen the navigation is behind a menu button.
3. [product/accounts.md, Rules, "Anybody can join any team"] The names of all teams are offered to every visitor.
4. [product/team.md, Rules, "An admin can delete members of the team"] A deleted person can no longer use the account.
5. [product/team.md, Rules, "The home page leads into the app"] "Get started" opens the dashboard for a signed-in user and the sign-in page for everybody else.
6. [product/general.md, Rules, "The user is told what happened"] Messages stay until the user closes them or the page is loaded anew.
7. [product/general.md, Rules, "A team sees only its own discussions and members"] A discussion of another team is reported as not found.
8. [product/comments.md, Rules, "Comments appear oldest first, ten at a time"] A button loads the next ten.
9. [product/general.md, Rules, "The user is told what happened"] Creating, changing and deleting discussions, comments, members or the own profile is confirmed by a message.
10. [product/comments.md, Rules, "Everybody in the team can comment"] A comment has a text, which is required.
11. [product/accounts.md, Rules, "Anybody can join any team"] Joining needs no invitation and no approval.
12. [product/general.md, Rules, "Text written by users can't run code"] Anything in them that would run code in a reader's browser is removed before it is shown.
13. [product/accounts.md, Rules, "An email address registers only once"] A second registration with the same address is refused.
14. [product/accounts.md, Rules, "The user stays signed in until they sign out"] Reloading the page keeps the user signed in.
15. [product/general.md, Rules, "The user is told what happened"] A request that fails shows an error message with the reason.
16. [product/general.md, Rules, "Everything inside the app needs a signed-in user"] The home page, the sign-in page and the registration page are open to everybody.
17. [product/team.md, Rules, "Only admins get the list of members"] It shows each member's first name, last name, email address, role and when they joined, all on one page.
18. [product/general.md, Rules, "Deleting asks first"] A discussion, a comment or a member is only deleted after the user confirms it in a dialog.
19. [product/general.md, Rules, "There are two roles, admin and member"] The role is shown as `ADMIN` or `USER`; a member is a `USER`.
20. [product/team.md, Rules, "Users can change their own profile"] The app offers no way to change the role or the team.
21. [technical/stand-in-server.md, Decisions, "The stand-in answers real HTTP requests and keeps the same rules as the product"] Reason: the application and its tests work as they would with a real server, so nothing in them has to be faked.
22. [product/discussions.md, Goals, ""] - As an admin I want to open topics for my team, so that the team has something to discuss and it stays in order.
23. [technical/general.md, Constraints, "Data and permissions belong to a separate server"] The application talks to it over an HTTP API, and its address is set when the application is built.
24. [product/team.md, Goals, ""] - As a user I want to see and correct my own details, so that others know who I am.
25. [technical/general.md, Constraints, "It runs in the browser as static files"] It can be delivered by any static host or CDN.
26. [product/comments.md, Goals, ""] - As a member of a team I want to answer in a discussion, so that my view is heard.
27. [technical/general.md, Constraints, "It runs in the browser as static files"] Every address of the app has to serve the application.
28. [product/team.md, Goals, ""] - As an admin I want to see who is in my team and remove people, so that only the right people take part.
29. [technical/general.md, Decisions, "The sign-in is kept in a cookie"] Reason: a token in the browser's storage can be stolen by injected scripts, and one in memory is lost on reload.
30. [technical/general.md, Constraints, "Data and permissions belong to a separate server"] The server has to check every permission itself; what the application hides is convenience and no protection.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
