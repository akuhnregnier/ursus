# 0-1 / cover


**1. Bash** 
````
cd /work; ls -la . handoff handoff/* bulletproof-react; 
````
<details><summary>result (error), 997 chars</summary>

````
Exit code 2
ls: cannot access 'handoff/*': No such file or directory
.:
total 20
drwxrwxrwt  6 root root  120 Dec 30 17:24 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x 11 root root 4096 Dec 30 17:24 bulletproof-react
drwxr-xr-x  2 root root 4096 Dec 30 17:24 handoff
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 30 17:15 ursus

bulletproof-react:
total 40
drwxr-xr-x 11 root root 4096 Dec 30 17:24 .
drwxrwxrwt  6 root root  120 Dec 30 17:24 ..
drwxr-xr-x  8 root root 4096 Dec 30 17:24 .git
drwxr-xr-x  4 root root 4096 Dec 30 17:24 a
drwxr-xr-x  4 root root 4096 Dec 30 17:24 b
drwxr-xr-x  4 root root 4096 Dec 30 17:24 c
drwxr-xr-x  4 root root 4096 Dec 30 17:24 d
drwxr-xr-x  4 root root 4096 Dec 30 17:24 e
drwxr-xr-x  4 root root 4096 Dec 30 17:24 f
drwxr-xr-x  4 root root 4096 Dec 30 17:24 g
drwxr-xr-x  4 root root 4096 Dec 30 17:24 h

handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 30 17:24 .
drwxrwxrwt 6 root root  120 Dec 30 17:24 ..
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; for d in a b c d e f g h; do echo "== $d"; find $d -type f | xargs wc -c; done
````
<details><summary>result, 1934 chars</summary>

````
== a
  778 a/product/comments.md
 1129 a/product/people.md
 1141 a/product/accounts.md
  768 a/product/discussions.md
 1863 a/product/general.md
 3408 a/open.md
  957 a/technical/general.md
10044 total
== b
  569 b/product/accounts/registration.md
  915 b/product/accounts/sign-in.md
  550 b/product/accounts/profile.md
  481 b/product/teams/membership.md
  747 b/product/teams/members.md
  542 b/product/discussions/comments.md
  765 b/product/discussions/discussions.md
 1572 b/product/general.md
 4628 b/open.md
  484 b/technical/stand-in-server.md
  852 b/technical/general.md
12105 total
== c
  686 c/product/comments.md
  612 c/product/members.md
 1641 c/product/accounts.md
 1106 c/product/discussions.md
 1027 c/product/general.md
 4759 c/open.md
  913 c/technical/stand-in-server.md
 1037 c/technical/general.md
11781 total
== d
 1096 d/product/team.md
  716 d/product/comments.md
 1729 d/product/accounts.md
  841 d/product/discussions.md
 1882 d/product/general.md
 4016 d/open.md
 1598 d/technical/general.md
11878 total
== e
  472 e/product/comments.md
  651 e/product/members.md
  702 e/product/navigation.md
  370 e/product/profile.md
 1578 e/product/accounts.md
  840 e/product/discussions.md
 1748 e/product/general.md
 2981 e/open.md
 1181 e/technical/general.md
10523 total
== f
  512 f/product/comments.md
  924 f/product/people.md
 1906 f/product/accounts.md
  868 f/product/discussions.md
 1464 f/product/general.md
 4338 f/open.md
 1218 f/technical/general.md
11230 total
== g
  560 g/product/comments.md
  824 g/product/members.md
 1715 g/product/accounts.md
  913 g/product/discussions.md
 1294 g/product/general.md
 4173 g/open.md
  732 g/technical/general.md
10211 total
== h
 1136 h/product/team.md
  405 h/product/comments.md
 1367 h/product/accounts.md
  731 h/product/discussions.md
 2171 h/product/general.md
 3286 h/open.md
  673 h/technical/stand-in-server.md
  950 h/technical/general.md
10719 total
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react; for f in $(find a b c -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (33.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/29ba2988-776b-4926-88e4-857df126f706/tool-results/bwf4y71wa.txt

Preview (first 2KB):
=== a/open.md
# Open questions

## product/general: goals and reasons that were guessed

The goals in every file of `product/` and the reasons under Decisions are partly taken from the project's documents and partly guessed.
The guesses are the team's goal in general, and all goals in accounts, discussions, comments and people.
Yes: they stay. No: write the right sentence in their place.

## product/people, "Role, team and password stay as they are": a profile change can set more

The app's form sends only name, email and short text.
The server takes whatever it is sent, so a user can make themselves admin or move into another team.
Fault: the server will ignore the rest, and "A profile change can't alter role or team" is added.
Intended for a stand-in: nothing is added.

## product/discussions, "Only admins create, change and delete discussions": deleting reaches other teams

Changing is limited to the admin's own team, deleting isn't.
Own team only: "An admin can change and delete only discussions of their own team."
Intended: "An admin can delete any team's discussion."

## product/comments: comments are not limited to the team

Somebody signed in who knows a discussion's identifier can read and write its comments, and an admin can delete comments of any team.
Own team only: "Comments are read, written and deleted only within one's own team."
Intended: "Comments are open to everybody who is signed in."

## product/accounts, "Signing out is in the user menu": the next person may see old data

Signing out keeps what the app has loaded, so somebody who signs in next without a reload can be shown the previous person's lists.
Fault: "After signing out, nothing loaded before is shown again."
Accepted: nothing is added.

## product/accounts: some letters and signs lock people out

With the stand-in in the browser, a name or profile text with characters such as "Ł", Chinese letters or emoji makes signing in fail.
At registration the account is still created.
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react; for f in $(find d e -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 22794 chars</summary>

````
=== d/open.md
# Questions for the owner

Answer under each question. Every sentence quoted as "then" is what will stand in the spec; the other answer means the code has to change first.

## Comments: who sees the author and time of a comment?

Name and time stand above a comment only for those who may delete it, so members can't tell who wrote the others.
Everybody should see them (then: "Every comment shows its author's name and when it was written.") or this is wanted (then: "Name and time of a comment are shown only to those who may delete it.").

## A team sees its own: may people reach into other teams by direct requests?

The stand-in server lets anybody signed in read and write comments on any team's discussion, and lets an admin delete any team's discussions and comments.
No (then: "Nobody can read, write or delete anything of another team.") or it doesn't matter for a stand-in (then: "The stand-in server doesn't keep teams apart for comments or deleting.").

## The profile: may a direct request change one's role or team?

The screen offers only names, email and bio, but the server saves whatever it is sent, so a member can make themself admin. New discussions and comments can likewise be sent under another person's name.
No (then: "Nobody can change their role or team, or write in another's name.") or it doesn't matter for a stand-in (then: "The stand-in server trusts what it is sent.").

## Logging in: how long must a password be?

Registering accepts three characters, logging in demands five: with three or four, a person can never log in again.
One limit for both (then: "A password has at least N characters."; say N) or keep both, which leaves those accounts locked out (then the two sentences stay as they are).

## Dates: what should be shown?

Where a date should show the day, it shows the number of the month (30 December reads "December 12").
The day (then: "Discussions, comments and people show the date and time of their creation.") or something else; say what.

## Signing out: may the next person see what the last one saw?

Fetched lists are not cleared when somebody signs out. Who logs in next in the same tab can be shown the other person's discussions or members for a while, even of another team.
No (then: "After signing out, nothing of that person's data is shown to the next.") or acceptable (then: "Until a reload, the next person may see what the last one saw.").

## Discussions: should members see "Update Discussion"?

Every member gets
... [20294 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react; for f in $(find f g h -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (31.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/29ba2988-776b-4926-88e4-857df126f706/tool-results/b2grt4oft.txt

Preview (first 2KB):
=== f/open.md
# Open questions

## 1. What may a request set? (Roles, Users change their own profile)

The app sends only the expected details, but the demo server stores whatever a request contains.
A member can make themselves admin, move to another team, set a password or take another account's email address; a comment can be posted in somebody else's name, and an admin can put a discussion into another team.

- Fix: "A request changes only what the app offers to change, and an email address belongs to one account."
- Leave it, because it is only a demo: "The demo server doesn't check which details a request sets."

## 2. Which names and texts must work? (Registering, A sign-in lasts over a reload)

The demo server in the browser packs the whole profile into the sign-in token. With a character outside the Western European ones (such as "Ł", Cyrillic or an emoji) in a name or the profile text, signing in fails, and so does it, by the browser's cookie limit, with a very long text.
Registering such a name creates the account and then reports an error.

- All must work: "Names and texts in any language and of any length work."
- Limit them: say what is allowed, and the forms have to refuse the rest.

## 3. Shortest password (Registering, Signing in)

Registering accepts 3 characters, signing in demands 5. Somebody with a password of 3 or 4 can't sign in again.

- 5 for both: "A password needs at least 5 characters."
- 3 for both: "A password needs at least 3 characters."

## 4. Are comments and deletion limited to one's own team? (A team's discussions are for that team)

Reading and changing a discussion is limited to the team. Deleting one is not, and neither is reading, writing or (for an admin) deleting comments, for whoever knows the identifier.

- Yes: "Nobody can read, write or delete anything of another team."
- No: say which of these is meant to be open.

## 5. May the server send out password fingerprints? (Users change their own profile)

...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/29ba2988-776b-4926-88e4-857df126f706/tool-results/bwf4y71wa.txt"
}
````
<details><summary>result, 38215 chars</summary>

````
1	=== a/open.md
2	# Open questions
3	
4	## product/general: goals and reasons that were guessed
5	
6	The goals in every file of `product/` and the reasons under Decisions are partly taken from the project's documents and partly guessed.
7	The guesses are the team's goal in general, and all goals in accounts, discussions, comments and people.
8	Yes: they stay. No: write the right sentence in their place.
9	
10	## product/people, "Role, team and password stay as they are": a profile change can set more
11	
12	The app's form sends only name, email and short text.
13	The server takes whatever it is sent, so a user can make themselves admin or move into another team.
14	Fault: the server will ignore the rest, and "A profile change can't alter role or team" is added.
15	Intended for a stand-in: nothing is added.
16	
17	## product/discussions, "Only admins create, change and delete discussions": deleting reaches other teams
18	
19	Changing is limited to the admin's own team, deleting isn't.
20	Own team only: "An admin can change and delete only discussions of their own team."
21	Intended: "An admin can delete any team's discussion."
22	
23	## product/comments: comments are not limited to the team
24	
25	Somebody signed in who knows a discussion's identifier can read and write its comments, and an admin can delete comments of any team.
26	Own team only: "Comments are read, written and deleted only within one's own team."
27	Intended: "Comments are open to everybody who is signed in."
28	
29	## product/accounts, "Signing out is in the user menu": the next person may see old data
30	
31	Signing out keeps what the app has loaded, so somebody who signs in next without a reload can be shown the previous person's lists.
32	Fault: "After signing out, nothing loaded before is shown again."
33	Accepted: nothing is added.
34	
35	## product/accounts: some letters and signs lock people out
36	
37	With the stand-in in the browser, a name or profile text with characters such as "Ł", Chinese letters or emoji makes signing in fail.
38	At registration the account is still created.
39	Fault: "Names and profile texts can use any characters."
40	Accepted: "Names and profile texts are limited to Western European characters."
41	
42	## product/comments: users don't see who wrote other people's comments
43	
44	Name and time of a comment are shown only to those who may delete it.
45	Fault: "Every comment shows its author and time."
46	Intended: "Users see name and time only on their own 
... [35715 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/29ba2988-776b-4926-88e4-857df126f706/tool-results/b2grt4oft.txt"
}
````
<details><summary>result, 36010 chars</summary>

````
1	=== f/open.md
2	# Open questions
3	
4	## 1. What may a request set? (Roles, Users change their own profile)
5	
6	The app sends only the expected details, but the demo server stores whatever a request contains.
7	A member can make themselves admin, move to another team, set a password or take another account's email address; a comment can be posted in somebody else's name, and an admin can put a discussion into another team.
8	
9	- Fix: "A request changes only what the app offers to change, and an email address belongs to one account."
10	- Leave it, because it is only a demo: "The demo server doesn't check which details a request sets."
11	
12	## 2. Which names and texts must work? (Registering, A sign-in lasts over a reload)
13	
14	The demo server in the browser packs the whole profile into the sign-in token. With a character outside the Western European ones (such as "Ł", Cyrillic or an emoji) in a name or the profile text, signing in fails, and so does it, by the browser's cookie limit, with a very long text.
15	Registering such a name creates the account and then reports an error.
16	
17	- All must work: "Names and texts in any language and of any length work."
18	- Limit them: say what is allowed, and the forms have to refuse the rest.
19	
20	## 3. Shortest password (Registering, Signing in)
21	
22	Registering accepts 3 characters, signing in demands 5. Somebody with a password of 3 or 4 can't sign in again.
23	
24	- 5 for both: "A password needs at least 5 characters."
25	- 3 for both: "A password needs at least 3 characters."
26	
27	## 4. Are comments and deletion limited to one's own team? (A team's discussions are for that team)
28	
29	Reading and changing a discussion is limited to the team. Deleting one is not, and neither is reading, writing or (for an admin) deleting comments, for whoever knows the identifier.
30	
31	- Yes: "Nobody can read, write or delete anything of another team."
32	- No: say which of these is meant to be open.
33	
34	## 5. May the server send out password fingerprints? (Users change their own profile)
35	
36	The answers to changing a profile and to deleting a user contain the stored password fingerprint.
37	
38	- No: "The server never sends out a password or its fingerprint."
39	- It doesn't matter in a demo: nothing is added.
40	
41	## 6. What is left after signing out? (The pages of the app need a sign-in)
42	
43	Signing out doesn't discard what was loaded. The next person signing in in the same tab can be shown the p
... [33510 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff && python3 -I - <<'E'
import json
r={k:{str(i):"spec" for i in range(1,20)} for k in "abcdefgh"}
for k in "abcdefgh": r[k]["17"]="question"
for k in "acdeh": r[k]["13"]="part"
r["a"]["15"]="no"; r["f"]["15"]="no"; r["b"]["16"]="no"
for k in "abcegh": r[k]["18"]="question"
for k in "acdeg": r[k]["19"]="question"
for k in "bfh": r[k]["19"]="no"
json.dump(r,open('/work/handoff/cover.json','w'),indent=1)
for k,v in r.items(): print(k,{i:x for i,x in v.items() if x!="spec"})
E
````
<details><summary>result, 507 chars</summary>

````
a {'13': 'part', '15': 'no', '17': 'question', '18': 'question', '19': 'question'}
b {'16': 'no', '17': 'question', '18': 'question', '19': 'no'}
c {'13': 'part', '17': 'question', '18': 'question', '19': 'question'}
d {'13': 'part', '17': 'question', '19': 'question'}
e {'13': 'part', '17': 'question', '18': 'question', '19': 'question'}
f {'15': 'no', '17': 'question', '19': 'no'}
g {'17': 'question', '18': 'question', '19': 'question'}
h {'13': 'part', '17': 'question', '18': 'question', '19': 'no'}
````
</details>

I've written `/work/handoff/cover.json`, covering all 19 facts for folders `a` to `h`, and changed nothing else. All entries are `spec` except these:

| Folder | `part` | `question` | `no` |
|---|---|---|---|
| a | 13 | 17, 18, 19 | 15 |
| b | | 17, 18 | 16, 19 |
| c | 13 | 17, 18, 19 | |
| d | 13 | 17, 19 | |
| e | 13 | 17, 18, 19 | |
| f | | 17 | 15, 19 |
| g | | 17, 18, 19 | |
| h | 13 | 17, 18 | 19 |

These are the judgement calls you might score differently:

- **Fact 13 (no deleting your own account):** I marked `part` where the folder only says the member list, or admins, can't remove themselves. That doesn't tell a reader that ordinary members have no way either. `f` says "The app offers no button for deleting oneself", so I counted it as `spec`.
- **Fact 15 (oldest first):** I counted "a new discussion is added at the end" as `spec` in `b`, `c`, `d` and `g`.
- **Fact 18 (3 characters to register, 5 to sign in):** `b` and `c` state the 3 in their spec entries, but the 5 appears only in `open.md`, so I marked them `question`.
