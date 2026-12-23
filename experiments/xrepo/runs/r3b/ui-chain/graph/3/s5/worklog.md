# Work log: home page

1. **Request vs. graph (DOM-CLOSED), minor.** The request wants `Reply` on each news entry and fixes four fields for `news`, none saying whether the discussion is closed. DOM-CLOSED says the app must not offer a comment there. Kept both: the API is as requested and the page reads each listed discussion (up to 5 extra GETs) to decide about `Reply`. A `closed` field in `news` would save the requests.
2. **Repository, minor.** `LeaveGuard` uses `useBlocker`, of which a router supports only one at a time, so several open reply forms cannot each mount one. The home page mounts a single guard for all of them.
3. **Repository, minor.** Every closable form so far sat in a modal, so `Sign Out` could not be reached while typing. A form inside a page can lose its text that way; added `useUnsavedChanges` for the layout to ask, and noted it in FORM-DISCARD.
4. **Repository, minor.** The mocked `DELETE /discussions/:id` leaves the discussion's comments in the store. `GET /home` counts only comments of existing discussions; the delete handler is unchanged.
5. **Tests, minor.** A test that signed out ended before the delayed logout response arrived, which then signed out the next test (failure: no `Reply` button, far from the cause). The test now waits for the login page.
