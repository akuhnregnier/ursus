# Work log

- **major, spec conflict:** the request allows one exception to "nobody sees another person's address", but existing tests (`test_users.py`: create and read-by-id as superuser) assert that superusers get addresses, POL-BACKEND said "existing tests keep passing unchanged", and the frontend admin screens show and require `email`. Decided for the request's wording: `email` is null for others, two assertions changed, POL-BACKEND reworded. The frontend was not touched (backend only).
- **major, guess:** the display-name rule applied to `full_name` in user responses would let the admin edit form save "Former member" as somebody's name. Added `display_name` and left `full_name` as stored.
- **minor, guess:** "everything we add from now on" has no natural place in a graph whose rules attach to features. Added an umbrella feature APP and a policy that names the existing endpoint groups as exempt.
- **minor, tests:** the `db` fixture is one session for the whole run, so one bad insert in a new test of mine made later tests and the teardown fail with PendingRollbackError. Fixed the test and re-ran.
