# Work log

- [minor] Graph had no product root. The new rules (lost text, messages, draft privacy) reach forms and pages outside the only feature, DISC. Wanted a place for product-wide rules; added feature APP containing DISC and made it the root (`ursus root`).
- [minor] `ursus affected --since HEAD` listed almost every existing node under each new product-wide rule. Wanted a short list of what needs a look; checked them as a group.
- [minor] react-hook-form `isDirty` stays true when a field without a default value is typed in and emptied again. Found by a new test; `Form` now also compares the values, treating missing and '' as equal.
- [minor] user-event's Enter submit ignores buttons tied to a form by the `form` attribute and sends no submitter; a real browser picks the first one. My first version would have published in that case. Now only an explicit Submit click publishes.
- [minor] Test setup keeps the mock database and the login cookie between tests of one file (`resetDb` only clears localStorage). New tests failed on leftovers; they now count only their own rows and clear the cookie.
- [minor] Guessed throughout where the request was silent; see "Open decisions" in the commit message.
