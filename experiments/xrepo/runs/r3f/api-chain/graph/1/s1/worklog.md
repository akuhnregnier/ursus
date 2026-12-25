# Work log

- (major, guessed) Request "never show anybody's email address to somebody else" vs. the superuser user-admin endpoints and `test_get_existing_user_as_superuser`, plus POL-BACKEND "existing tests keep passing unchanged". Followed the request: emails of others are null there; changed that one test and narrowed POL-BACKEND's sentence. Consequence: the frontend admin table/edit form shows no email for others.
- (minor) `ursus new policy` / `new data_model` require `--verification`; skill ursus-author only mentions severity for policy, so the first batch failed part-way while the rest went through. Re-ran with verifications.
- (minor, guessed) Existing concurrency test calls `crud.set_item_share` without an actor, and POL-BACKEND wants existing tests unchanged. Made `actor_id` optional, defaulting to the item's owner, so a share is always recorded.
- (minor, guessed) Request is silent on whether account deactivation or superuser grants are history events. Not recorded (stated in POL-HISTORY); deleting an account that ends shares records `unshared`.
