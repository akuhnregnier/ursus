# Work log, U1

- TRIP-01: no wording given for the create form's refusals. Wanted the messages; source: own assumption. Wrote them into TRIP-01. Minor.
- ENTRY-01 / POL-UI: silent on a half-filled time field, whose value reads as "" and would be dropped silently. Source: own assumption (refuse with `Please enter a complete time`), written into ENTRY-01. Minor.
- DEC-FORMS: "Save and Cancel return focus to the button that opened it" cannot hold when the edited entry was removed meanwhile, and where the form sits then is not said. Source: own assumption (form stays at the old place; focus goes to Add entry), written into DEC-FORMS. Minor.
- DEC-FORMS: silent on pressing the button of the form that is already open. Source: own assumption (keep what was typed), written into DEC-FORMS. Minor.
- DEC-STORE: silent on unreadable text first met during a write, on a failing copy to tripboard.unreadable, on storage that cannot be read, and on when the alerts disappear. Source: own assumption, written into DEC-STORE. Minor.
- ursus-implement step 4: "see the new tests fail on the base revision" says nothing for the first unit (there is no code at the base). Relied on the mutation checks only. Minor.
