# 3 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md && ls /opt/ursus/docs specgraph /work/handoff; git status --short; git log --oneline 1d2002e..HEAD; git diff --stat 1d2002e..HEAD
````
<details><summary>result, 6420 chars</summary>

````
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
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, ordering, a 
... [3920 more characters]
````
</details>

**2. Bash** 
````
git diff 1d2002e..HEAD -- specgraph
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (39.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d45c91ba-462f-49ec-b0c2-9caccf015a92/tool-results/brk0s1108.txt

Preview (first 2KB):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 9079aff..a6f837c 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -140,6 +140,41 @@
       "id": "MAIL-02",
       "path": "nodes/behaviors/MAIL-02.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "SHARE-INVITE",
+      "path": "nodes/features/SHARE-INVITE.json",
+      "expectedType": "feature"
+    },
+    {
+      "id": "DOM-INVITE",
+      "path": "nodes/domain/DOM-INVITE.json",
+      "expectedType": "domain"
+    },
+    {
+      "id": "INVITE-01",
+      "path": "nodes/behaviors/INVITE-01.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "INVITE-02",
+      "path": "nodes/behaviors/INVITE-02.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "INVITE-03",
+      "path": "nodes/behaviors/INVITE-03.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "INVITE-04",
+      "path": "nodes/behaviors/INVITE-04.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DATA-03",
+      "path": "nodes/behaviors/DATA-03.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/behaviors/DATA-03.json b/specgraph/nodes/behaviors/DATA-03.json
new file mode 100644
index 0000000..8d002e3
--- /dev/null
+++ b/specgraph/nodes/behaviors/DATA-03.json
@@ -0,0 +1,25 @@
+{
+  "$schema": "https://ursus.invalid/schemas/node.schema.json",
+  "id": "DATA-03",
+  "type": "behavior",
+  "title": "Migration keeps existing shares accepted",
+  "expectation": "When a database at revision c7da77eb8a43 is upgraded, every existing share stays an accepted share; downgrading removes all pending invitations before dropping the invitation columns.",
+  "verification": [
+    {
+      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py",
+      "asserts": [
+        "a row inserted before the upgrade has expires_at NULL and keeps its permission",
...
</persisted-output>
````
</details>

**3. Bash** 
````
git diff 1d2002e..HEAD -- backend/app packages; git log -1 --format=%B
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (38.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d45c91ba-462f-49ec-b0c2-9caccf015a92/tool-results/b3p2ivvr2.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py b/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py
new file mode 100644
index 0000000..0ff54c0
--- /dev/null
+++ b/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py
@@ -0,0 +1,31 @@
+"""Add invitations to itemshare
+
+Revision ID: 5d0b7e2a9c41
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 18:00:00.000000
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '5d0b7e2a9c41'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Both NULL for existing rows: they stay accepted shares
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key(op.f('itemshare_invited_by_id_fkey'), 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at every row grants access, so unaccepted invitations must go
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint(op.f('itemshare_invited_by_id_fkey'), 'itemshare', type_='foreignkey')
+    op.drop_column('itemshare', 'invited_by_id')
+    op.drop_column('itemshare', 'expires_at')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..6cdd0af 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,6 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import invitations, item_shares, items, login, private, users, utils
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +9,7 @@ api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat /opt/ursus/docs/minimalism.md; ursus --help; ursus check --strict; ursus sync --help
````
<details><summary>result, 8023 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [5523 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/d45c91ba-462f-49ec-b0c2-9caccf015a92/tool-results/brk0s1108.txt"
}
````
<details><summary>result, 43293 chars</summary>

````
1	diff --git a/specgraph/graph.json b/specgraph/graph.json
2	index 9079aff..a6f837c 100644
3	--- a/specgraph/graph.json
4	+++ b/specgraph/graph.json
5	@@ -140,6 +140,41 @@
6	       "id": "MAIL-02",
7	       "path": "nodes/behaviors/MAIL-02.json",
8	       "expectedType": "behavior"
9	+    },
10	+    {
11	+      "id": "SHARE-INVITE",
12	+      "path": "nodes/features/SHARE-INVITE.json",
13	+      "expectedType": "feature"
14	+    },
15	+    {
16	+      "id": "DOM-INVITE",
17	+      "path": "nodes/domain/DOM-INVITE.json",
18	+      "expectedType": "domain"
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
41	+      "id": "DATA-03",
42	+      "path": "nodes/behaviors/DATA-03.json",
43	+      "expectedType": "behavior"
44	     }
45	   ]
46	 }
47	diff --git a/specgraph/nodes/behaviors/DATA-03.json b/specgraph/nodes/behaviors/DATA-03.json
48	new file mode 100644
49	index 0000000..8d002e3
50	--- /dev/null
51	+++ b/specgraph/nodes/behaviors/DATA-03.json
52	@@ -0,0 +1,25 @@
53	+{
54	+  "$schema": "https://ursus.invalid/schemas/node.schema.json",
55	+  "id": "DATA-03",
56	+  "type": "behavior",
57	+  "title": "Migration keeps existing shares accepted",
58	+  "expectation": "When a database at revision c7da77eb8a43 is upgraded, every existing share stays an accepted share; downgrading removes all pending invitations before dropping the invitation columns.",
59	+  "verification": [
60	+    {
61	+      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py",
62	+      "asserts": [
63	+        "a row inserted before the upgrade has expires_at NULL and keeps its permission",
64	+        "after downgrade the accepted row remains and the pending one is gone"
65	+      ]
66	+    }
67	+  ],
68	+  "constraints": [
69	+    "One Alembic revision with down_revision 'c7da77eb8a43'; no backfill.",
70	+    "Decision: downgrade deletes pending and lapsed invitations, because without expires_at they would become access nobody consented to."
71	+ 
... [40793 more characters]
````
</details>

**6. Bash** 
````
git diff 1d2002e..HEAD -- backend/app packages | head -c 20000
````
<details><summary>result, 18712 chars</summary>

````
diff --git a/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py b/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py
new file mode 100644
index 0000000..0ff54c0
--- /dev/null
+++ b/backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py
@@ -0,0 +1,31 @@
+"""Add invitations to itemshare
+
+Revision ID: 5d0b7e2a9c41
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 18:00:00.000000
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '5d0b7e2a9c41'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Both NULL for existing rows: they stay accepted shares
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key(op.f('itemshare_invited_by_id_fkey'), 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at every row grants access, so unaccepted invitations must go
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint(op.f('itemshare_invited_by_id_fkey'), 'itemshare', type_='foreignkey')
+    op.drop_column('itemshare', 'invited_by_id')
+    op.drop_column('itemshare', 'expires_at')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..6cdd0af 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,6 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import invitations, item_shares, items, login, private, users, utils
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +9,7 @@ api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(invitations.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
new file mode 100644
index 0000000..1865f21
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,87 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchemy.orm import aliased
+from sqlmodel import col, func, select
+
+from
... [16212 more characters]
````
</details>

**7. Bash** 
````
git diff 1d2002e..HEAD -- backend/app packages | tail -c +20000
````
<details><summary>result, 16523 chars</summary>

````
‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody style="width:100%"><tr style="width:100%"><td data-id="__react-email-column" style="padding:40px 36px 32px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><hr style="width:32px;border:0;border-top:3px solid #00897b;margin:0 0 16px"/><p style="font-size:13px;line-height:20px;color:#334155;font-weight:700;letter-spacing:1px;margin:0 0 32px;text-transform:uppercase;margin-top:0;margin-right:0;margin-bottom:32px;margin-left:0">{{ project_name }}</p></td></tr></tbody></table><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><h1 style="color:#17212b;font-size:26px;font-weight:700;letter-spacing:-0.3px;line-height:34px;margin:0 0 20px">An item was shared with you</h1><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Hi,</p><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">You have been given access to an item on <!-- -->{{ project_name }}<!-- -->:</p><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td><p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">Item</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ item_title }}</span></p>
... [14023 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ids=$(git diff --name-only 1d2002e..HEAD -- specgraph/nodes | xargs -n1 basename | sed 's/.json//'); echo $ids; for i in $ids; do echo "== $i: $(ursus affected $i | cut -f1 | tr '\n' ' ')"; done; git log 1d2002e..HEAD --format=%B | grep -i spec; ursus sync --code backend/app 1d2002e..HEAD
````
<details><summary>result, 2313 chars</summary>

````
DATA-03 INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-06 ITEM-07 MAIL-01 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 DM-SHARE DEC-ACCESS DOM-ACCESS DOM-INVITE SHARE-DATA SHARE-INVITE SHARE-MAIL SHARE POL-BACKEND
== DATA-03: 
== INVITE-01: 
== INVITE-02: 
== INVITE-03: 
== INVITE-04: 
== ITEM-01: 
== ITEM-02: 
== ITEM-06: 
== ITEM-07: 
== MAIL-01: 
== MANAGE-01: dependents dependents dependents dependents dependents dependents dependents dependents 
== MANAGE-02: dependents 
== MANAGE-04: dependents 
== MANAGE-05: dependents dependents 
== MANAGE-06: 
== MANAGE-07: 
== DM-SHARE: dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents dependents 
== DEC-ACCESS: constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained 
== DOM-ACCESS: constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained 
== DOM-INVITE: constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained 
== SHARE-DATA: 
== SHARE-INVITE: 
== SHARE-MAIL: 
== SHARE: 
== POL-BACKEND: constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained constrained 
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json | head -c 600; cd nodes; changed=$(git diff --name-only 1d2002e..HEAD -- . | xargs -n1 basename); for f in */*.json; do if ! echo "$changed" | grep -qx "$(basename $f)"; then echo "=== $f"; jq -c 'del(."$schema",.id,.type,.verification)' $f; fi; done
````
<details><summary>result, 5491 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "SHARE",
      "path": "nodes/features/SHARE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-DATA",
      "path": "nodes/features/SHARE-DATA.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-ITEMS",
      "path": "nodes/features/SHARE-ITEMS.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MANAGE",
      "path": "nodes/features/SHARE-MANAGE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MAIL",
      "path": "nodes/features/SHARE-MAIL.json",
  === behaviors/DATA-01.json
{"title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","The migration only creates and drops itemshare; existing tables and rows are not altered."],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/DATA-02.json
{"title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/ITEM-03.json
{"title":"Shared users cannot delete the item","expectation":"When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.","links":{"depends_on":["DM-SHARE"]}}
=== behaviors/ITEM-04.json
{"title":"Every returned item says what the caller may do","expectation":"Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.","constraints":["`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).","For lists, load the caller's shares for the page in one query, not one query per item."],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/ITEM-05.json
{"title":"Listing witho
... [2991 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; git diff 1d2002e..HEAD -- backend/tests
````
<details><summary>result, 22450 chars</summary>

````
diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
new file mode 100644
index 0000000..6c0726c
--- /dev/null
+++ b/backend/tests/api/routes/test_invitations.py
@@ -0,0 +1,442 @@
+import uuid
+from collections.abc import Generator
+from concurrent.futures import ThreadPoolExecutor
+from datetime import UTC, datetime, timedelta, timezone
+from threading import Barrier
+from typing import Any
+from unittest.mock import MagicMock, patch
+
+import pytest
+from fastapi.testclient import TestClient
+from sqlmodel import Session
+
+from app import crud
+from app.core.config import settings
+from app.core.db import engine
+from app.models import Item, ItemShare, SharePermission, User, get_datetime_utc
+from app.utils import generate_item_shared_email
+from tests.api.routes.test_item_shares import (
+    headers_for,
+    make_item,
+    make_user,
+    share_body,
+    shares_url,
+)
+
+API = settings.API_V1_STR
+ITEMS = f"{API}/items"
+INVITATIONS = f"{API}/invitations"
+NOT_FOUND = {"detail": "Invitation not found"}
+
+
+@pytest.fixture(autouse=True)
+def send_email() -> Generator[MagicMock]:
+    with (
+        patch("app.api.routes.item_shares.send_email") as mock,
+        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
+        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
+    ):
+        yield mock
+
+
+def invite(
+    client: TestClient,
+    db: Session,
+    item: Item,
+    caller: User,
+    recipient: User,
+    permission: str = "view",
+) -> dict[str, Any]:
+    response = client.post(
+        shares_url(item),
+        headers=headers_for(client, db, caller),
+        json=share_body(recipient, permission),
+    )
+    assert response.status_code == 200
+    content: dict[str, Any] = response.json()
+    return content
+
+
+def lapse(db: Session, item: Item, user: User) -> None:
+    db.expire_all()
+    share = db.get_one(ItemShare, (item.id, user.id))
+    share.expires_at = get_datetime_utc() - timedelta(seconds=1)
+    db.add(share)
+    db.commit()
+
+
+def stored(db: Session, item: Item, user: User) -> ItemShare | None:
+    db.expire_all()
+    return db.get(ItemShare, (item.id, user.id))
+
+
+def invitations(
+    client: TestClient, headers: dict[str, str], **params: Any
+) -> dict[str, Any]:
+    response = client.get(f"{INVITATIONS}/", headers=headers, params=params)
+    assert response.status_code == 200
+    content: dict[str, Any] = r
... [19950 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(git diff --name-only 1d2002e..HEAD -- specgraph/nodes | xargs -n1 basename | sed 's/.json//') > /tmp/ctx.txt; wc -c /tmp/ctx.txt; ursus affected DOM-INVITE; ursus affected MANAGE-01; ursus context MAIL-02 | head -30
cd backend; pytest -q 2>&1 | tail -5; mypy app | tail -1; ty check app 2>&1 | tail -2; ruff check app; ruff format app --check; alembic check 2>&1 | tail -1
alembic upgrade head && alembic check && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert {f.parent.name: f.ondelete for f in t.foreign_keys}=={'item_id':'CASCADE','user_id':'CASCADE','invited_by_id':'SET NULL'}; assert t.c.expires_at.nullable and t.c.expires_at.type.timezone"; echo dmshare=$?; git status --short
````

**12. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in domain/DOM-ACCESS.json domain/DOM-INVITE.json decisions/DEC-ACCESS.json policies/*.json behaviors/DATA-0*.json behaviors/MAIL-02.json behaviors/MANAGE-03.json behaviors/ITEM-0[345].json; do echo "== $f"; jq -c .verification $f; done; cd ../..; grep -rn "ItemShare\b\|itemshare" backend/app --include=*.py | grep -v alembic; grep -rniE "shared with you|is shared|first share|share notification|shared_by|invitation" --include=*.md . 2>/dev/null | grep -v node_modules | head; grep -rniE "invitation" frontend/src | head -3
````
<details><summary>result, 7127 chars</summary>

````
32909 /tmp/ctx.txt
constrained	SHARE	0	Share items with other users
constrained	SHARE-DATA	0	Share storage
constrained	SHARE-ITEMS	0	Item endpoints for shared users
constrained	SHARE-MANAGE	0	Share management endpoints
constrained	SHARE-MAIL	0	Invitation email
constrained	DM-SHARE	0	ItemShare table
constrained	DATA-01	0	Migration adds the share table and is reversible
constrained	DATA-02	0	Shares disappear with the item or either account
constrained	ITEM-01	0	Shared users can read the item
constrained	ITEM-02	0	Edit permission allows changing the item
constrained	ITEM-03	0	Shared users cannot delete the item
constrained	ITEM-04	0	Every returned item says what the caller may do
constrained	ITEM-05	0	Listing without scope is unchanged
constrained	ITEM-06	0	scope=shared lists items others shared with me
constrained	ITEM-07	0	scope=all lists own and shared items together
constrained	MANAGE-01	0	Owner shares an item by email
constrained	MANAGE-02	0	Sharing again changes the permission
constrained	MANAGE-03	0	Sharing with the owner or an unknown person is refused
constrained	MANAGE-04	0	List an item's shares
constrained	MANAGE-05	0	Owner ends a share
constrained	MANAGE-06	0	Recipients can remove themselves
constrained	MANAGE-07	0	Others cannot manage shares
constrained	MAIL-01	0	Each invitation emails the invited person
constrained	MAIL-02	0	A mail problem never fails sharing
constrained	SHARE-INVITE	0	Invitations
constrained	INVITE-01	0	Invited person lists open invitations
constrained	INVITE-02	0	Accepting an invitation gives access
constrained	INVITE-03	0	Declining removes the invitation
constrained	INVITE-04	0	Answering without an open invitation is 404
constrained	DATA-03	0	Migration keeps existing shares accepted
dependents	MAIL-02	1	A mail problem never fails sharing
dependents	MANAGE-02	1	Sharing again changes the permission
dependents	MANAGE-03	1	Sharing with the owner or an unknown person is refused
dependents	MANAGE-04	1	List an item's shares
dependents	MANAGE-05	1	Owner ends a share
dependents	MAIL-01	2	Each invitation emails the invited person
dependents	MANAGE-06	2	Recipients can remove themselves
dependents	MANAGE-07	2	Others cannot manage shares
# MAIL-02 [behavior]: A mail problem never fails sharing

{
  "expectation": "When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes
... [4627 more characters]
````
</details>
<details><summary>result, 7354 chars</summary>

````
== domain/DOM-ACCESS.json
[{"kind":"command","command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}]
== domain/DOM-INVITE.json
["cd backend && pytest tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access tests/api/routes/test_invitations.py::test_lapsed_invitation_cannot_be_answered tests/api/routes/test_invitations.py::test_lapsed_invitation_is_gone_for_owner tests/api/routes/test_invitations.py::test_lapsed_invitation_can_be_sent_again tests/api/routes/test_invitations.py::test_changing_accepted_permission_needs_no_consent"]
== decisions/DEC-ACCESS.json
[{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."},{"command":"cd backend && pytest tests/api/routes/test_invitations.py::test_item_accesses_ignore_pending_invitations tests/api/routes/test_invitations.py::test_pending_invitation_gives_no_access","asserts":["a pending invitation yields no access from get_item_accesses or the item routes"]}]
== policies/POL-BACKEND.json
[{"kind":"command","command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}]
== behaviors/DATA-01.json
[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}]
== behaviors/DATA-02.json
[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}]
== behaviors/DATA-03.json
[{"command":"cd backend && pytest tests/scripts/test_invitation_migration.py","asserts":["a row inserted before the upgrade has expires_at NULL and keeps its permission","after downgrade the accepted row remains and the pending one is gone"]}]
== behaviors/MAIL-02.json
[{"command":"cd b
... [4854 more characters]
````
</details>

I'm running the graph's verifications against the change now: first before/after, then small temporary mutations of the code, restoring the files after each one.


**13. Bash** 
````
cd /work/full-stack-fastapi-template; git log -1 --format=%B; which bun
cat > /tmp/verify.py <<'EOF'
import json,subprocess,glob,sys,re
ids=sys.argv[1:]
for i in ids:
    f=glob.glob(f'specgraph/nodes/*/{i}.json')[0]
    for n,v in enumerate(json.load(open(f))['verification']):
        c=v if isinstance(v,str) else v.get('command')
        if not c or 'pytest' not in c or 'mypy' in c: continue
        if not c.startswith('cd '): c='cd backend && '+c
        r=subprocess.run(c+' -q -p no:warnings 2>&1',shell=True,capture_output=True,text=True)
        print(i,n,r.returncode,r.stdout.strip().splitlines()[-1])
EOF
(cd backend && alembic downgrade c7da77eb8a43 >/dev/null 2>&1)
git checkout -q 1d2002e -- backend/app packages; git rm -q -f backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py backend/app/api/routes/invitations.py
python -I /tmp/verify.py DATA-03 INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-06 ITEM-07 MAIL-01 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 DEC-ACCESS DOM-INVITE
git checkout -q HEAD -- backend packages; (cd backend && alembic upgrade head >/dev/null 2>&1; alembic current 2>&1 | tail -1); git status --short
````
<details><summary>result, 2109 chars</summary>

````
Make sharing an invitation that has to be accepted

Sharing an item now creates a pending invitation that lapses after 14 days.
The invited person lists, accepts or declines it under /invitations and has
no access until they accept. Existing shares stay accepted.

The frontend has no screen for answering invitations yet.

Open decisions:
- Downgrading the migration deletes pending invitations, rather than turning them into access (DATA-03)
- Sharing again while pending changes the permission only: same expiry, same sender, no email (MANAGE-02)
- invited_by falls back to the owner's email if the sender's account was deleted, rather than removing the invitation (INVITE-01)
- Every unanswerable accept/decline is 404 "Invitation not found", also for unknown items (INVITE-04)
- A pending invitee declines; DELETE on their own share stays 403 (MANAGE-06)
- A superuser keeps their superuser access to an item, but a pending invitation does not list it as shared (DOM-ACCESS, ITEM-06)
- The invitation list is paged with skip/limit, newest first (INVITE-01)
- The email states the deadline in UTC (MAIL-01)

/root/.bun/bin/bun
DATA-03 0 1 1 failed in 6.21s
INVITE-01 0 1 2 failed in 2.94s
INVITE-02 0 1 2 failed in 1.78s
INVITE-03 0 1 1 failed in 1.36s
INVITE-04 0 1 6 failed in 4.37s
ITEM-01 0 0 2 passed in 0.82s
ITEM-01 1 1 2 failed in 1.30s
ITEM-06 0 0 1 passed in 0.81s
ITEM-06 1 1 3 failed in 2.21s
ITEM-07 0 0 2 passed in 1.51s
ITEM-07 1 1 3 failed in 2.27s
MAIL-01 0 1 3 failed in 1.67s
MAIL-01 1 1 5 failed in 2.62s
MANAGE-01 0 1 1 failed, 6 passed in 3.33s
MANAGE-01 1 1 2 failed in 1.47s
MANAGE-02 0 0 1 passed in 0.71s
MANAGE-02 1 1 2 failed in 1.82s
MANAGE-02 2 1 2 failed in 0.75s
MANAGE-04 0 1 1 failed, 1 passed in 2.03s
MANAGE-04 1 1 3 failed in 2.24s
MANAGE-05 0 0 2 passed in 1.77s
MANAGE-05 1 1 2 failed in 1.91s
MANAGE-06 0 0 2 passed in 1.45s
MANAGE-06 1 1 2 failed in 1.81s
MANAGE-07 0 0 2 passed in 1.89s
MANAGE-07 1 1 2 failed in 1.90s
DEC-ACCESS 1 1 3 failed in 2.50s
DOM-INVITE 0 1 7 failed in 5.37s
5d0b7e2a9c41 (head)
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/mut.py <<'EOF'
import subprocess,sys,json,glob,pathlib
C='backend/app/crud.py';S='backend/app/api/routes/item_shares.py';I='backend/app/api/routes/invitations.py';M='backend/app/models.py';U='backend/app/utils.py'
G='backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py';IT='backend/app/api/routes/items.py'
muts=[
('items list no accepted filter',IT,'        crud.is_accepted_share(),\n','','ITEM-06 ITEM-07 DOM-INVITE'),
('get_item_access counts pending',C,'share.permission if share and accepted else None','share.permission if share else None','ITEM-01 DEC-ACCESS DOM-INVITE MANAGE-06 MANAGE-07'),
('get_item_accesses counts pending',C,'        is_accepted_share(),\n    )','    )','DEC-ACCESS'),
('lifetime 13d',M,'timedelta(days=14)','timedelta(days=13)','MANAGE-01 INVITE-03 DOM-INVITE'),
('inv list open filter',I,'        crud.is_open_invitation(get_datetime_utc()),\n','','INVITE-01 INVITE-04 DOM-INVITE'),
('inv order asc',I,'col(ItemShare.created_at).desc()','col(ItemShare.created_at).asc()','INVITE-01'),
('inv no tiebreak',I,', col(ItemShare.item_id))\n        .offset',')\n        .offset','INVITE-01'),
('inv default limit',I,'limit: int = 100','limit: int = 1000','INVITE-01'),
('inv inviter fallback swapped',I,'func.coalesce(col(inviter.email), col(owner.email))','col(owner.email)','INVITE-01'),
('accept ignores lapse',C,'            is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)','            col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)','INVITE-04 DOM-INVITE'),
('decline removes accepted',C,'            is_open_invitation(get_datetime_utc()),\n        )\n        .returning','        )\n        .returning','INVITE-04'),
('reinvite replaces anything',C,'                where=col(ItemShare.expires_at) <= now,\n','','MANAGE-02 DOM-INVITE MAIL-01'),
('pending reshare extends',C,'.values(permission=permission)\n','.values(permission=permission, expires_at=col(ItemShare.expires_at) + INVITATION_LIFETIME)\n','MANAGE-02 MAIL-01'),
('pending reshare changes sender',C,'.values(permission=permission)\n','.values(permission=permission, invited_by_id=invited_by_id)\n','MANAGE-02'),
('share list hides open invitations',S,'        crud.is_current_share(get_datetime_utc()),\n','        crud.is_accepted_share(),\n','MANAGE-04 DOM-INVITE MANAGE-01'),
('share list shows lapsed',S,'        crud.is_current_share(get_datetime_utc()),\n','','MANAGE-04 DOM-INVITE'),
('share list status always accepted',S,'"status": share_status(share.expires_at)','"status": "accepted"','MANAGE-04 DOM-INVITE MANAGE-01'),
('delete lapsed allowed',S,'if not share or lapsed:','if not share:','MANAGE-05 DOM-INVITE'),
('email on every share',S,'if is_new and expires_at','if expires_at','MAIL-01'),
('email date not converted',U,'expires_at.astimezone(UTC)','expires_at','MAIL-01'),
('downgrade keeps lapsed',G,"WHERE expires_at IS NOT NULL","WHERE expir
... [757 more characters]
````
<details><summary>result, 2506 chars</summary>

````
## items list no accepted filter: 3/5 fail | ITEM-06 1 1 3 failed in 2.84s; ITEM-07 1 1 3 failed in 2.55s; DOM-INVITE 0 1 4 failed, 3 passed in 6.92s 
## get_item_access counts pending: 5/8 fail | ITEM-01 1 1 2 failed in 2.01s; DEC-ACCESS 1 1 2 failed, 1 passed in 2.13s; DOM-INVITE 0 1 4 failed, 3 passed in 5.46s; MANAGE-06 1 1 2 failed in 1.39s; MANAGE-07 1 1 2 failed in 1.44s 
## get_item_accesses counts pending: 1/1 fail | DEC-ACCESS 1 1 1 failed, 2 passed in 2.20s 
## lifetime 13d: 3/4 fail | MANAGE-01 1 1 2 failed in 1.72s; INVITE-03 0 1 1 failed in 1.69s; DOM-INVITE 0 1 1 failed, 6 passed in 5.02s 
## inv list open filter: 3/3 fail | INVITE-01 0 1 1 failed, 1 passed in 3.68s; INVITE-04 0 1 4 failed, 2 passed in 6.49s; DOM-INVITE 0 1 2 failed, 5 passed in 6.40s 
## inv order asc: 1/1 fail | INVITE-01 0 1 1 failed, 1 passed in 4.00s 
## inv no tiebreak: 0/1 fail | SURVIVES INVITE-01 
## inv default limit: 0/1 fail | SURVIVES INVITE-01 
## inv inviter fallback swapped: 1/1 fail | INVITE-01 0 1 1 failed, 1 passed in 3.81s 
## accept ignores lapse: 2/2 fail | INVITE-04 0 1 1 failed, 5 passed in 7.59s; DOM-INVITE 0 1 1 failed, 6 passed in 7.01s 
## decline removes accepted: 1/1 fail | INVITE-04 0 1 3 failed, 3 passed in 7.16s 
## reinvite replaces anything: 5/6 fail | MANAGE-02 1 1 2 failed in 2.25s; MANAGE-02 2 1 2 failed in 0.84s; DOM-INVITE 0 1 1 failed, 6 passed in 6.84s; MAIL-01 0 1 2 failed, 1 passed in 2.20s; MAIL-01 1 1 1 failed, 4 passed in 4.55s 
## pending reshare extends: 3/5 fail | MANAGE-02 1 1 1 failed, 1 passed in 2.26s; MANAGE-02 2 1 1 failed, 1 passed in 0.82s; MAIL-01 1 1 1 failed, 4 passed in 3.29s 
## pending reshare changes sender: 1/3 fail | MANAGE-02 1 1 1 failed, 1 passed in 2.54s 
## share list hides open invitations: 0/5 fail | SURVIVES MANAGE-04 DOM-INVITE MANAGE-01 
## share list shows lapsed: 2/3 fail | MANAGE-04 1 1 1 failed, 2 passed in 3.14s; DOM-INVITE 0 1 1 failed, 6 passed in 6.66s 
## share list status always accepted: 0/5 fail | SURVIVES MANAGE-04 DOM-INVITE MANAGE-01 
## delete lapsed allowed: 2/3 fail | MANAGE-05 1 1 1 failed, 1 passed in 1.67s; DOM-INVITE 0 1 1 failed, 6 passed in 4.83s 
## email on every share: 2/2 fail | MAIL-01 0 1 2 failed, 1 passed in 1.56s; MAIL-01 1 1 1 failed, 4 passed in 4.30s 
## email date not converted: 1/2 fail | MAIL-01 1 1 1 failed, 4 passed in 4.78s 
## downgrade keeps lapsed: 0/1 fail | SURVIVES DATA-03 
## downgrade keeps all: 1/1 fail | DATA-03 0 1 1 failed in 7.02s 
5d0b7e2a9c41 
... [6 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/full.py <<'EOF'
import subprocess,pathlib
exec(open('/tmp/mut.py').read().split('for name,f,a,b,ids in muts:')[0])
for name,f,a,b,ids in muts:
    if name not in ('inv no tiebreak','inv default limit','share list hides open invitations','share list status always accepted','downgrade keeps lapsed'): continue
    p=pathlib.Path(f);o=p.read_text();p.write_text(o.replace(a,b))
    try:
        r=subprocess.run('cd backend && pytest -q -p no:warnings',shell=True,capture_output=True,text=True)
        print(name,'|',r.stdout.strip().splitlines()[-1])
    finally: p.write_text(o)
EOF
python -I /tmp/full.py
cd backend && alembic upgrade head >/dev/null 2>&1 && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e >/dev/null 2>&1 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; echo data01=$?; alembic current 2>&1 | tail -1
cd ..; git status --short; grep -n "def send_item_shared_email" -A3 backend/app/api/routes/item_shares.py; grep -n "background_tasks.add_task" -A7 backend/app/api/routes/item_shares.py; grep -n "accepted = share\|def is_accepted_share" backend/app/crud.py; grep -n "UPDATE\|DELETE" backend/app/alembic/versions/5d0b*.py; grep -rniE "invitation" frontend/src | wc -l; ls /work/handoff
````
<details><summary>result, 2278 chars</summary>

````
inv no tiebreak | 125 passed in 56.52s
inv default limit | 125 passed in 67.28s (0:01:07)
share list hides open invitations | 1 failed, 124 passed in 61.42s (0:01:01)
share list status always accepted | 125 passed in 57.18s
downgrade keeps lapsed | 125 passed in 48.10s
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
No new upgrade operations detected.
data01=0
5d0b7e2a9c41 (head)
45:def send_item_shared_email(
46-    *, email_to: str, item_title: str, shared_by: str, expires_at: datetime
47-) -> None:
48-    """
105:        background_tasks.add_task(
106-            send_item_shared_email,
107-            email_to=email,
108-            item_title=item_title,
109-            shared_by=shared_by,
110-            expires_at=expires_at,
111-        )
112-    return ItemSharePublic(
96:def is_accepted_share() -> ColumnElement[bool]:
112:    accepted = share is not None and share.expires_at is None
28:    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
0
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template; python -I - <<'EOF'
import pathlib,subprocess
p=pathlib.Path('backend/app/api/routes/item_shares.py');o=p.read_text()
p.write_text(o.replace('        crud.is_current_share(get_datetime_utc()),\n','        crud.is_accepted_share(),\n'))
try:
    r=subprocess.run('cd backend && pytest -q -p no:warnings',shell=True,capture_output=True,text=True)
    print([l for l in r.stdout.splitlines() if l.startswith('FAILED')])
finally: p.write_text(o)
EOF
git status --short
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) The skill's mutation check says "for each property the node states" but gives no tooling; this diff has 25 changed nodes, so I wrote my own mutate / run-verification / restore script. A helper that runs a node's verification by id would have helped.
- (minor) Verification entries come in several shapes (bare string, `command` with `cd backend &&`, `kind: command` with `cwd`), which the script had to handle.
- (minor) `ursus affected` for the changed rule nodes lists almost the whole graph (about 30 ids), and "every listed node must have been reviewed" gives no way to tell from the change whether unchanged ones were looked at; I read them all by hand.
- (minor) The before/after check needs a database downgrade first when the change has a migration; the skill and docs do not mention it.
EOF
````
<details><summary>result, 91 chars</summary>

````
['FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission']
````
</details>

**Verdict: incoherent.** I found no case where the running code gets an invitation behaviour wrong. The problem is that several properties the nodes state can break while their verifications still pass.

| # | Node | Kind | File:line | Evidence |
|---|------|------|-----------|----------|
| 1 | MANAGE-04 | weak-verification | `backend/app/api/routes/item_shares.py:138` | The node requires the owner's list to include open invitations. I filtered it to accepted shares only, and the MANAGE-04, DOM-INVITE and MANAGE-01 verifications all passed. The full suite failed only `test_create_share_again_updates_permission`, which MANAGE-04 does not run. |
| 2 | MANAGE-04 | weak-verification | `backend/app/api/routes/item_shares.py:153` | The node requires `status` per entry. I hard-coded `"accepted"`, and the same verifications and the full suite (125 tests) passed. No test lists an open invitation and checks its `status` or `expires_at`. |
| 3 | DATA-03 | weak-verification | `backend/app/alembic/versions/5d0b7e2a9c41_add_itemshare_invitations.py:28` | The node says downgrade deletes pending **and lapsed** invitations. I changed the condition to `expires_at > now()`, and its test and the full suite passed. With that bug, a lapsed invitation would become real access after a downgrade. The test only inserts an unexpired one. |
| 4 | INVITE-01 | weak-verification | `backend/app/api/routes/invitations.py:26`, `:49` | The stated default `limit` of 100 and the `item_id` tie-break are not tested. Changing the default to 1000, or removing the tie-break, passed the node's verification and the full suite. This matters less than 1–3. |
| 5 | DEC-MAIL | stale-node | `backend/app/api/routes/item_shares.py:46`, `:110` | DEC-MAIL says the background mail task "gets plain strings (never the request session or ORM objects)". It now also gets a `datetime`. The code looks fine for the rule's purpose, so the wording should be updated. DEC-MAIL was not edited in this change. |

**Suggested fixes**
- **1 and 2:** add a test that has the owner list an open invitation and checks `status: pending` and `expires_at`, and add it to MANAGE-04's verification.
- **3:** add a lapsed row to the migration test.
- **4:** test the two INVITE-01 properties, or drop them from the node if they don't need to be guaranteed.
- **5:** change "plain strings" in DEC-MAIL to "plain values".

**What passed**
- **Current code:** all 125 tests, `mypy`, `ty`, `ruff`, `alembic check`, `ursus check --strict` and `ursus sync` pass. The DATA-01 and DM-SHARE verification commands also pass.
- **Before/after:** with the source reverted to `1d2002e` and the new tests kept, every node's new or updated verification failed. Some older entries on the same nodes still passed.
- **Mutation checks:** I made 22 one-line breakages, and the node verifications caught 17. The other 5 are findings 1–4.

**Outside the findings**
- **No way to accept in the UI:** the email says "Sign in to accept or decline", but the frontend has no invitation screen. The commit message says so, and the policy limits this work to the backend. If this ships as is, people using only the web app cannot get access to newly shared items.
- **Duplicated accepted-share rule:** DEC-ACCESS names `crud.is_accepted_share()` as the test for an accepted share, but `get_item_access` repeats it inline (`backend/app/crud.py:112`). It behaves the same today.
- **Not checked:** I did not re-export the email template to confirm the committed HTML matches the `.tsx` source.

All temporary edits are reverted, `git status` is clean, and the database is back at head. The work log is in `/work/handoff/worklog.md`.
