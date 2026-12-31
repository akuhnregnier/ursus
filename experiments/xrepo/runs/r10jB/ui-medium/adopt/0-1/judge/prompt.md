The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/team.md, Rules, "Anybody can join any team"] Joining needs no invitation or approval, and makes the newcomer an ordinary member (role "USER").
2. [product/team.md, Rules, "Admins remove people"] The Users page offers no way to remove oneself.
3. [product/accounts.md, Rules, "Back to where you were headed"] What stood after a "?" in the address, such as a page number, is lost.
4. [product/team.md, Rules, "The Users page is for admins"] It lists everybody in the admin's team with names, email address and role.
5. [product/accounts.md, Rules, "The profile"] A person sees their first name, last name, email address, role and bio.
6. [product/accounts.md, Rules, "A session that the server no longer accepts"] As soon as the server answers a request with "not signed in", the log-in page is loaded.
7. [product/accounts.md, Rules, "Back to where you were headed"] Without such a page they get to the dashboard.
8. [product/discussions.md, Rules, "The list of discussions"] The page number is part of the address.
9. [product/comments.md, Rules, "Every member can comment"] It must not be empty and can be formatted with Markdown.
10. [product/general.md, Rules, "Deleting asks first"] A discussion, comment or person is deleted only after a second confirming click.
11. [product/accounts.md, Rules, "The profile"] Names and a well-formed email address are required, the bio may be empty.
12. [product/general.md, Rules, "Forms open in a side panel"] Closing it throws away what was typed.
13. [product/general.md, Rules, "Saving and deleting are confirmed"] Creating, changing or deleting something inside the application shows a message that says what was done.
14. [product/accounts.md, Rules, "Logging in"] People log in with email address and password.
15. [product/team.md, Rules, "Everybody joins or founds a team when registering"] Two teams may have the same name.
16. [product/general.md, Rules, "The application itself needs an account"] A visitor who opens any other page of the application without being signed in ends up at the log-in page.
17. [product/general.md, Rules, "The dashboard says who you are"] It greets a person by first and last name, names their role and lists things that the role allows.
18. [product/general.md, Rules, "The start page leads in"] "Get started" opens the dashboard for somebody who is signed in, and the log-in page for everybody else.
19. [product/general.md, Rules, "The application itself needs an account"] The start page, logging in, registering and the page for unknown addresses are open to everybody.
20. [product/discussions.md, Rules, "A discussion's page"] The address of a discussion that doesn't exist, or belongs to another team, shows an error instead.
21. [product/team.md, Rules, "Admins remove people"] Their discussions and comments stay, without their name.
22. [product/accounts.md, Rules, "What registering asks for"] An email address that already has an account is refused if it is written exactly the same, capitals included.
23. [product/general.md, Rules, "Open pages don't follow other people"] The application doesn't regularly ask for news while a page stays open.
24. [product/comments.md, Rules, "Oldest first, ten at a time"] A discussion without comments says "No Comments Found".
25. [product/general.md, Rules, "Forms open in a side panel"] The panel closes once saving succeeded, and stays open if it was refused.
26. [product/discussions.md, Rules, "A discussion has a title and a text"] The text can be formatted with Markdown, the title is plain text.
27. [product/accounts.md, Rules, "Back to where you were headed"] A visitor who was sent to log in from an address inside the application gets to that page after logging in or registering, also when switching between the two forms.
28. [product/accounts.md, Rules, "Logging in"] This works for a password of at least five characters and an address of the usual form (name@domain.tld) that no other account uses.
29. [product/accounts.md, Rules, "Staying signed in and signing out"] "Sign Out" in the user menu leads to the log-in page, and logging in there returns to the page that was left.
30. [product/comments.md, Rules, "Oldest first, ten at a time"] A new comment stands at the end, so in a long discussion it shows only after the older ones have been loaded.
31. [product/team.md, Rules, "Anybody can join any team"] Every team is offered to everybody who registers.
32. [product/team.md, Rules, "Everybody joins or founds a team when registering"] Founding a team needs only a name for it, and makes the founder its admin.
33. [product/discussions.md, Rules, "Only admins start, change and delete discussions"] The server refuses this to ordinary members.
34. [product/discussions.md, Rules, "The list of discussions"] A new discussion is added at the end of the list.
35. [product/team.md, Rules, "Admins remove people"] The removed person can't log in any more and is signed out at their next request.
36. [product/general.md, Rules, "A failed request is announced"] A message titled "Error" gives the server's reason, or what went wrong if the server gave none.
37. [product/comments.md, Rules, "Every member can comment"] Whoever can open a discussion can write a comment there.
38. [product/general.md, Rules, "An unknown address says so"] It shows "404 - Not Found" with a link to the start page.
39. [product/team.md, Rules, "Admins remove people"] Only an admin can remove a person, and only from their own team.
40. [product/discussions.md, Rules, "The list of discussions"] It shows the team's discussions by title, ten to a page, each with a link to open it.
41. [technical/general.md, Decisions, "A stand-in server comes with the application"] Reason: the application can be tried, developed and tested without the real server.
42. [technical/general.md, Decisions, "The session is a cookie"] A real server is expected to hide it from scripts; the stand-in doesn't.
43. [technical/general.md, Constraints, "The server is separate"] The application gets and stores all data through HTTP requests to a server whose address is set when it is built.
44. [technical/general.md, Constraints, "The server is separate"] The real server is not part of this application.
45. [technical/general.md, Decisions, "Features don't import each other"] Reason: each feature can be understood and changed on its own.
46. [technical/general.md, Decisions, "The session is a cookie"] Reason: a token that scripts can read can be stolen through injected code.
47. [technical/general.md, Decisions, "Server data lives only in the query cache"] It counts as fresh for a minute.
48. [technical/general.md, Decisions, "Server data lives only in the query cache"] What comes from the server is held by React Query and isn't copied into a store of the application.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
