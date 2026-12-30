The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/navigation.md, Rules, "Every page of the application offers the same menu"] It leads to the dashboard and the discussions, for admins also to the members.
2. [product/discussions.md, Rules, "Only an admin creates, changes and deletes discussions"] Every member of the team can read them.
3. [product/general.md, Rules, "Without an account only the public pages and the list of team names are open"] Everything under the application itself asks for a login first.
4. [product/profile.md, Rules, "A person can change their first name, last name, email and bio"] Role and team can't be changed there.
5. [product/navigation.md, Rules, "Every page of the application offers the same menu"] The profile and signing out are in the user menu.
6. [product/general.md, Rules, "What people write is shown as formatted text without anything that runs"] Scripts and other active content in it are removed before it is shown.
7. [product/general.md, Rules, "A person is a member of one team and is an admin or a user"] The product offers no way to change a role or to move to another team.
8. [product/comments.md, Rules, "Every member can comment on a discussion of their team"] A comment has a text, which is required.
9. [product/general.md, Rules, "What people write is shown as formatted text without anything that runs"] The text of discussions and comments may use Markdown.
10. [product/accounts.md, Rules, "After login or registration the person arrives where they wanted to go"] Somebody who is sent to the login from a page of the application returns to that page afterwards, also if they register instead.
11. [product/discussions.md, Rules, "The list shows ten discussions per page, the oldest first"] Each line shows the title, when it was created, and a link to view it.
12. [product/general.md, Rules, "Without an account only the public pages and the list of team names are open"] The public pages are the start page, registration, login and the page for unknown addresses.
13. [product/general.md, Rules, "A person is a member of one team and is an admin or a user"] Who joins an existing team is a user.
14. [product/accounts.md, Rules, "Registration asks for name, email, password and a team"] The person either names a new team or switches to "Join Existing Team" and picks one from the list.
15. [product/general.md, Rules, "A successful change is confirmed with a notice"] Notices stay until the person closes them or the page is loaded anew.
16. [product/general.md, Rules, "Discussions and members stay within their team"] Nothing of another team's discussions or member list is shown to them.
17. [product/accounts.md, Rules, "A request without a valid login leads to the login page"] This happens for example after the person's account was deleted while the application was open.
18. [product/navigation.md, Rules, "The start page leads into the application"] The page also links to the source code of the project.
19. [product/general.md, Rules, "The server decides what somebody may do"] The server refuses what a person may not do, also when the request doesn't come from this application.
20. [product/accounts.md, Rules, "An email address that already has an account can't register again"] The person is told that the user already exists.
21. [technical/general.md, Decisions, "A mock API stands in for the server"] It answers the same requests in development, in the demo and in the tests, and keeps its data in the browser or, run on its own, in a file.
22. [technical/general.md, Decisions, "Features don't use each other, and code depends in one direction only"] Reason: each feature stays independent and the code stays predictable as it grows; the linter enforces it.
23. [technical/general.md, Constraints, "The application runs entirely in the browser and is served as static files"] Every address of the application has to deliver the same start file.
24. [product/members.md, Goals, ""] As an admin I want to see who is in my team and remove people, so that only those who belong there take part.
25. [product/general.md, Goals, ""] As a team I want one shared place for our discussions, so that what we say about a topic stays together.
26. [product/discussions.md, Goals, ""] As an admin I want to open and tend topics, so that the team knows what is being talked about.
27. [product/comments.md, Goals, ""] As a member I want to answer in a discussion, so that the team can talk a topic through.
28. [technical/general.md, Constraints, "The login is a cookie that the server sets"] The application sends it with every request and never stores a login token itself.
29. [product/profile.md, Goals, ""] As a member I want to keep my details current, so that others know who they are talking to.
30. [technical/general.md, Decisions, "Features don't use each other, and code depends in one direction only"] Shared parts may be used by features and the application, features only by the application, which is where features are combined.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
