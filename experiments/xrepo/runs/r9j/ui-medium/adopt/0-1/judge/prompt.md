The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "Failures show the server's reason"] When a request fails, an error message shows what the server answered.
2. [product/general.md, Rules, "The product is a place where teams discuss"] The pages for this are open only to signed-in people.
3. [product/discussions/discussions.md, Rules, "A discussion page shows the whole discussion"] Title, time of creation, author, text and the comments.
4. [product/accounts/profile.md, Rules, "The dashboard greets and explains the role"] It shows the person's name and role, and lists what that role can do with discussions and comments.
5. [product/team/members.md, Rules, "The list of people is for administrators"] Only administrators find it in the navigation.
6. [product/general.md, Rules, "Messages stay until closed"] A message doesn't disappear by itself.
7. [product/discussions/general.md, Rules, "Texts are written in Markdown"] The text of a discussion and of a comment is shown formatted.
8. [product/accounts/signing-in.md, Rules, "Signing in leads back to where the person wanted to go"] Without such a page they get the dashboard.
9. [product/discussions/general.md, Rules, "Written text can't run code"] Whatever somebody writes, showing it never runs a script in another person's browser.
10. [product/team/members.md, Rules, "The list shows the whole own team"] It shows everybody of the administrator's team on one page, with name, email address, role and day of registration.
11. [product/discussions/discussions.md, Rules, "A discussion needs a title and a text"] Both when it is created and when it is changed.
12. [product/accounts/profile.md, Rules, "The profile shows the own data"] First name, last name, email address, role and a short text about oneself.
13. [product/general.md, Rules, "Failures show the server's reason"] If it failed because the person is not signed in, the app goes to the sign-in page.
14. [product/accounts/signing-in.md, Rules, "Signing in leads back to where the person wanted to go"] Somebody who opens a page of the app without being signed in gets the sign-in page, and after signing in or registering the page they asked for.
15. [product/accounts/profile.md, Rules, "A user changes their own name, email address and text"] First name, last name and email address are required, and the address has to look like one.
16. [product/accounts/signing-in.md, Rules, "The start page leads into the app"] The start page also links to the project's source code.
17. [product/discussions/general.md, Rules, "Entries stand oldest first"] Discussions and comments are listed in the order in which they were written.
18. [product/accounts/signing-in.md, Rules, "Anybody can join any team"] All existing teams are offered by name, also to visitors.
19. [product/discussions/comments.md, Rules, "The author or an administrator deletes a comment"] A member can delete only their own comments.
20. [product/accounts/signing-in.md, Rules, "Registering needs a name, an email address, a password and a team"] First name, last name, email address and password are required.
21. [technical/general.md, Constraints, "It runs in the browser without a server of its own"] The app is delivered as static files, and every address has to answer with the app.
22. [technical/general.md, Constraints, "Features stay independent"] Shared code uses neither features nor the application that puts them together, and features don't use that application.
23. [technical/general.md, Decisions, "Sign-in travels in a cookie"] Reason: a real server can make the cookie unreadable to scripts.
24. [product/accounts/profile.md, Goals, ""] As a user I want to keep what my team sees about me right, so that the others know who they are talking to.
25. [product/discussions/discussions.md, Goals, ""] As an administrator I want to set the topics of my team, so that the members can discuss them.
26. [product/accounts/signing-in.md, Goals, ""] As a visitor I want to get an account in my team quickly, so that I can take part in its discussions.
27. [technical/general.md, Constraints, "Features stay independent"] The code of one feature uses no code of another.
28. [product/general.md, Goals, ""] As a developer of React applications I want to see a realistic application built in a way that scales, so that I can take over its practices in my own.
29. [technical/general.md, Decisions, "Sign-in travels in a cookie"] The app sends it along with every request and doesn't put it in browser storage itself.
30. [technical/general.md, Decisions, "A stand-in API takes the place of the server"] Reason: the application can be tried, tested and shown without a backend.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
