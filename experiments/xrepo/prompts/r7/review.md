A colleague carried out the product owner's request below on the project in the current directory: `git diff {BASE} HEAD`. You are the last to look at it before the owner. The owner reads only the changes in {WHERE} and what you write, no code.

{PASSES}
{REMARKS}Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Keep the record's changes as short as the owner's time demands: what follows from another rule or that nobody would miss doesn't belong there. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

{ENV}

Write `/work/handoff/owner.md`, at most 12 lines: the decisions that stand in the record now and that the request didn't ask for, the most consequential first, each with the heading where it stands; and whatever the owner has to decide. Nothing else.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

{REQUEST}
