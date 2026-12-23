# Work log

- **Request vs graph: closed discussions** (major). The request fixes the fields of `news` and asks for `Reply` on each entry; DOM-DISC-CLOSE says the app does not offer what the API refuses. Wanted: the request to say what happens for closed ones. Did: added `closed` to each entry, no `Reply` there.
- **Request vs graph: inline form** (major). FORM-DISCARD only knew form drawers; a form with `Cancel` in the page would have lost typed text. Did: added `InlineForm` and widened FORM-DISCARD and the FORMS feature.
- **Request silent** (minor). "Who wrote last" could mean anybody (also the reader) or the last other person; drafts in the numbers were open too. Guessed: the last other person; drafts counted for nobody.
- **POL-MUTE-QUIET wording** (minor). It said "today that is the activity", a sentence that goes stale. It does cover news, which the request does not mention. Reworded.
- **`ursus affected`** (minor). Adding one feature under seven rules listed almost every node in the graph as "bound by a changed rule", although no other binding changed (six rules only gained a link to HOME). Wanted: only what the new link reaches. Did: read the "built on a change" list and the two rule texts I edited.
- **Test database** (minor). `resetDb` in the test setup clears localStorage only, so rows of the in-memory db survive between tests of a file; my first assertions assumed an empty db. Did: asserted per discussion.
- **`yarn lint`** (minor). Run after the test suite it passed the 120 s tool limit and went to the background.
