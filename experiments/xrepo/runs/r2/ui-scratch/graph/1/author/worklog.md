# Work log

- (minor) `ursus new` takes one `--assert` list per call and no `constraints`, `links` other than `--parent`, or `metadata`. With about 45 nodes I wrote the node JSON and `graph.json` from a generator script (kept outside the repo), then ran `ursus fmt`, `check --strict`, `lint` and `context`. Wanted: a bulk or full-JSON input for `new`.
