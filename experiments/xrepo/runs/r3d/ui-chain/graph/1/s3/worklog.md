# Work log

- (guess, major) Request: "whatever anybody does in a discussion shows up", but the listed types have no pinning. Took completeness as binding and added `discussion_pinned` / `discussion_unpinned`.
- (graph, minor) POL-CLOSED lists what is still possible on a closed discussion; muting was not among it. Added muting/unmuting there.
- (guess, minor) "Anywhere else where the app points out what is new": today only the activity page does. Wrote POL-MUTE so that it binds later places.
- (ursus, minor) `ursus context ID... --checks --rule-titles` is refused (exit 2). Wanted the checks with short rules; ran `--checks` alone.
- (ursus, minor) `ursus edit ID --assert P` cannot add an assert to the node's existing verification ("asserts need exactly one verification"), and `--help`/skill did not tell me whether repeating the command would duplicate it. Edited the JSON file and ran `ursus fmt`.
- (repo, minor) `yarn playwright test` wants a browser build that is not installed. Ran it with a temporary config pointing at /opt/pw-browsers/chromium (removed afterwards).
