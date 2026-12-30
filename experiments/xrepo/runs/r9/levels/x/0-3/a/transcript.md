# 0-3 / a


**1. Bash** 
````
git status --short | head; git log --oneline | head; ls -laR . | grep -v '\.git/' | head -60; cat docs/spec/README.md
````
<details><summary>result, 8009 chars</summary>

````
9bb298d Start
.:
total 12
drwxr-xr-x 4 root root 4096 Dec 30 16:22 .
drwxrwxrwt 5 root root  100 Dec 30 16:22 ..
drwxr-xr-x 8 root root 4096 Dec 30 16:22 .git
drwxr-xr-x 4 root root 4096 Dec 30 16:19 docs

./.git:
total 52
drwxr-xr-x 8 root root 4096 Dec 30 16:22 .
drwxr-xr-x 4 root root 4096 Dec 30 16:22 ..
-rw-r--r-- 1 root root    6 Dec 30 16:22 COMMIT_EDITMSG
-rw-r--r-- 1 root root   21 Dec 30 16:22 HEAD
drwxr-xr-x 2 root root 4096 Dec 30 16:22 branches
-rw-r--r-- 1 root root  160 Dec 30 16:22 config
-rw-r--r-- 1 root root   73 Dec 30 16:22 description
drwxr-xr-x 2 root root 4096 Dec 30 16:22 hooks
-rw-r--r-- 1 root root  211 Dec 30 16:22 index
drwxr-xr-x 2 root root 4096 Dec 30 16:22 info
drwxr-xr-x 3 root root 4096 Dec 30 16:22 logs
drwxr-xr-x 9 root root 4096 Dec 30 16:22 objects
drwxr-xr-x 4 root root 4096 Dec 30 16:22 refs

total 8
drwxr-xr-x 2 root root 4096 Dec 30 16:22 .
drwxr-xr-x 8 root root 4096 Dec 30 16:22 ..

total 72
drwxr-xr-x 2 root root 4096 Dec 30 16:22 .
drwxr-xr-x 8 root root 4096 Dec 30 16:22 ..
-rwxr-xr-x 1 root root  478 Dec 30 16:22 applypatch-msg.sample
-rwxr-xr-x 1 root root  896 Dec 30 16:22 commit-msg.sample
-rwxr-xr-x 1 root root 4726 Dec 30 16:22 fsmonitor-watchman.sample
-rwxr-xr-x 1 root root  189 Dec 30 16:22 post-update.sample
-rwxr-xr-x 1 root root  424 Dec 30 16:22 pre-applypatch.sample
-rwxr-xr-x 1 root root 1643 Dec 30 16:22 pre-commit.sample
-rwxr-xr-x 1 root root  416 Dec 30 16:22 pre-merge-commit.sample
-rwxr-xr-x 1 root root 1374 Dec 30 16:22 pre-push.sample
-rwxr-xr-x 1 root root 4898 Dec 30 16:22 pre-rebase.sample
-rwxr-xr-x 1 root root  544 Dec 30 16:22 pre-receive.sample
-rwxr-xr-x 1 root root 1492 Dec 30 16:22 prepare-commit-msg.sample
-rwxr-xr-x 1 root root 2783 Dec 30 16:22 push-to-checkout.sample
-rwxr-xr-x 1 root root 2308 Dec 30 16:22 sendemail-validate.sample
-rwxr-xr-x 1 root root 3650 Dec 30 16:22 update.sample

total 12
drwxr-xr-x 2 root root 4096 Dec 30 16:22 .
drwxr-xr-x 8 root root 4096 Dec 30 16:22 ..
-rw-r--r-- 1 root root  240 Dec 30 16:22 exclude

total 16
drwxr-xr-x 3 root root 4096 Dec 30 16:22 .
drwxr-xr-x 8 root root 4096 Dec 30 16:22 ..
-rw-r--r-- 1 root root  143 Dec 30 16:22 HEAD
drwxr-xr-x 3 root root 4096 Dec 30 16:22 refs

