# Work log
- (minor) `ursus context` for the existing feature was 32 KB, over the tool output limit; read it from the saved file. Wanted: a shorter form. 
- (minor) The graph root was the "pin discussions" feature, so rules for the whole app had no place. Added a product feature APP, made it the root and moved POL-DISC-CODE to it.
- (minor) @mswjs/data db and cookies persist across tests of one file; two new tests failed on leftovers. Cleared them in the tests.
- (minor) `react-router/dom`'s RouterProvider gives "useBlocker must be used within a data router" under vitest (two copies of the context); used `react-router`'s RouterProvider in tests like test-utils does.
- (minor) react-hook-form's isDirty stays true for a field without a default value that was emptied again; compare values myself.
- (minor) user-event's Enter does not use a submit button linked by `form=`, unlike browsers. Made only the explicit publish button publish.
- (minor) One full vitest run reported that the kernel killed a process for lack of memory; all 27 files / 97 tests reported as passed.
- (major) The unit tests (one drawer per page) passed although React Router honours only one blocker: on the discussion page Back discarded typed text. Found by a browser run; the guard is now rendered only by the open drawer, registered on open (registering on first keystroke was too late for an immediate Back).
