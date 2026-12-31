The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/teams/membership.md, Rules, "One team for each account"] An account belongs to the team chosen at registration.
2. [product/teams/members.md, Rules, "Only admins remove members"] The server refuses removal by users, and removes nobody from another team.
3. [product/discussions/discussions.md, Rules, "Title and text are required"] The app asks for both, for new and for changed discussions.
4. [product/general.md, Rules, "Deleting asks first"] Deleting a discussion, a comment or a member happens only after you confirm it.
5. [product/accounts/sign-in.md, Rules, "Signing in returns you to where you were"] This also holds when they register instead.
6. [product/discussions/comments.md, Rules, "No editing"] A comment cannot be changed after it is sent.
7. [product/general.md, Rules, "Written text cannot run code"] Scripts in them are removed before they are shown.
8. [product/discussions/comments.md, Rules, "Every member can comment"] Admins and users can add comments to their team's discussions.
9. [product/general.md, Rules, "Changes are confirmed"] After you create or delete a discussion or a comment, change a discussion or your profile, or remove a member, a message says that it worked.
10. [product/teams/members.md, Rules, "Only admins are shown the members"] Others are not offered the page, and see "Only admin can view this." if they open its address.
11. [product/general.md, Rules, "The app itself needs an account"] The start page, sign-in and registration are open to anyone.
12. [product/general.md, Rules, "The app does not follow what others do"] It shows when the data is loaded again, at the latest after reloading the page.
13. [product/discussions/comments.md, Rules, "Who may delete"] The server does not let a user delete somebody else's comment.
14. [product/general.md, Rules, "The built-in demo keeps data in your browser"] Other people and other devices do not see them.
15. [product/accounts/profile.md, Rules, "What you can see and change"] Your profile shows first name, last name, email address, role and a text about you.
16. [product/general.md, Rules, "Changes are confirmed"] An error that the server answers with is shown as a message with the server's text.
17. [product/accounts/profile.md, Rules, "No password change and no leaving"] The app cannot change or recover a password, and you cannot delete your own account in it.
18. [product/teams/membership.md, Rules, "The founder is the admin"] Who starts a team is its admin, and who joins one is a user.
19. [product/discussions/discussions.md, Rules, "The list"] A new discussion comes at the end.
20. [product/accounts/sign-in.md, Rules, "Signing in returns you to where you were"] Otherwise they land on the dashboard.
21. [product/general.md, Rules, "The app does not follow what others do"] Nothing tells an open page that somebody else added, changed or removed something.
22. [product/accounts/sign-in.md, Rules, "Signed-in users skip sign-in"] Opening sign-in or registration while signed in leads on into the app.
23. [product/accounts/profile.md, Rules, "What you can see and change"] Names and address must be filled in and the address must look like one; the text may be empty.
24. [product/accounts/registration.md, Rules, "Registering twice is refused"] An address that already has an account, written the same way, cannot register again.
25. [product/discussions/discussions.md, Rules, "A team's discussions are its own"] A discussion started in the app belongs to the admin's team.
26. [product/teams/members.md, Rules, "Only admins are shown the members"] Admins see the members of their own team with first name, last name, email address, role and the time they registered.
27. [product/accounts/registration.md, Rules, "What registration asks for"] A first name, a last name, an email address, a password of at least 3 characters, and a team.
28. [product/general.md, Rules, "Changes are confirmed"] Messages stay until you close them or leave or reload the app.
29. [product/discussions/comments.md, Rules, "Who may delete"] Users can delete their own comments, admins also those of others.
30. [product/teams/membership.md, Rules, "Anyone can join any team"] The names of all teams can be seen without signing in.
31. [product/teams/members.md, Rules, "Only admins remove members"] An admin can remove any other member of their team; the list offers no removal of yourself.
32. [product/teams/membership.md, Rules, "One team for each account"] The app offers no way to switch or leave it, or to rename or delete a team.
33. [product/discussions/discussions.md, Rules, "Only admins start, change and delete discussions"] The server refuses these to users.
34. [product/discussions/comments.md, Rules, "Order and amount"] Comments show the oldest first, 10 at first, and more on request.
35. [product/discussions/discussions.md, Rules, "Only admins start, change and delete discussions"] An admin can change only discussions of their own team.
36. [product/accounts/sign-in.md, Rules, "Signing in returns you to where you were"] A visitor who was sent to sign-in from a page of the app gets back to that page afterwards, without page number or other additions to its address.
37. [product/accounts/sign-in.md, Rules, "Signing out"] Signing out leads to sign-in, which remembers the page you were on and returns the next one who signs in there to it.
38. [product/discussions/discussions.md, Rules, "A team's discussions are its own"] The server lists and opens a discussion only for members of that team.
39. [product/general.md, Rules, "The built-in demo keeps data in your browser"] When the app runs with its stand-in server inside the browser, accounts and content exist only in that browser.
40. [product/general.md, Rules, "Written text cannot run code"] Discussion texts and comments can be formatted with Markdown.
41. [technical/stand-in-server.md, Decisions, "The stand-in is not secure"] Its sign-in cookie can be read and forged by scripts.
42. [technical/general.md, Decisions, "Features do not use each other"] Shared code is used by features, and both are put together by the application layer, never the other way round.
43. [technical/stand-in-server.md, Decisions, "One stand-in for demo and tests"] The app's only server in this repository is a stand-in that answers the app's requests in the browser, in the tests, or as a local process of its own.
44. [technical/general.md, Constraints, "The server is separate"] The address of the server is a setting, and without it the app does not start.
45. [technical/stand-in-server.md, Decisions, "The stand-in is not secure"] Reason: the stand-in only shows how the app behaves.
46. [technical/stand-in-server.md, Decisions, "The stand-in is not secure"] A real server has to set a cookie that scripts cannot read.
47. [technical/stand-in-server.md, Decisions, "One stand-in for demo and tests"] Reason: the app can be shown and tested without a backend.
48. [technical/general.md, Decisions, "Features do not use each other"] The lint rules enforce this.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
