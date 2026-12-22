# Work log
- minor: `ursus new domain` wrote DOM-INVITE to `nodes/domains/`, while the existing graph keeps domain nodes in `nodes/domain/`. Expected it to follow the existing folder. Moved the file and fixed the path in graph.json by hand (`check` passes).
- minor: constraints, extra verification entries and edits to existing text have no CLI command, so I edited node JSON with a script (`ursus new` with placeholders, then overwrite).
