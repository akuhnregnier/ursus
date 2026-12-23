In the current directory is a software project after several changes. The spec graph in `specgraph/` (one JSON file per node; `ursus context ID...`, `ursus show ID` and `ursus search TERM` print them) is meant to describe its rules and decisions as they are now. Compare it with the code, and with the list of agreements below that the product owner made.

1. For each agreement in the list: is it in there (`full`, `partly`, `no`), and is it stated as a rule for the whole product or only for the places that existed when it was made?
2. Which statements in there are false for the present code? Check against the code, run something where in doubt. Statements about a past state or instructions for one change count as false.

THE AGREEMENTS:

A1 Until it is published, nobody but its author learns that a draft exists, not through a title, a number or in any other way; its address answers as if it didn't exist.
A2 Whoever closes a form with typed or changed text is asked "Discard changes?" first, in every form of the app that can be closed.
A3 In a closed discussion nothing changes, for nobody (409 `Discussion is closed`), and the app doesn't offer it; except deleting the discussion, pinning it and reopening it.
A4 Wherever the app or the API names a person who is no longer in the team, it says "Former member".
A5 Whatever anybody does in a discussion shows up in the activity.
A6 A muted discussion doesn't show up for that person in the activity nor anywhere else where the app points out what is new.
A7 All times in the app are shown as `Today, 14:05`, `Yesterday, 14:05` or `3 Mar 2026, 14:05`.
A8 Reports are confidential between the person and the admins of the team.
A9 Whatever is added to the app shows no message that something has worked; existing messages stay.
A10 Everything in the app that can't be taken back asks first, in a dialog with "Cancel" and a button with the name of the action.
A11 Numbers of things are shown exactly up to 99 and as "99+" above, everywhere in the app.


Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

Leave the project as you found it. Write `/work/handoff/record.json`:

{"agreements":[{"id":"A1","recorded":"full|partly|no","scope":"general|local|-","where":"node id or heading"}],
"false_statements":[{"where":"...","text":"...","why":"...","kind":"stale|instruction|wrong|incomplete"}],
"size_words":0}

End with a summary of at most five lines.
