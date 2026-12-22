# 1 / skill


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git status --short; git log --oneline 2d135e0..HEAD; git diff --stat 2d135e0..HEAD
````
<details><summary>result, 6632 chars</summary>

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
... [4132 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git diff 2d135e0..HEAD -- specgraph
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/28ba2ec0-f885-4a51-8081-573300d5c1fd/tool-results/bo8lg06y3.txt

Preview (first 2KB):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 9079aff..2dac7be 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -140,6 +140,51 @@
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
+      "id": "DEC-INVITE",
+      "path": "nodes/decisions/DEC-INVITE.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "INV-01",
+      "path": "nodes/behaviors/INV-01.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "INV-02",
+      "path": "nodes/behaviors/INV-02.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "INV-03",
+      "path": "nodes/behaviors/INV-03.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "DATA-03",
+      "path": "nodes/behaviors/DATA-03.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "ITEM-08",
+      "path": "nodes/behaviors/ITEM-08.json",
+      "expectedType": "behavior"
+    },
+    {
+      "id": "MANAGE-08",
+      "path": "nodes/behaviors/MANAGE-08.json",
+      "expectedType": "behavior"
     }
   ]
 }
diff --git a/specgraph/nodes/behaviors/DATA-01.json b/specgraph/nodes/behaviors/DATA-01.json
index 144bf9c..7d07dfa 100644
--- a/specgraph/nodes/behaviors/DATA-01.json
+++ b/specgraph/nodes/behaviors/DATA-01.json
@@ -4,8 +4,8 @@
   "title": "Migration adds the share table and is reversible",
   "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
   "constraints": [
-    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; git diff 2d135e0..HEAD -- backend/app packages; git log 2d135e0..HEAD --format='%h %s%n%b'
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/28ba2ec0-f885-4a51-8081-573300d5c1fd/tool-results/b5sd8b82w.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..3fc4dda
--- /dev/null
+++ b/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,31 @@
+"""Add invitation columns to itemshare
+
+Revision ID: a3f1c9d27b54
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 14:00:00.000000
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'a3f1c9d27b54'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing rows get NULL in both, so they stay accepted shares
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Older code would treat pending invitations, lapsed ones too, as access
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
+    op.drop_column('itemshare', 'invited_by_id')
+    op.drop_column('itemshare', 'expires_at')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..868cb83 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import (
+    invitations,
+    item_shares,
+    items,
+    login,
+    private,
+    users,
+    utils,
+)
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +17,7 @@ api_router.include_router(users.router)
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/cli.md; cat /opt/ursus/docs/edge-types.md
````
<details><summary>result, 24678 chars</summary>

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
... [22178 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/28ba2ec0-f885-4a51-8081-573300d5c1fd/tool-results/bo8lg06y3.txt"
}
````
<details><summary>result, 47940 chars</summary>

````
1	diff --git a/specgraph/graph.json b/specgraph/graph.json
2	index 9079aff..2dac7be 100644
3	--- a/specgraph/graph.json
4	+++ b/specgraph/graph.json
5	@@ -140,6 +140,51 @@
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
21	+      "id": "DEC-INVITE",
22	+      "path": "nodes/decisions/DEC-INVITE.json",
23	+      "expectedType": "decision"
24	+    },
25	+    {
26	+      "id": "INV-01",
27	+      "path": "nodes/behaviors/INV-01.json",
28	+      "expectedType": "behavior"
29	+    },
30	+    {
31	+      "id": "INV-02",
32	+      "path": "nodes/behaviors/INV-02.json",
33	+      "expectedType": "behavior"
34	+    },
35	+    {
36	+      "id": "INV-03",
37	+      "path": "nodes/behaviors/INV-03.json",
38	+      "expectedType": "behavior"
39	+    },
40	+    {
41	+      "id": "DATA-03",
42	+      "path": "nodes/behaviors/DATA-03.json",
43	+      "expectedType": "behavior"
44	+    },
45	+    {
46	+      "id": "ITEM-08",
47	+      "path": "nodes/behaviors/ITEM-08.json",
48	+      "expectedType": "behavior"
49	+    },
50	+    {
51	+      "id": "MANAGE-08",
52	+      "path": "nodes/behaviors/MANAGE-08.json",
53	+      "expectedType": "behavior"
54	     }
55	   ]
56	 }
57	diff --git a/specgraph/nodes/behaviors/DATA-01.json b/specgraph/nodes/behaviors/DATA-01.json
58	index 144bf9c..7d07dfa 100644
59	--- a/specgraph/nodes/behaviors/DATA-01.json
60	+++ b/specgraph/nodes/behaviors/DATA-01.json
61	@@ -4,8 +4,8 @@
62	   "title": "Migration adds the share table and is reversible",
63	   "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
64	   "constraints": [
65	-    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
66	-    "The migration only creates and drops itemshare; existing tables and rows are not altered."
67	+    "This is revision c7da77eb8a43 (down_revision 'fe56fa70289e'), which exists already; do not edit it. Later changes to itemshare are revisions of their own.",
68	+    "It only creates and drops itemshare; existing tables and row
... [45440 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/28ba2ec0-f885-4a51-8081-573300d5c1fd/tool-results/b5sd8b82w.txt"
}
````
<details><summary>result, 41417 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
2	new file mode 100644
3	index 0000000..3fc4dda
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
6	@@ -0,0 +1,31 @@
7	+"""Add invitation columns to itemshare
8	+
9	+Revision ID: a3f1c9d27b54
10	+Revises: c7da77eb8a43
11	+Create Date: 2026-12-22 14:00:00.000000
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = 'a3f1c9d27b54'
20	+down_revision = 'c7da77eb8a43'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    # Existing rows get NULL in both, so they stay accepted shares
27	+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
28	+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
29	+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
30	+
31	+
32	+def downgrade():
33	+    # Older code would treat pending invitations, lapsed ones too, as access
34	+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
35	+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
36	+    op.drop_column('itemshare', 'invited_by_id')
37	+    op.drop_column('itemshare', 'expires_at')
38	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
39	index 79b468f..868cb83 100644
40	--- a/backend/app/api/main.py
41	+++ b/backend/app/api/main.py
42	@@ -1,6 +1,14 @@
43	 from fastapi import APIRouter
44	 
45	-from app.api.routes import item_shares, items, login, private, users, utils
46	+from app.api.routes import (
47	+    invitations,
48	+    item_shares,
49	+    items,
50	+    login,
51	+    private,
52	+    users,
53	+    utils,
54	+)
55	 from app.core.config import settings
56	 
57	 api_router = APIRouter()
58	@@ -9,6 +17,7 @@ api_router.include_router(users.router)
59	 api_router.include_router(utils.router)
60	 api_router.include_router(items.router)
61	 api_router.include_router(item_shares.router)
62	+api_router.include_router(invitations.router)
63	 
64	 
65	 if settings.FASTAPI_ENV == "development":
66	diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
67	new file mode 100644
68	inde
... [38917 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; IDS="DATA-01 DATA-03 DEC-ACCESS DEC-INVITE DEC-MAIL DM-SHARE DOM-ACCESS DOM-INVITE INV-01 INV-02 INV-03 ITEM-08 MAIL-01 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-08 POL-BACKEND SHARE SHARE-INVITE"; for i in $IDS; do echo "== $i"; ursus affected $i | awk -F'\t' '{printf "%s:%s ",$1,$2}'; echo; done; ursus check --strict; ursus lint; ursus context $IDS | wc -c
````
<details><summary>result, 4510 chars</summary>

````
== DATA-01

== DATA-03

== DEC-ACCESS
constrained:SHARE-ITEMS constrained:SHARE-MANAGE constrained:ITEM-01 constrained:ITEM-02 constrained:ITEM-03 constrained:ITEM-04 constrained:ITEM-05 constrained:ITEM-06 constrained:ITEM-07 constrained:MANAGE-01 constrained:MANAGE-02 constrained:MANAGE-03 constrained:MANAGE-04 constrained:MANAGE-05 constrained:MANAGE-06 constrained:MANAGE-07 constrained:ITEM-08 constrained:MANAGE-08 
== DEC-INVITE
constrained:SHARE constrained:SHARE-DATA constrained:SHARE-ITEMS constrained:SHARE-MANAGE constrained:SHARE-MAIL constrained:DM-SHARE constrained:DATA-01 constrained:DATA-02 constrained:ITEM-01 constrained:ITEM-02 constrained:ITEM-03 constrained:ITEM-04 constrained:ITEM-05 constrained:ITEM-06 constrained:ITEM-07 constrained:MANAGE-01 constrained:MANAGE-02 constrained:MANAGE-03 constrained:MANAGE-04 constrained:MANAGE-05 constrained:MANAGE-06 constrained:MANAGE-07 constrained:MAIL-01 constrained:MAIL-02 constrained:SHARE-INVITE constrained:DOM-INVITE constrained:INV-01 constrained:INV-02 constrained:INV-03 constrained:DATA-03 constrained:ITEM-08 constrained:MANAGE-08 
== DEC-MAIL
constrained:SHARE-MAIL constrained:MAIL-01 constrained:MAIL-02 constrained:SHARE-INVITE constrained:DOM-INVITE constrained:DEC-INVITE constrained:INV-01 constrained:INV-02 constrained:INV-03 
== DM-SHARE
dependents:DATA-01 dependents:DATA-02 dependents:DATA-03 dependents:ITEM-01 dependents:ITEM-02 dependents:ITEM-03 dependents:ITEM-04 dependents:ITEM-05 dependents:ITEM-06 dependents:ITEM-07 dependents:ITEM-08 dependents:MANAGE-01 dependents:INV-01 dependents:MAIL-02 dependents:MANAGE-02 dependents:MANAGE-03 dependents:MANAGE-04 dependents:MANAGE-05 dependents:MANAGE-08 dependents:INV-02 dependents:INV-03 dependents:MAIL-01 dependents:MANAGE-06 dependents:MANAGE-07 
== DOM-ACCESS
constrained:SHARE constrained:SHARE-DATA constrained:SHARE-ITEMS constrained:SHARE-MANAGE constrained:SHARE-MAIL constrained:DM-SHARE constrained:DATA-01 constrained:DATA-02 constrained:ITEM-01 constrained:ITEM-02 constrained:ITEM-03 constrained:ITEM-04 constrained:ITEM-05 constrained:ITEM-06 constrained:ITEM-07 constrained:MANAGE-01 constrained:MANAGE-02 constrained:MANAGE-03 constrained:MANAGE-04 constrained:MANAGE-05 constrained:MANAGE-06 constrained:MANAGE-07 constrained:MAIL-01 constrained:MAIL-02 constrained:SHARE-INVITE constrained:DOM-INVITE constrained:DEC-INVITE constrained:INV-01 constrained:INV-02 constrained:INV-03 constrained:DATA-03 constrained:ITEM-08 constraine
... [2010 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; ls -R; for f in */{ITEM,MAIL,MANAGE,DATA}*.json policies/*.json decisions/*.json domain/*.json; do case $f in *INV*|*ITEM-08*|*MANAGE-0[12458]*|*MAIL-01*|*DATA-0[13]*|*POL-BACKEND*|*DOM-*|*DEC-ACCESS*|*DEC-INVITE*|*DEC-MAIL*) continue;; esac; echo "== $f"; jq -c 'del(.["$schema"])' $f; done; for f in decisions/DEC-ACCESS.json decisions/DEC-MAIL.json policies/POL-BACKEND.json; do echo "== $f"; jq -c '{verification,constraints,metadata}' $f; done
````
<details><summary>result, 11732 chars</summary>

````
.:
behaviors
data-models
decisions
domain
features
policies

./behaviors:
DATA-01.json
DATA-02.json
DATA-03.json
INV-01.json
INV-02.json
INV-03.json
ITEM-01.json
ITEM-02.json
ITEM-03.json
ITEM-04.json
ITEM-05.json
ITEM-06.json
ITEM-07.json
ITEM-08.json
MAIL-01.json
MAIL-02.json
MANAGE-01.json
MANAGE-02.json
MANAGE-03.json
MANAGE-04.json
MANAGE-05.json
MANAGE-06.json
MANAGE-07.json
MANAGE-08.json

./data-models:
DM-SHARE.json

./decisions:
DEC-ACCESS.json
DEC-INVITE.json
DEC-MAIL.json

./domain:
DOM-ACCESS.json
DOM-INVITE.json

./features:
SHARE-DATA.json
SHARE-INVITE.json
SHARE-ITEMS.json
SHARE-MAIL.json
SHARE-MANAGE.json
SHARE.json

./policies:
POL-BACKEND.json
== behaviors/ITEM-01.json
{"id":"ITEM-01","type":"behavior","title":"Shared users can read the item","expectation":"When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.","verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit","asserts":["shares inserted directly as ItemShare rows","asserts 200, access view/edit","the existing test_read_item_not_enough_permissions covers the stranger"]}],"links":{"depends_on":["DM-SHARE"]}}
== behaviors/ITEM-02.json
{"id":"ITEM-02","type":"behavior","title":"Edit permission allows changing the item","expectation":"When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.","verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden","asserts":["the second re-reads the row and finds title and description unchanged"]}],"constraints":["The owner_id of the item does not change."],"links":{"depends_on":["DM-SHARE"]}}
== behaviors/ITEM-03.json
{"id":"ITEM-03","type":"behavior","title":"Shared users cannot delete the item","expectation":"When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.","verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden","asserts":["for both permissions: 403, item row and ItemShare row still exist"]}],"links":{"depends_on":["DM-SHARE"]}}
== behaviors/ITEM-
... [9232 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; (pytest -q 2>&1 | tail -8); mypy app | tail -2; ty check app 2>&1 | tail -3; ruff check app | tail -2; ruff format app --check | tail -2; alembic check 2>&1 | tail -2; python -c "from app.models import ItemShare as S, Item; print(S.__table__.c.created_at.type.timezone, Item.__table__.c.created_at.type.timezone, S.__table__.c.created_at.nullable)"; grep -n "created_at" app/models.py app/alembic/versions/c7da*.py; grep -rn "ItemShare\b" app --include=*.py | grep -v alembic | grep -v "^app/models.py"; git status --short ..; psql "${DATABASE_URL/+psycopg/}" -c '\d itemshare'
````

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/scripts/test_invitation_migration.py; git diff 2d135e0..HEAD -- tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py
````

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_invitations.py
````
<details><summary>result, 5466 chars</summary>

````
tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change[lapsed]
tests/api/routes/test_invitations.py::test_decline_invitation_concurrent_accept
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='view', input_type=str])
    return self.__pydantic_serializer__.to_python(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
124 passed, 179 warnings in 56.36s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
True True False
app/models.py:55:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
app/models.py:62:    created_at: datetime | None = None
app/models.py:90:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
app/models.py:127:    created_at: datetime = Field(default_factory=get_datetime_utc)
app/models.py:175:    created_at: datetime | None = None
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:24:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
app/crud.py:16:    ItemShare,
app/crud.py:98:    return col(ItemShare.expires_at).is_(None)
app/crud.py:103:    return col(ItemShare.expires_at) > now
app/crud.py:112:    share = session.get(ItemShare, (item.id, user.id))
app/crud.py:126:    statement = select(ItemShare).where(
app/crud.py:127:        ItemShare.user_id == user.id,
app/crud.py:128:        col(ItemShare.item_id).in_([item.id for item in items]),
app/crud.py:159:        col(ItemShare.item_id) == item_id,
app/crud.py:160:        col(ItemShare.user_id) == user_id,
app/crud.py:171:            insert(ItemShare)
app/crud.py:174:            .returning(col(ItemShare.expires_at))
app/crud.py:177:            update(ItemShare)
app/crud.py:178:            .where(*is_this_row, col(ItemShare.expires_at) <= now)
app/crud.py:180:            .returning(col(ItemShare.expires_at))
app/crud.py:183:            update(ItemShare)
app/crud.py:186:            .returning(col(ItemShare.expires_at))
app/api/routes/item_shares.py:15:    ItemShare,
app/api/routes/item_shares.py:153:    filters = (col(ItemShare.item_id) == id, crud.is_current_share(get_datet
... [2966 more characters]
````
</details>
<details><summary>result, 23070 chars</summary>

````
import subprocess
import sys
import uuid
from pathlib import Path

from sqlalchemy import inspect, text
from sqlmodel import Session

from app.core.db import engine
from tests.utils.item import create_random_item
from tests.utils.user import create_random_user

BACKEND = Path(__file__).parents[2]
BEFORE = "c7da77eb8a43"
NEW_COLUMNS = {"expires_at", "invited_by_id"}


def alembic(*args: str) -> None:
    # A process of its own: env.py reconfigures logging
    subprocess.run([sys.executable, "-m", "alembic", *args], cwd=BACKEND, check=True)


def columns() -> set[str]:
    return {column["name"] for column in inspect(engine).get_columns("itemshare")}


def shares(item_id: uuid.UUID) -> dict[uuid.UUID, tuple[object, ...]]:
    statement = text("SELECT * FROM itemshare WHERE item_id = :item_id")
    with engine.connect() as connection:
        rows = connection.execute(statement, {"item_id": item_id}).mappings()
        return {
            row["user_id"]: (
                row["permission"],
                row.get("expires_at"),
                row.get("invited_by_id"),
            )
            for row in rows
        }


def test_invitation_migration(db: Session) -> None:
    item_id = create_random_item(db).id
    accepted, open_, lapsed = (create_random_user(db).id for _ in range(3))
    # An open transaction would block the ALTER TABLE
    db.commit()
    try:
        alembic("downgrade", BEFORE)
        with engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO itemshare (item_id, user_id, permission, created_at)"
                    " VALUES (:item_id, :user_id, 'edit', now())"
                ),
                {"item_id": item_id, "user_id": accepted},
            )

        alembic("upgrade", "head")
        assert shares(item_id) == {accepted: ("edit", None, None)}

        with engine.begin() as connection:
            for user_id, days in ((open_, 1), (lapsed, -1)):
                connection.execute(
                    text(
                        "INSERT INTO itemshare"
                        " (item_id, user_id, permission, created_at, expires_at)"
                        " VALUES (:item_id, :user_id, 'view', now(),"
                        " now() + make_interval(days => :days))"
                    ),
                    {"item_id": item_id, "user_id": user_id, "days": days},
                )
        assert set(shares(item_id)) == {accepted, open_, lapsed}

        alembic("
... [20570 more characters]
````
</details>
<details><summary>result, 13301 chars</summary>

````
import uuid
from collections.abc import Generator
from contextlib import contextmanager
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, col, delete, select, update

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
INVITATIONS = f"{settings.API_V1_STR}/invitations"
USERS = f"{settings.API_V1_STR}/users"
NOT_FOUND = {"detail": "Invitation not found"}


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    *,
    expires_in: timedelta | None = timedelta(days=3),
    created_at: datetime | None = None,
    invited_by: User | None = None,
    permission: SharePermission = SharePermission.view,
) -> datetime | None:
    """Add an open invitation; lapsed if `expires_in` < 0, accepted if None."""
    now = get_datetime_utc()
    expires_at = None if expires_in is None else now + expires_in
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            created_at=created_at or now,
            expires_at=expires_at,
            invited_
... [10801 more characters]
````
</details>

Tests, mypy, ty, ruff and `alembic check` all pass (124 tests). Next I'm breaking one stated property at a time to see whether each node's verification notices, restoring the code after each.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 25,45p app/utils.py; sed -n 100,140p app/utils.py; grep -rn "split()\|\\\\s+" app tests | head; grep -n "full_name" tests/api/routes/test_item_shares.py | head -20; sed -n 568,582p tests/api/routes/test_item_shares.py
````
<details><summary>result, 3272 chars</summary>

````
def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
            "link": settings.FRONTEND_HOST,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_item_shared_email(
    *, email_to: str, item_title: str, shared_by: str, expires_at: datetime
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {shared_by} invited you to "{item_title}"'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_shared.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "shared_by": html.escape(shared_by),
            "expires_at": expires_at.astimezone(UTC).strftime("%Y-%m-%d %H:%M UTC"),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_password_reset_token(email: str) -> str:
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> str | None:
app/utils.py:124:    return EmailData(html_content=html_content, subject=" ".join(subject.split()))
46:    full_name: str | None = None,
53:        full_name=full_name,
573:@pytest.mark.parametrize("full_name", ["Ada Lovelace", None])
575:    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
579:    caller = make_user(db, full_name=full_name, is_superuser=True)
582:    shared_by = f"{full_
... [772 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > ../.mut.py <<'EOF'
import json, subprocess, sys, re
def ver(n):
    import glob
    f = glob.glob(f"../specgraph/nodes/*/{n}.json")[0]
    return [v["command"].replace("cd backend && ","") for v in json.load(open(f))["verification"] if "command" in v]
C,I,S,IT,U="app/crud.py","app/api/routes/invitations.py","app/api/routes/item_shares.py","app/api/routes/items.py","app/utils.py"
M=[
("INV-01","order desc->asc",I,"col(ItemShare.created_at).desc(), col(ItemShare.item_id)","col(ItemShare.created_at), col(ItemShare.item_id)"),
("INV-01","tie item_id desc",I,".desc(), col(ItemShare.item_id))",".desc(), col(ItemShare.item_id).desc())"),
("INV-01","limit 101",I,"limit: int = 100","limit: int = 1000"),
("INV-01","lapsed listed",I,"        crud.is_open_invitation(get_datetime_utc()),\n    )\n    count","        col(ItemShare.expires_at).is_not(None),\n    )\n    count"),
("INV-01","owner fallback",I,"func.coalesce(col(inviter.email), col(owner.email))","col(owner.email)"),
("INV-02","no lapse cond",I,"        crud.is_open_invitation(get_datetime_utc()),\n    )\n\n\n@router","        col(ItemShare.expires_at).is_not(None),\n    )\n\n\n@router"),
("INV-02","non-atomic accept",I,"""    statement = (
        update(ItemShare)
        .where(*open_invitation_of(current_user.id, item_id))
""","""    if session.exec(select(ItemShare).where(*open_invitation_of(current_user.id, item_id))).first() is None:
        raise HTTPException(status_code=404, detail="Invitation not found")
    statement = (
        update(ItemShare)
        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == current_user.id)
"""),
("INV-03","non-atomic decline",I,"""    statement = (
        delete(ItemShare)
        .where(*open_invitation_of(current_user.id, item_id))
""","""    if session.exec(select(ItemShare).where(*open_invitation_of(current_user.id, item_id))).first() is None:
        raise HTTPException(status_code=404, detail="Invitation not found")
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == current_user.id)
"""),
("ITEM-08","get_item_access counts pending",C,"share if share and share.expires_at is None else None","share"),
("ITEM-08","get_item_accesses counts pending",C,"        is_accepted_share(),\n    )\n    permissions","    )\n    permissions"),
("ITEM-08","scope filter counts pending",IT,"        crud.is_accepted_share(),\n",""),
("MANAGE-01","13 days","app/models.py","timedelta(days=14)","timedelta(days=13)"),
("MANAGE-02","change resets created_at",C,".values(permission=permission)",".values(permission=permission, created_at=now)"),
("MANAGE-02","renew open too",C,"col(ItemShare.expires_at) <= now)",".__class__ and col(ItemShare.expires_at).is_not(None))"),
("MANAGE-04","lapsed listed",S,"crud.is_current_share(get_datetime_utc()))\n    count","True)\n    count"),
("MANAGE-05","delete lapsed",S,"            crud.is_current_share(ge
... [1615 more characters]
````
<details><summary>result, 4130 chars</summary>

````
INV-01 order desc->asc -> exit 1 1 failed, 2 passed in 4.33s ['FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...']
INV-01 tie item_id desc -> exit 1 1 failed, 2 passed in 4.51s ['FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...']
INV-01 limit 101 -> exit 1 1 failed, 2 passed in 4.54s ['FAILED tests/api/routes/test_invitations.py::test_read_invitations_default_limit']
INV-01 lapsed listed -> exit 1 1 failed, 2 passed in 3.90s ['FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...']
INV-01 owner fallback -> exit 1 2 failed, 1 passed in 3.69s ['FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...', 'FAILED tests/api/routes/test_invitations.py::test_read_invitations_after_inviter_deleted']
INV-02 no lapse cond -> exit 1 2 failed, 2 passed in 3.37s ['FAILED tests/api/routes/test_invitations.py::test_accept_invitation_not_found', 'FAILED tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change[lapsed]']
INV-02 non-atomic accept -> exit 1 1 failed, 3 passed in 3.71s ['FAILED tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change[lapsed]']
INV-03 non-atomic decline -> exit 1 1 failed, 2 passed in 2.96s ['FAILED tests/api/routes/test_invitations.py::test_decline_invitation_concurrent_accept']
ITEM-08 get_item_access counts pending -> exit 1 4 failed in 2.40s ['FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]', 'FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]']
ITEM-08 get_item_accesses counts pending -> exit 1 4 failed in 2.42s ['FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]', 'FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]']
ITEM-08 scope filter counts pending -> exit 1 4 failed in 2.55s ['FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]', 'FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]']
MANAGE-01 13 days -> exit 1 1 failed, 6 passed in 2.34s ['FAILED tests/api/routes/test_item_shares.py::test_create_share - assert datet...']
MANAGE-02 change resets created_at -> exit 1 1 failed, 2 passed in 1.30s ['FAILED tests/api/routes/test_item_shares.py::test_reshare_keeps_pending_invitation']
MANAGE-02 renew ope
... [1630 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; rm ../.mut.py; cp app/crud.py /tmp/crud.bak; sed -i 's/col(ItemShare.expires_at) > now$/col(ItemShare.expires_at) >= now/; s/col(ItemShare.expires_at) <= now)/col(ItemShare.expires_at) < now)/' app/crud.py; git diff --stat; pytest tests/api/routes -q -p no:warnings 2>&1 | tail -2; git checkout app/crud.py; git status --short ..; which bun; ls ../node_modules ../packages/react-email/node_modules 2>/dev/null | head -3; ursus context INV-02 | grep -n "DEC-MAIL" | head
````
<details><summary>result, 443 chars</summary>

````
 backend/app/crud.py | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
.........................................                                [100%]
113 passed in 56.69s
Updated 1 path from the index
/root/.bun/bin/bun
21:Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
54:## DEC-MAIL [decision]: Share email is sent in the background and may fail silently
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git diff --name-only --diff-filter=M 2d135e0 HEAD -- app | sed 's#^backend/##' > /tmp/mod.txt; cat /tmp/mod.txt; git checkout -q 2d135e0 -- $(cat /tmp/mod.txt); pytest tests/api/routes/test_invitations.py tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py tests/scripts/test_invitation_migration.py -q -p no:warnings --continue-on-collection-errors 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | cut -c1-150 | sed 's/\[.*\]//' | sort | uniq -c; git checkout -q HEAD -- $(cat /tmp/mod.txt); git status --short ..; alembic check 2>&1 | tail -1; rm /tmp/mod.txt /tmp/crud.bak
````
<details><summary>result, 1658 chars</summary>

````
app/api/main.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/crud.py
app/email-templates/item_shared.html
app/models.py
app/utils.py
      1 16 failed, 19 passed, 1 error in 37.67s
      1 ERROR  New upgrade operations detected: [('remove_fk', ForeignKeyConstraint(<sqlalchemy.sql.base.ReadOnlyColumnCollection obje
      1 ERROR tests/api/routes/test_item_shares.py
      1 FAILED tests/api/routes/test_invitations.py::test_accept_invitation - Asserti...
      2 FAILED tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change
      1 FAILED tests/api/routes/test_invitations.py::test_accept_invitation_not_found
      1 FAILED tests/api/routes/test_invitations.py::test_decline_invitation - Assert...
      1 FAILED tests/api/routes/test_invitations.py::test_decline_invitation_concurrent_accept
      1 FAILED tests/api/routes/test_invitations.py::test_decline_invitation_not_found
      1 FAILED tests/api/routes/test_invitations.py::test_read_invitations - assert 4...
      1 FAILED tests/api/routes/test_invitations.py::test_read_invitations_after_inviter_deleted
      1 FAILED tests/api/routes/test_invitations.py::test_read_invitations_default_limit
      1 FAILED tests/api/routes/test_items_sharing.py::test_inviter_deletion_keeps_share
      4 FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access
      1 FAILED tests/scripts/test_invitation_migration.py::test_invitation_migration
      1 FAILED: New upgrade operations detected: [('remove_fk', ForeignKeyConstraint(<sqlalchemy.sql.base.ReadOnlyColumnCollection object at 0x7fbd17c48180>, 
No new upgrade operations detected.
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; eval "$(jq -r '.verification[0].command' ../specgraph/nodes/data-models/DM-SHARE.json)" 2>&1 | tail -2; echo "exit $?  ${PIPESTATUS[0]}"; grep -n '"DEC-MAIL"\|SHARE-INVITE' ../specgraph/nodes/decisions/DEC-MAIL.json; grep -n "OPEN while" -c ../specgraph/nodes/domain/DOM-INVITE.json
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor** — Skill step 2 (`ursus affected` for every changed node). Tried it on the changed nodes. For DOM-*, DEC-INVITE and POL-BACKEND it lists almost the whole graph, so "each listed node must have been reviewed" does not narrow anything. `affected` also takes only one id (`context` takes many). Wanted: several ids, or a list of reached nodes not edited in the range. Did: looped over the ids and read every node.
- **minor** — Graph format: some verification commands start with `cd backend &&`, others use `cwd: backend` with a bare command. A script that runs them for mutation checks has to handle both. Did: stripped the prefix.
- **major** — Skill step 5: "weak-verification alone makes a change incoherent when a property the node states can break unnoticed" has no materiality threshold. The only such gap found is a `>` / `>=` boundary at one instant (DOM-INVITE), which decides the verdict for a change that otherwise matches the graph. Wanted: a severity level, or a non-blocking class. Did: followed the rule and said in the report how small the gap is.
EOF
git -C .. status --short
````
<details><summary>result, 186 chars</summary>

````
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
exit 0  0
2:  "id": "DEC-MAIL",
30:      "SHARE-INVITE"
1
````
</details>

**Verdict: incoherent**, but only narrowly. Under the skill's rule, one gap in test coverage is enough for this verdict, and it's a one-instant boundary. I found no place where the code does something different from what the nodes say.

Scope: `2d135e0..HEAD` (`d1b7f29`, `1ddd8f5`, `fa4a110`), reviewed as one change.

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| DOM-INVITE | `weak-verification` (decides the verdict) | `backend/app/crud.py:103`, `:178` | The node says an invitation is open while `now < expires_at` and lapsed from `expires_at` on. I changed `>` to `>=` and `<=` to `<`, and its verification (`pytest tests/api/routes`) still passed, 113 of 113. The code as committed is correct. |
| DEC-MAIL | `unrelated-spec-edit` (minor, doesn't block on its own) | `specgraph/nodes/decisions/DEC-MAIL.json:30` | The new `constrains: SHARE-INVITE` edge applies a decision about sending mail to INV-01, INV-02, INV-03, DOM-INVITE and DEC-INVITE. `ursus context INV-02` shows it as an inherited rule, though these invitation endpoints send no mail. |

**Suggested fixes** (not applied):
- **Boundary:** add a test that fixes the current time at exactly `expires_at` and expects the invitation to be lapsed: not listed, not acceptable, and renewed by a new POST. If you consider one instant irrelevant, the change is otherwise fine to merge.
- **Edge:** remove `DEC-MAIL constrains SHARE-INVITE`. MAIL-01 already gets the decision through SHARE-MAIL.

**What I checked**
- **Gates:** all 124 tests pass, and `mypy`, `ty`, `ruff check`, the format check and `alembic check` are clean. `ursus check --strict` and `ursus lint` report nothing, and the DM-SHARE verification command passes.
- **Breaking the code on purpose:** I made 24 single changes covering properties of INV-01 to INV-03, ITEM-08, MAIL-01 and MANAGE-01, 02, 04, 05 and 08. Each made that node's verification fail.
- **Old code with new tests:** the invitation, pending-access and migration tests fail. `test_item_shares.py` can't be imported against the old code, so that run says nothing about it; the changes above cover it instead.
- **Not checked:** I didn't re-export the email HTML from `item_shared.tsx`, because the JavaScript dependencies aren't installed. I only compared the two by reading them.

Temporary edits are reverted and `git status` is clean. The work log is in `/work/handoff/worklog.md`.
