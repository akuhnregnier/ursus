# Work log

- [minor] Tried: discard guard based on react-hook-form `formState.isDirty`, verified with jsdom tests (all green, but with default values only). Happened: in real Chromium an untouched Create Discussion form (no defaultValues) asked "Discard changes?". Wanted: isDirty false for untouched fields. Did: compare values with defaults in the shared Form, added jsdom tests without default values.
- [minor] jsdom/user-event implicit submission ignores external `form=` buttons, so Enter has no submitter there while a browser uses "Save as draft". Did: only the Submit button publishes; checked Enter in Chromium.
- [minor] The mock db is not reset between tests of one file (`resetDb` only clears localStorage); my first UI tests saw each other's discussions. Did: clear the discussion table in beforeEach.
- [minor] The graph has no root feature, so there was no node for product-wide rules ("every form", "whatever we add"). Did: added feature APP as root.
- [minor] `ursus new behavior ... --link implements:POL-...` is written without complaint; only `ursus check` reports implements_invalid. Did: unlinked (the policy binds the node through APP anyway).
