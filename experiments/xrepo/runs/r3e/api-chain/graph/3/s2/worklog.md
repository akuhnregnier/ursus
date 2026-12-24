# Work log: archive feature

- (minor) POL-NEW-API says "where something new is created, the answer is 201", but `tests/api/test_api_conventions.py` requires 201 of every newer POST. Archive and restore create nothing and answer 200. Added an explicit `CREATES_NOTHING` list to the test.
- (minor) `test_list_items_default_superuser_sees_all` counts every row of `item` and failed only in the full run, once other tests had left archived items behind. The request changes that behaviour, so the test now counts unarchived items (ITEM-05's assert updated too).
- (minor) Guess: the request does not say whether a recipient may still remove their own share of an archived item (DOM-ACCESS allows it always), or what account deletion does with shares of archived items. Chose 409 for the first; deletion still works for the second (POL-ARCHIVED).
