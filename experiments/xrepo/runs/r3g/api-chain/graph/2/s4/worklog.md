# Work log

- major (guess): "assignee_id and due_on are set like the title" meets POL-ITEM-OWNER ("who is in charge of it ... is up to the owner and superusers"), and edit holders may set the title. Followed the policy: edit holders get 403 on a changed assignee or due date.
- minor (guess): "their account goes" does not say whether deactivation counts. Took it to mean deletion.
- minor (graph): `ursus affected --since HEAD` answers a new or slightly edited root-wide policy with "binds 47 nodes". I wanted the nodes whose code could actually conflict; I relied on the full test suite and the context output.
- minor (tooling): `pytest` takes about 2 minutes, just over the shell's default 120 s limit, so the first run moved to the background and looked like a hang on a lock.
