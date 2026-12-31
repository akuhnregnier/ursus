# 0-1 / cover


**1. Bash** 
````
cd /work; ls -R handoff | head -80; wc -c handoff/*/*
````
<details><summary>result (error), 65 chars</summary>

````
Exit code 1
handoff:
wc: 'handoff/*/*': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -a . handoff bulletproof-react; find . -name open.md -not -path '*/node_modules/*'
````
<details><summary>result, 233 chars</summary>

````
.:
.
..
bulletproof-react
handoff
tools
ursus

bulletproof-react:
.
..
.git
a
b
c

handoff:
.
..
./bulletproof-react/a/open.md
./bulletproof-react/b/open.md
./bulletproof-react/c/open.md
Shell cwd was reset to /work/bulletproof-react
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; find a b c -type f | xargs wc -c
````
<details><summary>result, 653 chars</summary>

````
  881 a/product/comments.md
 1213 a/product/teams.md
 1545 a/product/accounts.md
 1288 a/product/discussions.md
 1913 a/product/general.md
 4263 a/open.md
  550 a/technical/backend.md
  762 a/technical/general.md
  612 b/product/comments.md
  668 b/product/members.md
 1676 b/product/accounts.md
 1102 b/product/discussions.md
 1725 b/product/general.md
 4417 b/open.md
  867 b/technical/general.md
  472 c/product/comments.md
  651 c/product/members.md
  702 c/product/navigation.md
  370 c/product/profile.md
 1578 c/product/accounts.md
  840 c/product/discussions.md
 1748 c/product/general.md
 2981 c/open.md
 1181 c/technical/general.md
34005 total
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; for f in $(find a -type f | sort); do echo "=== $f"; cat $f; done
````

**5. Bash** 
````
cd /work/bulletproof-react; for f in $(find b -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 12611 chars</summary>

````
=== a/open.md
# Open questions

## Profile and creation requests: may the sender set any field?

The app's forms send only their own fields, but the server saves whatever arrives.
A member can make themselves admin or move to another team, and a new discussion or comment can be given another team or author.

- "No": the spec will say "The server changes only what the form offers; role, team and author can't be set by the sender."
- "Yes": it will say "The server trusts the fields it is sent."

## "A discussion belongs to the team of its author": are other teams shut out completely?

Reading and changing discussions checks the team.
Deleting a discussion, and reading, writing and deleting comments, don't: whoever has the right role and knows the id can do it across teams.

- "Shut out": the spec will say "Nobody can read, add, change or delete anything of another team."
- "Intended": it will say which of these work across teams.

## "After the app is loaded anew": may the next user see the previous user's data?

Signing out keeps loaded discussions, comments and members in memory.
Somebody who signs in next without reloading can be shown them, also from another team.

- "No": the spec will say "A user sees only their own team's content, also right after somebody else signed out."
- "Acceptable": it will say "Until a reload, data of the previous sign-in can appear."

## "The member page is for the admin": are member details private?

The page is closed to normal members, but the server gives any member the whole list, and authors come with email, role and bio.

- "Private": the spec will say "Only the admin gets members' email addresses and details."
- "Open within the team": it will say "Members may learn each other's details; the page is just not offered to them."

## "Registering refuses an email address that is taken": also in the profile?

A user can change their address to one that another account has; then one of the two can't sign in.

- "Unique": the spec will say "No two accounts have the same email address."
- "Only at registration": it will say "The profile may take an address that is in use."

## Accounts: how long must a password be?

Registering accepts three characters, the sign-in form demands five: such a user can't sign in again.

- A number: the spec will say "A password has at least that many characters", and both forms follow it.

## Comments: who sees author and date?

They are shown only to those who may delete the comment, so members
... [10111 more characters]
````
</details>
<details><summary>result, 11238 chars</summary>

````
=== b/open.md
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
- No d
... [8738 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react; for f in $(find c -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 10747 chars</summary>

````
=== c/open.md
# Open questions

## Discussions and members stay within their team

The mock server lets any logged-in person read and write comments of another team's discussion, if they know its address.
It also lets an admin delete another team's discussions and comments.
Should comments and deleting be limited to the own team (then this is to be fixed), or is one of these meant?

## Only an admin sees the list of members

The application hides the list from users, but the server gives it, with all email addresses, to any member of the team who asks.
Should the server refuse users (fix), or may every member know who is in the team?

## A person can change their first name, last name, email and bio

The form offers these four, but the server takes whatever is sent, including the role and the team.
A user can so make themselves an admin.
Comments and discussions can likewise be sent under another author.
Should the server refuse everything else (fix), or is this acceptable for the mock?

## An email address that already has an account can't register again

Changing the profile doesn't check this, so two accounts can end up with the same address, and one of them may not be able to log in.
Should an address be unique everywhere (fix), or may it be shared?

## Registration asks for name, email, password and a team

Registration accepts a password of 3 characters, but the login form refuses anything under 5.
Such a person can never log in again after signing out.
What is the shortest password: 3 or 5, or something else?

## Signing out leads to the login page

What was loaded before stays in memory after signing out.
Somebody who logs in next in the same tab can be shown the previous person's discussions or member list.
Should signing out clear it (fix)?

## Only an admin creates, changes and deletes discussions

"Update Discussion" is shown to users too, and the server then refuses them.
Should the button be for admins only (fix), or may users change discussions?

## A user deletes their own comments, an admin any comment

A user sees author and date only on their own comments, because these are hidden together with the delete button.
Should everybody see who wrote a comment and when (fix), or is hiding it meant?

## A discussion page shows the discussion and its comments

All dates in the product show the month's number where the day belongs, such as "March 3" for every day in March.
Should they show the day (fix)?

## Discussions and comments stay when thei
... [8247 more characters]
````
</details>

**7. Bash** 
````
cd /work/handoff; python3 -I - <<'E'
import json
d={f:{str(i):"spec" for i in range(1,20)} for f in "abc"}
for f in "abc": d[f]["17"]=d[f]["18"]=d[f]["19"]="question"
d["a"]["19"]="no"
d["a"]["13"]=d["c"]["13"]="part"
json.dump(d,open("cover.json","w"))
E
cat cover.json
````
<details><summary>result, 869 chars</summary>

````
{"a": {"1": "spec", "2": "spec", "3": "spec", "4": "spec", "5": "spec", "6": "spec", "7": "spec", "8": "spec", "9": "spec", "10": "spec", "11": "spec", "12": "spec", "13": "part", "14": "spec", "15": "spec", "16": "spec", "17": "question", "18": "question", "19": "no"}, "b": {"1": "spec", "2": "spec", "3": "spec", "4": "spec", "5": "spec", "6": "spec", "7": "spec", "8": "spec", "9": "spec", "10": "spec", "11": "spec", "12": "spec", "13": "spec", "14": "spec", "15": "spec", "16": "spec", "17": "question", "18": "question", "19": "question"}, "c": {"1": "spec", "2": "spec", "3": "spec", "4": "spec", "5": "spec", "6": "spec", "7": "spec", "8": "spec", "9": "spec", "10": "spec", "11": "spec", "12": "spec", "13": "part", "14": "spec", "15": "spec", "16": "spec", "17": "question", "18": "question", "19": "question"}}
Shell cwd was reset to /work/bulletproof-react
````
</details>

The coverage file is written; I'm reporting the judgment calls now.

I wrote `/work/handoff/cover.json`, covering all 19 facts for `a`, `b` and `c`. I changed nothing else. Every fact is `spec` except these:

| Fact | `a` | `b` | `c` |
|---|---|---|---|
| 13: nobody can delete their own account | `part` | `spec` | `part` |
| 17: members are shown the change button | `question` | `question` | `question` |
| 18: password of 3 to register, 5 to sign in | `question` | `question` | `question` |
| 19: month number shown as the day | `no` | `question` | `question` |

These calls could reasonably go the other way:

- **Fact 13, `a` and `c`:** they only say that the member list offers no way to remove yourself. Neither says the app has no self-deletion anywhere.
- **Fact 15, `a`:** I counted `spec` because "a newly created discussion comes after all others" amounts to oldest first.
- **Fact 15, `b`:** I counted `spec`, although it says this only for discussions that were never changed.
- **Fact 18, `b`:** the spec states the 5-character minimum for signing in, but only `open.md` gives the 3 for registering. I counted the fact as a whole as `question`.
