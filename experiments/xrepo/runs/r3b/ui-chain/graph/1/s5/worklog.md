# Work log

- **Request vs. rule (POL-CLOSED-FROZEN), minor.** "Each has a button Reply" and the listed `news` fields (no `closed`) do not fit a closed discussion, which must not offer a comment. Wanted: the request or graph to say which gives way. Did: no Reply for closed ones; kept the API fields as listed and the app asks GET /discussions/:id per entry.
- **Graph (FORM-DRAWER-DISCARD), minor.** Its constraint said every closable form lives in `FormDrawer`; an inline reply form makes that false, and no inline guard existed. Did: added `useInlineForms` and reworded the constraint.
- **Guessed, minor.** The request is silent on drafts and muted discussions; graph policies decide muted news and others' drafts. Whether own drafts count, and whether "who wrote last" can be oneself, I chose (see commit).
- **Repository (tests), minor.** The mock DB is not reset between tests of one file (`resetDb` only clears localStorage), so my first counts were off (103 instead of 2). Did: scoped assertions to the test's own discussion.
