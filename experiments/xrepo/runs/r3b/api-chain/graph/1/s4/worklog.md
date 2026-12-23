# Work log

- (minor) Verification commands in ARCH-01, ARCH-03, POL-CONTENT and POL-ARCHIVED are several `cd backend && pytest ...` glued into one string, so pytest fails with "file or directory not found: cd". `ursus check --strict` does not notice. Wanted: runnable commands. Fixed the two nodes I edited (POL-CONTENT, POL-ARCHIVED); ARCH-01 and ARCH-03 are left as they were (their tests pass in the full run).
- (minor) The full `pytest` run takes a bit over 2 minutes, above my tool's default timeout; it went to the background and I first took it for a hang. Re-ran with longer limits.
- (minor) `alembic revision --autogenerate` rendered an unnamed foreign key whose downgrade would fail; named it `item_assignee_id_fkey` by hand.
- (guess) POL-ARCHIVED named only shares and owned items as what account deletion changes on archived items; the request also needs the assignment cleared. Added "and assignments".
