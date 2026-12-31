The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "With the simulated server, everything stays in the reader's browser"] Then, used in one tab, accounts, teams, discussions and comments survive a reload, and other browsers don't see them.
2. [product/general.md, Rules, "With the simulated server, everything stays in the reader's browser"] The app can run with a simulated server inside the browser.
3. [product/discussions.md, Rules, "Only admins change discussions"] Title and text can be changed and are both required.
4. [product/accounts.md, Rules, "The pages of the app need a signed-in user"] After signing in or registering they arrive on the page they wanted, though not necessarily on the same page of a list, and otherwise on the dashboard.
5. [product/accounts.md, Rules, "The pages of the app need a signed-in user"] A visitor who opens one is sent to sign in.
6. [product/comments.md, Rules, "Comments are read from the oldest on, ten at a time"] A new comment behind those shown appears only once they are loaded up to it.
7. [product/discussions.md, Rules, "Members see the discussions of their team"] Discussions that were never changed stand in the order of their creation, the oldest first.
8. [product/members.md, Rules, "Admins see the members of their team"] The Users page lists first name, last name, email and role of each member, all on one page.
9. [product/comments.md, Rules, "Every member can comment on a discussion of the team"] It can't be changed afterwards.
10. [product/comments.md, Rules, "Comments are read from the oldest on, ten at a time"] "Load More Comments" adds the next ten.
11. [product/general.md, Rules, "Deleting asks first"] Before a discussion, a comment or a member is deleted, the user has to confirm.
12. [product/discussions.md, Rules, "Only admins change discussions"] The discussion's page shows the change at once.
13. [product/members.md, Rules, "Admins can remove members of their own team"] A removed person can't sign in any more, and is sent to sign-in at their next request for the team's content.
14. [product/accounts.md, Rules, "Users sign in with email and password"] This works for an account with a usual email address that no other account uses and a password of at least five characters.
15. [product/accounts.md, Rules, "Registering founds a team or joins one"] All of these are required.
16. [product/accounts.md, Rules, "Users can change their own name, email and bio"] The profile page shows the new values at once, along with the role.
17. [product/members.md, Rules, "Admins see the members of their team"] It also shows the month, year and time at which each account was made.
18. [product/accounts.md, Rules, "Registering founds a team or joins one"] A visitor gives first name, last name, email, password and either the name of a new team or one existing team.
19. [product/discussions.md, Rules, "Members see the discussions of their team"] The list shows the title of each and the month, year and time it was created, ten to a page.
20. [product/general.md, Rules, "Signed-in users move between the dashboard, the discussions and their profile"] Admins also have a Users page in the menu.
21. [product/members.md, Rules, "Admins see the members of their team"] A list loaded after the page was opened anew holds only members of the admin's own team.
22. [product/discussions.md, Rules, "Members see the discussions of their team"] All this holds for what is loaded after the page was opened anew.
23. [product/comments.md, Rules, "Users delete their own comments, admins delete anyone's in the discussions they see"] Whoever may delete a comment also sees above it who wrote it and the month, year and time it was written.
24. [product/discussions.md, Rules, "Members see the discussions of their team"] "Previous" goes one page back, and the neighbouring pages can be chosen by their number.
25. [product/accounts.md, Rules, "Registering founds a team or joins one"] Anyone can join any existing team, without an invitation, so the names of all teams can be seen without signing in.
26. [product/general.md, Rules, "Signed-in users move between the dashboard, the discussions and their profile"] A user who opens its address without being an admin is told that only admins can view it.
27. [product/general.md, Rules, "The user is told how an action went"] A notice stays until the user closes it or the page is loaded anew.
28. [product/general.md, Rules, "Text of discussions and comments is shown as Markdown"] Anything in it that would run code in the reader's browser is removed.
29. [product/accounts.md, Rules, "Users can change their own name, email and bio"] First name, last name and a well-formed email are required, and the bio may be empty.
30. [product/discussions.md, Rules, "A discussion has its own page"] It shows the title, the text and the comments, and the name of the author while the author is still a member.
31. [product/discussions.md, Rules, "Only admins create discussions"] Title and text are required.
32. [product/general.md, Rules, "The user is told how an action went"] A request to the server that fails shows an error notice, with the server's reason if it gives one, unless it sends the user to sign in.
33. [product/accounts.md, Rules, "There is no way to change a password or to delete one's own account"] The app offers neither, and no way to recover a forgotten password.
34. [product/general.md, Rules, "There are two roles, admin and user"] The app offers no way to change a role or to move to another team.
35. [product/discussions.md, Rules, "Members see the discussions of their team"] A discussion of another team or one that doesn't exist is reported as not found.
36. [product/general.md, Rules, "The user is told how an action went"] Creating, changing or deleting a discussion, comment, member or profile is confirmed with a notice.
37. [product/general.md, Rules, "There are two roles, admin and user"] Whoever founds a team when registering is an admin, and whoever joins an existing team is a user.
38. [product/general.md, Rules, "Signed-in users move between the dashboard, the discussions and their profile"] The dashboard greets the user by name and says their role and what it allows with discussions and comments.
39. [product/accounts.md, Rules, "Users sign in with email and password"] A signed-in user stays signed in when the page is loaded anew.
40. [product/accounts.md, Rules, "The pages of the app need a signed-in user"] A signed-in user who opens the sign-in or registration page is sent on in the same way.
41. [technical/general.md, Decisions, "One simulated server serves the demo, development and the tests"] Reason: the app can be tried and tested without a real backend, with real requests.
42. [technical/general.md, Constraints, "The app is served as static files and runs in the browser"] The address of that server is set when the app is built.
43. [technical/general.md, Decisions, "The server keeps users signed in with a cookie"] The app sends it along with every request and doesn't keep a token of its own.
44. [technical/general.md, Decisions, "One simulated server serves the demo, development and the tests"] It runs inside the browser, inside the tests or as a process of its own.
45. [technical/general.md, Constraints, "Features don't use each other"] Shared code is used by features, and features are put together by the application layer, never the other way round.
46. [technical/general.md, Decisions, "The server keeps users signed in with a cookie"] Reason: a real server can hide such a cookie from scripts, which protects it from injected code.
47. [technical/general.md, Constraints, "The app is served as static files and runs in the browser"] Everything it keeps for more than one reader goes through a server that it reaches over HTTP.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
