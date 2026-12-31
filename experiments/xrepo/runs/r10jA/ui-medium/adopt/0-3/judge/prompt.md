The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "A person is a member of one team and is an admin or a user"] Who starts a team is its admin.
2. [product/accounts.md, Rules, "After login or registration the person arrives where they wanted to go"] Somebody who is sent to the login from a page of the application returns to that page afterwards, also if they register instead.
3. [product/general.md, Rules, "Without an account only the public pages and the list of team names are open"] Everything under the application itself asks for a login first.
4. [product/accounts.md, Rules, "An email address that already has an account can't register again"] The person is told that the user already exists.
5. [product/discussions.md, Rules, "A discussion page shows the discussion and its comments"] It shows the title, when it was created, who wrote it and the text.
6. [product/accounts.md, Rules, "Anybody can join any team"] No invitation and no approval is needed.
7. [product/discussions.md, Rules, "The list shows ten discussions per page, the oldest first"] Admins can also delete from the list.
8. [product/general.md, Rules, "The server decides what somebody may do"] The server refuses what a person may not do, also when the request doesn't come from this application.
9. [product/accounts.md, Rules, "Team names need not be unique"] Two teams may carry the same name, and the list shows both.
10. [product/general.md, Rules, "A person is a member of one team and is an admin or a user"] Who joins an existing team is a user.
11. [product/general.md, Rules, "What people write is shown as formatted text without anything that runs"] Scripts and other active content in it are removed before it is shown.
12. [product/accounts.md, Rules, "After login or registration the person arrives where they wanted to go"] Without such a page they arrive on the dashboard.
13. [product/discussions.md, Rules, "The list shows ten discussions per page, the oldest first"] The page number is part of the address.
14. [product/profile.md, Rules, "A person can change their first name, last name, email and bio"] First name, last name and a well formed email address are required, the bio may be empty.
15. [product/accounts.md, Rules, "A failed login doesn't say which part was wrong"] An unknown email and a wrong password get the same message.
16. [product/general.md, Rules, "What people write is shown as formatted text without anything that runs"] The text of discussions and comments may use Markdown.
17. [product/discussions.md, Rules, "The list shows ten discussions per page, the oldest first"] Each line shows the title, when it was created, and a link to view it.
18. [product/members.md, Rules, "Only an admin sees the list of members"] The menu offers it to admins only, and a user who opens its address is told that only admins can view it.
19. [product/general.md, Rules, "Discussions and members stay within their team"] Nothing of another team's discussions or member list is shown to them.
20. [product/members.md, Rules, "Only an admin sees the list of members"] It shows all members at once with first name, last name, email, role and when they joined.
21. [product/members.md, Rules, "An admin can delete members of their own team"] The list offers no way to delete one's own account.
22. [product/general.md, Rules, "Deleting asks for confirmation first"] A deletion can't be undone.
23. [product/comments.md, Rules, "Every member can comment on a discussion of their team"] A comment has a text, which is required.
24. [product/general.md, Rules, "The server decides what somebody may do"] Hiding a button is a convenience and protects nothing.
25. [product/general.md, Rules, "Without an account only the public pages and the list of team names are open"] The public pages are the start page, registration, login and the page for unknown addresses.
26. [product/general.md, Rules, "A person is a member of one team and is an admin or a user"] The product offers no way to change a role or to move to another team.
27. [product/accounts.md, Rules, "Registration asks for name, email, password and a team"] The person either names a new team or switches to "Join Existing Team" and picks one from the list.
28. [product/members.md, Rules, "An admin can delete members of their own team"] A deleted member can't log in any more, and their email address can be used to register again.
29. [product/navigation.md, Rules, "The start page leads into the application"] "Get started" goes to the dashboard for somebody who is logged in, and to the login otherwise.
30. [product/navigation.md, Rules, "Every page of the application offers the same menu"] The profile and signing out are in the user menu.
31. [product/navigation.md, Rules, "Every page of the application offers the same menu"] On narrow screens the menu opens from a button.
32. [product/general.md, Rules, "Every failed request is reported with the server's message"] A notice with the title "Error" shows what the server said, or what went wrong with the connection.
33. [product/profile.md, Rules, "A person can change their first name, last name, email and bio"] Role and team can't be changed there.
34. [product/general.md, Rules, "Without an account only the public pages and the list of team names are open"] The list of teams is needed to join one.
35. [product/general.md, Rules, "A successful change is confirmed with a notice"] This holds for creating, changing and deleting discussions, comments, members and one's own profile.
36. [product/accounts.md, Rules, "A login lasts across reloads"] It ends when the person signs out, their account no longer exists, or the browser ends its session.
37. [product/general.md, Rules, "A successful change is confirmed with a notice"] Notices stay until the person closes them or the page is loaded anew.
38. [product/general.md, Rules, "Deleting asks for confirmation first"] This holds for discussions, comments and members.
39. [product/accounts.md, Rules, "A request without a valid login leads to the login page"] This happens for example after the person's account was deleted while the application was open.
40. [product/profile.md, Rules, "A person can change their first name, last name, email and bio"] The new details are shown right after saving.
41. [technical/general.md, Decisions, "A mock API stands in for the server"] It is not a secure server: what it accepts is no statement of what a real server may accept.
42. [technical/general.md, Decisions, "A mock API stands in for the server"] It answers the same requests in development, in the demo and in the tests, and keeps its data in the browser or, run on its own, in a file.
43. [technical/general.md, Constraints, "The application runs entirely in the browser and is served as static files"] Every address of the application has to deliver the same start file.
44. [technical/general.md, Constraints, "The login is a cookie that the server sets"] With a real server it is out of reach of scripts and only sent over encrypted connections.
45. [technical/general.md, Decisions, "Features don't use each other, and code depends in one direction only"] Reason: each feature stays independent and the code stays predictable as it grows; the linter enforces it.
46. [technical/general.md, Decisions, "Features don't use each other, and code depends in one direction only"] Shared parts may be used by features and the application, features only by the application, which is where features are combined.
47. [technical/general.md, Constraints, "The login is a cookie that the server sets"] The application sends it with every request and never stores a login token itself.
48. [technical/general.md, Decisions, "A mock API stands in for the server"] Reason: the application can be built and tested without a backend, over real HTTP calls.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
