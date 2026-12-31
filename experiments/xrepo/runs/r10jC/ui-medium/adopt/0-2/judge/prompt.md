The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "The start page leads into the app"] "Get started" opens the dashboard for a signed-in user and the sign-in page for everyone else.
2. [product/accounts.md, Rules, "Registering asks for name, email, password and a team"] Registering signs the new user in, if the details are short and use only Western European characters.
3. [product/accounts.md, Rules, "Anyone can join any team"] Two teams may have the same name.
4. [product/accounts.md, Rules, "The dashboard greets the user"] It shows their name, their role and what that role can do.
5. [product/people.md, Rules, "Users change their own profile"] The app lets them change first name, last name, email address and a short text about themselves.
6. [product/general.md, Rules, "Deleting asks for confirmation"] Before a discussion, a comment or a user is deleted, the app asks whether it should be.
7. [product/general.md, Rules, "Discussions and comments are written in Markdown"] Anything in it that could run code in the reader's browser is removed.
8. [product/accounts.md, Rules, "Anyone can join any team"] The names of all teams can be seen without signing in.
9. [product/general.md, Rules, "Discussions and comments are written in Markdown"] Their text is shown formatted.
10. [product/discussions.md, Rules, "The list has ten discussions per page"] It shows title and time of creation, with a link to each discussion.
11. [product/general.md, Rules, "With the built-in demo server, data stays in the visitor's browser"] Whoever runs the app can switch on a demo server that lives inside the app.
12. [product/people.md, Rules, "The admin can delete other users of the team"] A deleted user can't sign in any more.
13. [product/general.md, Rules, "With the built-in demo server, data stays in the visitor's browser"] Accounts, teams, discussions and comments are then kept in that browser only, and nobody on another device sees them.
14. [product/general.md, Rules, "There are two roles: admin and member"] The app offers no way to change a role or to move to another team.
15. [product/accounts.md, Rules, "Registering asks for name, email, password and a team"] First name, last name, email address, password and a team are required.
16. [product/people.md, Rules, "The Users page is for the admin"] It lists everyone in the team with first name, last name, email address, role and time of joining.
17. [product/general.md, Rules, "With the built-in demo server, data stays in the visitor's browser"] While only one tab is in use, they are still there after a reload.
18. [product/accounts.md, Rules, "Signing in takes email and password"] The sign-in form accepts only a well-formed email address and a password of at least 5 characters.
19. [product/discussions.md, Rules, "The list has ten discussions per page"] The page number is part of the address.
20. [product/general.md, Rules, "A form beside the page closes itself once saving worked"] If saving fails, the form stays open with what was typed.
21. [product/discussions.md, Rules, "Only the admin creates, changes and deletes discussions"] The buttons for creating and deleting are shown to the admin only.
22. [product/discussions.md, Rules, "A discussion needs a title and a text"] The forms for creating and changing one don't accept either of them empty.
23. [product/general.md, Rules, "Refusals and failures are reported"] A request that the server refuses or that fails shows an error message, with the server's explanation if it sends one.
24. [product/accounts.md, Rules, "The pages of the app need a sign-in"] A visitor who isn't signed in and opens one of them is sent to the sign-in page.
25. [product/comments.md, Rules, "Members delete their own comments, the admin any"] The button is shown only on comments that the user may delete.
26. [product/general.md, Rules, "Refusals and failures are reported"] Error and success messages don't disappear by themselves; loading the page anew clears them.
27. [product/comments.md, Rules, "Comments appear ten at a time, oldest first"] "Load More Comments" adds the next ten.
28. [product/accounts.md, Rules, "The pages of the app need a sign-in"] A request that the server rejects as not signed in leads to the sign-in page too.
29. [product/accounts.md, Rules, "Signed-in users skip the sign-in and registration pages"] They are sent on into the app.
30. [product/accounts.md, Rules, "Anyone can join any team"] No invitation or approval is needed.
31. [product/comments.md, Rules, "Members delete their own comments, the admin any"] The server ignores a member's attempt to delete somebody else's comment.
32. [product/people.md, Rules, "Users change their own profile"] Names and email address are required, the address has to be well formed, and the text may be empty.
33. [product/general.md, Rules, "There are two roles: admin and member"] Whoever founds a team when registering is its admin, and whoever joins an existing team is a member.
34. [product/discussions.md, Rules, "Only the admin creates, changes and deletes discussions"] The server refuses these to members.
35. [product/comments.md, Rules, "Members delete their own comments, the admin any"] The admin can delete every comment on the team's discussions.
36. [product/people.md, Rules, "The admin can delete other users of the team"] The app offers no button for deleting oneself.
37. [product/discussions.md, Rules, "A team's discussions are for that team"] Asked for the list or for one discussion, the server gives only those of the user's own team.
38. [product/accounts.md, Rules, "An email address can be registered once"] Registering with the address of an existing account, written exactly the same, is refused.
39. [product/accounts.md, Rules, "Registering asks for name, email, password and a team"] The team is either a new one, given by its name, or an existing one, picked from a list.
40. [product/accounts.md, Rules, "A sign-in lasts over a reload"] A signed-in user stays signed in when the page is loaded again, until they sign out.
41. [technical/general.md, Decisions, "One demo server stands in for the API"] The same request handlers answer inside the browser, as a separate local server for end-to-end tests, and in the other tests.
42. [technical/general.md, Decisions, "One demo server stands in for the API"] Reason: the app can be run, shown and tested without a real backend.
43. [technical/general.md, Constraints, "Everything shared goes through an HTTP API"] The address of the API is set when the app is built.
44. [technical/general.md, Constraints, "Everything shared goes through an HTTP API"] The sign-in travels with each request as a cookie.
45. [technical/general.md, Decisions, "The sign-in token is kept in a cookie"] The demo server doesn't do that.
46. [technical/general.md, Constraints, "The app runs entirely in the browser"] It is delivered as static files, so any static host can serve it.
47. [technical/general.md, Decisions, "Hiding something in the app protects nothing"] The app hides what a role may not do for convenience only.
48. [technical/general.md, Constraints, "The app runs entirely in the browser"] The host has to answer every address of the app with its start page.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
