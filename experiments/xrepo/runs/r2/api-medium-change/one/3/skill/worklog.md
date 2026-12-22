# Work log

- (minor) The skill's mutation check says "for each property the node states" but gives no tooling; this diff has 25 changed nodes, so I wrote my own mutate / run-verification / restore script. A helper that runs a node's verification by id would have helped.
- (minor) Verification entries come in several shapes (bare string, `command` with `cd backend &&`, `kind: command` with `cwd`), which the script had to handle.
- (minor) `ursus affected` for the changed rule nodes lists almost the whole graph (about 30 ids), and "every listed node must have been reviewed" gives no way to tell from the change whether unchanged ones were looked at; I read them all by hand.
- (minor) The before/after check needs a database downgrade first when the change has a migration; the skill and docs do not mention it.
