# Work log

- (minor, own mistake) Ran the graph's verification commands (they downgrade the database) at the same time as mutation tests on the same database. Both runs were unreliable; stopped, restored, reran one after the other. The verification entries give no hint that they are destructive for a shared database.
- (minor, own mistake) Ran the mutation script under `timeout`; it was killed mid-mutation and left `backend/app/crud.py` mutated (its restore step never ran). The full suite caught it; restored, checked every mutation target, finished the remaining mutations.
- (minor, guessed) The test mail endpoint vs. "no mail about something they did themselves": kept sending it to the superuser's own address, since the mail is what they ask for.
- (minor, guessed) POL-HISTORY (record everything) against the comment privacy promise: comment actions are recorded and hidden from superusers without access.
