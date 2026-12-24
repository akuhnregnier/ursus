# Work log

- **Request vs. DOM-ACCESS (guess, major).** The graph gives superusers `owner` access to every item and lets only the owner side do anything "whatever else is added to items"; view "may only read". Comments need the opposite on both counts. Wanted: a rule that already says who decides. Did: added the exception for comments to DOM-ACCESS and a separate `get_member_access` (DEC-COMMENT-ACCESS).
- **Request vs. DOM-HISTORY (guess, major).** Every operation on an item must be in its history, and superusers read every history, so recording comments would tell them there are some. Did: recorded them, but show and count them only for people who take part in the comments.
- **`ursus context --checks` output (minor).** Commands come in two forms, plain shell lines and `{"command":..,"cwd":..}` JSON. Wanted one runnable form. Did: wrote a small script that handles both.
- **Command time limit (minor).** A mutation run of about 40 full test runs hit the 10 minute limit and was killed with one source line still mutated; `-x` runs take longer than I assumed. The tests showed it; I restored the line and ran the remaining mutations.
