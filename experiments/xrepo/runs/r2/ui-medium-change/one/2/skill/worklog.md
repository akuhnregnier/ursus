# Work log: ursus-coherence on 5b3d7ac..HEAD

- [minor] Skill step 3, before/after check. Reverting the sources removes the new `pin` model, so the new tests for DISC-PIN-DELETE, DISC-PIN-CARRY and most of the pin API stop with `TypeError ... undefined`. That is the case the skill says shows nothing. Wanted: a way to judge these (e.g. keep new schema/types, revert behaviour only). Did: relied on the mutation checks for them.
- [minor] `ursus affected DISC` (and leaf nodes) prints nothing and exits 0. Wanted: an explicit "nothing affected" line, to tell it from a command that did not run properly. Did: read empty output as none.
