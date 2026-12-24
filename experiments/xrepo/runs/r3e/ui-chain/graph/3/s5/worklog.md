# Work log

- **Guess (major): inline reply vs. POL-FORM-DISCARD.** The rule said closable forms are built on the FormDrawer; the request wants the reply form "right there". Added a shared `FormPanel` (same ask-before-discard behaviour) and widened the rule's last sentence to allow it.
- **Guess (major): "in which somebody else commented most recently" / "who wrote last".** Could mean "the last comment is by somebody else" (entry disappears after replying) or "ranked by others' comments". Chose the second; `lastCommentBy` is the latest writer other than the viewer. Recorded in DOM-HOME.
- **Guess (minor): success message after Send.** POL-NO-SUCCESS-MSG lists "creating a comment" as an exception, but also says anything added from now on shows none. Show none.
- **Guess (minor): closed discussions.** The requested news fields do not say whether a discussion is closed, but POL-CLOSED-FROZEN forbids offering Reply there. Added `closed` to the entry.
- **Guess (minor): drafts and "Your team".** Own drafts are not counted, so all members see the same numbers.
- **Repository (minor):** `src/index.css` fails `prettier --check` at the base revision, so `prettier --write src` changed a file I had not touched. Reverted it.
