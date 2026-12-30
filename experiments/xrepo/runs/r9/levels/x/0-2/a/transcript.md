# 0-2 / a


**1. Bash** 
````
git log --oneline | head; git ls-files | head -50; cat docs/spec/README.md; ls -R docs
````
<details><summary>result, 5717 chars</summary>

````
9bb298d Start
docs/spec/README.md
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody 
... [3217 more characters]
````
</details>

**2. Bash** 
````
ls -laR docs; git status --short; ls -a
````
<details><summary>result, 480 chars</summary>

````
docs:
total 16
drwxr-xr-x 4 root root 4096 Dec 30 16:19 .
drwxr-xr-x 4 root root 4096 Dec 30 16:22 ..
drwxr-xr-x 2 root root 4096 Dec 30 16:19 product
drwxr-xr-x 2 root root 4096 Dec 30 16:19 spec

docs/product:
total 8
drwxr-xr-x 2 root root 4096 Dec 30 16:19 .
drwxr-xr-x 4 root root 4096 Dec 30 16:19 ..

docs/spec:
total 16
drwxr-xr-x 2 root root 4096 Dec 30 16:19 .
drwxr-xr-x 4 root root 4096 Dec 30 16:19 ..
-rw-r--r-- 1 root root 5628 Dec 30 16:19 README.md
.
..
.git
docs
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && mkdir product technical
cat > product/general.md <<'EOF'
# The whole product

## Rules

### What a child has borrowed is visible to its parents and to nobody else

This holds wherever in the product loans can be seen.

### All data can be saved by copying one file

Somebody copies it to a stick every evening.

### A lost copy of the data opens nothing

The stick with the copy gets lost sometimes.
Whoever finds it can't use anything on it to get into Shelfie or to act for a member.
EOF
cat > product/loans.md <<'EOF'
# Loans

## Goals

As a parent I want to see what my children have borrowed, so that I find it before it is due.

## Rules

### A member can have at most five books at a time

The limit counts the books that the member has at the same time.

### An overdue book costs 10 cents a day, at most 5 euros

The charge stops growing when it reaches 5 euros.

### A book can be extended from its reminder without logging in

The reminder holds a link that extends the book.
People who have forgotten their password can extend it too.
EOF
cat > product/reminders.md <<'EOF'
# Reminders

## Goals

As a volunteer I want to be rid of phoning people about overdue books, so that my evenings are no longer spent on it.

## Rules

### A reminder goes out two days before a book is due

The member is reminded without a volunteer having to phone.
EOF
cat > product/search.md <<'EOF'
# Search

## Rules

### The search answers within a second

This also holds with 20,000 books.
EOF
cat > product/members.md <<'EOF'
# Members

## Rules

### A deleted member's loans stay in the statistics without a name

Deleting a member does not lower the counts of what was borrowed.
EOF
cat > technical/general.md <<'EOF'
# The whole product

## Constraints

### Everything runs on the Raspberry Pi in the library

### There is no internet in the reading room

### There is no money for paid services

### All software has an open source licence

The town allows no other software.
EOF
cat > technical/data.md <<'EOF'
# Data

## Decisions

### The data is kept in SQLite

Reason: the data is one file, which somebody can copy to a stick every evening.

### Due dates are kept as days without a time

Reason: with times, reminders for evening loans came a day early.
EOF
cat > technical/reminders.md <<'EOF'
# Reminders

## Decisions

### Reminders wait in a table and a loop sends them every ten minutes

Reason: a queue server would have eaten the Pi's memory.

### The links that extend a book are signed, not stored

Reason: the stick with the copy of the data gets lost sometimes, and the copy must not open anything.
EOF
wc -c */*.md; cd /work/shelfie; git status --short
````
<details><summary>result, 252 chars</summary>

````
 429 product/general.md
 526 product/loans.md
 155 product/members.md
 267 product/reminders.md
  95 product/search.md
 248 technical/data.md
 260 technical/general.md
 315 technical/reminders.md
2295 total
?? docs/spec/product/
?? docs/spec/technical/
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && sed -i 's/^The member is reminded without a volunteer having to phone\./It reaches the member while the book can still be returned in time./' product/reminders.md && sed -i 's/^### Everything runs on the Raspberry Pi in the library$/&\n\nNo part of the product needs another machine to run on./; s/^### There is no internet in the reading room$/&\n\nWhat is used there has to work without it./; s/^### There is no money for paid services$/&\n\nNothing the product relies on may cost a fee./' technical/general.md && cat technical/general.md product/reminders.md
````
<details><summary>result, 682 chars</summary>

````
# The whole product

## Constraints

### Everything runs on the Raspberry Pi in the library

No part of the product needs another machine to run on.

### There is no internet in the reading room

What is used there has to work without it.

### There is no money for paid services

Nothing the product relies on may cost a fee.

### All software has an open source licence

The town allows no other software.
# Reminders

## Goals

As a volunteer I want to be rid of phoning people about overdue books, so that my evenings are no longer spent on it.

## Rules

### A reminder goes out two days before a book is due

It reaches the member while the book can still be returned in time.
````
</details>

I've written the spec from your notes in `docs/spec/`, under `product/` and `technical/`. It isn't committed, and since the code isn't here, nothing is checked against code or tests.

What stands there that goes beyond the notes' wording, most consequential first:

- **A lost copy of the data opens nothing:** I read this as the finder can't get into Shelfie or act for a member.
- **Everything runs on the Raspberry Pi:** I added that no part needs another machine.
- **What a child has borrowed:** "nobody else" applies wherever loans can be seen, so volunteers are excluded too.
- **A reminder goes out two days before:** I added that it arrives while the book can still be returned in time.

Decisions recorded: SQLite, due dates as days, the reminder table with its ten-minute loop, and signed links.

I left out "reminders first, then search" (a plan), the old three-book limit (history) and `loans/due.py` (belongs to the code).

Two gaps in the notes are worth knowing about:

- **Lost stick:** signing the links stops the copy from providing them, but the notes don't say the file is encrypted. Whoever finds it could probably read what children have borrowed.
- **Phone calls:** the only reminder described goes out before the due date, so volunteers may still have to phone about books that are already overdue.
