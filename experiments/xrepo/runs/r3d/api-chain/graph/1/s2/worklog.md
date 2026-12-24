# Work log

- (minor) Existing test `test_list_items_default_superuser_sees_all` counted every row in `item`, so it failed once
  other tests left archived items in the shared database. Changed it to count unarchived items (behaviour changed on purpose).
- (minor) Guess: POL-NEWAPI caps "new parts of the API" at 100 per list, but exempts the address GET /items. Unclear whether
  `?archived=true` is new. Read it literally (same address, no cap) and noted it on ARCH-02.
- (minor) Running my ten break-the-code checks in one call exceeded the 120 s tool timeout; it finished in the background.
