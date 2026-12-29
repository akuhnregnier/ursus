# Work log: checked is bought

- (guess, minor) The request does not say whether finishing still marks foods as on hand. Kept it, so items checked before this change still count. Side effect: a mark removed by hand between checking and finishing comes back at finishing.
- (guess, minor) "Checking" read as the change from unchecked to checked, or adding as checked. Saving an already checked item again marks nothing.
- (guess, minor) "Stays with whoever made it": kept the existing exception for members who may manage the household.
- (repository, major) The existing rule that removing a recipe skips items whose food is on hand now bites more often: an item that was checked and unchecked again, or a second unchecked item of a bought food, is no longer lowered. Not asked for, so left unchanged and reported to the owner.
- (repository, minor) With finishing open to all, no call enforces "a list as a whole belongs to whoever made it", so that entry now has "Tests: none".
