# Open questions

## Does a team's content stay inside the team? (discussions, comments)

The server checks the team for listing, opening and changing discussions.
It doesn't for reading or writing comments, for an admin deleting a comment, or for an admin deleting a discussion: whoever knows the id can do it from any team.

- Yes: the spec will say "Nobody can read, write or delete anything of another team", and the server has to be fixed.
- No: it will say which of these are open to other teams.

## May users change their own role or team? (There are two roles)

The profile form sends only name, email and bio, but the server stores whatever a request holds, so a user can make themselves admin or move to any team.
In the same way, a new discussion or comment can name another author or team.

- No: the spec will say "A profile change alters only name, email and bio", and the server has to be fixed.
- Yes: it will say "Users can set their own role and team through the server".

## What may the next person in the same browser tab see? (Members see the discussions of their team)

Signing out keeps what was loaded, so another account that signs in without a reload can be shown the former team's lists and discussions.

- Nothing: the spec will say "After signing out nothing of the former account is shown", and the two sentences about opening the page anew go.
- It is accepted: it will say "Loaded content stays until the page is loaded anew".

## Who sees author and time of a comment? (comments)

Both are hidden together with the delete button, so a user sees other people's comments without a name.

- Everyone: the spec will say "Every comment shows who wrote it and when".
- Only who may delete it: the sentence about this stays.

## How short may a password be, and which emails count? (accounts)

Registration accepts passwords from three characters, but sign-in demands five. Registration also checks the email less strictly than sign-in.
Such accounts can be made and then not signed into again.

- One rule for both: the spec will say "A password has at least N characters" (name N) and "An account that was registered can be signed into".
- Intended: it will say that such accounts work only until sign-out.

## Which date is shown? (discussions, members, comments)

Where the day belongs, the number of the month is shown: every date in March reads "March 3".

- The day: the spec will say "shows the date and time", and the display has to be fixed.
- No day wanted: it will keep "month, year and time", and the number goes.

## Who is offered "Update Discussion"? (Only admins change discussions)

Every member sees the button and the form, and a user's change is then refused. Create and delete are hidden from users.

- Admins only: the spec will say "Only admins are offered to change a discussion".
- Everyone: it will say "Users see the form, but their change is refused".

## May two accounts have the same email? (Users can change their own name, email and bio)

Registration refuses a taken email, a profile change doesn't. Sign-in then finds only one of the two accounts.

- No: the spec will say "No two accounts have the same email".
- Yes: it will say how such users sign in.

## Where does "Next" lead in the list of discussions? (Members see the discussions of their team)

It jumps to the last page, while "Previous" goes back one.

- One page on: the spec will say "Previous and Next move by one page".
- The last page: it will say "Next jumps to the last page", and its label may need to change.

## Should the list show a changed title at once? (Only admins change discussions)

After a change, the list can show the old title for up to a minute, and longer if it stays open.

- Yes: the spec will say "A change shows at once, on the page and in the list".
- No: the spec stays as it is.

## Are these guesses about purpose and reasons right? (goals, technical)

The goals of the single parts (accounts, members, discussions, comments) are guesses, as is the goal of a team member.
So are the reasons for the simulated server and the cookie, and that both are meant as fixed decisions.
The developer goal comes from the project's readme, and the rule about features from its instructions for agents.
That the app is served as static files comes from the deployment notes.

- Right: nothing changes.
- Wrong: say what is meant, and the sentence is replaced or removed.
