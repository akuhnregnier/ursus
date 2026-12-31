The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "Users change their own name, email and bio"] The profile form changes the two names, the email address and the bio.
2. [product/accounts.md, Rules, "After signing in you arrive where you were going"] Somebody who is already signed in and opens sign-in or registration is sent on in the same way.
3. [product/accounts.md, Rules, "After signing in you arrive where you were going"] A visitor who was sent to sign-in from a page returns to that page after signing in or registering, without anything that followed a "?" in its address.
4. [product/discussions.md, Rules, "Admins create, change and delete discussions"] The server refuses these actions to a normal member.
5. [product/teams.md, Rules, "A removed member is locked out, their texts stay"] It is sent to sign-in when the app next asks the server for something that needs a sign-in.
6. [product/accounts.md, Rules, "Signing out leads to the sign-in page"] Signing in again from there returns to the page where the user signed out.
7. [product/accounts.md, Rules, "Registering asks for name, email, password and a team"] First name, last name, email address and password have to be filled in.
8. [product/comments.md, Rules, "Comments run from oldest to newest"] Ten are shown at first, and a button loads the next ten.
9. [product/discussions.md, Rules, "The list shows ten discussions per page"] A newly created discussion comes after all others.
10. [product/accounts.md, Rules, "Users change their own name, email and bio"] The names and a well-formed email address are required, the bio may be empty.
11. [product/general.md, Rules, "Actions on team content are confirmed by a message"] Creating, changing and deleting a discussion, creating and deleting a comment, removing a member and changing the profile each show a success message.
12. [product/discussions.md, Rules, "A discussion has a title and a text"] Both are required, when creating and when changing.
13. [product/general.md, Rules, "Messages stay until they are closed"] A message doesn't disappear by itself while the app stays loaded.
14. [product/teams.md, Rules, "The admin can remove other members"] Removing asks for confirmation.
15. [product/accounts.md, Rules, "Registering asks for name, email, password and a team"] A successful registration signs the user in.
16. [product/discussions.md, Rules, "The text is formatted Markdown"] Formatting is shown, and scripts hidden in a text are not run.
17. [product/discussions.md, Rules, "The list shows ten discussions per page"] The page number is part of the address.
18. [product/discussions.md, Rules, "The list shows ten discussions per page"] An empty list says that there are no entries.
19. [product/teams.md, Rules, "Whoever founds a team is its admin"] Registering with a new team name creates that team and makes the user its admin.
20. [product/general.md, Rules, "A refused request shows the reason"] If a page of the signed-in area can't load its data when it is opened, it says that something went wrong.
21. [product/general.md, Rules, "The menu leads to the dashboard, the discussions and the member list"] A further menu leads to the own profile and signs out.
22. [product/discussions.md, Rules, "A discussion belongs to the team of its author"] A discussion created in the app belongs to the team of the person who created it.
23. [product/accounts.md, Rules, "Users change their own name, email and bio"] The profile page shows first name, last name, email, role and bio.
24. [product/accounts.md, Rules, "A sign-in survives a reload"] Reloading the page doesn't sign the user out.
25. [product/comments.md, Rules, "Members and admins can comment"] Every discussion page offers to write a comment, whatever the user's role.
26. [product/comments.md, Rules, "Members delete their own comments, admins also those of others"] The server deletes nothing when a normal member asks to delete somebody else's comment.
27. [product/general.md, Rules, "The dashboard says who you are"] It greets the user by name, shows their role and lists things that this role can do.
28. [product/comments.md, Rules, "Comments run from oldest to newest"] A new comment joins the end of the list, so it may show only after loading more.
29. [product/general.md, Rules, "A refused request shows the reason"] When the server refuses a request, an error message shows the reason it gave.
30. [product/general.md, Rules, "Past the start page, the app asks for a sign-in"] A visitor who isn't signed in and opens a page of the app behind it is sent to the sign-in page.
31. [product/discussions.md, Rules, "A discussion page shows author, date, text and comments"] A changed title or text appears on it right after saving.
32. [product/comments.md, Rules, "Members delete their own comments, admins also those of others"] The app offers deleting accordingly and asks for confirmation.
33. [product/general.md, Rules, "The menu leads to the dashboard, the discussions and the member list"] The entry for the member list is shown only to an admin.
34. [product/comments.md, Rules, "A comment is formatted Markdown text"] Formatting is shown, and scripts hidden in a text are not run.
35. [product/teams.md, Rules, "Whoever founds a team is its admin"] Registering into an existing team makes the user a normal member.
36. [product/teams.md, Rules, "The member page is for the admin"] A normal member who opens it is told that only an admin can view it.
37. [product/accounts.md, Rules, "Registering refuses an email address that is taken"] An address that an account already has, written the same way, can't be registered again.
38. [product/teams.md, Rules, "The member page is for the admin"] After the app is loaded anew, it lists the members of the admin's team with first name, last name, email, role and the date they joined.
39. [product/discussions.md, Rules, "A discussion belongs to the team of its author"] After the app is loaded anew, the list and the discussion pages give a user the discussions of their own team and no other.
40. [product/teams.md, Rules, "A removed member is locked out, their texts stay"] Its discussions and comments remain, without the author's name.
41. [technical/backend.md, Decisions, "The sign-in token travels in a cookie"] The app never puts it into local storage itself.
42. [technical/general.md, Constraints, "The app runs in the browser and is served as static files"] It gets its data from a backend over HTTP, whose address is a setting.
43. [technical/general.md, Decisions, "Code is grouped by feature and flows one way"] Features use shared code, never the other way round, and the linter enforces both.
44. [technical/general.md, Decisions, "Shared components are part of the code"] They are built on unstyled libraries and live in the repository instead of coming from a styled component package.
45. [technical/backend.md, Decisions, "A stand-in answers in place of a backend"] It runs inside the browser, or as a small server of its own for end-to-end tests, and keeps its data in the browser or in a file.
46. [technical/general.md, Constraints, "The app runs in the browser and is served as static files"] Any static web host or content delivery network can deliver it.
47. [technical/general.md, Decisions, "Shared components are part of the code"] Reason: they can be changed and styled as needed.
48. [technical/general.md, Decisions, "Code is grouped by feature and flows one way"] Reason: features stay independent and the code stays understandable as it grows.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
