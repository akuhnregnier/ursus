# Work log: Archive

- (minor, guessed) "Nothing about it can be changed" meets the existing rule that anyone may remove their own share. Followed the request: 409 on archived items too.
- (minor, guessed) Account deletion removes shares, also on archived items. Refusing would block deleting an account, so it stays allowed and is recorded.
- (minor) `tests/api/routes/test_api_rules.py` requires 201 for every new POST and says its exemption sets never grow, while POL-API asks for 201 only where something is created. Added a separate set for POSTs that create nothing.
- (minor) My mutation check (9 mutants, full archive test file each) exceeded the 120 s foreground limit and was moved to the background.
