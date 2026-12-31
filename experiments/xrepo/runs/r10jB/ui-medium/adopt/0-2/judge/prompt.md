The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "The app says what happened"] Every change made inside the app is confirmed by a message.
2. [product/comments.md, Rules, "Users delete their own comments, admins any"] A user is offered deletion only on their own comments, and the server deletes no other comment for them.
3. [product/accounts.md, Rules, "Anybody can join any team"] The names of all teams are visible without signing in.
4. [product/accounts.md, Rules, "Registering needs a name, an email address, a password and a team"] A successful registration signs the person in.
5. [product/people.md, Rules, "The admin has a list of the team"] Only admins find it in the menu, and a user who opens its address is told that only admins can view it.
6. [product/general.md, Rules, "Deleting asks first and is final"] The app offers no way to bring it back.
7. [product/accounts.md, Rules, "Signing in takes email address and password"] A sign-in lasts across reloads of the page.
8. [product/general.md, Rules, "There are no live updates"] The app doesn't watch for what others change while a page is open.
9. [product/discussions.md, Rules, "A team's discussions are listed for its members"] Asking for the list or for one discussion gives only discussions of one's own team.
10. [product/general.md, Rules, "Formatted text can't run code"] Whatever in them could run code is removed before it is shown.
11. [product/general.md, Rules, "The app is for signed-in people"] A visitor who is not signed in and opens a page inside the app is sent to the sign-in page.
12. [product/accounts.md, Rules, "Registering needs a name, an email address, a password and a team"] An email address that already has an account, written the same way, is refused.
13. [product/discussions.md, Rules, "A discussion needs a title and a text"] The forms for creating and changing accept neither one empty.
14. [product/general.md, Rules, "The demo keeps its data in the browser"] With the built-in stand-in server running in the browser, everything entered stays in that browser and nobody else sees it.
15. [product/general.md, Rules, "Deleting asks first and is final"] Deleting a discussion, a comment or a user happens only after a second, confirming click.
16. [product/general.md, Rules, "The app is for signed-in people"] When the server answers that somebody is not signed in, the app goes to the sign-in page too.
17. [product/accounts.md, Rules, "After signing in people get back to where they were"] A signed-in person who opens the sign-in or registration page is sent on in the same way.
18. [product/comments.md, Rules, "Comments are read in the order they were written"] A new comment goes to the end, so in a long discussion it shows only after the rest is loaded.
19. [product/comments.md, Rules, "Everybody who opens a discussion can comment on it"] Users and admins alike write comments, and the form accepts no empty one.
20. [product/general.md, Rules, "The app says what happened"] A message stays until it is closed or the page is loaded anew.
21. [product/accounts.md, Rules, "After signing in people get back to where they were"] Somebody who was sent to the sign-in page from inside the app returns to that page, also when they register instead.
22. [product/comments.md, Rules, "Comments are read in the order they were written"] The oldest comes first, ten at a time, and "Load More Comments" adds the next ones.
23. [product/general.md, Rules, "The app says what happened"] A request that fails shows an error message with the reason, unless it fails for a missing sign-in and the app moves to the sign-in page.
24. [product/general.md, Rules, "There are two roles"] Whoever creates a team is its admin, and whoever joins a team is a user of it.
25. [product/general.md, Rules, "The dashboard greets and explains"] It shows the person's name and role and lists what that role can do.
26. [product/general.md, Rules, "Formatted text can't run code"] Discussion texts and comments are written in Markdown and shown formatted.
27. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] An admin can change only discussions of their own team.
28. [product/people.md, Rules, "Everybody can change their own profile"] The profile shows first name, last name, email address, role and a short text about the person.
29. [product/comments.md, Rules, "Comments can't be edited"] The app offers no way to change a comment.
30. [product/people.md, Rules, "Everybody can change their own profile"] First name, last name and email address can't be left empty, and the address must look like one.
31. [product/people.md, Rules, "The admin has a list of the team"] It shows everybody in the team with first name, last name, email address, role and when they joined.
32. [product/discussions.md, Rules, "A discussion has its own page"] It shows title, creation time, the author's name as long as that account exists, the text and the comments.
33. [product/people.md, Rules, "Admins remove people from their team"] The list offers no way to remove oneself, and the server removes nobody of another team.
34. [product/comments.md, Rules, "Users delete their own comments, admins any"] An admin can delete every comment in their team's discussions.
35. [product/people.md, Rules, "Everybody can change their own profile"] The short text may be empty.
36. [product/accounts.md, Rules, "Anybody can join any team"] Every team can be picked by anybody, without invitation or approval.
37. [product/discussions.md, Rules, "A team's discussions are listed for its members"] The list shows title and creation time, ten to a page.
38. [product/accounts.md, Rules, "Signing in takes email address and password"] A failed sign-in doesn't say which of the two was wrong.
39. [product/general.md, Rules, "The app is for signed-in people"] An unknown address shows a "not found" page with a link to the start page.
40. [product/discussions.md, Rules, "Only admins create, change and delete discussions"] The server refuses these from a user.
41. [technical/general.md, Decisions, "Features don't depend on each other"] Code flows one way, from shared parts to features to the pages that combine them, and the lint rules enforce it.
42. [technical/general.md, Decisions, "A stand-in for the API is part of the project"] It answers in the browser or as a small local server, and the tests run against it.
43. [technical/general.md, Decisions, "The sign-in is carried by a cookie"] The app sends it along with every request and keeps no token of its own.
44. [technical/general.md, Decisions, "The sign-in is carried by a cookie"] Reason: a real server can then hide the cookie from scripts in the page.
45. [technical/general.md, Decisions, "A stand-in for the API is part of the project"] Reason: the app can be built, shown and tested with real requests although there is no real server.
46. [technical/general.md, Decisions, "Features don't depend on each other"] Reason: each feature can be understood and changed on its own, which is much of what the project wants to show.
47. [technical/general.md, Constraints, "It runs in the browser and is served as static files"] The app needs no server of its own to render pages.
48. [technical/general.md, Constraints, "Data comes from a separate HTTP API"] The address of that API is a setting of each installation.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
