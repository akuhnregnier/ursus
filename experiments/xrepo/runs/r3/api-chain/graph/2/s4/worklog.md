# Work log

Written towards the end of the task, from what happened along the way.

- **minor, ursus CLI:** `ursus new` has no option for constraints or `depends_on`. Wanted to create a complete node in one call; wrote a small script that edits the JSON afterwards.
- **minor, ursus affected:** with a new policy on `APP`, the output lists nearly every node of the graph, so it is hard to see what really needs reading. Read the HIST nodes (built on the changed `DM-HISTORY`) and relied on the rules' verifications for the rest.
- **minor, ursus lint:** reports a redundant edge `HIST-03 depends_on MANAGE-01` that predates this change. Left it.
- **major, graph/repository:** `POL-ARCHIVE` says share changes lock the item FOR SHARE and do not block each other, but unassigning on unshare writes the item row. A plain lock upgrade could deadlock. Added `lock_item_for_share_change`, which takes the stronger lock only when the assignee may lose edit, and updated the constraint.
- **minor, guess:** the request does not say who may set assignee and due day. `DOM-ACCESS` answers it ("who is in charge of it", "whatever is added to items later" are the owner's), so edit recipients get 403.
- **minor, guess:** "their account goes" read as deletion, not deactivation (matches `DATA-02`).
