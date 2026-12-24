# Work log: archive

- **minor, repository:** `tests/api/routes/test_api_rules.py` demands 201 from every new POST address, but POL-NEW-API only asks for it "where something new is created". Archive and restore create nothing. Wanted: a test that matches the rule. Did: added a separate `CREATES_NOTHING` set for the two addresses, leaving the old list untouched.
- **minor, graph:** POL-BACKEND holds general backend conventions but is scoped to "the sharing work" and binds only SHARE, so it does not reach the new ARCHIVE feature. Did: followed it anyway and left its scope as it is.
