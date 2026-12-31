The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "A failed request is reported"] A request that the backend refuses or that doesn't get through shows an error notice with the reason.
2. [product/discussions/comments.md, Rules, "Every user comments"] The app offers no way to change a comment.
3. [product/navigation.md, Rules, "The start page leads into the app"] It leads to the dashboard if the visitor is signed in, else to the sign-in page, and links to the source code.
4. [product/general.md, Rules, "Successful changes are confirmed"] Notices stay until the user closes them or the page is loaded anew.
5. [product/navigation.md, Rules, "An address that matches no page says so"] It shows that the page was not found and links to the start page.
6. [product/discussions/comments.md, Rules, "Members delete their own comments, admins any"] The app offers deleting a comment only to its author and to admins.
7. [product/general.md, Rules, "Every page under the app needs a sign-in"] After signing in they return to the page they asked for, without anything that stood after a question mark in its address.
8. [product/accounts/registration.md, Rules, "Founding a team makes its admin"] Whoever joins an existing team is a member, shown as `USER`.
9. [product/discussions/discussions.md, Rules, "Texts are formatted with markdown"] Scripts in such a text are removed and don't run.
10. [product/navigation.md, Rules, "The dashboard greets the user"] It shows the user's name and role and lists things that role can do.
11. [product/general.md, Rules, "Forms check what was typed"] A required field that is left empty, or an entry that doesn't fit, is marked with a message and nothing is sent.
12. [product/accounts/registration.md, Rules, "Anyone can join any team"] The list of team names is open to anyone who is registering.
13. [product/discussions/discussions.md, Rules, "A team sees its own discussions"] The list of discussions, and the page of each one, show only discussions of the user's own team.
14. [product/accounts/sign-in.md, Rules, "A sign-in has no end date of its own"] The app and the built-in mock set no expiry date for it.
15. [product/accounts/sign-in.md, Rules, "Signing out leads to the sign-in page"] Signing in again from there returns to the page where the user signed out, without anything that stood after a question mark in its address.
16. [product/discussions/discussions.md, Rules, "Admins create discussions"] The app offers creating only to admins, and the backend refuses it to members.
17. [product/team/members.md, Rules, "Admins see the list of their team"] The navigation offers the page only to admins, and a member who opens it is told that only admins can view it.
18. [product/accounts/sign-in.md, Rules, "Users sign in with email and password"] The sign-in form accepts only a well-formed email address and a password of at least five characters.
19. [product/accounts/registration.md, Rules, "A new user is signed in at once"] After registering they see the page they were on their way to, or else the dashboard.
20. [product/discussions/discussions.md, Rules, "The list comes in pages of ten"] The app doesn't sort it by title or date, and a newly created discussion comes last.
21. [product/accounts/registration.md, Rules, "Registration asks for name, email, password and team"] First name, last name, email address and password are required.
22. [product/team/members.md, Rules, "Admins remove members"] The list offers to delete every user except oneself.
23. [product/accounts/sign-in.md, Rules, "A signed-in user skips the sign-in pages"] Opening the sign-in or registration page while signed in leads on to the dashboard, or to the page that was asked for.
24. [product/discussions/discussions.md, Rules, "Admins change discussions"] The backend accepts a change of title or text only from an admin, and only for a discussion of their team.
25. [product/accounts/registration.md, Rules, "Founding a team makes its admin"] Whoever registers with a new team is its admin.
26. [product/general.md, Rules, "Successful changes are confirmed"] Creating, changing or deleting a discussion, comment, member or one's own profile shows a notice that says what happened.
27. [product/discussions/comments.md, Rules, "Members delete their own comments, admins any"] The backend deletes another user's comment only for an admin.
28. [product/accounts/sign-in.md, Rules, "Users sign in with email and password"] The email address has to match exactly, also in upper and lower case.
29. [product/general.md, Rules, "Without a server the product can run on a built-in mock"] What this spec says the backend does or refuses is what this mock does with requests as the app sends them.
30. [product/accounts/registration.md, Rules, "Founding a team makes its admin"] The app offers no way to change a role or to move to another team.
31. [product/accounts/sign-in.md, Rules, "Signing out leads to the sign-in page"] It is offered in the user menu.
32. [product/general.md, Rules, "Without a server the product can run on a built-in mock"] A setting replaces the server with a mock that runs in the browser.
33. [product/general.md, Rules, "Forms check what was typed"] Closing the panel discards what was typed.
34. [product/general.md, Rules, "Every page under the app needs a sign-in"] A visitor who is not signed in and opens the address of such a page is sent to the sign-in page.
35. [product/discussions/comments.md, Rules, "Comments come ten at a time"] Whoever may delete a comment also sees its date and author.
36. [product/team/members.md, Rules, "Admins remove members"] Their discussions and comments stay, without their name.
37. [product/accounts/registration.md, Rules, "Anyone can join any team"] Joining needs no invitation and no approval.
38. [product/team/members.md, Rules, "Admins see the list of their team"] It shows first name, last name, email address, role and the date of registration of everyone in the team.
39. [product/accounts/profile.md, Rules, "Users change their own name, email address and bio"] The app offers no way to change the password.
40. [product/discussions/discussions.md, Rules, "The list comes in pages of ten"] Each entry has a title and a date of creation and leads to the discussion.
41. [technical/general.md, Decisions, "The mock backend answers real HTTP requests"] Reason: the app can be built and tested without a real backend and without replacing its request code.
42. [technical/general.md, Decisions, "Code is arranged by feature and flows one way"] Shared code doesn't import from features or pages, and features don't import from pages.
43. [technical/general.md, Constraints, "The backend is a separate service"] The browser sends the sign-in cookie along with each request.
44. [technical/general.md, Constraints, "It is a web app that can be served as static files"] Whatever serves it has to answer every address of the app with the same start page.
45. [technical/general.md, Constraints, "It is a web app that can be served as static files"] It runs in the user's browser.
46. [technical/general.md, Decisions, "Code is arranged by feature and flows one way"] The lint check enforces this.
47. [technical/general.md, Constraints, "The app never handles the sign-in token itself"] The backend keeps the sign-in in a cookie, so that a real one can hide it from scripts.
48. [technical/general.md, Constraints, "The backend is a separate service"] All data comes over HTTP from a backend whose address is a setting.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
