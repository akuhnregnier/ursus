The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "Registration creates a new team or joins an existing one"] They either name a new team and become its admin, or pick an existing team and become a member of it.
2. [product/general.md, Rules, "The user is told what happened"] A failed request is not repeated by itself.
3. [product/accounts.md, Rules, "The user stays signed in until they sign out"] Reloading the page keeps the user signed in.
4. [product/accounts.md, Rules, "Anybody can join any team"] Joining needs no invitation and no approval.
5. [product/accounts.md, Rules, "After signing in the user is where they wanted to go"] Somebody who is signed in and opens the sign-in or registration page is sent on in the same way.
6. [product/general.md, Rules, "There are two roles, admin and member"] Everybody who has an account belongs to one team and has one of the two roles in it.
7. [product/discussions.md, Rules, "The list shows the team's discussions, ten per page"] They stand in the order in which they were created, the oldest first, each with title and date.
8. [product/general.md, Rules, "Text written by users can't run code"] Anything in them that would run code in a reader's browser is removed before it is shown.
9. [product/team.md, Rules, "The home page leads into the app"] "Get started" opens the dashboard for a signed-in user and the sign-in page for everybody else.
10. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] Creating and deleting are offered to admins only, on the list of discussions.
11. [product/team.md, Rules, "Users can change their own profile"] First name, last name, email address and a short text about themselves can be changed; all but the text are required.
12. [product/accounts.md, Rules, "The user stays signed in until they sign out"] If the server no longer accepts the sign-in, the user is sent to the sign-in page.
13. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] A discussion is changed on its own page.
14. [product/team.md, Rules, "The dashboard greets the user"] It shows the user's name and role and what that role can do.
15. [product/general.md, Rules, "There are two roles, admin and member"] Each team starts with one admin, the person who created it.
16. [product/general.md, Rules, "Everything inside the app needs a signed-in user"] The home page, the sign-in page and the registration page are open to everybody.
17. [product/general.md, Rules, "Text written by users can't run code"] Discussions and comments are written in Markdown and shown formatted.
18. [product/general.md, Rules, "There are two roles, admin and member"] The role is shown as `ADMIN` or `USER`; a member is a `USER`.
19. [product/team.md, Rules, "An admin can delete members of the team"] A deleted person can no longer use the account.
20. [product/comments.md, Rules, "A comment can be deleted by its author and by an admin"] Nobody else is offered to delete it.
21. [product/accounts.md, Rules, "Registration creates a new team or joins an existing one"] A person gives first name, last name, email address and password, all of them required.
22. [product/team.md, Rules, "Only admins get the list of members"] The navigation offers it to admins only, and others who open its address are told that only admins can view it.
23. [product/team.md, Rules, "Users can change their own profile"] The app offers no way to change the role or the team.
24. [product/general.md, Rules, "A team sees only its own discussions and members"] The list of discussions, a single discussion and the list of members show only what belongs to the team of the person who is signed in.
25. [product/team.md, Rules, "Only admins get the list of members"] It shows each member's first name, last name, email address, role and when they joined, all on one page.
26. [product/general.md, Rules, "The user is told what happened"] Messages stay until the user closes them or the page is loaded anew.
27. [product/comments.md, Rules, "Everybody in the team can comment"] A comment has a text, which is required.
28. [product/accounts.md, Rules, "Anybody can join any team"] The names of all teams are offered to every visitor.
29. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] The server refuses these actions from members.
30. [product/accounts.md, Rules, "Sign-in uses email address and password"] A wrong address and a wrong password give the same error, so it doesn't tell which of them was wrong.
31. [product/accounts.md, Rules, "An email address registers only once"] A second registration with the same address is refused.
32. [product/general.md, Rules, "Deleting asks first"] A discussion, a comment or a member is only deleted after the user confirms it in a dialog.
33. [product/discussions.md, Rules, "The list shows the team's discussions, ten per page"] The page is part of the address, so it can be linked and reloaded.
34. [product/general.md, Rules, "An unknown address is not a dead end"] An address that doesn't exist shows a "not found" page with a link to the home page.
35. [product/general.md, Rules, "A team sees only its own discussions and members"] A discussion of another team is reported as not found.
36. [product/general.md, Rules, "The user is told what happened"] A request that fails shows an error message with the reason.
37. [product/general.md, Rules, "The user is told what happened"] Creating, changing and deleting discussions, comments, members or the own profile is confirmed by a message.
38. [product/accounts.md, Rules, "The user stays signed in until they sign out"] Signing out leads to the sign-in page, which remembers the page the user was on.
39. [product/general.md, Rules, "Changes by others don't appear by themselves"] What was loaded is treated as current for a minute, and returning to the browser window loads nothing anew.
40. [product/general.md, Rules, "Everything inside the app needs a signed-in user"] Somebody who is not signed in and opens any other page of the app is sent to the sign-in page and, after signing in, back to that page; a list then starts at its first page.
41. [technical/general.md, Constraints, "Data and permissions belong to a separate server"] The application talks to it over an HTTP API, and its address is set when the application is built.
42. [technical/general.md, Decisions, "The sign-in is kept in a cookie"] The browser sends it with every request, and a real server should make it unreadable for scripts.
43. [technical/general.md, Decisions, "Code flows from shared parts to features to the application"] Features don't use each other; the application layer combines them.
44. [technical/general.md, Constraints, "It runs in the browser as static files"] It can be delivered by any static host or CDN.
45. [technical/stand-in-server.md, Constraints, "The app can be tried and tested without a real server"] Automated tests use it too.
46. [technical/general.md, Decisions, "Code flows from shared parts to features to the application"] Reason: each feature can be understood and changed by itself, also as the project and the team grow.
47. [technical/general.md, Decisions, "The sign-in is kept in a cookie"] Reason: a token in the browser's storage can be stolen by injected scripts, and one in memory is lost on reload.
48. [technical/general.md, Constraints, "Data and permissions belong to a separate server"] The server has to check every permission itself; what the application hides is convenience and no protection.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
