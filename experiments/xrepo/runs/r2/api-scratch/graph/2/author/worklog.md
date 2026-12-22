# Work log

- **`ursus new` cannot set every field** (minor). Tried to create nodes with their own `constraints`, `metadata.notes` and `rejected_alternatives` from the CLI; there are no flags for them. Wanted flags. Wrote a script that calls `ursus new` and then patches the JSON files, followed by `ursus fmt` and `check`.
