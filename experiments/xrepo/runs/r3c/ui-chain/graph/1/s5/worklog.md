# Work log

- **Guess: "who wrote last".** The request can mean the last comment of anyone (possibly the reader's own) or the last by somebody else. Took the latter, matching how news is selected; recorded in API-HOME. Matters: minor.
- **Gap in the request: closed discussions.** "Each has a button Reply" meets DOM-CLOSED (no new comments), and the listed API fields do not say whether a discussion is closed. Wanted: a stated answer. Added a `closed` field and show no Reply there; recorded in API-HOME and HOME-REPLY. Matters: major (changes the API shape the owner listed).
- **Guess: what the numbers count.** Own drafts and closed unanswered discussions: counted (as the discussion list does, and as "without an answer" reads). Recorded in API-HOME. Matters: minor.
- **Repository: shared form rule covers drawers only.** POL-FORM-DISCARD is carried by `FormDrawer`; a form opening in the page had nothing to reuse. Wrote `InlineForm`, and reworded the policy's constraint to name it. The router takes one blocker at a time, so only one reply form is open at once. Matters: minor.
- **Tests: a mutation of mine was a syntax error** and was first reported as "caught". Redone with a valid one. Matters: minor.
