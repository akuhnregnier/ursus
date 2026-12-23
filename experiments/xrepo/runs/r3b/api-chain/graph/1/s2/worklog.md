# Work log

- (minor, guess) The request says nothing about an archived item can change, but deleting an account ends its shares. Kept account deletion working: it ends and records shares on archived items too (written into POL-ARCHIVED).
- (minor, guess) "Nothing can be changed" vs. MANAGE-06 (recipients remove themselves): leaving an archived item now gives 409.
- (minor, repo) Tests share one database for the whole run; a new list test passed alone and failed in the full run because of other tests' future-dated rows. Made it date its items after the newest existing one.
