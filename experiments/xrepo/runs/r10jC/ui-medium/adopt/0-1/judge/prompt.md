The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/members.md, Rules, "The list of members is offered to admins"] The server gives an admin the members of their own team, and the page shows their names, email addresses and roles.
2. [product/accounts.md, Rules, "The app is for signed-in members"] When the server answers that you are no longer signed in, the app goes to the sign-in page.
3. [product/comments.md, Rules, "Every member comments"] Admins and users can comment on the discussions of their team.
4. [product/general.md, Rules, "Success and failure are announced"] A message stays until it is closed or the page is loaded anew.
5. [product/members.md, Rules, "Admins remove members"] A removed member can no longer sign in or load the team's discussions.
6. [product/general.md, Rules, "Pages don't update live"] The app doesn't ask the server for news at intervals or when its window gets the focus again.
7. [product/comments.md, Rules, "Comments load ten at a time"] They are listed oldest first.
8. [product/discussions.md, Rules, "Admins start discussions"] Only admins can create a discussion.
9. [product/general.md, Rules, "Success and failure are announced"] A request that the server answers with an error shows an error message with the reason it gives.
10. [product/accounts.md, Rules, "Members keep their own profile"] After a change of the address, the old one no longer signs you in.
11. [product/members.md, Rules, "The list of members is offered to admins"] A user who opens that page is told that only admins can view it.
12. [product/discussions.md, Rules, "Texts are Markdown"] Whatever in them could run code is removed before they are shown.
13. [product/discussions.md, Rules, "Admins delete discussions"] Only admins can delete a discussion, after confirming it.
14. [product/discussions.md, Rules, "A discussion belongs to one team"] Asking the server for another team's discussion, or one that doesn't exist, gets the same answer, that it isn't found.
15. [product/accounts.md, Rules, "Signing in"] You sign in with your email address and password.
16. [product/comments.md, Rules, "Who deletes a comment"] Others are not offered this, and the server keeps the comment if a user who is not its author asks to delete it.
17. [product/comments.md, Rules, "Who deletes a comment"] The author of a comment and an admin can delete it, after confirming it.
18. [product/general.md, Rules, "Pages don't update live"] What others change may show only later.
19. [product/members.md, Rules, "Admins remove members"] The app doesn't offer admins to remove themselves.
20. [product/accounts.md, Rules, "The app is for signed-in members"] A visitor who opens a page of the app is sent to sign in.
21. [product/accounts.md, Rules, "Signing out"] Signing out leads to the sign-in page.
22. [product/comments.md, Rules, "Comments load ten at a time"] "Load More Comments" adds the next ten, so a new comment may show only after loading more.
23. [product/discussions.md, Rules, "Admins change discussions"] The form requires a title and a text.
24. [product/accounts.md, Rules, "Signing out"] Signing in there leads back to the page that was left, again without what followed a `?`.
25. [product/accounts.md, Rules, "Registration founds a team or joins one"] Everybody who registers can see the names of all teams.
26. [product/general.md, Rules, "Success and failure are announced"] A message confirms creating or deleting a discussion or comment, changing a discussion or your profile, and removing a member.
27. [product/general.md, Rules, "A member is either an admin or a user"] The app offers no way to change a role or to move to another team.
28. [product/discussions.md, Rules, "The list shows ten per page"] A newly created discussion is added at the end.
29. [product/discussions.md, Rules, "A discussion belongs to one team"] A discussion that is written in the app belongs to the writer's team.
30. [product/accounts.md, Rules, "Signing in"] You stay signed in when the page is reloaded.
31. [product/general.md, Rules, "Success and failure are announced"] A failed request is not tried again by itself.
32. [product/discussions.md, Rules, "Admins change discussions"] The server saves a change to a discussion only for an admin of its team.
33. [product/discussions.md, Rules, "Admins start discussions"] The form requires a title and a text.
34. [product/accounts.md, Rules, "Members keep their own profile"] The form requires both names and a valid email address, the text may be empty.
35. [product/accounts.md, Rules, "Registration asks who you are"] The form asks for a first name, a last name, an email address and a password of at least three characters.
36. [product/accounts.md, Rules, "Members keep their own profile"] The role is shown, and the app offers no way to edit it.
37. [product/accounts.md, Rules, "Registration founds a team or joins one"] You either name a new team or pick any existing one.
38. [product/comments.md, Rules, "Comments can't be edited"] A comment stays as it was written until it is deleted.
39. [product/general.md, Rules, "Unknown addresses"] An address that leads nowhere shows "404 - Not Found" and a link to the start page.
40. [product/accounts.md, Rules, "Members keep their own profile"] A member can change their first name, last name, email address and a short text about themselves.
41. [technical/general.md, Constraints, "Features stay independent"] No feature uses another one.
42. [technical/general.md, Constraints, "The app runs in the browser and talks to a separate server"] It reaches the server only over HTTP, at an address that is set when the app is built.
43. [technical/stand-in-server.md, Decisions, "The stand-in keeps its data"] In the browser it stays in that browser's storage, and as a program of its own in a local file; both survive a restart.
44. [technical/general.md, Decisions, "The sign-in is a cookie that the app doesn't handle"] Reason: a real server can then keep the token where scripts can't read it.
45. [technical/general.md, Decisions, "Data from the server lives in the query cache only"] It is not copied into a global store, which holds only the messages shown to the user.
46. [technical/general.md, Decisions, "Data from the server lives in the query cache only"] Reason: a cache built for server data handles loading and refreshing better than a general store.
47. [technical/stand-in-server.md, Decisions, "The stand-in keeps its data"] In the automated tests of the source it is not saved.
48. [technical/stand-in-server.md, Decisions, "The stand-in protects nothing"] Reason: it holds demo data and is not meant to be a real server.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
