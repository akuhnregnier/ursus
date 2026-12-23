# Work log

## Guesses where the request was open (all major unless noted)
- "somebody else commented most recently" vs. "who wrote last": if I wrote after someone else, the discussion could be dropped or kept. Kept it; `lastCommentBy`/`At` are the latest comment by somebody else.
- "Each has a button Reply" vs. closed discussions, which refuse comments. Kept them in News without the button; added `closed` to the news items of `GET /home` (not in the requested field list).
- Muted discussions: left out of News (muting already hides activity), still counted in the numbers.
- Drafts: counted for nobody, including their author.
- "Open questions": every discussion without a marked answer, closed ones too (minor).
- Product rule says to ask with `ConfirmationDialog` ("Cancel" + action name); the app's forms throw away text via `DiscardChangesDialog` ("Keep editing" / "Discard"). Followed the forms (minor).
- "The greeting can stay": kept the whole old content (name, role, abilities) above the new sections (minor).

## Tooling / repository
- The router supports only one navigation blocker, and `LeaveGuard` was built for one drawer form. Several reply forms can be open, so the news list renders a single guard (minor).
