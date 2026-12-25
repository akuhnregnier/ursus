# Work log

- (major, guess) Request: `assignee_id`/`due_on` are "set like the title". DOM-ACCESS: who is in charge and whatever is added to items later is up to owner. Tried to read both as true: same requests (POST/PUT), but owner/superuser only; edit sharees get 403 on a different value. If "like the title" meant "edit sharees may too", DOM-ACCESS has to be changed by the owner.
- (minor, conflict) POL-ARCHIVE lets account deletion remove only *shares* on archived items; the request needs the assignment removed too. Extended the exception to assignments.
- (minor, guess) Request does not say whether deactivating an account counts as the account "going". Treated it as not (as for shares, DATA-02); no new assignment to an inactive account.
- (minor, repository) The threaded race test did not fail when either lock was removed. Added two tests that hold the lock from a second session.
