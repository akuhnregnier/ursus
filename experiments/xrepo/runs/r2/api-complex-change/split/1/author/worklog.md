# Work log

- (minor) Superseding DEC-MPCOPY-SLOTS: `supersedes` prunes only layer-propagated rules, so the old decision would still have reached MPCOPY-03..05 through its direct `constrains` links and contradicted its successor in the brief. The author skill says only to add `supersedes`. Wanted: direct constraints pruned too, or a `check` warning. Did: unlinked its `constrains` and removed it from the feature's `contains`.
- (minor) `ursus new` takes one `--verification` and cannot set `constraints`, `rejected_alternatives` or links. Did: created each new node with a placeholder, then rewrote its JSON from a script.