total 12
drwxr-xr-x 3 root root 4096 Dec 30 16:22 .
drwxr-xr-x 3 root root 4096 Dec 30 16:22 ..
drwxr-xr-x 2 root root 4096 Dec 30 16:22 heads
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who w
... [5509 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && mkdir -p product technical
cat > product/general.md <<'EOF'
# Shelfie

## Goals

As a parent I want to see what my children have borrowed, so that I find the books before they are due.

## Rules

### Only a child's parents see what the child has borrowed

What a child has borrowed is visible to the child's parents and to nobody else.

### One file holds all the library's data

Somebody can save all of it every evening by copying that one file to a stick.

### A lost copy of the data opens nothing

Whoever finds the stick with the copy can't use anything on it to get in or to extend a book.
EOF
cat > product/loans.md <<'EOF'
# Loans

## Rules

### A member can have at most five books at a time

### An overdue book costs 10 cents a day, at most 5 euros

The limit of 5 euros is for each book.

### Loans of a deleted member stay in the statistics without a name
EOF
cat > product/reminders.md <<'EOF'
# Reminders

## Goals

As a volunteer I want to stop phoning people about overdue books, so that my evenings are free of it.

As a member I want to extend a book without my password, so that a forgotten password doesn't make me give up.

## Rules

### A reminder goes out two days before a book is due

### The link in a reminder extends the book without logging in
EOF
cat > product/search.md <<'EOF'
# Search

## Rules

### The search answers within a second

This also holds with 20,000 books.
EOF
cat > technical/general.md <<'EOF'
# All of Shelfie

## Constraints

### Everything runs on the Raspberry Pi in the library

### Shelfie works without internet in the reading room

The reading room has none.

### No paid services

There is no money for them.

### All software has an open source licence

The town allows no other.
EOF
cat > technical/data.md <<'EOF'
# Data

## Decisions

### The data is kept in SQLite

Reason: it is one file, which somebody can copy to a stick.

### Due dates are kept as days without a time

Reason: with times, reminders for evening loans came a day early.
EOF
cat > technical/reminders.md <<'EOF'
# Reminders

## Decisions

### Reminders wait in a table, and a loop sends them every ten minutes

Reason: a queue server would have eaten the Raspberry Pi's memory.

### Extension links are signed instead of stored

Reason: the stick with the copy of the data gets lost sometimes and must not open anything.
EOF
find . -type f | sort; wc -c */*.md; git -C /work/shelfie status --short
````
<details><summary>result, 391 chars</summary>

````
./README.md
./product/general.md
./product/loans.md
./product/reminders.md
./product/search.md
./technical/data.md
./technical/general.md
./technical/reminders.md
 537 product/general.md
 238 product/loans.md
 366 product/reminders.md
  95 product/search.md
 228 technical/data.md
 296 technical/general.md
 309 technical/reminders.md
2069 total
?? docs/spec/product/
?? docs/spec/technical/
````
</details>

I wrote the spec in `docs/spec/`: four files under `product/` and three under `technical/`. It isn't committed, and there's no `open.md`. There is no code here, so nothing is checked against code or tests.

Beyond the literal wording of your notes, or worth a look:
- **A lost copy of the data opens nothing:** I widened your reason for signing links into a rule, covering both getting in and extending a book.
- **An overdue book costs 10 cents a day:** I read the 5 euro maximum as per book, not per member.
- **One file holds all the library's data:** I read your SQLite note as a promise that the evening copy is complete.
- **Only a child's parents see what the child has borrowed:** taken literally, this also shuts out volunteers and the child.
- **Same entry and the stick:** signed links stop a finder extending books, but not necessarily reading children's loans from the copy.

Decisions: SQLite, due dates without a time, the reminder table with its ten-minute loop, and signed extension links. I left out the old three-book limit, the `loans/due.py` path and the order of work.
