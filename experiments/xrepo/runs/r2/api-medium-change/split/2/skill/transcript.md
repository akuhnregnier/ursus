# 2 / skill


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs; mkdir -p /work/full-stack-feature 2>/dev/null; rmdir /work/full-stack-feature; ls /work /work/handoff; git log --oneline b42bb9d..HEAD; git status; git diff --stat b42bb9d..HEAD
````
<details><summary>result, 6864 chars</summary>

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
... [4364 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md cli.md; 
````
<details><summary>result, 18190 chars</summary>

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
... [15690 more characters]
````
</details>

**3. Bash** 
````
git log b42bb9d..HEAD; git diff b42bb9d..HEAD -- specgraph
````
<details><summary>result, 2041 chars</summary>

````
<persisted-output>
Output too large (49.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bqgyffl14.txt

Preview (start and end):
commit 74e023a25014f9510742a4aaa52f86b8b8bbd205
Author: Dev <dev@localhost>
Date:   Tue Dec 22 17:29:22 2026 +0000

    Make sharing an invitation that the recipient accepts
    
    POST /items/{id}/shares now creates a pending invitation lasting 14 days,
    which gives no access until accepted. Adds GET /invitations/ and
    POST /invitations/{item_id}/accept and /decline, two itemshare columns
    (migration 5b1e0f4a9c2d; existing shares stay accepted) and reworks the
[… 47.5KB omitted …]
+  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only (the frontend gets no invitation screens in this work): do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing. Change an existing test only where it asserts behaviour that a node now states differently (for example the fields of a share response, or access right after POST /shares). `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
   "verification": [
     {
       "kind": "command",
</persisted-output>
````
</details>

**4. Bash** 
````
git diff b42bb9d..HEAD -- backend/app packages
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (38.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/b6ga678sw.txt

Preview (start and end):
diff --git a/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..f30b81e
--- /dev/null
+++ b/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,34 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 5b1e0f4a9c2d
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 13:00:00.000000
+
+"""
[… 36.3KB omitted …]
   project_name = "{{ project_name }}",
   item_title = "{{ item_title }}",
   shared_by = "{{ shared_by }}",
+  expires_at = "{{ expires_at }}",
   link = "{{ link }}",
 }: ItemSharedProps) {
   return (
     <Layout
-      title={`${project_name} - Item shared with you`}
-      preview={`An item was shared with you on ${project_name}`}
+      title={`${project_name} - Invitation to an item`}
+      preview={`You have an invitation to an item on ${project_name}`}
       project_name={project_name}
     >
-      <Heading>An item was shared with you</Heading>
+      <Heading>You are invited to an item</Heading>
       <Text style={bodyTextStyle}>Hi,</Text>
       <Text style={bodyTextStyle}>
-        You have been given access to an item on {project_name}:
+        You have received an invitation to an item on {project_name}:
       </Text>
       <Callout>
         <Detail label="Item" value={item_title} />
-        <Detail label="Shared by" value={shared_by} />
+        <Detail label="Invited by" value={shared_by} />
+        <Detail label="Accept until" value={expires_at} />
       </Callout>
-      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
+      <Text style={bodyTextStyle}>
+        You can access the item only after accepting the invitation.
+      </Text>
       <LinkButton href={link}>Go to Dashboard</LinkButton>
       <Text style={supportingTextStyle}>
         Or copy and paste this link into your browser:
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bqgyffl14.txt",
 "allow_large": true
}
````
<details><summary>result, 53736 chars</summary>

````
1	commit 74e023a25014f9510742a4aaa52f86b8b8bbd205
2	Author: Dev <dev@localhost>
3	Date:   Tue Dec 22 17:29:22 2026 +0000
4	
5	    Make sharing an invitation that the recipient accepts
6	    
7	    POST /items/{id}/shares now creates a pending invitation lasting 14 days,
8	    which gives no access until accepted. Adds GET /invitations/ and
9	    POST /invitations/{item_id}/accept and /decline, two itemshare columns
10	    (migration 5b1e0f4a9c2d; existing shares stay accepted) and reworks the
11	    share email into an invitation.
12	    
13	    Spec: DATA-03, DATA-04, ITEM-06, ITEM-07, ITEM-08, ITEM-09, MANAGE-01,
14	    MANAGE-02, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MANAGE-08, MAIL-01,
15	    MAIL-02, INVITE-01, INVITE-02, INVITE-03, INVITE-04
16	    
17	    Open decisions:
18	    - The mail task receives expires_at as a datetime, alternative: a preformatted string; DEC-MAIL said "plain strings" and now says "plain values" (DEC-MAIL).
19	    
20	    Co-Authored-By: <model> <noreply@anthropic.com>
21	
22	commit 25bec0470a70360ddd5de3c74c646d2444482b52
23	Author: Dev <dev@localhost>
24	Date:   Tue Dec 22 17:19:11 2026 +0000
25	
26	    spec: sharing becomes an invitation
27	    
28	    Spec only: the named tests do not exist yet; the implementation makes them pass.
29	    
30	    Open decisions:
31	    - Posting again during an open invitation changes only the permission: same
32	      expiry and sender, no email.
33	    - Lapsed invitations are hidden from the owner; DELETE on one gives 404.
34	    - An invited person cannot DELETE a pending share (403); they decline.
35	    - Accept/decline without an open invitation: always 404 "Invitation not found".
36	    - Superusers keep the access their role gives, invited or not.
37	    - A deleted sender's invitations name the item owner as invited_by.
38	    - Migration downgrade deletes unaccepted invitations (DATA-03).
39	    - Email gives the deadline in UTC and links to the frontend, which has no
40	      accept screen (backend only).
41	    - New tests named in: DATA-03, DATA-04, ITEM-08, ITEM-09, MANAGE-02,
42	      MANAGE-05, MANAGE-08, INVITE-01..04; changed asserts in MANAGE-01,
43	      MANAGE-04, MAIL-01.
44	    
45	    Co-Authored-By: <model> <noreply@anthropic.com>
46	diff --git a/specgraph/graph.json b/specgraph/graph.json
47	index 9079aff..83cf067 100644
48	--- a/specgraph/graph.json
49	+++ b/specgraph/graph.json
50	@@ -140,6 +140,61 @@
51	       "id": "MAIL-02",
52	   
... [51236 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/b6ga678sw.txt",
 "allow_large": true
}
````
<details><summary>result, 39227 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
2	new file mode 100644
3	index 0000000..f30b81e
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
6	@@ -0,0 +1,34 @@
7	+"""Add invitation columns to itemshare
8	+
9	+Revision ID: 5b1e0f4a9c2d
10	+Revises: c7da77eb8a43
11	+Create Date: 2026-12-22 13:00:00.000000
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = '5b1e0f4a9c2d'
20	+down_revision = 'c7da77eb8a43'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    # Existing rows get NULL in both columns: they stay accepted shares
27	+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
28	+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
29	+    op.create_foreign_key(
30	+        'itemshare_invited_by_id_fkey', 'itemshare', 'user',
31	+        ['invited_by_id'], ['id'], ondelete='SET NULL'
32	+    )
33	+
34	+
35	+def downgrade():
36	+    # Without expires_at, unaccepted invitations would become effective shares
37	+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
38	+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
39	+    op.drop_column('itemshare', 'invited_by_id')
40	+    op.drop_column('itemshare', 'expires_at')
41	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
42	index 79b468f..6cdd0af 100644
43	--- a/backend/app/api/main.py
44	+++ b/backend/app/api/main.py
45	@@ -1,6 +1,6 @@
46	 from fastapi import APIRouter
47	 
48	-from app.api.routes import item_shares, items, login, private, users, utils
49	+from app.api.routes import invitations, item_shares, items, login, private, users, utils
50	 from app.core.config import settings
51	 
52	 api_router = APIRouter()
53	@@ -9,6 +9,7 @@ api_router.include_router(users.router)
54	 api_router.include_router(utils.router)
55	 api_router.include_router(items.router)
56	 api_router.include_router(item_shares.router)
57	+api_router.include_router(invitations.router)
58	 
59	 
60	 if settings.FASTAPI_ENV == "development":
61	diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
62	new file mode 100644
63	index 0000000..9df6de8
64	--- 
... [36727 more characters]
````
</details>

**7. Bash** 
````
ursus check --strict; ursus lint; grep -n "^from\|^import" backend/app/utils.py
ids="DATA-01 DATA-03 DATA-04 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 INVITE-01 INVITE-02 INVITE-03 INVITE-04 DM-SHARE DEC-ACCESS DEC-MAIL DOM-ACCESS DOM-INVITE POL-BACKEND"
ursus context $ids > /tmp/ctx.txt; wc -c /tmp/ctx.txt
for i in $ids SHARE SHARE-DATA SHARE-INVITE SHARE-ITEMS SHARE-MANAGE SHARE-MAIL; do echo "== $i: $(ursus affected $i | awk -F'\t' '{print $2}' | sort -u | tr '\n' ' ')"; done
cd backend && pytest -q 2>&1 | tail -15; mypy app | tail -3; ruff check app; ruff format app --check; which ty && ty check app | tail -3; alembic check
````
<details><summary>result, 5247 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 39 node(s))
1:import html
2:import logging
3:from dataclasses import dataclass
4:from datetime import UTC, datetime, timedelta
5:from pathlib import Path
6:from typing import Any
8:import emails
9:import jwt
10:from jinja2 import Template
11:from jwt.exceptions import InvalidTokenError
13:from app.core import security
14:from app.core.config import settings
37074 /tmp/ctx.txt
== DATA-01: 
== DATA-03: 
== DATA-04: 
== ITEM-06: 
== ITEM-07: 
== ITEM-08: 
== ITEM-09: 
== MAIL-01: 
== MAIL-02: 
== MANAGE-01: MAIL-01 MAIL-02 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 
== MANAGE-02: MAIL-01 
== MANAGE-04: MANAGE-07 
== MANAGE-05: MANAGE-06 MANAGE-07 MANAGE-08 
== MANAGE-06: 
== MANAGE-07: 
== MANAGE-08: 
== INVITE-01: DATA-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 
== INVITE-02: INVITE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 
== INVITE-03: INVITE-04 MANAGE-08 
== INVITE-04: 
== DM-SHARE: DATA-01 DATA-02 DATA-03 DATA-04 INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 
== DEC-ACCESS: INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 SHARE-INVITE SHARE-ITEMS SHARE-MANAGE 
== DEC-MAIL: MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 SHARE-MAIL SHARE-MANAGE 
== DOM-ACCESS: DATA-01 DATA-02 DATA-03 DATA-04 DM-SHARE INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 SHARE SHARE-DATA SHARE-INVITE SHARE-ITEMS SHARE-MAIL SHARE-MANAGE 
== DOM-INVITE: DATA-01 DATA-02 DATA-03 DATA-04 DM-SHARE INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MANAGE-08 SHARE SHARE-DATA SHARE-INVITE SHARE-ITEMS SHARE-MAIL SHARE-MANAGE 
== POL-BACKEND: DATA-01 DATA-02 DATA-03 DATA-04 DM-SHARE INVITE-01 INVITE-02 INVITE-03 INVITE-04 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 ITEM-08 ITEM-09 MAIL-01 MAIL-02 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 M
... [2747 more characters]
````
</details>

**8. Bash** 
````
cat /tmp/ctx.txt
````
<details><summary>result, 2235 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bd8ac8d1b.txt

Preview (start and end):
# DATA-01 [behavior]: Migration adds the share table and is reversible

{
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "Revision c7da77eb8a43 in app/alembic/versions/ has down_revision 'fe56fa70289e'.",
    "That revision only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": [
[… 34.3KB omitted …]
{
  "description": "The share table (accepted shares and invitations), its migrations and its lifetime."
}

Also contains, not part of this brief: DATA-02 (Shares disappear with the item or either account)

## SHARE [feature]: Share items with other users

{
  "description": "Owners invite other users to single items as view or edit; a share takes effect when the invited person accepts. Backend only (backend/); all paths are below /api/v1."
}

## SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Also contains, not part of this brief: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged)

## SHARE-MAIL [feature]: Share notification email

{
  "description": "The invitation email a person gets when an invitation is created for them."
}

## SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares, where the owner invites, lists, and ends or withdraws shares."
}

Also contains, not part of this brief: MANAGE-03 (Sharing with the owner or an unknown person is refused)

## SHARE-INVITE [feature]: Answering invitations

{
  "description": "Endpoints under /invitations where the invited person sees, accepts and declines invitations."
}
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for i in ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 MANAGE-03 MANAGE-06 MANAGE-07 DATA-02; do f=$(ls */$i.json); jq -c '{id,expectation,constraints,verification:[.verification[]|{command,asserts}]}' $f; done
````
<details><summary>result, 5921 chars</summary>

````
{"id":"ITEM-01","expectation":"When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.","constraints":null,"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit","asserts":["shares inserted directly as ItemShare rows","asserts 200, access view/edit","the existing test_read_item_not_enough_permissions covers the stranger"]}]}
{"id":"ITEM-02","expectation":"When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.","constraints":["The owner_id of the item does not change."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden","asserts":["the second re-reads the row and finds title and description unchanged"]}]}
{"id":"ITEM-03","expectation":"When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.","constraints":null,"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden","asserts":["for both permissions: 403, item row and ItemShare row still exist"]}]}
{"id":"ITEM-04","expectation":"Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.","constraints":["`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).","For lists, load the caller's shares for the page in one query, not one query per item."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field","asserts":["owner gets owner from POST, GET one, PUT and list","a recipient gets view/edit from GET one and list","a superuser gets owner on another user's item"]}]}
{"id":"ITEM-05","expectation":"When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole f
... [3421 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/tests; cat api/routes/test_invitations.py utils/share.py scripts/test_invitation_migration.py
````
<details><summary>result, 15677 chars</summary>

````
import uuid
from datetime import datetime, timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.models import Item, SharePermission, User, get_datetime_utc
from tests.utils.share import (
    add_invitation,
    add_share,
    headers_for,
    make_item,
    make_user,
    share_rows,
    shares_of,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"
INVITATIONS = f"{settings.API_V1_STR}/invitations"


def list_invitations(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{INVITATIONS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def answer(
    client: TestClient, headers: dict[str, str], item_id: uuid.UUID, verb: str
) -> tuple[int, Any]:
    response = client.post(f"{INVITATIONS}/{item_id}/{verb}", headers=headers)
    return response.status_code, response.json()


def state(db: Session, item: Item) -> dict[uuid.UUID, tuple[str, datetime | None]]:
    return {
        user_id: (share.permission, share.expires_at)
        for user_id, share in share_rows(db, item).items()
    }


@pytest.mark.parametrize("is_superuser", [False, True])
def test_read_invitations(client: TestClient, db: Session, is_superuser: bool) -> None:
    user = make_user(db, is_superuser=is_superuser)
    headers = headers_for(client, db, user)
    item, _ = make_item(db)
    sender = make_user(db, is_superuser=True)
    expires_at = add_invitation(db, item, user, SharePermission.edit, invited_by=sender)
    # Somebody else's invitation to the same item and to another one
    add_invitation(db, item, make_user(db))
    add_invitation(db, make_item(db)[0], make_user(db))
    add_share(db, make_item(db)[0], user)
    add_invitation(db, make_item(db)[0], user, lapsed=True)

    content = list_invitations(client, headers)

    assert content["count"] == 1
    [invitation] = content["data"]
    assert datetime.fromisoformat(invitation.pop("expires_at")) == expires_at
    assert invitation == {
        "item_id": str(item.id),
        "item_title": item.title,
        "permission": "edit",
        "invited_by": sender.email,
    }

    # Title and sender email are the current ones
    item.title = "Renamed"
    sender.email = f"new-{sender.email}"
    db.add(item)
    db.add(sender)
    db.comm
... [13177 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; git diff b42bb9d..HEAD -- backend/tests/api/routes/test_item_shares.py; cat backend/tests/api/routes/test_item_shares.py
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (37.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bpuavb5bd.txt

Preview (start and end):
diff --git a/backend/tests/api/routes/test_item_shares.py b/backend/tests/api/routes/test_item_shares.py
index 0bd50d8..6f786f6 100644
--- a/backend/tests/api/routes/test_item_shares.py
+++ b/backend/tests/api/routes/test_item_shares.py
@@ -1,30 +1,39 @@
 import uuid
 from collections.abc import Generator
 from concurrent.futures import ThreadPoolExecutor
-from datetime import timedelta
+from datetime import UTC, datetime, timedelta
 from threading import Barrier
[… 35.4KB omitted …]
        'invited you to "<b>Tea</b> & biscuits"'
    )
    html_content = kwargs["html_content"]
    assert "<b>" not in html_content
    assert "&lt;b&gt;Tea&lt;/b&gt; &amp;" in html_content
    assert "&lt;b&gt;Bo&lt;/b&gt; &amp;" in html_content


@pytest.mark.parametrize(
    "failing",
    [
        "app.api.routes.item_shares.send_email",
        "app.api.routes.item_shares.generate_item_shared_email",
    ],
)
def test_share_email_failure_does_not_fail_share(
    client: TestClient, db: Session, failing: str
) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    headers = headers_for(client, db, owner)
    with patch(failing, side_effect=RuntimeError("boom")) as mock:
        response = client.post(
            shares_url(item), headers=headers, json=share_body(recipient)
        )
    mock.assert_called_once()
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view"}


def test_share_without_email_configured(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    item, owner = make_item(db)
    recipient = create_random_user(db)
    headers = headers_for(client, db, owner)
    with patch("app.core.config.settings.SMTP_HOST", None):
        response = client.post(
            shares_url(item), headers=headers, json=share_body(recipient)
        )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view"}
    send_email.assert_not_called()
</persisted-output>
````
</details>

All 137 tests and the static checks pass. I'm now comparing the node texts with the tests, then I'll run the before/after and mutation checks.


**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bpuavb5bd.txt",
 "allow_large": true
}
````
<details><summary>result, 42318 chars</summary>

````
1	diff --git a/backend/tests/api/routes/test_item_shares.py b/backend/tests/api/routes/test_item_shares.py
2	index 0bd50d8..6f786f6 100644
3	--- a/backend/tests/api/routes/test_item_shares.py
4	+++ b/backend/tests/api/routes/test_item_shares.py
5	@@ -1,30 +1,39 @@
6	 import uuid
7	 from collections.abc import Generator
8	 from concurrent.futures import ThreadPoolExecutor
9	-from datetime import timedelta
10	+from datetime import UTC, datetime, timedelta
11	 from threading import Barrier
12	 from unittest.mock import MagicMock, patch
13	 
14	 import pytest
15	 from fastapi.testclient import TestClient
16	-from sqlmodel import Session, select
17	+from sqlmodel import Session
18	 
19	 from app import crud
20	 from app.core.config import settings
21	 from app.core.db import engine
22	 from app.models import (
23	+    INVITATION_LIFETIME,
24	     Item,
25	     ItemShare,
26	     SharePermission,
27	     User,
28	-    UserCreate,
29	     get_datetime_utc,
30	 )
31	-from tests.utils.item import create_random_item
32	-from tests.utils.user import authentication_token_from_email, create_random_user
33	-from tests.utils.utils import random_email, random_lower_string
34	+from tests.utils.share import (
35	+    add_invitation,
36	+    add_share,
37	+    headers_for,
38	+    make_item,
39	+    make_user,
40	+    share_rows,
41	+    shares_of,
42	+)
43	+from tests.utils.user import create_random_user
44	+from tests.utils.utils import random_email
45	 
46	 ITEMS = f"{settings.API_V1_STR}/items"
47	+INVITATIONS = f"{settings.API_V1_STR}/invitations"
48	 
49	 
50	 @pytest.fixture(autouse=True)
51	@@ -38,48 +47,6 @@ def send_email() -> Generator[MagicMock]:
52	         yield mock
53	 
54	 
55	-def make_user(
56	-    db: Session,
57	-    *,
58	-    full_name: str | None = None,
59	-    is_active: bool = True,
60	-    is_superuser: bool = False,
61	-) -> User:
62	-    user_in = UserCreate(
63	-        email=random_email(),
64	-        password=random_lower_string(),
65	-        full_name=full_name,
66	-        is_active=is_active,
67	-        is_superuser=is_superuser,
68	-    )
69	-    return crud.create_user(session=db, user_create=user_in)
70	-
71	-
72	-def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
73	-    return authentication_token_from_email(client=client, email=user.email, db=db)
74	-
75	-
76	-def make_item(db: Session) -> tuple[Item, User]:
77	-    item = create_random_item(db)
78	-    return item, db.get_one(User, item.owner_id)
79	-
... [39818 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/3e2ff42f-623e-4d92-96f7-e0ff2d99416c/tool-results/bd8ac8d1b.txt",
 "allow_large": true
}
````
<details><summary>result, 39458 chars</summary>

````
1	# DATA-01 [behavior]: Migration adds the share table and is reversible
2	
3	{
4	  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
5	  "constraints": [
6	    "Revision c7da77eb8a43 in app/alembic/versions/ has down_revision 'fe56fa70289e'.",
7	    "That revision only creates and drops itemshare; existing tables and rows are not altered."
8	  ],
9	  "verification": [
10	    {
11	      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
12	    }
13	  ]
14	}
15	
16	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
17	Depends on: DM-SHARE
18	Within: SHARE-DATA, SHARE (2 hops)
19	
20	# DATA-03 [behavior]: Invitation migration keeps every existing share
21	
22	{
23	  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every share stays in effect as accepted (expires_at NULL) with nothing for anyone to do.",
24	  "verification": [
25	    {
26	      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_existing_shares_stay_accepted tests/scripts/test_invitation_migration.py::test_downgrade_drops_unaccepted",
27	      "asserts": [
28	        "a row inserted by SQL at c7da77eb8a43 is unchanged after upgrade, with expires_at and invited_by_id NULL",
29	        "downgrade to c7da77eb8a43 with one accepted, one pending and one lapsed row keeps only the accepted one, and upgrading again succeeds"
30	      ]
31	    }
32	  ],
33	  "constraints": [
34	    "One new Alembic revision with down_revision 'c7da77eb8a43' adds the two nullable columns and the foreign key, without server default and without backfill.",
35	    "Decision: downgrade first deletes every row with expires_at not NULL, then drops the columns; otherwise unanswered invitations would turn into effective shares.",
36	    "The tests run `alembic` as a subprocess, commit the session-wide `db` session first (its open transaction would block ALTER TABLE), and upgrade to head again in a `finally`."
37	  ]
38	}
39	
40	Rules: POL-BACKEND [inherited], DOM-ACCESS
... [36958 more characters]
````
</details>

**14. Bash** 
````
cat > /work/handoff/mutate.py <<'EOF'
import subprocess, pathlib, re
B = pathlib.Path("/work/full-stack-fastapi-template/backend")
C, I, S, L, M, U = ("app/crud.py", "app/api/routes/invitations.py", "app/api/routes/item_shares.py",
                    "app/api/routes/items.py", "app/models.py", "app/utils.py")
MIG = "app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py"
T, H, G = "tests/api/routes/test_invitations.py::", "tests/api/routes/test_item_shares.py::", "tests/scripts/test_invitation_migration.py::"
v = {
 "INV01": [T+"test_read_invitations", T+"test_read_invitations_paging"],
 "INV02": [T+"test_accept_invitation"], "INV03": [T+"test_decline_invitation"],
 "INV04": [T+"test_answer_without_open_invitation"],
 "IT06": ["tests/api/routes/test_items_sharing.py::test_list_items_scope_shared"],
 "IT07": ["tests/api/routes/test_items_sharing.py::test_list_items_scope_all"],
 "IT08": [T+"test_unaccepted_invitation_gives_no_access"], "IT09": [T+"test_unaccepted_invitation_not_listed"],
 "M01": [H+"test_create_share", H+"test_create_share_as_superuser", H+"test_create_share_invalid_body"],
 "M02": [H+"test_create_share_again_updates_permission", H+"test_update_pending_invitation", H+"test_concurrent_first_shares_insert_once"],
 "M04": [H+"test_read_shares", H+"test_read_shares_paging"],
 "M05": [H+"test_delete_share", H+"test_delete_share_not_found", H+"test_withdraw_invitation"],
 "M08": [H+"test_invite_again"],
 "MAIL": [H+"test_share_email_sent_on_first_share_only", H+"test_share_email_escapes_html"],
 "D03": [G+"test_existing_shares_stay_accepted", G+"test_downgrade_drops_unaccepted"],
 "D04": [T+"test_inviter_account_deleted"],
 "ALL": ["tests"],
}
F = "col(ItemShare.user_id) == current_user.id,\n        crud.is_open_invitation(get_datetime_utc()),"
muts = [
 ("INV01","other users' rows",I,F,"crud.is_open_invitation(get_datetime_utc()),"),
 ("INV01","accepted+lapsed filter",I,F,"col(ItemShare.user_id) == current_user.id,"),
 ("INV01","lapsed included",I,F,"col(ItemShare.user_id) == current_user.id,\n        col(ItemShare.expires_at).is_not(None),"),
 ("INV01","invited_by=owner",I,"func.coalesce(col(sender.email), col(owner.email))","col(owner.email)"),
 ("INV01","order asc",I,"col(ItemShare.created_at).desc()","col(ItemShare.created_at).asc()"),
 ("INV01","tie desc",I,"col(ItemShare.item_id))\n","col(ItemShare.item_id).desc())\n"),
 ("INV01","default limit 1",I,"limit: int = 100","limit: int = 1"),
 ("INV02","accept changes permission",C,".values(expires_at=None)",".values(expires_at=None, permission=SharePermission.view)"),
 ("INV02","accept lapsed",C,"is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)","col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)"),
 ("INV03","decline all users",C,"col(ItemShare.user_id) == user_id,\n            is_open_invitation(get_datetime_utc()),\n        )\n        .returning","is_open_invitation(get_datetime_utc()),\n      
... [3217 more characters]
````
<details><summary>result, 5931 chars</summary>

````
INV01 other users' rows matches=1 killed rc=1 | 3 failed in 3.93s | E       assert 3 == 1 ; E       assert 6 == 1
INV01 accepted+lapsed filter matches=1 killed rc=1 | 2 failed, 1 passed in 4.04s | E       pydantic_core._pydantic_core.ValidationError: 1 validation error for InvitationPublic ; E       expires_at
INV01 lapsed included matches=1 killed rc=1 | 2 failed, 1 passed in 3.91s | E       assert 2 == 1 ; E       assert 2 == 1
INV01 invited_by=owner matches=1 killed rc=1 | 2 failed, 1 passed in 3.96s | E       AssertionError: assert {'item_id': '...kqvehozj.com'} == {'item_id': '...drbpxdaz.com'} ; E         
INV01 order asc matches=1 killed rc=1 | 1 failed, 2 passed in 2.83s | E           AssertionError: assert ['794cbf0c-14...29d4413be2a4'] == ['0f9d9e88-f7...4c649e5362b7'] ; E             
INV01 tie desc matches=2 killed rc=1 | 3 failed in 3.33s | E           psycopg.errors.SyntaxError: syntax error at or near "DESC" ; E           LINE 2: ...temshare JOIN item ON item.id = itemshare.item_id DESC JOIN ...
INV01 default limit 1 matches=1 SURVIVED | 3 passed in 2.60s | 
INV02 accept changes permission matches=1 killed rc=1 | 1 failed, 1 passed in 1.80s | E       AssertionError: assert {UUID('c1ae25...'view', None)} == {UUID('c1ae25...edit'>, None)} ; E         
INV02 accept lapsed matches=1 SURVIVED | 2 passed in 1.92s | 
INV03 decline all users matches=1 killed rc=1 | 1 failed in 0.86s | E       AssertionError: assert [] == [UUID('334318...673855d3d85')] ; E         
INV04 decline removes accepted matches=1 killed rc=1 | 1 failed, 13 passed in 8.78s | E       AssertionError: assert (200, {'messa...on declined'}) == (404, {'detai...n not found'}) ; E         
INV04 accept lapsed matches=1 killed rc=1 | 1 failed, 13 passed in 8.79s | E       AssertionError: assert (200, {'messa...on accepted'}) == (404, {'detai...n not found'}) ; E         
IT06 pending listed matches=1 SURVIVED | 1 passed in 1.19s | 
IT07 pending listed matches=1 SURVIVED | 2 passed in 1.78s | 
IT09 pending listed matches=1 killed rc=1 | 1 failed in 1.07s | E           AssertionError: assert (3, ['88e6d36...1ca155aaaab']) == (1, ['88e6d36...1ca155aaaab']) ; E             
IT08 pending grants access matches=1 killed rc=1 | 4 failed in 3.27s | E           assert 200 == 403 ; E            +  where 200 = <Response [200 OK]>.status_code
M01 lifetime 7 days matches=1 SURVIVED | 7 passed in 2.91s | 
ALL lifetime 7 days, whole suite matches=1 SURVIVED | 137 passed in 72.28s (0:01:12) | 
M01 inv
... [3431 more characters]
````
</details>

**15. Bash** 
````
python - <<'EOF'
import re
s = open('/work/handoff/mutate.py').read()
s = s[:s.index('muts = [')] + '''muts = [
 ("INV01","tie desc",I,"col(ItemShare.item_id))\\n        .offset","col(ItemShare.item_id).desc())\\n        .offset"),
 ("M04","tie desc",S,"col(ItemShare.user_id))\\n            .offset","col(ItemShare.user_id).desc())\\n            .offset"),
 ("M04","tie desc b",S,"col(ItemShare.user_id))\\n        .offset","col(ItemShare.user_id).desc())\\n        .offset"),
]
''' + s[s.index('for node, label'):]
open('/work/handoff/mutate2.py','w').write(s)
EOF
python /work/handoff/mutate2.py
cd backend
python -c "from sqlalchemy import text; from app.core.db import engine; print(engine.connect().execute(text('show timezone')).scalar())" 2>&1 | tail -1
M="pytest -q -p no:warnings tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only"
echo "original, PGTZ=Asia/Tokyo"; PGTZ=Asia/Tokyo $M | tail -1
sed -i 's/expires_at\.astimezone(UTC)\.strftime/expires_at.strftime/' app/utils.py
echo "mutant, PGTZ=Asia/Tokyo"; PGTZ=Asia/Tokyo $M | tail -1; git checkout app/utils.py
echo "--- ITEM-06/07 before/after: app behaviour files at base"
git checkout b42bb9d -- app/api app/crud.py app/models.py app/utils.py app/email-templates
rm -f app/api/routes/invitations.py
pytest -q -p no:warnings tests/api/routes/test_items_sharing.py::test_list_items_scope_shared tests/api/routes/test_items_sharing.py::test_list_items_scope_all | tail -1
pytest -q -p no:warnings tests/api/routes/test_invitations.py 2>&1 | grep -m2 -i importerror
git checkout HEAD -- app; git status --short
echo "--- DM-SHARE / DATA-01"
alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1 && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert {f.parent.name: f.ondelete for f in t.foreign_keys}=={'item_id':'CASCADE','user_id':'CASCADE','invited_by_id':'SET NULL'}; assert t.c.expires_at.nullable and t.c.invited_by_id.nullable and t.c.expires_at.type.timezone" 2>/dev/null && echo DM-OK
alembic downgrade fe56fa70289e >/dev/null 2>&1 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" 2>/dev/null && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; alembic current 2>&1 | tail -1
cd ..; grep -rnE "ItemShare\b|owner_id ==|owner_id !=|is_superuser" backend/app/api/routes backend/app/crud.py; which bun; ls node_modules packages/react-email/node_modules 2>/dev/null | head -3
````
<details><summary>result, 4517 chars</summary>

````
INV01 tie desc matches=1 killed rc=1 | 1 failed, 2 passed in 3.35s | E           AssertionError: assert ['afa626bb-e1...86a142ccc638'] == ['7afa1316-34...b48953edc2e7'] ; E             
M04 tie desc PATTERN MISSING
M04 tie desc b matches=1 killed rc=1 | 1 failed, 1 passed in 1.75s | E           AssertionError: assert ['c7f4a116-82...5a23e9dea034'] == ['be42a8e7-65...75704e664040'] ; E             
Etc/UTC
original, PGTZ=Asia/Tokyo
2 passed in 2.31s
mutant, PGTZ=Asia/Tokyo
2 failed in 1.62s
Updated 1 path from the index
--- ITEM-06/07 before/after: app behaviour files at base
3 passed in 3.09s
ImportError while importing test module '/work/full-stack-fastapi-template/backend/tests/api/routes/test_invitations.py'.
E   ImportError: cannot import name 'INVITATION_LIFETIME' from 'app.models' (/work/full-stack-fastapi-template/backend/app/models.py)
--- DM-SHARE / DATA-01
No new upgrade operations detected.
DM-OK
No new upgrade operations detected.
5b1e0f4a9c2d (head)
backend/app/api/routes/users.py:137:    if current_user.is_superuser:
backend/app/api/routes/users.py:172:    if not current_user.is_superuser:
backend/app/api/routes/item_shares.py:15:    ItemShare,
backend/app/api/routes/item_shares.py:138:        col(ItemShare.item_id) == id,
backend/app/api/routes/item_shares.py:141:    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
backend/app/api/routes/item_shares.py:144:        select(ItemShare, col(User.email))
backend/app/api/routes/item_shares.py:145:        .join(User, col(User.id) == col(ItemShare.user_id))
backend/app/api/routes/item_shares.py:147:        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.user_id))
backend/app/api/routes/items.py:15:    ItemShare,
backend/app/api/routes/items.py:45:        col(ItemShare.item_id) == col(Item.id),
backend/app/api/routes/items.py:46:        col(ItemShare.user_id) == current_user.id,
backend/app/api/routes/items.py:54:    elif not current_user.is_superuser:
backend/app/api/routes/invitations.py:14:    ItemShare,
backend/app/api/routes/invitations.py:34:        col(ItemShare.user_id) == current_user.id,
backend/app/api/routes/invitations.py:37:    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
backend/app/api/routes/invitations.py:45:        select(ItemShare, col(Item.title), invited_by)
backend/app/api/routes/invitations.py:46:        .join(Item, col(Item.id) == col(ItemShare.item_id))
backend/app/api/routes/invitations.py:48:        .ou
... [2017 more characters]
````
</details>

**16. Bash** 
````
rm /work/handoff/mutate.py /work/handoff/mutate2.py && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Minor. Skill, weak-verification.** A node's own verification passed with a stated property broken, but a sibling node's test catches it (ITEM-06/07 via ITEM-09, INVITE-02 via INVITE-04). Step 3 says to judge per node; step 5 says "a property the node states can break unnoticed". Wanted: a rule for whether "unnoticed" means by this node's verification or by any. Did: reported them as findings, marked as caught elsewhere, and did not rest the verdict on them.
- **Minor. Skill, before/after check.** The new tests import a helper module that imports a new constant (`INVITATION_LIFETIME`), so most before/after runs end in an ImportError, which the skill says shows nothing. Did: ran it only for ITEM-06/07 (unchanged tests) and relied on mutation checks for the rest.
- **Minor. `ursus affected`.** For rules near the top (DOM-ACCESS, DOM-INVITE, POL-BACKEND) it lists almost the whole graph, so it does not narrow what to review. Wanted: a way to see only reached nodes not touched in a git range. Did: compared the lists with the diff by hand.
EOF
git status --short; cd backend && alembic current 2>&1 | tail -1
````
<details><summary>result, 19 chars</summary>

````
5b1e0f4a9c2d (head)
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && grep -n "INVITATION_LIFETIME =" backend/app/models.py; grep -n "astimezone" backend/app/utils.py; grep -n "limit: int" backend/app/api/routes/invitations.py; grep -n "crud.is_accepted_share" backend/app/api/routes/items.py; grep -n "is_open_invitation(get" backend/app/crud.py; grep -n "def assert_new_expiry" -A7 backend/tests/api/routes/test_item_shares.py | head -3; grep -n "def test_list_items_scope" backend/tests/api/routes/test_items_sharing.py; git status --short
````
<details><summary>result, 612 chars</summary>

````
14:INVITATION_LIFETIME = timedelta(days=14)
118:            "expires_at": expires_at.astimezone(UTC).strftime("%Y-%m-%d %H:%M UTC"),
28:    limit: int = 100,
47:        crud.is_accepted_share(),
231:            is_open_invitation(get_datetime_utc()),
252:            is_open_invitation(get_datetime_utc()),
58:def assert_new_expiry(value: str | datetime, before: datetime) -> None:
59-    """The expiry lies one lifetime after a moment between `before` and now."""
60-    if isinstance(value, str):
306:def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
342:def test_list_items_scope_all(
````
</details>

**Verdict: incoherent.** I found no place where the code does something different from what a node says. The problem is verification: some stated properties can be broken while the node's check still passes, including the 14-day invitation lifetime.

I reviewed `b42bb9d..HEAD` (commits `25bec04` and `74e023a`) as one change. On the unchanged code, all 137 tests pass, as do `mypy`, `ty`, `ruff` and `alembic check`. `ursus check --strict` and `ursus lint` report nothing.

## Findings

All are `weak-verification`. "Survives" means I broke the property in the code and the node's own verification still passed.

| # | Node | Where | Evidence | Caught by another node's test? |
|---|---|---|---|---|
| 1 | DOM-INVITE, MANAGE-01 (also MANAGE-08) | `backend/app/models.py:14`, `backend/tests/api/routes/test_item_shares.py:58` | Changing `timedelta(days=14)` to `days=7` survives MANAGE-01's verification **and the whole suite (137 passed)**. The tests compute the expected expiry from `INVITATION_LIFETIME` itself, so nothing checks for 14 days. | **No** |
| 2 | MAIL-01 | `backend/app/utils.py:118` | The node says the deadline is in UTC. Removing `.astimezone(UTC)` survives, because the database session runs in `Etc/UTC`. With `PGTZ=Asia/Tokyo`, the original code passes and the broken code fails. | **No** (under the current database setting) |
| 3 | INVITE-01 | `backend/app/api/routes/invitations.py:28` | The node says `limit` defaults to 100. Changing it to 1 survives: the listing test has one invitation, and the paging test always passes `limit`. The node's `asserts` don't list the default either. | **No** (only INVITE-01's tests were run against it) |
| 4 | ITEM-06, ITEM-07 | `backend/app/api/routes/items.py:47` | Both now say "accepted share". Removing `crud.is_accepted_share()` survives both verifications. With the app code put back to the base version, they also still pass (3 passed). Their tests create no pending invitation. | Yes, ITEM-09 |
| 5 | INVITE-02 | `backend/app/crud.py:231` | The node says a lapsed invitation can never be accepted. Letting accept take lapsed ones survives `test_accept_invitation`. | Yes, INVITE-04 |

## Suggested fixes
1. Assert a literal `timedelta(days=14)` in `test_create_share`.
2. In the email test, run the database session in a non-UTC time zone, or call the email generator with a non-UTC `expires_at`.
3. Call `GET /invitations/` without `limit` with enough rows to tell the default apart. Checking for exactly 100 needs 101 rows.
4. Add a pending invitation to the ITEM-06 and ITEM-07 tests, or add ITEM-09's test to their verification.
5. Add INVITE-04's test to INVITE-02's verification.

## What else I checked
- **Mutation checks:** the other properties I broke were caught, including filtering, ordering, sender fallback, re-inviting, withdrawal, email escaping and migration downgrade.
- **Before/after:** this only says something for ITEM-06 and ITEM-07. The new invitation tests fail to import on the old code, which proves nothing either way.
- **Unchanged nodes:** ITEM-01 to 05, MANAGE-03, 06 and 07, MAIL-02 and DATA-02 still agree with the code, reading "share" as "accepted share" as DOM-ACCESS now says.
- **Decisions:** the ones listed in the spec commit are all recorded in nodes.

## Minor note, not part of the verdict
POL-BACKEND says to change an existing test only where the asserted behaviour changed. `test_item_shares.py` also had its helpers moved to `tests/utils/share.py`. No assertion changed because of the move.

## Not checked
- I did not re-export the email template with `bun`, since the email package has no installed dependencies. I only compared the `.tsx` and `.html` text by reading them.
- I did not break MANAGE-02's rule that a permission update cannot undo an acceptance happening at the same time. The code writes only the permission column, but no test exercises that race.

The repository is as I found it, and the database is back at head. The work log is in `/work/handoff/worklog.md`.
