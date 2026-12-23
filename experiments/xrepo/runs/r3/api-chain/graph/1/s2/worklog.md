# Work log: Archive

- minor, graph: POL-NEWAPI said the existing item and share endpoints keep their status codes, but the request adds 409 to them. Guessed that the request wins and named the exception in the policy.
- minor, request/graph: "no list" could also cover the lists that belong to one item (shares, history). Guessed it means lists of items, so those stay readable on an archived item (POL-ARCHIVE).
- minor, request/graph: DATA-02 (account deletion removes shares) meets "nothing can be changed" on archived items. Guessed that account deletion still works and ends those shares.
- minor, repository: the full test suite once ran 116 s (28 s before the change) and passed the shell's 120 s default together with the other checks. New tests create several users each, and password hashing dominates.
- minor, ursus: `affected --since HEAD` lists nearly every node once a rule constrains APP, so it did not help narrow down what to reread.
