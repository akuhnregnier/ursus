The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "Successful changes are confirmed"] Creating, changing and deleting a discussion, adding and deleting a comment, changing your profile and removing a member each show a confirmation.
2. [product/comments.md, Rules, "Comments are listed oldest first, ten at a time"] A discussion without comments says "No Comments Found".
3. [product/accounts.md, Rules, "Signing out leads to the login page"] The page you left is remembered for the next sign-in.
4. [product/accounts.md, Rules, "You can change your first name, last name, email and bio"] Names and email are required, the bio may be empty.
5. [product/discussions.md, Rules, "The list shows ten discussions a page"] Each has its title, a link to open it and, for the admin, a button to delete it.
6. [product/comments.md, Rules, "Comments are listed oldest first, ten at a time"] "Load More Comments" adds the next ten.
7. [product/discussions.md, Rules, "The server lists and opens a team's discussions only for its members"] Opening a discussion of another team, or one that doesn't exist, shows "Discussion not found" and, instead of the page, "Something went wrong!".
8. [product/members.md, Rules, "The members page is for the admin"] It lists everybody in the team with first name, last name, email and role.
9. [product/accounts.md, Rules, "You can change your first name, last name, email and bio"] A change shows there without reloading.
10. [product/general.md, Rules, "Everybody belongs to one team and has one role in it"] The role is admin or user.
11. [product/accounts.md, Rules, "You can change your first name, last name, email and bio"] The profile page shows these and your role.
12. [product/discussions.md, Rules, "The list shows ten discussions a page"] A team without discussions sees "No Entries Found".
13. [product/accounts.md, Rules, "Signing in takes email and password"] The server answers a wrong pair with "Invalid username or password", without saying which of the two was wrong.
14. [product/accounts.md, Rules, "Anybody can join any existing team"] All teams are offered, without invitation or approval.
15. [product/discussions.md, Rules, "Only the admin creates, changes and deletes discussions"] Users are not offered creating and deleting, and the server refuses all three from them.
16. [product/general.md, Rules, "A failed request is reported on screen"] If the app sends you to the login page at that moment, the message is gone with the old page.
17. [product/members.md, Rules, "The admin can remove any other member of the team"] The server removes nobody for a user, and nobody outside the admin's team.
18. [product/accounts.md, Rules, "After signing in or up you arrive where you were headed"] This also holds after switching between the login and the sign-up page.
19. [product/general.md, Rules, "With the built-in stand-in server, the demo keeps its data in the reader's browser"] If you use one tab, what you enter is still there after a reload.
20. [product/members.md, Rules, "The members page is for the admin"] Only the admin finds it in the menu, and a user who opens its address reads "Only admin can view this.".
21. [product/accounts.md, Rules, "After signing in or up you arrive where you were headed"] Only the page is remembered, not additions to its address such as the page number of a list.
22. [product/members.md, Rules, "The admin can remove any other member of the team"] The app asks for confirmation and offers no way to remove yourself.
23. [product/general.md, Rules, "Everybody belongs to one team and has one role in it"] The app offers no way to change a role, to switch or leave a team, or to delete your own account.
24. [product/discussions.md, Rules, "The list shows ten discussions a page"] A new discussion comes after the older ones.
25. [product/general.md, Rules, "Written texts can be formatted and can't run code"] The texts of discussions and comments are shown with Markdown formatting.
26. [product/comments.md, Rules, "Users delete their own comments, the admin deletes any"] The delete button appears only where you may use it.
27. [product/general.md, Rules, "A failed request is reported on screen"] A message titled "Error" shows what the server said.
28. [product/general.md, Rules, "Written texts can be formatted and can't run code"] Anything in them that would run code in the reader's browser is removed.
29. [product/accounts.md, Rules, "The pages under /app need a signed-in user"] Anybody else is sent to the login page.
30. [product/general.md, Rules, "With the built-in stand-in server, the demo keeps its data in the reader's browser"] Other people, on other devices, don't see it.
31. [product/general.md, Rules, "Everybody belongs to one team and has one role in it"] Whoever creates a team becomes its admin, and whoever joins one becomes a user.
32. [product/comments.md, Rules, "Users delete their own comments, the admin deletes any"] Deleting asks for confirmation.
33. [product/accounts.md, Rules, "After signing in or up you arrive where you were headed"] Without such a page you arrive at the dashboard.
34. [product/members.md, Rules, "A removed member is locked out"] They can't sign in with that account any more, and the next time the app asks the server on their behalf, they end up on the login page.
35. [product/accounts.md, Rules, "The pages under /app need a signed-in user"] The start page is open to everybody, and its "Get started" leads to the dashboard or to the login page.
36. [product/accounts.md, Rules, "An email that already has an account can't sign up again"] This holds for the email written exactly the same, capitals included.
37. [product/accounts.md, Rules, "Signing up asks for first name, last name, email, password and a team"] The team is either the name of a new one or one chosen from the existing ones.
38. [technical/general.md, Decisions, "The sign-in is kept in a cookie that goes with every request"] Reason: it survives a reload, and a real server can hide it from scripts in the page, which storage in the browser can't.
39. [technical/general.md, Constraints, "The app works without a real server"] A stand-in that behaves like the server can be switched on, in the browser or as a program of its own, for demos, development and tests.
40. [technical/general.md, Decisions, "The stand-in answers real HTTP requests"] Reason: the app and its tests then run the same way as against a real server.
41. [technical/general.md, Constraints, "The app runs in the browser and gets its data from a server over HTTP"] The address of the server is set when the app is built.
42. [technical/general.md, Decisions, "The stand-in answers real HTTP requests"] It replaces the server, not the app's code that calls it.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
