# 2 / skill


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph; git status --short; git log --oneline 59c7bbb..HEAD; git diff --stat 59c7bbb HEAD; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 6681 chars</summary>

````
Exit code 1
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, 
... [4181 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git diff 59c7bbb HEAD -- specgraph
````
<details><summary>result, 1885 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e15fcff2-6ae4-428a-a11e-313917b18a16/tool-results/bh2xi465a.txt

Preview (start and end):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 9079aff..4b23724 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -140,6 +140,51 @@
       "id": "MAIL-02",
       "path": "nodes/behaviors/MAIL-02.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DOM-INVITE",
+      "path": "nodes/domain/DOM-INVITE.json",
+      "expectedType": "domain"
+    },
+    {
+      "id": "SHARE-INVITE",
+      "path": "nodes/features/SHARE-INVITE.json",
[… 40.8KB omitted …]
+  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; one is changed only where a node changes the behavior it asserts. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
   "verification": [
     {
       "kind": "command",
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; git diff 59c7bbb HEAD -- backend/app packages; git log -1 --format=%B
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (38.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e15fcff2-6ae4-428a-a11e-313917b18a16/tool-results/b6xiw80hv.txt

Preview (start and end):
diff --git a/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..77a048c
--- /dev/null
+++ b/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,35 @@
+"""Add invitation columns to itemshare
+
+Revision ID: a7f3c1d9e2b4
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 00:00:00.000000
+
+"""
[… 36.7KB omitted …]
+      <Text style={bodyTextStyle}>You get access only if you accept. Sign in to answer the invitation:</Text>
       <LinkButton href={link}>Go to Dashboard</LinkButton>
       <Text style={supportingTextStyle}>
         Or copy and paste this link into your browser:
Make sharing an invitation that takes effect on acceptance

Sharing creates a pending share that gives no access until the invited
person accepts it under /invitations. Invitations lapse after 14 days.
Existing shares stay accepted.

The frontend and its generated client are not changed (POL-BACKEND), so
there is no UI yet for answering an invitation.

Open decisions:
- Changing the permission of a pending invitation keeps its deadline and sender and sends no mail; alternative: a new invitation (MANAGE-02, MAIL-01)
- invited_by is the account that sent it (may be a superuser); the owner stands in if that account is deleted (INVITE-01)
- Accept and decline answer 404 "Invitation not found" for every case, including unknown items (INVITE-04)
- Declined invitations are deleted; lapsed rows stay until overwritten (INVITE-03, INVITE-06)
- Downgrading the migration deletes unaccepted invitations; alternative: they would become accessible (DATA-03)
- Superusers keep owner access to everything, whatever invitations they hold (DOM-INVITE)
- GET /invitations/ pages with skip/limit, newest first (INVITE-01)
</persisted-output>
````
</details>

**4. Bash** 
````
cat /opt/ursus/docs/cli.md /opt/ursus/docs/minimalism.md /opt/ursus/docs/edge-types.md; ursus check --strict; ursus sync 59c7bbb..HEAD 2>&1 | head -40
````
<details><summary>result, 24860 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [22360 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/e15fcff2-6ae4-428a-a11e-313917b18a16/tool-results/bh2xi465a.txt"
}
````
<details><summary>result, 46111 chars</summary>

````
1	diff --git a/specgraph/graph.json b/specgraph/graph.json
2	index 9079aff..4b23724 100644
3	--- a/specgraph/graph.json
4	+++ b/specgraph/graph.json
5	@@ -140,6 +140,51 @@
6	       "id": "MAIL-02",
7	       "path": "nodes/behaviors/MAIL-02.json",
8	       "expectedType": "behavior"
9	+    },
10	+    {
11	+      "id": "DOM-INVITE",
12	+      "path": "nodes/domain/DOM-INVITE.json",
13	+      "expectedType": "domain"
14	+    },
15	+    {
16	+      "id": "SHARE-INVITE",
17	+      "path": "nodes/features/SHARE-INVITE.json",
18	+      "expectedType": "feature"
19	+    },
20	+    {
21	+      "id": "INVITE-01",
22	+      "path": "nodes/behaviors/INVITE-01.json",
23	+      "expectedType": "behavior"
24	+    },
25	+    {
26	+      "id": "INVITE-02",
27	+      "path": "nodes/behaviors/INVITE-02.json",
28	+      "expectedType": "behavior"
29	+    },
30	+    {
31	+      "id": "INVITE-03",
32	+      "path": "nodes/behaviors/INVITE-03.json",
33	+      "expectedType": "behavior"
34	+    },
35	+    {
36	+      "id": "INVITE-04",
37	+      "path": "nodes/behaviors/INVITE-04.json",
38	+      "expectedType": "behavior"
39	+    },
40	+    {
41	+      "id": "INVITE-05",
42	+      "path": "nodes/behaviors/INVITE-05.json",
43	+      "expectedType": "behavior"
44	+    },
45	+    {
46	+      "id": "INVITE-06",
47	+      "path": "nodes/behaviors/INVITE-06.json",
48	+      "expectedType": "behavior"
49	+    },
50	+    {
51	+      "id": "DATA-03",
52	+      "path": "nodes/behaviors/DATA-03.json",
53	+      "expectedType": "behavior"
54	     }
55	   ]
56	 }
57	diff --git a/specgraph/nodes/behaviors/DATA-01.json b/specgraph/nodes/behaviors/DATA-01.json
58	index 144bf9c..aa8c353 100644
59	--- a/specgraph/nodes/behaviors/DATA-01.json
60	+++ b/specgraph/nodes/behaviors/DATA-01.json
61	@@ -4,8 +4,8 @@
62	   "title": "Migration adds the share table and is reversible",
63	   "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
64	   "constraints": [
65	-    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
66	-    "The migration only creates and drops itemshare; existing tables and rows are not altered."
67	+    "The table is created by the Alembic revision with down_revision 'fe56fa70289e'.",
68	+    "That revision only creates and drops itemshare; existing tables and rows are not altered."
69	   ],
70	   "verifica
... [43611 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/e15fcff2-6ae4-428a-a11e-313917b18a16/tool-results/b6xiw80hv.txt"
}
````
<details><summary>result, 39447 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
2	new file mode 100644
3	index 0000000..77a048c
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
6	@@ -0,0 +1,35 @@
7	+"""Add invitation columns to itemshare
8	+
9	+Revision ID: a7f3c1d9e2b4
10	+Revises: c7da77eb8a43
11	+Create Date: 2026-12-22 00:00:00.000000
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = 'a7f3c1d9e2b4'
20	+down_revision = 'c7da77eb8a43'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    # Both nullable without default: existing shares have no expiry, so they
27	+    # are accepted
28	+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
29	+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
30	+    op.create_foreign_key(
31	+        'itemshare_invited_by_id_fkey', 'itemshare', 'user',
32	+        ['invited_by_id'], ['id'], ondelete='SET NULL'
33	+    )
34	+
35	+
36	+def downgrade():
37	+    # The older code grants access for every row: drop what was never accepted
38	+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
39	+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
40	+    op.drop_column('itemshare', 'invited_by_id')
41	+    op.drop_column('itemshare', 'expires_at')
42	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
43	index 79b468f..6cdd0af 100644
44	--- a/backend/app/api/main.py
45	+++ b/backend/app/api/main.py
46	@@ -1,6 +1,6 @@
47	 from fastapi import APIRouter
48	 
49	-from app.api.routes import item_shares, items, login, private, users, utils
50	+from app.api.routes import invitations, item_shares, items, login, private, users, utils
51	 from app.core.config import settings
52	 
53	 api_router = APIRouter()
54	@@ -9,6 +9,7 @@ api_router.include_router(users.router)
55	 api_router.include_router(utils.router)
56	 api_router.include_router(items.router)
57	 api_router.include_router(item_shares.router)
58	+api_router.include_router(invitations.router)
59	 
60	 
61	 if settings.FASTAPI_ENV == "development":
62	diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
63	new file mode 100644
64	in
... [36947 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus sync 59c7bbb..HEAD --code backend --code packages; ids=$(git diff --name-only 59c7bbb HEAD -- specgraph/nodes | xargs -n1 basename | sed 's/.json//'); ursus context $ids > /tmp/ctx.txt; wc -c /tmp/ctx.txt; for i in $ids; do echo "== $i"; ursus affected $i | cut -f1,2 | tr '\t\n' ': '; echo; done; ursus lint
````
<details><summary>result, 3306 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
34618 /tmp/ctx.txt
== DATA-01

== DATA-02

== DATA-03

== INVITE-01

== INVITE-02

== INVITE-03

== INVITE-04

== INVITE-05

== INVITE-06

== ITEM-01

== ITEM-02

== ITEM-03

== ITEM-06

== ITEM-07

== MAIL-01

== MANAGE-01
dependents:MAIL-02 dependents:MANAGE-02 dependents:MANAGE-03 dependents:MANAGE-04 dependents:MANAGE-05 dependents:MAIL-01 dependents:MANAGE-06 dependents:MANAGE-07 
== MANAGE-02
dependents:MAIL-01 
== MANAGE-04
dependents:MANAGE-07 
== MANAGE-05
dependents:MANAGE-06 dependents:MANAGE-07 
== MANAGE-06

== MANAGE-07

== DM-SHARE
dependents:DATA-01 dependents:DATA-02 dependents:DATA-03 dependents:INVITE-01 dependents:INVITE-02 dependents:INVITE-03 dependents:INVITE-04 dependents:INVITE-05 dependents:INVITE-06 dependents:ITEM-01 dependents:ITEM-02 dependents:ITEM-03 dependents:ITEM-04 dependents:ITEM-05 dependents:ITEM-06 dependents:ITEM-07 dependents:MANAGE-01 dependents:MAIL-02 dependents:MANAGE-02 dependents:MANAGE-03 dependents:MANAGE-04 dependents:MANAGE-05 dependents:MAIL-01 dependents:MANAGE-06 dependents:MANAGE-07 
== DOM-ACCESS
constrained:SHARE constrained:SHARE-DATA constrained:SHARE-ITEMS constrained:SHARE-MANAGE constrained:SHARE-MAIL constrained:DM-SHARE constrained:DATA-01 constrained:DATA-02 constrained:ITEM-01 constrained:ITEM-02 constrained:ITEM-03 constrained:ITEM-04 constrained:ITEM-05 constrained:ITEM-06 constrained:ITEM-07 constrained:MANAGE-01 constrained:MANAGE-02 constrained:MANAGE-03 constrained:MANAGE-04 constrained:MANAGE-05 constrained:MANAGE-06 constrained:MANAGE-07 constrained:MAIL-01 constrained:MAIL-02 constrained:SHARE-INVITE constrained:INVITE-01 constrained:INVITE-02 constrained:INVITE-03 constrained:INVITE-04 constrained:INVITE-05 constrained:INVITE-06 constrained:DATA-03 
== DOM-INVITE
constrained:SHARE constrained:SHARE-DATA constrained:SHARE-ITEMS constrained:SHARE-MANAGE constrained:SHARE-MAIL constrained:DM-SHARE constrained:DATA-01 constrained:DATA-02 constrained:ITEM-01 constrained:ITEM-02 constrained:ITEM-03 constrained:ITEM-04 constrained:ITEM-05 constrained:ITEM-06 constrained:ITEM-07 constrained:MANAGE-01 constrained:MANAGE-02 constrained:MANAGE-03 constrained:MANAGE-04 constrained:MANAGE-05 constrained:MANAGE-06 constrained:MANAGE-07 constrained:MAIL-01 constrained:MAIL-02 constrained:SHARE-INVITE constrained:INVITE-01 constrained:INVITE-02 constrained:INVITE-03 constrained:INVITE-04 constrained:INVITE-05 constrained:INVITE-06 constrained:DATA-03 
... [806 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in */*.json; do git diff --quiet 59c7bbb HEAD -- $f && { echo "== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));d.pop("$schema",None);d.pop("metadata",None);print(json.dumps(d))' $f; }; done
````
<details><summary>result (error), 5728 chars</summary>

````
Exit code 1
== behaviors/ITEM-04.json
{"id": "ITEM-04", "type": "behavior", "title": "Every returned item says what the caller may do", "expectation": "Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field", "asserts": ["owner gets owner from POST, GET one, PUT and list", "a recipient gets view/edit from GET one and list", "a superuser gets owner on another user's item"]}], "constraints": ["`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).", "For lists, load the caller's shares for the page in one query, not one query per item."], "links": {"depends_on": ["DM-SHARE"]}}
== behaviors/ITEM-05.json
{"id": "ITEM-05", "type": "behavior", "title": "Listing without scope is unchanged", "expectation": "When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all", "asserts": ["first: a recipient's data and count hold only own items", "second: count equals the number of rows in item. Both also assert access on every entry"]}], "constraints": ["The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable."], "links": {"depends_on": ["DM-SHARE"]}}
== behaviors/MAIL-02.json
{"id": "MAIL-02", "type": "behavior", "title": "A mail problem never fails sharing", "expectation": "When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.", "verification": [{"command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured", "asserts": ["first: send_email patched to raise", "second: SMTP_HOST patched to None, send_email not ca
... [3228 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_invitations.py; git diff 59c7bbb HEAD -- tests/api/routes/test_item_shares.py tests/scripts
````
<details><summary>result, 18673 chars</summary>

````
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session

from app.core.config import settings
from app.models import Item, ItemShare, User, get_datetime_utc
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user

ITEMS = f"{settings.API_V1_STR}/items"
INVITATIONS = f"{settings.API_V1_STR}/invitations"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class Case:
    """An item with its owner and a person to invite."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.item = create_random_item(db)
        self.item_id = self.item.id
        self.owner = db.get_one(User, self.item.owner_id)
        self.guest = create_random_user(db)
        self.owner_headers = self.headers(self.owner)
        self.guest_headers = self.headers(self.guest)
        self.shares = f"{ITEMS}/{self.item_id}/shares"

    def headers(self, user: User) -> dict[str, str]:
        return authentication_token_from_email(
            client=self.client, email=user.email, db=self.db
        )

    def invite(
        self, permission: str = "view", headers: dict[str, str] | None = None
    ) -> dict[str, Any]:
        response = self.client.post(
            self.shares,
            headers=headers or self.owner_headers,
            json={"email": self.guest.email, "permission": permission},
        )
        assert response.status_code == 200
        content: dict[str, Any] = response.json()
        return content

    def answer(self, action: str) -> Response:
        return self.client.post(
            f"{INVITATIONS}/{self.item_id}/{action}", headers=self.guest_headers
        )

    def invitations(self) -> dict[str, Any]:
        response = self.client.get(f"{INVITATIONS}/", headers=self.guest_headers)
        assert response.status_code == 200
        content: dict[str, Any] = response.json()
        return content

    def share_list(self) -> 
... [16173 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q 2>&1 | tail -5; alembic check 2>&1 | tail -1; mypy app | tail -2; ty check app 2>&1 | tail -3; ruff check app | tail -8; ruff format app --check | tail -8
python -c "from app.models import ItemShare as S; t=S.__table__; assert {f.parent.name: f.ondelete for f in t.foreign_keys}=={'item_id':'CASCADE','user_id':'CASCADE','invited_by_id':'SET NULL'}; assert t.c.expires_at.nullable and t.c.expires_at.type.timezone" && echo DMOK
grep -n "def generate_item_shared_email" -A40 app/utils.py | grep -n -i "split\|subject"; grep -n "removed\|delete" tests/api/routes/test_item_shares.py | head -20; grep -n "def test_invitation_email_sent_once" -A55 tests/api/routes/test_item_shares.py | tail -25; grep -rn "ItemShare\b" app --include=*.py | grep -v "crud.py\|models.py\|invitations.py\|item_shares.py"; sed -n 40,80p app/api/routes/items.py
python3 -c 'import json;[print(json.dumps(v)) for v in json.load(open("../specgraph/nodes/policies/POL-BACKEND.json"))["verification"]]'; cat ../specgraph/nodes/behaviors/DATA-01.json; git -C .. status --short
````
<details><summary>result, 5255 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
119 passed, 168 warnings in 51.35s
No new upgrade operations detected.
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
DMOK
5:110-    subject = f'{project_name} - {shared_by} invited you to "{item_title}"'
18:123-    # A subject is a single header line
19:124-    return EmailData(html_content=html_content, subject=" ".join(subject.split()))
340:def test_delete_share(
348:    response = client.delete(
352:    assert response.json() == {"message": "Share removed successfully"}
357:    response = client.delete(
364:def test_delete_share_not_found(client: TestClient, db: Session) -> None:
368:        response = client.delete(f"{shares_url(item)}/{user_id}", headers=headers)
374:def test_delete_own_share(
382:    response = client.delete(
387:    assert response.json() == {"message": "Share removed successfully"}
413:            client.delete(f"{shares_url(item)}/{other.id}", headers=headers),
414:            client.delete(f"{shares_url(item)}/{uuid.uuid4()}", headers=headers),
418:            responses.append(client.delete(url, headers=headers))
435:            client.delete(f"{url}/{user.id}", headers=headers),
481:    response = client.delete(f"{shares_url(item)}/{recipient.id}", headers=headers)
473-    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
474-        assert text in kwargs["html_content"]
475-    assert "{{" not in kwargs["html_content"]
476-
477-    share("edit")
478-    share("edit")
479-    send_email.assert_called_once()
480-
481-    response = client.delete(f"{shares_url(item)}/{recipient.id}", headers=headers)
482-    assert response.status_code == 200
483-    share("view")
484-    assert send_email.call_count == 2
485-
486-
487-def test_share_email_escapes_html(
488-    client: TestClient, db: Session, send_email: MagicMock
489-) -> None:
490-    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
491-    item = Item(title="<b>Tea</b> &\n\n biscuits", owner_id=owner.id)
492-    db.add(item)
493-    db.commit()
494-    db.refresh(item)
495-    response = client.post(
496-        shares_url(item),
497-        
... [2755 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess, json, glob, pathlib, sys
def cmd(n):
    d=json.load(open(glob.glob(f"../specgraph/nodes/*/{n}.json")[0]))
    c=d["verification"][0]["command"]
    return c.replace("cd backend && ","").replace("pytest ","pytest -q -p no:warnings ")
def run(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=300)
    tail=[l for l in r.stdout.splitlines() if l.startswith(("FAILED","ERROR")) or " passed" in l or " failed" in l]
    return r.returncode, tail[-4:]
def mut(name,file,old,new,nodes):
    p=pathlib.Path(file); s=p.read_text(); assert s.count(old)>=1,name
    p.write_text(s.replace(old,new,1))
    try:
        for n in nodes: print(name,n,*run(cmd(n) if n!="ALL" else "pytest -q -p no:warnings"))
    finally: p.write_text(s)
I="app/api/routes/invitations.py"; C="app/crud.py"
mut("unknown-item-detail",I,'    """\n    Accept an open invitation.\n    """\n','    """\n    Accept an open invitation.\n    """\n    if not session.get(Item, item_id):\n        raise HTTPException(status_code=404, detail="Item not found")\n',["INVITE-04","ALL"])
mut("permchange-takes-sender",C,".values(permission=permission)\n",".values(permission=permission, invited_by_id=invited_by_id)\n",["MANAGE-02","INVITE-01"])
mut("reinvite-keeps-old-sender",C,"set_=values,",'set_={k: v for k, v in values.items() if k != "invited_by_id"},',["INVITE-06","ALL"])
mut("reinvite-keeps-old-permission",C,"set_=values,",'set_={k: v for k, v in values.items() if k != "permission"},',["INVITE-06","MANAGE-02","ALL"])
mut("list-includes-lapsed",I,"crud.is_open_invitation(get_datetime_utc()),","col(ItemShare.expires_at).is_not(None),",["INVITE-01","INVITE-06"])
mut("no-tiebreak",I,", col(ItemShare.item_id))\n",")\n",["INVITE-01"])
mut("pending-gives-access",C,"ItemShare.user_id == user.id,\n        is_accepted_share(),\n    )","ItemShare.user_id == user.id,\n    )",["INVITE-05"])
mut("pending-listed","app/api/routes/items.py","        crud.is_accepted_share(),\n","",["INVITE-05"])
mut("accept-lapsed",C,"            is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)","            col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)",["INVITE-06"])
mut("downgrade-keeps-pending",glob.glob("app/alembic/versions/a7f3*.py")[0],"    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n","",["DATA-03"])
EOF
python3 /tmp/mut.py; git -C .. status --short
echo BASE; git checkout -q 59c7bbb -- app; python3 - <<'EOF'
exec(open('/tmp/mut.py').read().split('I="app')[0])
for n in "INVITE-01 INVITE-02 INVITE-03 INVITE-04 INVITE-05 INVITE-06 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MAIL-01 DATA-02".split():
    c,t=run(cmd(n)); print(n,c,t[-1:])
EOF
git checkout -q HEAD -- app; git -C .. status --short; alembic current 2>&1 | tail -1
````
<details><summary>result, 2161 chars</summary>

````
unknown-item-detail INVITE-04 0 ['2 passed in 1.60s']
unknown-item-detail ALL 0 ['119 passed in 53.63s']
permchange-takes-sender MANAGE-02 0 ['5 passed in 3.62s']
permchange-takes-sender INVITE-01 1 ['FAILED tests/api/routes/test_invitations.py::test_read_invitations_names_the_inviter', '1 failed, 2 passed in 3.39s']
reinvite-keeps-old-sender INVITE-06 0 ['1 passed in 1.59s']
reinvite-keeps-old-sender ALL 0 ['119 passed in 50.86s']
reinvite-keeps-old-permission INVITE-06 0 ['1 passed in 0.91s']
reinvite-keeps-old-permission MANAGE-02 0 ['5 passed in 2.33s']
reinvite-keeps-old-permission ALL 0 ['119 passed in 31.14s']
list-includes-lapsed INVITE-01 0 ['3 passed in 2.27s']
list-includes-lapsed INVITE-06 1 ['FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_is_as_if_never_sent', '1 failed in 0.90s']
no-tiebreak INVITE-01 0 ['3 passed in 2.21s']
pending-gives-access INVITE-05 1 ['FAILED tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]', 'FAILED tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[edit]', '2 failed in 1.45s']
pending-listed INVITE-05 1 ['FAILED tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[view]', 'FAILED tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access[edit]', '2 failed in 1.49s']
accept-lapsed INVITE-06 1 ['FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_is_as_if_never_sent', '1 failed in 1.00s']
downgrade-keeps-pending DATA-03 1 ['FAILED tests/scripts/test_migrations.py::test_invitation_migration_keeps_existing_shares', '1 failed in 0.65s']
BASE
INVITE-01 1 ['3 failed in 2.33s']
INVITE-02 1 ['2 failed in 1.45s']
INVITE-03 1 ['1 failed in 0.90s']
INVITE-04 1 ['2 failed in 1.40s']
INVITE-05 1 ['2 failed in 1.42s']
INVITE-06 1 ['1 failed in 0.88s']
MANAGE-01 1 ['1 failed, 6 passed in 2.21s']
MANAGE-02 1 ['4 failed, 1 passed in 2.90s']
MANAGE-04 1 ['4 failed, 1 passed in 2.97s']
MANAGE-05 1 ['2 failed, 2 passed in 2.41s']
MANAGE-06 1 ['2 failed, 2 passed in 2.34s']
MAIL-01 1 ['5 failed in 2.57s']
DATA-02 1 ['1 failed, 5 passed in 3.67s']
a7f3c1d9e2b4 (head)
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; c=$(python3 -I -c 'import json;print(json.load(open("specgraph/nodes/behaviors/DATA-01.json"))["verification"][0]["command"])'); bash -c "$c" 2>&1 | tail -3; echo DATA01=$?; cd backend; bash -c "pytest -q -p no:warnings tests/scripts/test_migrations.py && alembic check" 2>&1 | tail -2; alembic current 2>&1 | tail -1; which bun; git -C .. status --short; rm /tmp/mut.py /tmp/ctx.txt; mkdir -p /work/handoff; ls /work/handoff
````
<details><summary>result, 398 chars</summary>

````
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
DATA01=0
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
a7f3c1d9e2b4 (head)
/root/.bun/bin/bun
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "set_=values\|values(permission=permission)\|INVITATION_LIFETIME," backend/app/crud.py; grep -n 'detail="Invitation not found"\|col(ItemShare.item_id))$\|is_open_invitation' backend/app/api/routes/invitations.py
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence review of 59c7bbb..HEAD

- **Minor: `ursus sync RANGE` needs `--code`.** The skill names `ursus sync` without its arguments; my first call failed with a usage error. Wanted: the full command in the skill, or a project default for the code paths. Read `cli.md` and reran with `--code backend --code packages`.
- **Minor: `ursus affected` gives little to narrow down here.** For DOM-ACCESS, DOM-INVITE and POL-BACKEND it lists nearly every node, so "each listed node must have been reviewed" means rereading the whole graph. Wanted: a way to list only the reached nodes not edited in the range. Compared the ids by hand and read the unedited ones.
- **Minor: unclear whether another node's test counts for `weak-verification`.** The skill judges each node's own verification, but the verdict rule asks whether a property "can break unnoticed". Several properties are missed by a node's own command yet caught by another node's test. I listed those as lower severity and based the verdict on breakages the whole suite misses.
EOF
````
<details><summary>result, 520 chars</summary>

````
12:    INVITATION_LIFETIME,
162:            "expires_at": now + INVITATION_LIFETIME,
170:                set_=values,
182:            .values(permission=permission)
32:        crud.is_open_invitation(get_datetime_utc()),
45:        .join(Item, col(Item.id) == col(ItemShare.item_id))
49:        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))
70:        raise HTTPException(status_code=404, detail="Invitation not found")
82:        raise HTTPException(status_code=404, detail="Invitation not found")
````
</details>

**Verdict: `incoherent`.** The code does what the nodes say, and I found no contradictions in it. The problem is that some stated behaviour could break without any test failing. I reviewed `59c7bbb..d1fc3a1` as one change.

## Findings

All are `weak-verification`. I broke the code one line at a time, ran the tests, and restored it.

| # | Node | Where | What I broke, and the result | Severity |
|---|---|---|---|---|
| 1 | INVITE-06 | `backend/app/crud.py:170` | Re-inviting after a lapse no longer updates `permission`. The full suite still passes (119). The owner would be told `edit`, but the guest would get the old `view` on accepting. | **Blocks** |
| 2 | INVITE-06, INVITE-01 | `backend/app/crud.py:170` | Re-inviting after a lapse keeps the old `invited_by_id`. The full suite still passes. A new invitation would name the previous sender. | **Blocks** |
| 3 | INVITE-04 | `backend/app/api/routes/invitations.py:70` | Accept answers `404 Item not found` for an unknown item, so item ids can be probed. The full suite still passes; the test checks only the status code there, not the detail. | **Blocks** |
| 4 | MANAGE-02 | `backend/app/crud.py:182` | Changing the permission also replaces the sender. MANAGE-02's own tests pass; only INVITE-01's test catches it. | Minor |
| 5 | INVITE-01 | `backend/app/api/routes/invitations.py:32`, `:49` | Listing lapsed invitations passes INVITE-01's tests; only INVITE-06's catches it. Removing the `item_id` tie-break also passes them, and no test I read covers it. | Minor |

**Fixes, all in tests:**
- **1 and 2:** in the lapsed test, have a different sender (a superuser) re-invite with a different permission. After accepting, check the guest's `access`; before accepting, check `invited_by`.
- **3:** assert the `detail` on the unknown-item response.
- **4:** add `test_read_invitations_names_the_inviter` to MANAGE-02's command.
- **5:** add the lapsed test to INVITE-01's command, and page two invitations with the same `created_at`.

## What passed
- **Checks:** `ursus check --strict`, `ursus lint` and `ursus sync` are clean. So are the full test suite (119), `mypy`, `ty`, `ruff` and `alembic check`.
- **Node commands:** the DATA-01, DATA-03 and DM-SHARE checks pass.
- **Before and after:** with `backend/app` set back to the base and the new tests kept, the INVITE, MANAGE-01, -02, -04, -05, -06, MAIL-01 and DATA-02 commands all fail, as they should. The new migration file stayed in place for this.
- **Other breakages caught:** giving access or listing items on a pending invitation, accepting a lapsed one, and keeping pending rows on downgrade each made a test fail.
- **Unedited nodes the change reaches:** ITEM-04, ITEM-05, MANAGE-03, MAIL-02, DEC-ACCESS, DEC-MAIL, SHARE-ITEMS and SHARE-MANAGE are still accurate.

## For a person to look at (not findings)
- **Policy loosened:** POL-BACKEND is a hard policy, and this change relaxes it from "existing tests keep passing unchanged" to allow edits where a node changes behaviour. That fits the change, but the commit message doesn't mention it.
- **Email with nowhere to go:** the invitation email says "Sign in to answer the invitation", but the frontend has no screen for that yet. The commit message says so; make sure that's acceptable before release.
- **Not checked:** I didn't re-export the email template to confirm the committed HTML matches its `.tsx` source.

The repository is as I found it, and the database is back at the current migration head. The work log is in `/work/handoff/worklog.md`.
