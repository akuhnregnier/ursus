# 0-1 / a


**1. Bash** 
````
git log --oneline | head -5; git ls-files; ls -laR docs; cat docs/spec/README.md
````
<details><summary>result, 6127 chars</summary>

````
9bb298d Start
docs/spec/README.md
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
- Before you start, read in full every `general*.md` on the way from `product/` and fr
... [3627 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && mkdir -p product technical

cat > product/general.md <<'EOF'
## Goals

As a parent I want to see what my children have borrowed, so that I find it before it is due.

## Rules

### What a child has borrowed is visible to its parents and to nobody else

### All data can be saved by copying one file

Somebody can copy it to a stick every evening.

### A lost copy of the data opens nothing

Whoever finds the stick gets nothing from it that works as a key to Shelfie, such as a link that extends a book.
EOF

cat > product/loans.md <<'EOF'
## Rules

### A member can have at most five books at a time

### An overdue book costs 10 cents a day, at most 5 euros
EOF

cat > product/reminders.md <<'EOF'
## Goals

As a volunteer I want to be rid of phoning people about overdue books, so that my evenings are no longer spent on it.

As a member I want to extend a book even if I have forgotten my password, so that I don't give up on extending it.

## Rules

### A reminder goes out two days before a book is due

### A link in the reminder extends the book without logging in
EOF

cat > product/search.md <<'EOF'
## Rules

### The search answers within a second

This also holds with 20,000 books.
EOF

cat > product/members.md <<'EOF'
## Rules

### A deleted member's loans stay in the statistics without a name
EOF

cat > technical/general.md <<'EOF'
## Constraints

### Everything runs on the Raspberry Pi in the library

### It works without internet in the reading room

### It needs no paid service

There is no money for one.

### Only software with an open source licence is used

The town allows no other.
EOF

cat > technical/data.md <<'EOF'
## Decisions

### The data is kept in SQLite

Reason: the whole database is one file, which can be copied to a stick.

### Due dates are kept as days without a time

Reason: with times, reminders for evening loans came a day early.
EOF

cat > technical/reminders.md <<'EOF'
## Decisions

### Reminders wait in a table, and a loop sends them every ten minutes

Reason: a queue server would have eaten the Pi's memory.

### Links that extend a book are signed, not stored

Reason: the stick with the copy of the data gets lost sometimes and must not open anything.
EOF
git -C /work/shelfie status --short; tail -n +1 product/*.md technical/*.md | wc -c
````
<details><summary>result, 50 chars</summary>

````
?? docs/spec/product/
?? docs/spec/technical/
2107
````
</details>

I wrote the spec in `docs/spec/`, under `product/` and `technical/`. It isn't committed, and the code isn't here, so none of it is checked against code. These are the places where I interpreted your notes:

- **What a child has borrowed is visible to its parents and to nobody else:** kept literally, so it also shuts out volunteers and the child.
- **A lost copy of the data opens nothing:** this means no working keys or links. It doesn't say the file is unreadable, so whoever finds the stick may still read names and loans.
- **All data can be saved by copying one file:** I made this a product rule, apart from the choice of SQLite.
- **Goals:** I turned the reason for the extension link into a member's goal.
- **Left out:** the location of the due date calculation (`loans/due.py`), the old three-book limit and the order "reminders, then search".

Decisions added: SQLite, due dates without a time, the reminder table with its ten-minute loop, and signed links.
