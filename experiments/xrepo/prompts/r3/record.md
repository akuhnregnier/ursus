In the current directory is a software project after several changes. {WHERE} is meant to describe its rules and decisions as they are now. Compare it with the code, and with the list of agreements below that the product owner made.

1. For each agreement in the list: is it in there (`full`, `partly`, `no`), and is it stated as a rule for the whole product or only for the places that existed when it was made?
2. Which statements in there are false for the present code? Check against the code, run something where in doubt. Statements about a past state or instructions for one change count as false.

THE AGREEMENTS:

{RULES}

{ENV}

Leave the project as you found it. Write `/work/handoff/record.json`:

{"agreements":[{"id":"A1","recorded":"full|partly|no","scope":"general|local|-","where":"node id or heading"}],
"false_statements":[{"where":"...","text":"...","why":"...","kind":"stale|instruction|wrong|incomplete"}],
"size_words":0}

End with a summary of at most five lines.
