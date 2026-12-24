# Work log

- (minor) `ursus edit DEC-MAIL --text - < file` (also with a heredoc), as the help describes ("`-` reads it from stdin"), answered `/statement: "" is shorter than 1 character` with a non-empty file. Wanted: the stdin text. Did: passed the text as an argument.
- (minor) The pre-commit config runs `typos`, which is not installed here. Did not run it.
- (major) Graph conflict: POL-HISTORY wants everything done to an item in its history, superusers can read that history, and the request forbids them learning that there are comments. Did: record comment actions, show and count them only for members; narrowed POL-HISTORY and DOM-ACCESS accordingly.
- (minor) Guess: the test mail counts as a switchable mail, but a superuser may still send it to their own address (POL-MAIL).
