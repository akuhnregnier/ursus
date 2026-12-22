# Work log

- **minor: graph vs. request.** DOM-ACCESS fixes the error order for "every endpoint that takes an item id" (unknown item -> `Item not found`), but the request wants 404 when there is no open invitation. I added an explicit exception to DOM-ACCESS: accept/decline always answer `Invitation not found`.
- **minor: graph.** POL-BACKEND said "Existing tests keep passing unchanged", which was written for the earlier sharing work and cannot hold when behaviour changes. Reworded to allow changes where a node changes the asserted behaviour.
- **minor: alembic.** Autogenerate emitted an unnamed foreign key, so the generated downgrade would have failed (no naming convention in the project). It would also have turned pending invitations into shares. I wrote the migration by hand.
- **minor: ursus.** `ursus new domain` created `nodes/domains/`, although this graph keeps domain nodes in `nodes/domain/`. I expected it to follow the existing directory. Moved the file and fixed the path in graph.json by hand.
- **minor: my own mutation check.** Breaking the "only overwrite a lapsed row" condition makes `set_item_share`'s retry loop spin, so the test run hung instead of failing and hit my script's timeout. I killed it and ran the other mutations.
- **minor: repo.** The react-email `lint` script writes with `--unsafe` and no pre-commit hook covers `packages/`, so I ran `biome check` on the changed template by hand.
