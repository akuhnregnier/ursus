# Work log

- (minor) Ran the unit and recipe tests. 20 `test_nlp_parser` tests fail with `LookupError` and 2 OIDC tests have errors. I wanted a clean run. I ran the same set without my changes (`git stash -u`): the counts are the same. I left them.
- (minor) Ran pytest and piped it to `grep`. The captured logs hid the summary line. I ran the tests again with fewer report options.
- (minor) Guess: the request does not say whether a change to an already checked item counts as a check. I decided that it does not.
- (minor) Guess: the request does not say whether finishing still marks foods on hand. I kept that behaviour.
