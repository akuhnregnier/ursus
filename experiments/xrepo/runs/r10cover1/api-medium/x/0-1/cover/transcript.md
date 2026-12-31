# 0-1 / cover


**1. Bash** 
````
cd /work; ls -R . | head -80; ls /work/handoff; wc -c handoff/*/* 2>/dev/null
````
<details><summary>result (error), 1101 chars</summary>

````
Exit code 1
.:
full-stack-fastapi-template
handoff
tools
ursus

./full-stack-fastapi-template:
a
b
c
d
e
f
g
h

./full-stack-fastapi-template/a:
open.md
product
technical

./full-stack-fastapi-template/a/product:
accounts
emails.md
general.md
items
operation.md

./full-stack-fastapi-template/a/product/accounts:
administration.md
general.md
own-account.md
signing-in.md

./full-stack-fastapi-template/a/product/items:
items.md

./full-stack-fastapi-template/a/technical:
accounts-and-data.md
general.md

./full-stack-fastapi-template/b:
open.md
product
technical

./full-stack-fastapi-template/b/product:
accounts.md
emails.md
general.md
items.md
operation.md
sign-in.md

./full-stack-fastapi-template/b/technical:
general.md

./full-stack-fastapi-template/c:
open.md
product
technical

./full-stack-fastapi-template/c/product:
accounts
general.md
items
operation

./full-stack-fastapi-template/c/product/accounts:
administration.md
general.md
own-account.md
signing-in.md

./full-stack-fastapi-template/c/product/items:
items.md

./full-stack-fastapi-template/c/product/operation:
emails.md
setup.md
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; find . -type f -name '*.md' -not -path './.git/*' | grep -E '^./[a-h]/' | xargs wc -c
````
<details><summary>result, 2332 chars</summary>

````
  675 ./a/product/accounts/own-account.md
 1382 ./a/product/accounts/signing-in.md
  931 ./a/product/accounts/general.md
 1098 ./a/product/accounts/administration.md
  832 ./a/product/emails.md
  598 ./a/product/items/items.md
  954 ./a/product/general.md
 1283 ./a/product/operation.md
 3898 ./a/open.md
  817 ./a/technical/accounts-and-data.md
 1261 ./a/technical/general.md
 1385 ./g/product/sign-in.md
  733 ./g/product/items.md
 1535 ./g/product/accounts.md
  448 ./g/product/general.md
 1616 ./g/product/operation.md
 5148 ./g/open.md
 1380 ./g/technical/general.md
 1001 ./e/product/sign-in.md
  859 ./e/product/items.md
 2051 ./e/product/accounts.md
 1171 ./e/product/general.md
 1342 ./e/product/operation.md
 3634 ./e/open.md
  265 ./e/technical/email.md
  490 ./e/technical/sign-in.md
  724 ./e/technical/general.md
  551 ./h/product/items.md
 1929 ./h/product/accounts.md
 1593 ./h/product/general.md
 1303 ./h/product/operation.md
 1022 ./h/product/administration.md
 3460 ./h/open.md
  207 ./h/technical/emails.md
  618 ./h/technical/accounts.md
  728 ./h/technical/general.md
  732 ./d/product/emails.md
 1351 ./d/product/sign-in.md
  635 ./d/product/items.md
 1588 ./d/product/accounts.md
 1435 ./d/product/general.md
 1576 ./d/product/operation.md
 3503 ./d/open.md
  190 ./d/technical/emails.md
  513 ./d/technical/sign-in.md
  910 ./d/technical/general.md
  795 ./b/product/emails.md
 1264 ./b/product/sign-in.md
  841 ./b/product/items.md
 2019 ./b/product/accounts.md
 1504 ./b/product/general.md
  931 ./b/product/operation.md
 4155 ./b/open.md
 1351 ./b/technical/general.md
  880 ./c/product/accounts/own-account.md
 1053 ./c/product/accounts/signing-in.md
  779 ./c/product/accounts/general.md
  603 ./c/product/accounts/administration.md
  506 ./c/product/operation/emails.md
 1207 ./c/product/operation/setup.md
  665 ./c/product/items/items.md
  789 ./c/product/general.md
 5280 ./c/open.md
  534 ./c/technical/security.md
 1026 ./c/technical/general.md
  556 ./f/product/accounts/passwords.md
 1551 ./f/product/accounts/managing.md
  317 ./f/product/accounts/sign-in.md
  710 ./f/product/accounts/general.md
 1365 ./f/product/operation/operation.md
  605 ./f/product/items/items.md
 1183 ./f/product/general.md
 4457 ./f/open.md
  418 ./f/technical/security.md
  768 ./f/technical/general.md
99467 total
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; for f in $(find a b -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 27112 chars</summary>

````
=== a/open.md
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
... [24612 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; for f in $(find c d -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 26338 chars</summary>

````
=== c/open.md
# Open questions

## Who may read a single item?

About "Only the owner and administrators change or delete an item" in [items](product/items/items.md).
Today every signed-in user who knows an item's identifier can read it, although a test expects a refusal.

- Only owner and administrators (looks meant): the sentence becomes "Only the owner and administrators see, change or delete an item", and the code follows.
- Every signed-in user: add "Every signed-in user who knows an item can read it", and the test goes.

## May the first administrator get the password `changethis` on FastAPI Cloud?

About "The server does not start with the example secrets" in [setup](product/operation/setup.md).
The deployment workflow prepares the database in development mode, taken from the settings file in the repository.
If the password secret is missing there, the administrator is created with `changethis` and only a warning appears.

- No: the sentence becomes "Outside development mode it refuses to start or to prepare the database ...", and the workflow follows.
- Accepted: add "Preparing the database on FastAPI Cloud does not check this".

## What does a user's item count include?

About "A user's list shows their own items" in [items](product/items/items.md).
For an ordinary user, the number given with the list counts everybody's items.

- Their own (looks meant): add "The list says how many items of theirs exist", and the code follows.
- All items: add "The list says how many items exist in the whole product".

## Does a new password end earlier sign-ins and reset links?

About "A sign-in lasts 8 days by default" and the reset link in [signing in](product/accounts/signing-in.md).
Today changing or resetting a password ends no sign-in, and a reset link works again and again until it expires.

- It should end them: add "A new password ends all sign-ins and reset links", and the code follows.
- Links only: add "A reset link works once", and the code follows.
- Keep: add "Sign-ins and reset links stay valid until they expire, also after a new password".

## May administrators set passwords shorter than 8 characters?

About "An administrator can set everything about an account" in [managing accounts](product/accounts/administration.md).
The limit holds when an account is created, but not when its password is changed: then even an empty one is taken.
The owner of a password shorter than 8 characters can't change it while signed in.

- No (looks meant): the last 
... [23838 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; for f in $(find e f -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 23984 chars</summary>

````
=== e/open.md
# Open questions

## Who may read a single item

"Only the owner or a superuser changes or deletes an item" says nothing about reading.
Today any signed-in user who knows an item's identifier can read it, although a test expects a refusal.

- Only owner and superuser (the server has to change): "Only the owner or a superuser sees, changes or deletes an item."
- Everybody signed in: "Every signed-in user can read any item whose identifier they know."

## The number of items a user is told

"The list of items holds one's own" gives a count only for superusers.
Today a regular user is told the number of everybody's items.

- Their own (the server has to change): "The list tells how many items it has in all."
- Everybody's: "The list tells how many items exist in the whole product."

## Using a reset link twice

"A forgotten password is reset through a link by email" gives only the time limit.
Today the link keeps working after it was used, until it expires.

- Once (the server has to change): "The link works once."
- As often as wanted: "The link works any number of times until it expires."

## Short passwords set by a superuser

"Passwords have 8 to 128 characters" leaves out one case.
A superuser who changes an account can give it a password of any length up to 128, even an empty one.

- Same limit (the server has to change): "Every password has 8 to 128 characters."
- Allowed: "A superuser who changes an account may set a shorter password."

## Superusers who demote or deactivate themselves

"Superusers can't delete their own account" protects only against deleting.
A superuser can deactivate their own account or take away their own right, also as the last one.

- Refuse it (the server has to change): "Superusers can't delete, deactivate or demote themselves."
- Allow it: "A superuser may give up their right or deactivate themselves, also as the last one."

## Hiding which addresses are registered

The server's notes say password recovery must not show who is registered.
Creating an account says that an address is taken, and without email set up, recovery fails only for registered addresses.

- Hide it everywhere (the server has to change): "Nobody can find out whether an address is registered."
- Only in recovery (recovery without email has to change): "Password recovery doesn't show whether an address is registered; creating an account does."
- Not important: "Anyone can find out whether an address is registered."

## Capital letters in ema
... [21484 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; for f in $(find g h -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 24050 chars</summary>

````
=== g/open.md
# Open questions

## Items: who may read a single item

No entry says it yet.
Changing and deleting are limited to the owner and admins, and a test expects the same for reading, but any signed-in user who has an item's identifier can read it.

- Only owner and admins: the code has to change, and the spec will say "Only the owner or an admin reads, changes or deletes an item".
- Anybody signed in: the spec will say "Any signed-in user can read an item whose identifier they have", and the test has to change.

## Items: the total in a user's own list

The entry "Users list their own items, admins list all" gives a total for admins only.
A user who is not an admin gets their own items, but the total counts everybody's.

- Own items: the code has to change, and the spec will say "A list of items says how many there are in total that the person may list".
- Everybody's on purpose: the spec will say "Every list of items says how many items exist in the whole installation".

## Accounts: short passwords set by an admin

The entry "A chosen password has 8 to 128 characters" leaves out an admin changing somebody's password.
There any length up to 128 is accepted, even an empty one.

- Same limits: the code has to change, and the entry will say "This holds wherever a password is set".
- Admins may: the spec will say "An admin who changes a password can set a shorter one".

## Sign-in: recovery when email is not set up

The entry "Password recovery doesn't say who has an account" holds only with email set up.
Without it, a request for a registered address fails with a server error and one for an unknown address succeeds, so anyone can find out who has an account.

- Never tell: the code has to change, and the entry will say "The answer to a recovery request reads the same whether or not an account has that address".
- Acceptable: the spec will say "Without email, password recovery fails for registered addresses".

## Sign-in: using a reset link again

The entry "A reset link expires after 48 hours" says nothing about use.
The link keeps working until then, also after it was used or the password was changed.

- Once only: the code has to change, and the spec will say "A reset link works once, and not after the password has changed".
- Until it expires: the spec will say "A reset link can be used again until it expires".

## Sign-in: other sign-ins after a new password

The entry "A sign-in lasts eight days" names only deactivation and deletion as ending i
... [21550 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff && python3 -I - <<'E'
import json
r={}
for f in "abcdefgh":
    d={str(i):"spec" for i in range(1,17)}
    d.update({str(i):"question" for i in (17,18,19)})
    if f in "efg": d["16"]="part"
    r[f]=d
json.dump(r,open('/work/handoff/cover.json','w'),indent=1)
E
python3 -I -c "import json;d=json.load(open('/work/handoff/cover.json'));print({k:len(v) for k,v in d.items()})"
````
<details><summary>result, 72 chars</summary>

````
{'a': 19, 'b': 19, 'c': 19, 'd': 19, 'e': 19, 'f': 19, 'g': 19, 'h': 19}
````
</details>

I wrote `/work/handoff/cover.json`, covering all 19 facts for all eight folders, and changed nothing else. The file is outside the project directory, so you may not be able to open it from the app.

| Facts | a, b, c, d, h | e, f, g |
|---|---|---|
| 1–15 | `spec` | `spec` |
| 16: passwords hashed and never returned | `spec` | `part` |
| 17–19: reading others' items, the item total, short passwords set by an admin | `question` | `question` |

- **Fact 16 in e, f and g:** they say passwords are stored as hashes, but no entry says that account data never includes the password.
- **Fact 15 in b:** I counted it as `spec`, although it is implied: an inactive account is told it is inactive under "A failed sign-in".
- **Fact 19 in f:** the entry title about "the usual ways of setting a password" only hints at an exception. Only `open.md` says that an admin can set a shorter one, so it is `question`.
