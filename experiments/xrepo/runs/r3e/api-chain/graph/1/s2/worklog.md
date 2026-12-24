# Work log

- (minor, guess) "Nothing about an archived item can be changed" meets DOM-ACCESS/MANAGE-06 "recipients can always remove themselves". No way to keep both; followed the request (409) and changed the older rule.
- (minor, guess) POL-NEW-API exempts the address GET /items/, but `archived=true` is a new list on it. Capped `limit` at 100 for the archive only, so both readings' old behaviour holds.
- (minor, guess) Account deletion removes shares, also on archived items. Kept it working and recorded it, rather than blocking deletion.
- (minor, repo) An existing test (superuser sees all) counts every row in the shared test database, so it failed once other tests left archived items behind. Updated it to count unarchived items.
