# Work log: Archive

- (minor) `test_new_posts_answer_201` and the POL-API assert say every new POST answers 201, but the policy text only asks that of POSTs that create something. Archive/restore create nothing: added a named, explained exception set in the test (its comment asks for that) and reworded the assert.
- (minor) The existing test `test_list_items_default_superuser_sees_all` and ITEM-05's assert compared the count with all rows in `item`. The request changes that; updated both to count items that are not archived.
- (minor, guessed) "Nothing can be changed" versus account deletion, which ends the account's shares, also on archived items. Kept that (the account is gone) and wrote it into POL-ARCHIVED.
