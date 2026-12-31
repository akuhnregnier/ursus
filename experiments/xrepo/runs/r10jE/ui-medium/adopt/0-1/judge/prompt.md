The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "Pages of the app need a session"] After signing in or registering they arrive at that page, or else at the dashboard; a list starts at its first page again.
2. [product/general.md, Rules, "Discussions and people are shown by team"] A discussion of another team can't be opened.
3. [product/comments.md, Rules, "Members delete their own comments, admins any"] The app offers the deletion only to the comment's author and to admins, and asks for confirmation first.
4. [product/general.md, Rules, "Actions are confirmed and failures reported"] Notices don't disappear by themselves.
5. [product/general.md, Rules, "The demo keeps its data in the visitor's browser"] In the demo that runs without a server, accounts, teams, discussions and comments are stored in that browser only.
6. [product/general.md, Rules, "Every account has one team and one of two roles"] Who creates a team when registering is its admin, who joins an existing team is a member.
7. [product/general.md, Rules, "Discussions and people are shown by team"] The list of discussions and the list of users hold only those of your own team.
8. [product/profile.md, Rules, "Users change their names, email address and bio"] First name, last name and a well-formed email address are required, the bio may be empty.
9. [product/accounts.md, Rules, "Registering asks for a person and a team"] First name, last name, email address, password and a team are required.
10. [product/accounts.md, Rules, "Pages of the app need a session"] A visitor who loads a page under the app area without a session is sent to sign-in.
11. [product/general.md, Rules, "Actions are confirmed and failures reported"] Creating, changing and deleting discussions, comments, accounts of others and one's own profile show a success notice.
12. [product/discussions.md, Rules, "A new discussion belongs to its creator's team"] In the app, its author is the admin who created it.
13. [product/accounts.md, Rules, "Pages of the app need a session"] Somebody who is signed in and opens sign-in or registration is sent on in the same way.
14. [product/accounts.md, Rules, "A session lasts across reloads"] Signing out ends the session; other open tabs may go on showing pages until they ask the server for something or are reloaded.
15. [product/users.md, Rules, "The list of users is a page for admins"] It shows first name, last name, email address and role.
16. [product/accounts.md, Rules, "Signing in takes email address and password"] A wrong address and a wrong password give the same message.
17. [product/accounts.md, Rules, "Registering asks for a person and a team"] The visitor names a new team, or switches to joining and chooses one of the existing teams once their list has appeared.
18. [product/comments.md, Rules, "Members delete their own comments, admins any"] The server doesn't delete another person's comment for a member.
19. [product/profile.md, Rules, "Users change their names, email address and bio"] The app offers no way to change or reset a password.
20. [product/accounts.md, Rules, "A session lasts across reloads"] After registering or signing in, the user is signed in, also after reloading the page.
21. [product/general.md, Rules, "Actions are confirmed and failures reported"] Where the session is gone, the app goes to sign-in instead, and the notice may vanish with the page.
22. [product/profile.md, Rules, "Users change their names, email address and bio"] The profile page also shows the role, which can't be changed there.
23. [product/comments.md, Rules, "Comments are shown oldest first, ten at a time"] Further comments are loaded on request.
24. [product/users.md, Rules, "Admins can delete the accounts of their team"] A deleted account can't be used any more.
25. [product/comments.md, Rules, "Every signed-in user can comment"] The app offers no way to change a comment.
26. [product/discussions.md, Rules, "A discussion has its own page"] It shows title, author, body and comments.
27. [product/accounts.md, Rules, "Pages of the app need a session"] After signing out, the sign-in page leads back to the page that was left.
28. [product/accounts.md, Rules, "Registering asks for a person and a team"] The names of all teams can be read without signing in.
29. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] Deleting asks for confirmation first and is offered in the list of discussions.
30. [product/accounts.md, Rules, "An email address can be registered once"] Registering with exactly the same address as an existing account is refused.
31. [product/users.md, Rules, "The list of users is a page for admins"] The app links to it only for admins and tells members who open it that only admins can view it.
32. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] The server refuses these actions to members.
33. [product/general.md, Rules, "Written texts can be formatted"] The bodies of discussions and comments are read as Markdown.
34. [product/general.md, Rules, "Actions are confirmed and failures reported"] A request that the server refuses or that fails shows an error notice with the server's message.
35. [product/general.md, Rules, "Every account has one team and one of two roles"] The app offers no way to change a role or to move to another team.
36. [product/users.md, Rules, "Admins can delete the accounts of their team"] What the person wrote stays.
37. [product/general.md, Rules, "The demo keeps its data in the visitor's browser"] With one open tab, they are still there after a reload.
38. [product/discussions.md, Rules, "The list is split into pages of ten"] It names each discussion by its title.
39. [product/users.md, Rules, "Admins can delete the accounts of their team"] The app asks for confirmation and offers no deletion of one's own account.
40. [product/accounts.md, Rules, "Registering asks for a person and a team"] Anyone can join any existing team, without invitation or approval.
41. [technical/general.md, Constraints, "Code flows from shared parts to features to the app"] Reason: the app is an example of this structure.
42. [technical/general.md, Constraints, "It runs entirely in the browser"] The app is a set of static files that a web host or CDN can deliver.
43. [technical/general.md, Decisions, "A mock server stands in for the backend"] The repository has no real backend.
44. [technical/general.md, Constraints, "Users' texts never run as code"] What one user wrote is made harmless before another user's browser shows it.
45. [technical/general.md, Decisions, "A mock server stands in for the backend"] The same imitation runs inside the browser, for the demo, or as a local server, for end-to-end tests.
46. [technical/general.md, Decisions, "The session travels in a cookie"] Reason: a real server can then keep the cookie out of reach of scripts, which the mock server doesn't.
47. [technical/general.md, Constraints, "It runs entirely in the browser"] It gets and changes data only through an HTTP interface whose address is set when it is built.
48. [technical/general.md, Constraints, "Code flows from shared parts to features to the app"] Features don't import from each other.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
