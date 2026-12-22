# Work log

- (minor) `ursus new domain` put the node in `nodes/domains/`, while the existing domain node is in `nodes/domain/`. Wanted it to follow the existing layout. Moved the file and fixed the path in graph.json by hand.
- (minor) `ursus new behavior` takes `--verification` strings with `--assert` only for a single command, and no constraints. Created nodes with a placeholder verification `true` and wrote the real fields into the JSON with a script.
- (minor) POL-BACKEND said "Existing tests keep passing unchanged", which the request contradicts (sharing no longer grants access at once). Reworded the policy and adapted the affected tests in test_item_shares.py.
- (minor, guessed) The frontend has no screen for invitations and POL-BACKEND limits sharing work to the backend. Kept to the backend; the email therefore asks people to sign in and answer although the UI cannot do that yet. Also did not regenerate the frontend client.
- (minor) The ursus-implement skill and docs write `ursus sync --code PATH...`; with two paths the second is read as a git range and it fails with a raw git usage dump. It needs `--code` repeated. Did that; passed.
