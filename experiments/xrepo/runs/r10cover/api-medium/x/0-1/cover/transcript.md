# 0-1 / cover


**1. Bash** 
````
cd /work; ls -R handoff | head -50; ls; find handoff -type f | xargs wc -c
````
<details><summary>result, 115 chars</summary>

````
handoff:
full-stack-fastapi-template
handoff
tools
ursus
0
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**2. Bash** 
````
cd /work/handoff; ls -laR . | head -80; find . -type f | xargs wc -c
````
<details><summary>result, 156 chars</summary>

````
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 09:15 .
drwxrwxrwt 6 root root  120 Dec 31 09:15 ..
0
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**3. Bash** 
````
pwd; ls -la; ls -la /work /work/*; 
````
<details><summary>result, 1423 chars</summary>

````
/work/full-stack-fastapi-template
total 20
drwxr-xr-x 6 root root 4096 Dec 31 09:15 .
drwxrwxrwt 6 root root  120 Dec 31 09:15 ..
drwxr-xr-x 8 root root 4096 Dec 31 09:15 .git
drwxr-xr-x 4 root root 4096 Dec 31 09:15 a
drwxr-xr-x 4 root root 4096 Dec 31 09:15 b
drwxr-xr-x 4 root root 4096 Dec 31 09:15 c
/work:
total 20
drwxrwxrwt  6 root root  120 Dec 31 09:15 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  6 root root 4096 Dec 31 09:15 full-stack-fastapi-template
drwxr-xr-x  2 root root 4096 Dec 31 09:15 handoff
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 30 17:15 ursus

/work/full-stack-fastapi-template:
total 20
drwxr-xr-x 6 root root 4096 Dec 31 09:15 .
drwxrwxrwt 6 root root  120 Dec 31 09:15 ..
drwxr-xr-x 8 root root 4096 Dec 31 09:15 .git
drwxr-xr-x 4 root root 4096 Dec 31 09:15 a
drwxr-xr-x 4 root root 4096 Dec 31 09:15 b
drwxr-xr-x 4 root root 4096 Dec 31 09:15 c

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 09:15 .
drwxrwxrwt 6 root root  120 Dec 31 09:15 ..

/work/tools:
total 20
drwxr-xr-x   4 root root  4096 Dec 30 16:22 .
drwxrwxrwt   6 root root   120 Dec 31 09:15 ..
drwxr-xr-x   2 root root  4096 Dec 30 16:22 bin
drwxr-xr-x 199 root root 12288 Dec 30 16:22 node_modules

/work/ursus:
total 8
drwxr-xr-x 3 root root 4096 Dec 30 17:15 .
drwxrwxrwt 6 root root  120 Dec 31 09:15 ..
drwxr-xr-x 5 root root 4096 Dec 30 11:06 template
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; find a b c -type f | xargs wc -c
````
<details><summary>result, 1171 chars</summary>

````
  610 a/product/accounts/password-recovery.md
  611 a/product/accounts/own-account.md
  656 a/product/accounts/signing-in.md
 1346 a/product/administration/users.md
  545 a/product/operation/email.md
 1717 a/product/operation/setup.md
  678 a/product/items/items.md
 1384 a/product/general.md
 3986 a/open.md
  213 a/technical/email.md
  450 a/technical/accounts.md
  428 a/technical/general.md
  320 a/technical/data.md
  675 b/product/accounts/own-account.md
 1382 b/product/accounts/signing-in.md
  931 b/product/accounts/general.md
 1098 b/product/accounts/administration.md
  832 b/product/emails.md
  598 b/product/items/items.md
  954 b/product/general.md
 1283 b/product/operation.md
 3898 b/open.md
  817 b/technical/accounts-and-data.md
 1261 b/technical/general.md
  659 c/product/accounts/sign-up-and-sign-in.md
  847 c/product/accounts/passwords.md
  414 c/product/accounts/own-account.md
  689 c/product/accounts/general.md
 1029 c/product/accounts/administration.md
 1083 c/product/operation/running.md
  869 c/product/items/items.md
  747 c/product/general.md
 4459 c/open.md
  741 c/technical/data-and-security.md
 1113 c/technical/general.md
39323 total
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/a; for f in $(find . -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 13338 chars</summary>

````
=== ./open.md
# Open questions

## Items: who may read a single item

Changing and deleting are limited to the owner and administrators.
Reading one item by its identifier works for every signed-in user, although a test expects a refusal.

- Owner and administrators only: "Only the owner or an administrator can read, change or delete an item."
- Every signed-in user: "Any signed-in user who knows an item can read it."

## Items: the number shown with a user's own list

A user who isn't an administrator gets their own items, but the number beside them counts everybody's.

- Own items: "A list of items says how many items the user can see in it."
- Everybody's, on purpose: "Every user learns how many items there are in total."

## Setup: the deployment to FastAPI Cloud runs in development mode

Its database preparation reads the development settings file from the repository.
If a secret is missing there, "changethis" is accepted, and the first administrator can be created with that password.

- A fault: "A deployment stops when a secret is missing or still an example."
- Accepted: "The preparation before a deployment to FastAPI Cloud accepts example secrets."

## Forgotten passwords: a used link keeps working

A recovery link can be used again until it expires, also after the password was changed.

- Once only: "A recovery link stops working once the password has changed."
- As it is: "A recovery link can be used any number of times until it expires."

## Sign-in: a new password doesn't end other sign-ins

After a password change or reset, earlier sign-ins go on until they expire.

- End them: "A new password signs the account out everywhere else."
- As it is: "Changing a password leaves existing sign-ins valid."

## Passwords: administrators can set one of any short length

When changing an account, an administrator can set a password shorter than 8 characters, even an empty one.
Its owner then can't use it to change the password.

- Same limits: "A password has 8 to 128 characters, however it is set."
- Exception wanted: "An administrator changing an account can set a shorter password."

## Forgotten passwords: without email set up, the answer gives accounts away

A request for a registered address then fails with an error, while an unknown one gets the usual message.

- Always the same: "The answer never says whether the address has an account."
- Say it is unavailable: "Without email, every request for a link is refused alike."

## Signing up: it says th
... [10838 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/b; for f in $(find . -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 14061 chars</summary>

````
=== ./open.md
# Questions to the owner

## Items: who may read a single item

The spec says nothing yet. Today any signed-in user can read any item by its identifier, although changing and deleting are refused and a test expects reading to be refused too.
Only owner and administrators: the server has to change. Everybody: the test has to change, and the spec says so.

## Items: "Users list their own items", the total

The list of a user who is no administrator holds only their items, but the total given with it counts everybody's.
Own items: the server has to change. All items: the spec says that everybody learns this number.

## Accounts: "Asking for a password link does not tell whether an account exists", without email

Without email set up, the request fails for a known address and succeeds for an unknown one, so it does tell.
Same answer always: the server has to change. Otherwise the spec says that the promise holds only with email. Signing up tells it anyway.

## Accounts: "A new password has 8 to 128 characters", changes by an administrator

When an administrator changes an account's password, any length up to 128 is taken, even an empty one. A user with such a short password can't change it under their own account, only through a password link.
Same rule: the server has to change. Free choice: the spec says so.

## Accounts: what a password change ends

The spec says nothing yet. A new password does not end existing sign-ins (up to 8 days). A password link can be used again and again for its 48 hours, also after the password was changed, and it follows the address: if another account takes that address, the link opens that one.
End them: the server has to change. Keep: the spec says so.

## Accounts: administrators and their own rights

Administrators can't delete their own account, but can deactivate it or give up their administrator rights (and then delete it), even as the last administrator.
Forbid: the server has to change. Allow: the spec says so.

## Operation: "Setting up creates the first administrator", later runs

Every deployment runs the setup again. If no account has the configured address (deleted, or its owner changed it), an administrator with the configured password appears again. If somebody has signed up with that address, they stay an ordinary user and there may be no administrator.
Only on a new installation, or always make sure of it: the server has to change. As it is: the spec says so.

## Accounts: "no two accounts have th
... [11561 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/c; for f in $(find . -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 13011 chars</summary>

````
=== ./open.md
# Questions to the owner

## Who may read a single item?

The entries on items say nothing about reading one item.
Today every signed-in user can read any item whose identifier they have; a test expects this to be refused.
"Owner and administrators only": the spec will say "Only the owner or an administrator reads, changes or deletes an item", and the server has to check it.
"Everybody signed in": it will say "Every signed-in user can read an item whose identifier they know", and the test goes.

## Which number of items does an ordinary user's list report?

"An ordinary user's list shows their own items" says nothing about their number.
Today an ordinary user is told the number of everybody's items.
"Their own": the spec will add "and says how many of them there are".
"All items": it will add "and says how many items there are in the whole product".

## May preparing the database for FastAPI Cloud use placeholder secrets?

"No placeholder secrets outside development" speaks of the server only.
The automatic deployment prepares the database with the project's local settings file, which says development.
A secret that was forgotten there is filled with "changethis" with only a warning, so the first administrator can get that password.
"No": the spec will add "Preparing a deployed database fails too".
"Yes": it will add "Preparing the database may use them".

## Does the password length also bind an administrator who changes a password?

"Passwords for new accounts, own changes and resets have 8 to 128 characters" leaves this case out.
Today an administrator can give an existing account a shorter or empty password; its owner then can't change it themselves.
"Yes": the entry will say "Every password has 8 to 128 characters".
"No": it will add "An administrator may give an existing account a shorter one".

## What does a new password end?

The entries on passwords and sign-in say nothing about this.
Today sign-ins stay valid after a change or reset, and a reset link works again and again until it expires.
It even works for another account that later takes the old address.
"End them": the spec will say "A new password ends all earlier sign-ins and reset links, and a link works once".
"Keep them": it will say "Sign-ins and reset links stay valid until they expire".

## Should it stay hidden whether an address has an account?

"Asking for a link doesn't tell" holds only while email is set up.
Without it, the request fails for an existing account and 
... [10511 more characters]
````
</details>

I'm comparing the three descriptions (`a`, `b`, `c`) against the 19 facts, then writing the results file.


**8. Bash** 
````
python3 -I - <<'E'
import json
q={"17":"question","18":"question","19":"question"}
def m(part): return {str(i):q.get(str(i),"part" if str(i) in part else "spec") for i in range(1,20)}
json.dump({"a":m({"2","3","16"}),"b":m(set()),"c":m(set())},open('/work/handoff/cover.json','w'),indent=1)
E
python3 -I -c "import json;d=json.load(open('/work/handoff/cover.json'));print({k:(len(v),{i:s for i,s in v.items() if s!='spec'}) for k,v in d.items()})"; git -C /work/full-stack-fastapi-template status --short | head
````
<details><summary>result, 241 chars</summary>

````
{'a': (19, {'2': 'part', '3': 'part', '16': 'part', '17': 'question', '18': 'question', '19': 'question'}), 'b': (19, {'17': 'question', '18': 'question', '19': 'question'}), 'c': (19, {'17': 'question', '18': 'question', '19': 'question'})}
````
</details>

I wrote the results to `/work/handoff/cover.json`, covering all 19 facts for all three folders. I changed nothing in the descriptions. That path is outside the folder you can open in the app, so here is the summary.

| Folder | `spec` | `part` | `question` | `no` |
|---|---|---|---|---|
| `a` | 13 | 2, 3, 16 | 17, 18, 19 | none |
| `b` | 16 | none | 17, 18, 19 | none |
| `c` | 16 | none | 17, 18, 19 | none |

What is missing in `a`:
- **Fact 2:** it says a sign-in lasts 8 days, but not that this can be configured. The general line that settings come from the environment doesn't name this duration.
- **Fact 3:** it says a recovery link expires after 48 hours, but not that this can be configured.
- **Fact 16:** it says passwords are stored as Argon2 hashes, but never that they aren't returned.

Facts 17–19 (reading someone else's item, the item total, short passwords set by an administrator) appear only in each folder's `open.md`. The entries in all three either leave them out or cover only the neighbouring cases.
