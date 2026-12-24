# Work log
- minor: `ursus new policy` / `ursus new data_model` with `--description` failed: they take `--statement` and need `--verification`. The author skill only shows a behavior. Reran with the right flags; the `set -e` script had stopped half-way, so I checked which nodes existed.
- minor: base-revert check of the new tests showed only fixture errors (the autouse fixture patches `app.api.routes.items.send_email`, which the base lacks), so it proved nothing. Relied on mutation checks.
- minor: my mutation script (full test file per mutant) exceeded the tool's time limit; its own `timeout` killed it mid-mutant and left `app/api/routes/tasks.py` mutated. Noticed, restored, reran the rest.
- minor (guess): the request says assignee and due day are "set like the title", POL-OWNER says who is in charge is the owner's. Read as: same endpoints, owner/superuser only.
