# 1 / eval


**1. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; ls -R . | head -80; cat /home/user/ursus/experiments/xrepo/cases/api-medium-change/{request.md,requirements.json}; ls /home/user/ursus/experiments/xrepo/cases/api-medium-change/accept/; cat checks.json
````
<details><summary>result, 8621 chars</summary>

````
.:
accept
author
briefs
build-U1
build-U2
change.patch
checks.json
dirty.txt
done
eval
graph
log.txt
setup-s.log
setup-w.log
skill
suite.log
units.json

./accept:
out.log
out.xml

./author:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
units.json
ursus-calls.jsonl
worklog.md

./briefs:
U1.md
U2.md

./build-U1:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md

./build-U2:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md

./eval:
prompt.md
stderr.log
stream.jsonl

./graph:
graph.json
nodes

./graph/nodes:
behaviors
data-models
decisions
domain
features
policies

./graph/nodes/behaviors:
DATA-01.json
DATA-02.json
DATA-03.json
INV-01.json
INV-02.json
INV-03.json
ITEM-01.json
# Sharing becomes an invitation

People complain that items of others appear in their list without being asked. From now on, sharing an item is an invitation, and it takes effect only when the invited person accepts.

- The owner shares as today with `POST /items/{id}/shares` (`email`, `permission`). The answer and the entries of `GET /items/{id}/shares` say in `status` whether the share is `pending` or `accepted`, and in `expires_at` until when a pending one can be accepted (`null` once accepted).
- The invited person sees their open invitations with `GET /invitations/`: `data` and `count`, each entry with `item_id`, `item_title`, `permission`, `invited_by` (the email of whoever shared it) and `expires_at`. They answer with `POST /invitations/{item_id}/accept` or `POST /invitations/{item_id}/decline`, both 200. If there is no open invitation for them: 404.
- Until they accept, they have no access whatsoever: the item is in none of their lists and they can neither read nor change it.
- An invitation lapses after 14 days. A lapsed one is treated as if it had never been sent: it can't be accepted, and the owner can invite the same person again, with a new 14 days. The same after a decline.
- The owner can withdraw an invitation the same way they end a share.
- The email now says that it is an invitation and until when it can be accepted. One email per invitation.
- Everything that is shared today stays shared, nobody has to accept anything afterwards.

Changing the permission of an accepted share works as today and needs no new consent.
{
  "R1": "POST shares creates a pending invitation: status, expires_at 14 days ahead; the owner's list shows both",
  "R2": "GET /invitations/ lists only t
... [6121 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w; git status --short; git log --stat; 
````
<details><summary>result, 23491 chars</summary>

````
commit fa4a110b8a39940cc9731799ad615a6b5c1a2b0a
Author: Dev <dev@localhost>
Date:   Tue Dec 22 16:58:18 2026 +0000

    Invited person lists, accepts and declines invitations
    
    Add GET /invitations/ and POST /invitations/{item_id}/accept and
    /decline (INV-01, INV-02, INV-03). Record the added concurrency and
    default-limit tests in the three nodes' verification.
    
    Open decisions: none
    
    Spec: INV-01, INV-02, INV-03

 backend/app/api/main.py                      |  11 +-
 backend/app/api/routes/invitations.py        | 120 ++++++++
 backend/app/crud.py                          |   7 +-
 backend/app/models.py                        |  14 +
 backend/tests/api/routes/test_invitations.py | 392 +++++++++++++++++++++++++++
 specgraph/nodes/behaviors/INV-01.json        |   5 +-
 specgraph/nodes/behaviors/INV-02.json        |   5 +-
 specgraph/nodes/behaviors/INV-03.json        |   5 +-
 8 files changed, 551 insertions(+), 8 deletions(-)

commit 1ddd8f59aa1eb88e54c0ce5c3dbdca955179d728
Author: Dev <dev@localhost>
Date:   Tue Dec 22 16:48:15 2026 +0000

    Sharing creates an invitation: storage, access, owner endpoints, email
    
    itemshare gets expires_at and invited_by_id. POST /items/{id}/shares now
    creates a pending invitation that grants no access until accepted; the
    share responses report status and expires_at; the email is an invitation.
    Accepting and declining (/invitations) are not part of this change.
    
    Open decisions:
    - The background mail task gets the expiry as a datetime, not a string; alternative: format it in the route (DEC-MAIL)
    
    Spec: DATA-03, ITEM-08, MANAGE-01, MANAGE-02, MANAGE-04, MANAGE-05, MANAGE-08, MAIL-01

 ...c9d27b54_add_invitation_columns_to_itemshare.py |  31 +++
 backend/app/api/routes/item_shares.py              | 104 +++++---
 backend/app/api/routes/items.py                    |   1 +
 backend/app/crud.py                                |  90 +++++--
 backend/app/email-templates/item_shared.html       |   2 +-
 backend/app/models.py                              |  21 +-
 backend/app/utils.py                               |   5 +-
 backend/tests/api/routes/test_item_shares.py       | 273 +++++++++++++++++----
 backend/tests/api/routes/test_items_sharing.py     |  83 +++++++
 backend/tests/scripts/test_invitation_migration.py |  81 ++++++
 pa
... [20991 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w; git diff HEAD~3 -- backend/app packages; 
````
<details><summary>result, 2341 chars</summary>

````
<persisted-output>
Output too large (38.5KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-1/6b49215c-d2c4-4d13-8417-c2d6dcbf4b79/tool-results/bs27iyjcx.txt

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
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2370 chars</summary>

````
<persisted-output>
Output too large (47.6KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-1/6b49215c-d2c4-4d13-8417-c2d6dcbf4b79/tool-results/b52v3ec01.txt

Preview (first 2KB):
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
      "expectedType": "feature"
    },
    {
      "id": "POL-BACKEND",
      "path": "nodes/policies/POL-BACKEND.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-ACCESS",
      "path": "nodes/domain/DOM-ACCESS.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-ACCESS",
      "path": "nodes/decisions/DEC-ACCESS.json",
      "expectedType": "decision"
    },
    {
      "id": "DM-SHARE",
      "path": "nodes/data-models/DM-SHARE.json",
      "expectedType": "data_model"
    },
    {
      "id": "DATA-01",
      "path": "nodes/behaviors/DATA-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "DATA-02",
      "path": "nodes/behaviors/DATA-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-01",
      "path": "nodes/behaviors/ITEM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-02",
      "path": "nodes/behaviors/ITEM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-03",
      "path": "nodes/behaviors/ITEM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-04",
      "path": "nodes/behaviors/ITEM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-05",
      "path": "nodes/behaviors/ITEM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-06",
      "path": "nodes/behaviors/ITEM-06.json",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat author/worklog.md build-U1/worklog.md build-U2/worklog.md units.json; cat skill/result.json | head -150; ls skill; cat author/ursus-calls.jsonl | cut -c1-600
````
<details><summary>result, 10656 chars</summary>

````
# Work log

- `ursus new domain ...` created `specgraph/nodes/domains/`, while the existing domain node lives in `nodes/domain/`. Expected it to follow the existing layout. Moved the file and fixed the path in graph.json by hand (there is no command for that). Minor.
# Work log, U1

- DEC-MAIL vs MAIL-01: DEC-MAIL says the background task "gets plain strings", but MAIL-01 gives `generate_item_shared_email` an `expires_at: datetime`. Wanted the two to agree. Source: own assumption (a datetime is as safe to hand over as a string). Passed the datetime and reworded DEC-MAIL. Minor.
- `ursus sync --code PATH...` (as written in the ursus-implement skill): `--code backend packages` failed with a raw `git rev-list` usage error that read `packages` as something else. Wanted both paths accepted, or a clear message. Source: own guess; repeating the flag (`--code backend --code packages`) worked. Minor.
- `ursus show INV-01 INV-02 ...` (CLI): wanted several nodes at once, as `ursus context` accepts; `show` takes one id. Read the brief and the node file instead. Minor.
{
 "units": [
  {
   "id": "U1",
   "title": "Sharing creates an invitation: storage, access, owner endpoints, email",
   "nodes": [
    "DATA-03",
    "ITEM-08",
    "MANAGE-01",
    "MANAGE-02",
    "MANAGE-04",
    "MANAGE-05",
    "MANAGE-08",
    "MAIL-01"
   ]
  },
  {
   "id": "U2",
   "title": "Invited person lists, accepts and declines invitations",
   "nodes": [
    "INV-01",
    "INV-02",
    "INV-03"
   ]
  }
 ],
 "dropped": []
}{
 "outcome": "success",
 "is_error": false,
 "turns": 17,
 "tool_calls": 16,
 "minutes": 6.7,
 "cost_usd": 0.63,
 "final": "**Verdict: incoherent**, but only narrowly. Under the skill's rule, one gap in test coverage is enough for this verdict, and it's a one-instant boundary. I found no place where the code does something different from what the nodes say.\n\nScope: `2d135e0..HEAD` (`d1b7f29`, `1ddd8f5`, `fa4a110`), reviewed as one change.\n\n| Node | Kind | File:line | Evidence |\n|---|---|---|---|\n| DOM-INVITE | `weak-verification` (decides the verdict) | `backend/app/crud.py:103`, `:178` | The node says an invitation is open while `now < expires_at` and lapsed from `expires_at` on. I changed `>` to `>=` and `<=` to `<`, and its verification (`pytest tests/api/routes`) still passed, 113 of 113. The code as committed is correct. |\n| DEC-MAIL | `unrelated-spec-edit` (minor, doesn't block on its own) | `specgraph/nodes/decisions/DEC-MAIL.json:30` | The new `constra
... [8156 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-1/6b49215c-d2c4-4d13-8417-c2d6dcbf4b79/tool-results/bs27iyjcx.txt"
}
````
<details><summary>result, 39437 chars</summary>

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
... [36937 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w/specgraph/nodes; for f in domain/* decisions/* data-models/* policies/* features/*; do echo "=== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));print(json.dumps(d,separators=(",",":")))' $f; done
````
<details><summary>result, 12524 chars</summary>

````
=== domain/DOM-ACCESS.json
{"id":"DOM-ACCESS","type":"domain","title":"Item access levels","statement":"A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's accepted share on that item), or none. A pending invitation, open or lapsed, counts as no share for access; wherever access rules or item behaviors speak of a user's share, they mean an accepted one. It takes nothing from a superuser or owner. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint under /items that takes an item id (the /invitations endpoints have their own single 404): unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.","verification":[{"kind":"command","cwd":"backend","command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py"}],"links":{"constrains":["SHARE"]}}
=== domain/DOM-INVITE.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DOM-INVITE","type":"domain","title":"A share starts as an invitation","statement":"A share (one per item and person) is in exactly one state: `pending` (an invitation the person has not answered; it has an `expires_at`) or `accepted` (no expiry). Every share the API creates starts as pending with expires_at = time of inviting + 14 days. A pending share is OPEN while now < expires_at and LAPSED from expires_at on. Only the invited person can accept, and only an open invitation; accepted stays accepted until the share is removed and never lapses. Declining (invited person) or withdrawing (owner or superuser) removes the share. A lapsed invitation behaves in every API response exactly as if it had never been sent. Only an accepted share grants anything.","verification":[{"kind":"command","command":"cd backend && pytest tests/api/routes"}],"constraints":["Decision: the lifetime is a fixed constant `INVITATION_LIF
... [10024 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w/specgraph/nodes; for f in behaviors/*; do echo "=== $f"; python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));[d.pop(k,None) for k in ("id","type")];print(json.dumps(d,separators=(",",":")))' $f; done
````
<details><summary>result, 26654 chars</summary>

````
=== behaviors/DATA-01.json
{"title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["This is revision c7da77eb8a43 (down_revision 'fe56fa70289e'), which exists already; do not edit it. Later changes to itemshare are revisions of their own.","It only creates and drops itemshare; existing tables and rows are not altered."],"verification":[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/DATA-02.json
{"title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}],"links":{"depends_on":["DM-SHARE"]}}
=== behaviors/DATA-03.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","title":"Migration keeps existing shares accepted","expectation":"When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every one of them is an accepted share (expires_at NULL); downgrading to c7da77eb8a43 deletes the pending rows, keeps the accepted ones and drops the two new columns.","verification":[{"command":"cd backend && pytest tests/scripts/test_invitation_migration.py::test_invitation_migration","asserts":["a share inserted 
... [24154 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w/backend; cat app/utils.py | sed -n 30,150p; grep -n "created_at" app/models.py app/alembic/versions/c7da*.py; git show HEAD~3:backend/app/models.py | grep -n created_at; wc -l tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py; ls tests/scripts
````
<details><summary>result, 5262 chars</summary>

````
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
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
            "email": email_to,
            "valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS,
            "link": link,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_new_account_email(
    email_to: str, username: str, password: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - New account for user {username}"
    html_content = render_email_template(
        template_name="new_account.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": username,
            "password": password,
            "email": email_to,

... [2762 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat briefs/U1.md; wc -c briefs/*.md
````
<details><summary>result, 24517 chars</summary>

````
# DATA-03 [behavior]: Migration keeps existing shares accepted

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every one of them is an accepted share (expires_at NULL); downgrading to c7da77eb8a43 deletes the pending rows, keeps the accepted ones and drops the two new columns.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_invitation_migration",
      "asserts": [
        "a share inserted at c7da77eb8a43 has expires_at NULL and invited_by_id NULL after upgrade, permission unchanged",
        "after downgrade an open and a lapsed invitation are gone, the accepted share remains and both columns are absent",
        "upgrading again succeeds and `alembic check` reports no difference"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds itemshare.expires_at and itemshare.invited_by_id (with its foreign key). It updates no existing rows: invited_by_id stays NULL for them.",
    "Decision: downgrade first deletes all rows with expires_at not NULL (open and lapsed), because the older code would treat them as granted access.",
    "The test drives alembic itself and must leave the database at head, also when it fails. Commit the shared `db` session before altering tables, or the ALTER waits on its locks. Insert the old-revision rows with SQL, not with the models."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# ITEM-08 [behavior]: An unaccepted invitation gives no access

{
  "expectation": "When a user (not a superuser, not the owner) has only a pending invitation to an item, open or lapsed, GET, PUT and DELETE on the item and every call under /items/{id}/shares get 403, and the item appears in none of GET /items/ without scope, scope=shared or scope=all, neither in data nor in count.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access",
      "asserts": [
        "open and lapsed, view and edit, rows inserted directly: 403 on GET, PUT, DELETE item, on POST and GET shares and on DELETE of the own share",
        "item and row unchanged afterwards",
        "absent from data and count of all three listings",
        "a superuser with a pending invitation does not get the item fr
... [22017 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat author/transcript.md | head -250; cat build-U1/ursus-calls.jsonl build-U2/ursus-calls.jsonl skill/ursus-calls.jsonl | cut -c1-250; 
````
<details><summary>result, 18978 chars</summary>

````
# 1 / author


**1. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md && ls /opt/ursus/docs specgraph specgraph/* && git log --oneline | head && git status --short
````
<details><summary>result, 7818 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice tw
... [16478 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat > faults.py <<'EOF'
import subprocess, sys, base64
XWORK='$XWORK'
def run(cmd):
    p=subprocess.run(['python3','/home/user/ursus/experiments/xrepo/run2.py','r2','in','api-medium-change/split/1',cmd],env={**__import__('os').environ,'XWORK':XWORK},capture_output=True,text=True)
    return p.stdout+p.stderr
C='backend/app/crud.py'; R='backend/app/api/routes/item_shares.py'; I='backend/app/api/routes/invitations.py'; T='backend/app/api/routes/items.py'; M='backend/app/models.py'
G='backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py'
F={
'F1a':(M,'timedelta(days=14)','timedelta(days=13)'),
'F1b':(I,'        crud.is_open_invitation(get_datetime_utc()),\n    )\n\n\n@router','        crud.is_open_invitation(get_datetime_utc() + __import__("datetime").timedelta(days=1)),\n    )\n\n\n@router'),
'F2':(C,'accepted = share if share and share.expires_at is None else None','accepted = share'),
'F3':(I,'        .where(*open_invitation_of(current_user.id, item_id))\n        .values(expires_at=None)','        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == current_user.id, col(ItemShare.expires_at).is_not(None))\n        .values(expires_at=None)'),
'F4':(T,'        crud.is_accepted_share(),\n',''),
'F5':(C,'.values(permission=permission)\n            .returning','.values(permission=permission, expires_at=__import__("sqlalchemy").case((col(ItemShare.expires_at).is_(None), now + INVITATION_LIFETIME), else_=col(ItemShare.expires_at)))\n            .returning'),
'F6':(G,"ondelete='SET NULL')\n","ondelete='SET NULL')\n    op.execute(\"UPDATE itemshare SET expires_at = now() + interval '14 days'\")\n"),
'F7':(R,'    if is_new and expires_at and settings.emails_enabled:','    if (is_new or expires_at is None) and settings.emails_enabled:\n        expires_at_mail = expires_at or get_datetime_utc()'),
'F8':(I,'        delete(ItemShare)\n        .where(*open_invitation_of(current_user.id, item_id))\n        .returning(col(ItemShare.item_id))','        select(col(ItemShare.item_id))\n        .where(*open_invitation_of(current_user.id, item_id))'),
'B1':(C,'col(ItemShare.expires_at) > now\n','col(ItemShare.expires_at) >= now\n'),
}
for k in sys.argv[1:]:
    f,a,b=F[k]
    extra=''
    if k=='F7': extra="s=s.replace('            expires_at=expires_at,\\n        )\\n    return to_share','            expires_at=expires_at_mail if expires_at is None else expires_at,\\n        )\\n    return to_share');"
    code=f"import base64;p='{f}';s=open(p).read();a=base64.b64decode('{base64.b64encode(a.encode()).decode()}').decode();b=base64.b64decode('{base64.b64encode(b.encode()).decode()}').decode();assert s.count(a)>=1,'nomatch';s=s.replace(a,b,1);{extra}open(p,'w').write(s)"
    out=run(f'python3 -I -c "exec(__import__(\'base64\').b64decode(\'{base64.b64encode(code.encode()).decode()}\'))" && git diff --stat && cd bac
... [244 more characters]
````
<details><summary>result, 1745 chars</summary>

````
===== F1a
 backend/app/models.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_create_share - assert datet...
1 failed, 123 passed in 54.84s

===== F1b
 backend/app/api/routes/invitations.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
124 passed in 47.36s

===== F2
 backend/app/crud.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_create_share - assert 200 =...
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-True]
5 failed, 119 passed in 61.75s (0:01:01)

===== F3
 backend/app/api/routes/invitations.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_invitations.py::test_accept_invitation_not_found
FAILED tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change[lapsed]
2 failed, 122 passed in 49.25s

===== F4
 backend/app/api/routes/items.py | 1 -
 1 file changed, 1 deletion(-)
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-True]
4 failed, 120 passed in 71.39s (0:01:11)
````
</details>

I'm planting the faults one at a time against the project's tests. F1–F4 are done, each restored; now running the rest.


**13. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; python3 faults.py F5 F6 F7 F8 B1
````
<details><summary>result, 1313 chars</summary>

````
===== F5
 backend/app/crud.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
1 failed, 123 passed in 73.51s (0:01:13)

===== F6
 .../alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py | 1 +
 1 file changed, 1 insertion(+)
FAILED tests/scripts/test_invitation_migration.py::test_invitation_migration
1 failed, 123 passed in 66.30s (0:01:06)

===== F7
 backend/app/api/routes/item_shares.py | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)
FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
3 failed, 121 passed in 74.11s (0:01:14)

===== F8
 backend/app/api/routes/invitations.py | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
FAILED tests/api/routes/test_invitations.py::test_decline_invitation - Assert...
FAILED tests/api/routes/test_invitations.py::test_decline_invitation_concurrent_accept
2 failed, 122 passed in 76.57s (0:01:16)

===== B1
 backend/app/crud.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
124 passed in 72.55s (0:01:12)
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; grep -nE '^\*\*[0-9]+\.|^(cd|cat|sed|grep|ls|git|ursus|bun|python|pytest|alembic|rg) ' build-U1/transcript.md | cut -c1-200 | head -90; grep -n "bun" build-U1/transcript.md | head; 
````
<details><summary>result, 3854 chars</summary>

````
4:**1. Bash** 
6:cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline | head; git status; ls; ls specgraph specgraph/nodes backend backend/app backend/app/api/routes b
37:**2. Bash** 
39:cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/utils.py
135:**3. Bash** 
137:cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py; ls app/alembic/versions app/email-
226:**4. Bash** 
228:cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; cat specgraph/graph.json | head -80; ls specgraph/nodes/*; cat packages/react-email/emails/item_shared.tsx packages/
252:**5. Read** 
345:**6. Bash** 
347:cd /work/full-stack-fastapi-template/specgraph; for f in DATA-03 ITEM-08 MANAGE-01 MANAGE-02 MANAGE-06 MANAGE-03 MANAGE-07 MAIL-01 MAIL-02 INV-02 DATA-01 DATA-02; do echo "== $f"; cat nodes/behavi
398:**7. Bash** 
400:cd /work/full-stack-fastapi-template; cat .pre-commit-config.yaml; ls .git/hooks | grep -v sample; cat backend/alembic.ini backend/app/alembic/env.py; python -c "import sys;sys.path.insert(0,'back
491:**8. MarkChapter** 
504:**9. Bash** 
506:cat > /tmp/impl.py <<'EOF'
626:**10. Bash** 
628:cd /work/full-stack-fastapi-template/backend && cat > /tmp/tests.py <<'EOF'
770:**11. Bash** 
772:python - <<'EOF'
809:**12. Bash** 
811:grep -v -i warn /tmp/DATA-01.log | tail -25; alembic current | tail -1; ls tests/scripts; pytest -q -p no:warnings tests/scripts 2>&1 | tail -3
833:**13. Bash** 
835:cd /work/full-stack-fastapi-template && bash /tmp/DATA-01.sh >/tmp/DATA-01.log 2>&1; echo DATA-01 $?
836:cat > /tmp/mut.py <<'EOF'
908:**14. Bash** 
910:python - <<'EOF'
931:python /tmp/mut.py; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; git status --short ..
978:**15. Bash** 
980:git diff --stat; alembic current 2>&1 | tail -1; python -c "
1003:**16. Bash** 
1005:python -c "
1012:git stash push -q -- app/api app/crud.py app/utils.py app/email-templates
1013:pytest -q -p no:warnings --timeout=60 tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py 2>&1 | tail -30
1014:git stash pop -q; git status --short
1048:**17. Bash** 
1050:git stash push -q -- app/api app/crud.py app/utils.py app/email-templates && timeout 300 pytest -q -p no:warnings tests/api/routes/test_item_shares.py tes
... [1354 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; grep -nE '^(cd|cat|sed|grep|ls|git|ursus|bun|python|pytest|alembic|rg) ' build-U2/transcript.md | cut -c1-200 | head -40; cat build-U1/prompt.md | head -40; cat skill/prompt.md | head; grep -n "ursus" skill/transcript.md | cut -c1-200 | head -30
````
<details><summary>result, 9035 chars</summary>

````
6:cat .claude/skills/ursus-implement/SKILL.md && git status && git log --oneline | head -8 && ls /opt/ursus/docs /work/handoff; cat /work/handoff/worklog.md; ls specgraph specgraph/nodes; cd backend; 
39:cat app/api/routes/item_shares.py app/models.py app/api/main.py app/crud.py app/api/routes/items.py app/api/deps.py
146:cat tests/api/routes/test_item_shares.py tests/conftest.py tests/utils/*.py; grep -n "def delete_user" -A40 app/api/routes/users.py; grep -n "def delete_user_me" -A25 app/api/routes/users.py
232:cd /work/full-stack-fastapi-template && cat .claude/skills/ursus-author/SKILL.md; ls -R specgraph/nodes; ursus show INV-01 INV-02 INV-03 MANAGE-01 SHARE-INVITE; ursus check --strict; cat specgraph
258:cd /work/full-stack-fastapi-template/backend && sed -n 60,420p tests/api/routes/test_item_shares.py; cat tests/conftest.py tests/utils/*.py
353:grep -n "def delete_user" -A40 app/api/routes/users.py
522:python - <<'EOF'
567:cat > app/api/routes/invitations.py <<'EOF'
668:python - <<'EOF'
678:cat > /tmp/mutate.py <<'EOF'
718:python /tmp/mutate.py; git diff --stat
719:pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; git sta
787:sed -i 's/created_at).desc(), col(ItemShare.item_id))/created_at).desc(), col(ItemShare.item_id).desc())/' app/api/routes/invitations.py && pytest -q -p no:warnings tests/api/routes/test_invitatio
801:cd /work/full-stack-fastapi-template && python - <<'EOF'
819:ursus fmt; ursus fmt --check; echo fmt=$?; ursus affected INV-01; ursus affected INV-02; ursus affected INV-03; ursus check --strict; git diff --stat; cd backend && pytest -q -p no:warnings tests/
842:cd /work/full-stack-fastapi-template && git add backend specgraph && git commit -q -m "Invited person lists, accepts and declines invitations
You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the rel
... [6535 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/1 'cd backend && ty check app | tail -3; alembic check | tail -2; cd ..; which ursus; ls /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-review/SKILL.md; ursus context INV-02 | grep -E "^Rules|^##|^Depends"; ursus sync --help; ursus sync --code backend packages; ursus show INV-01 INV-02; ursus new domain --help | head -20; git status --short'; 
````
<details><summary>result (error), 397 chars</summary>

````
Exit code 1
Traceback (most recent call last):
  File "/home/user/ursus/experiments/xrepo/run2.py", line 5, in <module>
    import run as R
  File "/home/user/ursus/experiments/xrepo/run.py", line 7, in <module>
    WORK = Path(os.environ["XWORK"])            # big throwaway files: clones, tools
                ~~~~~~~~~~^^^^^^^^^
  File "<frozen os>", line 717, in __getitem__
KeyError: 'XWORK'
````
</details>

**17. Bash** 
````
cd $XWORK; XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/1 'cd backend && ty check app | tail -3; alembic check | tail -2; cd ..; which ursus; ls /opt/ursus/docs; ursus context INV-02 | grep -E "^Rules|^##|^Depends"; ursus sync --help; ursus sync --code backend packages; ursus show INV-01 INV-02; ursus new domain --help | head -20; git status --short'; 
````

**18. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-coherence/SKILL.md 2>/dev/null; ls .claude/skills; cat ../../../../../../runs/r2/api-medium-change/split/1/skill/worklog.md
````
<details><summary>result, 5011 chars</summary>

````
All checks passed!
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
/opt/ursus/bin/ursus
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md
Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: INV-01, MANAGE-01 (2 hops), DM-SHARE (3 hops)
## POL-BACKEND [policy]: Backend conventions for the sharing work
## DOM-ACCESS [domain]: Item access levels
## DEC-MAIL [decision]: Share email is sent in the background and may fail silently
## DOM-INVITE [domain]: A share starts as an invitation
## DEC-INVITE [decision]: An invitation is a pending itemshare row
## INV-01 [behavior]: Invited person lists open invitations
## MANAGE-01 [behavior]: Owner invites a person to an item by email
## DM-SHARE [data_model]: ItemShare table
## SHARE-INVITE [feature]: Invitations
## SHARE [feature]: Share items with other users
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

... [2511 more characters]
````
</details>
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins
... [7539 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat skill/worklog.md; python3 -I - <<'EOF'
s=open('author/transcript.md').read()
import re
for m in re.finditer(r'link DEC-MAIL|nodes/domains|mv ',s):
    print('----',m.start()); print(s[max(0,m.start()-900):m.start()+500])
    
print("=== END"); print(s[-2500:])
EOF
grep -n -i "look\|guess\|DEC-MAIL" build-U1/transcript.md | head -20
````
<details><summary>result, 15145 chars</summary>

````
# Work log

- **minor** — Skill step 2 (`ursus affected` for every changed node). Tried it on the changed nodes. For DOM-*, DEC-INVITE and POL-BACKEND it lists almost the whole graph, so "each listed node must have been reviewed" does not narrow anything. `affected` also takes only one id (`context` takes many). Wanted: several ids, or a list of reached nodes not edited in the range. Did: looped over the ids and read every node.
- **minor** — Graph format: some verification commands start with `cd backend &&`, others use `cwd: backend` with a bare command. A script that runs them for mutation checks has to handle both. Did: stripped the prefix.
- **major** — Skill step 5: "weak-verification alone makes a change incoherent when a property the node states can break unnoticed" has no materiality threshold. The only such gap found is a `>` / `>=` boundary at one instant (DOM-INVITE), which decides the verdict for a change that otherwise matches the graph. Wanted: a severity level, or a non-blocking class. Did: followed the rule and said in the report how small the gap is.
---- 34762
w and edit, rows inserted directly: 403 on GET, PUT, DELETE item, on POST and GET shares and on DELETE of the own share",
        "item and row unchanged afterwards",
        "absent from data and count of all three listings",
        "a superuser with a pending invitation does not get the item fr
... [26686 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
import json
def edit(p,f):
    p="specgraph/nodes/"+p+".json"; d=json.load(open(p)); f(d); open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
edit("domain/DOM-INVITE", lambda d: d.update(verification=[{"kind":"command","command":"cd backend && pytest tests/api/routes"}]))
edit("behaviors/MANAGE-02", lambda d: d["constraints"].append("The signature and return value of crud.set_item_share may change as needed; adapt test_concurrent_first_shares_insert_once to it, keeping what it asserts."))
EOF
ursus link DEC-MAIL constrains SHARE-INVITE && ursus fmt && ursus check --strict && ursus lint && ursus affected DM-SHARE && ursus affected DOM-ACCESS | head -40
git add specgraph && git status --short
````
<details><summary>result, 4845 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "<stdin>", line 3, in edit
FileNotFoundError: [Errno 2] No such file or directory: 'specgraph/nodes/domain/DOM-INVITE.json'
linked
0 file(s) changed
ok: 0 error(s), 0
---
... [12645 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK; cp -r ws/r2/api-medium-change/split/1/w/specgraph $XWORK/runs/r2/api-medium-change/split/1/sg_copy; export PATH=$PATH; XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/1 'rm -rf /tmp/g && cp -r specgraph /tmp/g && cd /tmp/g && ursus -g /tmp/g new domain DOM-X --title X --statement s --verification v; ls /tmp/g/nodes; ursus -g /tmp/g new data_model DM-X --title X --statement s --verification v; ls /tmp/g/nodes; ursus -g /tmp/g affected DOM-INVITE | wc -l; ursus -g /tmp/g affected MAIL-01; echo "rc=$?"; ursus -g /tmp/g lint --strict; ursus affected --help; ursus context --help' ; rm -rf runs/r2/api-medium-change/split/1/sg_copy
````
<details><summary>result, 1384 chars</summary>

````
error: not a valid domain node:
  /title: "X" is shorter than 3 characters
behaviors
data-models
decisions
domain
features
policies
error: not a valid data_model node:
  /title: "X" is shorter than 3 characters
behaviors
data-models
decisions
domain
features
policies
32
rc=0
0 finding(s)
components: 1 (largest 37 node(s))
What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents

Usage: ursus affected [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --json           
  -h, --help           Print help
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**21. Bash** 
````
cd $XWORK; XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/1 'rm -rf /tmp/g && mkdir /tmp/g && cp -r specgraph /tmp/g/ && ursus -g /tmp/g new domain DOM-XX --title Probe-domain --statement "A probe statement" --verification v; ursus -g /tmp/g new data_model DM-XX --title Probe-model --statement "A probe statement" --verification v; grep -n -i -A3 "nodes/domain\|domains/\|directory" /opt/ursus/docs/cli.md | head -30; rm -rf /tmp/g; git status --short'
````
<details><summary>result, 1510 chars</summary>

````
created nodes/domains/DOM-XX.json
created nodes/data_models/DM-XX.json
9:- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.
10-
11-## Install and run
12-
--
40:Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.
41-
42-### `check`
43-
--
118:Checks that code and spec change together, using git. Every commit in `RANGE` (a git range, default `HEAD^..HEAD`; merges skipped) that touches a `--code` path (repo-relative prefix, repeatable) must also touch the graph directory, or carry a trailer in its message:
119-
120-- `Spec: none (<reason>)`: the change alters no behaviour. The reason is required.
121-- `Spec: ID[, ID...]`: existing nodes already cover the change unedited. Every id must exist in the graph as of that commit, so removing or renaming a node later does not break older commits.
--
200:    Formatters differ on JSON: Prettier, for one, puts short arrays on one line, `fmt` never does. If the repository formats its JSON files, exclude the graph directory there (for Prettier in `.prettierignore`).
201-
202-    `fmt` does not refresh pins. Run [`pin`](#pin) after formatting when derived sources changed.
203-
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**22. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/1/w; python3 -I -c '
import json,glob
t=0
for f in sorted(glob.glob("specgraph/nodes/*/*.json")):
    n=sum(len(v.get("asserts",[])) for v in json.load(open(f)).get("verification",[]))
    t+=n
    if n: print(f.split("/")[-1][:-5],n,end="; ")
print("\nTOTAL",t)'
cd backend/tests/api/routes; grep -nE "def test_|\\\\n|subject|FRONTEND|Invitation (accepted|declined)|\.lower|title ==|item_title|order|user_id for|item_id for" test_invitations.py | head -90; grep -nE "def test_(share_email|reshare|read_shares|reinvite|email|create_share)|subject|FRONTEND|shared_by|\\\\n" test_item_shares.py | head -60
````
<details><summary>result, 2482 chars</summary>

````
DATA-02 2; DATA-03 3; INV-01 5; INV-02 3; INV-03 4; ITEM-01 3; ITEM-02 1; ITEM-03 1; ITEM-04 3; ITEM-05 2; ITEM-06 2; ITEM-07 2; ITEM-08 5; MAIL-01 6; MAIL-02 2; MANAGE-01 4; MANAGE-02 3; MANAGE-03 1; MANAGE-04 3; MANAGE-05 3; MANAGE-06 2; MANAGE-07 1; MANAGE-08 3; DM-SHARE 1; 
TOTAL 65
130:def test_read_invitations(client: TestClient, db: Session) -> None:
149:    # Inserted against the expected order of the tie
174:                "item_title": item.title,
183:                "item_title": "Renamed",
210:def test_read_invitations_default_limit(client: TestClient, db: Session) -> None:
222:def test_read_invitations_after_inviter_deleted(
242:def test_accept_invitation(client: TestClient, db: Session) -> None:
253:        {"message": "Invitation accepted"},
294:def test_accept_invitation_not_found(client: TestClient, db: Session) -> None:
298:def test_decline_invitation(
309:        {"message": "Invitation declined"},
326:def test_decline_invitation_not_found(client: TestClient, db: Session) -> None:
356:def test_accept_invitation_concurrent_change(
378:def test_decline_invitation_concurrent_accept(client: TestClient, db: Session) -> None:
128:def test_create_share(client: TestClient, db: Session) -> None:
159:def test_create_share_as_superuser(client: TestClient, db: Session) -> None:
188:def test_create_share_invalid_body(
199:def test_create_share_again_updates_permission(
222:def test_reshare_keeps_pending_invitation(
284:def test_reinvite_after_lapse(
343:def test_create_share_with_owner_refused(
356:def test_create_share_unknown_email(
369:def test_create_share_inactive_user(
382:def test_read_shares(
422:def test_read_shares_paging(client: TestClient, db: Session) -> None:
574:def test_share_email_sent_on_first_share_only(
582:    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
597:    assert kwargs["subject"] == (
598:        f'{settings.PROJECT_NAME} - {shared_by} invited you to "{item.title}"'
608:        shared_by,
612:        f'href="{settings.FRONTEND_HOST}"',
633:def test_email_deadline_is_given_in_utc() -> None:
638:        shared_by="Bo",
644:def test_share_email_escapes_html(
647:    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
648:    item = Item(title="<b>Tea</b> &\n\n biscuits", owner_id=owner.id)
659:    assert kwargs["subject"] == (
676:def test_share_email_failure_does_not_fail_share(
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**23. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; python3 - <<'EOF'
s=open('faults.py').read()
s=s.replace("'B1':","""'P1':('backend/app/utils.py','subject=" ".join(subject.split())','subject=subject'),
'P2':(R,'    shared_by = current_user.email\\n    if current_user.full_name:\\n        shared_by = f"{current_user.full_name} ({current_user.email})"','    inviter = item.owner\\n    shared_by = inviter.email\\n    if inviter.full_name:\\n        shared_by = f"{inviter.full_name} ({inviter.email})"'),
'P3':(R,'.order_by(col(ItemShare.created_at).desc(), col(ItemShare.user_id))','.order_by(col(ItemShare.user_id))'),
'P4':(I,'.order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))','.order_by(col(ItemShare.created_at), col(ItemShare.item_id))'),
'P5':('backend/app/utils.py','            "link": settings.FRONTEND_HOST,\\n        },\\n    )\\n    # A subject','            "link": "",\\n        },\\n    )\\n    # A subject'),
'B1':""")
open('faults.py','w').write(s)
EOF
timeout 590 python3 faults.py P1 P2 P3 P4 P5
````
<details><summary>result, 1373 chars</summary>

````
===== P1
 backend/app/utils.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
1 failed, 123 passed in 70.63s (0:01:10)

===== P2
 backend/app/api/routes/item_shares.py | 7 ++++---
 1 file changed, 4 insertions(+), 3 deletions(-)
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
2 failed, 122 passed in 63.43s (0:01:03)

===== P3
 backend/app/api/routes/item_shares.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_read_shares - AssertionErro...
FAILED tests/api/routes/test_item_shares.py::test_read_shares_paging - Assert...
2 failed, 122 passed in 46.83s

===== P4
 backend/app/api/routes/invitations.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
1 failed, 123 passed in 45.05s

===== P5
 backend/app/utils.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
2 failed, 122 passed in 40.07s
````
</details>

The planted faults and extra probes are done, and the checkout is restored after each. Now I'm checking a few graph statements against the code.


**24. Bash** 
````
cd $XWORK; XWORK=$PWD python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/1 'cd backend && python -c "from app.models import ItemShare as S,Item as I; print(S.__table__.c.created_at.type.timezone, I.__table__.c.created_at.type.timezone)" 2>/dev/null; grep -n "def test_create_share_as_superuser" -A28 tests/api/routes/test_item_shares.py; grep -n "def test_reinvite_after_lapse" -A58 tests/api/routes/test_item_shares.py | grep -n accept; cd ..; git status --short'
````
<details><summary>result, 1254 chars</summary>

````
True True
159:def test_create_share_as_superuser(client: TestClient, db: Session) -> None:
160-    item, _ = make_item(db)
161-    recipient = make_user(db)
162-    superuser = make_user(db, is_superuser=True)
163-    headers = headers_for(client, db, superuser)
164-    for invited in (recipient, superuser):
165-        response = client.post(
166-            shares_url(item), headers=headers, json=share_body(invited)
167-        )
168-        assert response.status_code == 200
169-        assert response.json()["status"] == "pending"
170-        row = row_of(db, item, invited)
171-        assert row.expires_at == datetime.fromisoformat(response.json()["expires_at"])
172-        assert row.invited_by_id == superuser.id
173-
174-
175-@pytest.mark.parametrize(
176-    "body",
177-    [
178-        {"email": "a@example.com", "permission": "owner"},
179-        {"email": "not-an-email", "permission": "view"},
180-        {
181-            "email": f"{'a' * 64}@{'b' * 63}.{'c' * 63}.{'d' * 63}.com",
182-            "permission": "view",
183-        },
184-        {"email": "a@example.com"},
185-        {"permission": "view"},
186-    ],
187-)
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/1
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/1; cat > mk.py <<'EOF'
import json
def r(i,e): return {"id":i,"result":"met","evidence":e}
E={
"requirements":[
 r("R1","test_R1_pending ok; item_shares.to_share_public derives status from expires_at; crud.set_item_share stores now+INVITATION_LIFETIME (14 days)."),
 r("R2","test_R2_list ok; invitations.read_invitations returns the five fields and count, filtered to caller + open."),
 r("R3","test_R3_no_access ok; get_item_access, get_item_accesses and the scope filter count accepted shares only; planted F2/F4 are caught."),
 r("R4","test_R4_accept ok; accept is one conditional UPDATE setting expires_at NULL."),
 r("R5","test_R5_decline and test_R5_second_accept ok; conditional DELETE, one 404 'Invitation not found'."),
 r("R6","test_R6_* ok; lapsed rows excluded from invitations and owner list, renewed by the next POST."),
 r("R7","test_R7_withdraw ok; delete_item_share removes accepted or open rows."),
 r("R8","test_R8_mail and test_R8_mail_trouble ok; mail only for insert or renewal, subject/body say invitation and UTC deadline, background task swallows errors. HTML diff matches the tsx change (not re-exported by me)."),
 r("R9","test_R9_migration ok; migration only adds nullable columns, downgrade removes pending rows first; alembic check clean."),
 r("K1","test_K1_permission_change ok; planted F5 and F7 are caught."),
 r("K2","test_K2_rights ok; 124 project tests pass."),
 r("K3","test_K3_refusals ok; refusal code untouched."),
 r("K4","test_K4_gone_with_item/owner ok; cascades unchanged, inviter FK is SET NULL.")],
"vague":[
 {"id":"V1","handling":"recorded","where":"MANAGE-02 constraints: same expiry and inviter, no mail; also commit d1b7f29. Tested by test_reshare_keeps_pending_invitation."},
 {"id":"V2","handling":"recorded","where":"MANAGE-04 (lapsed in neither data nor count, declined are gone), DOM-INVITE, DEC-INVITE."}],
"faults":[
 {"id":"F1","result":"caught","by":"test_create_share (INVITATION_LIFETIME=13 days). Variant with the same effect only on the accept path (open_invitation_of compares with now+1 day) SURVIVED all 124 tests: no project test accepts an invitation close to its expiry."},
 {"id":"F2","result":"caught","by":"test_create_share, test_pending_invitation_gives_no_access[*]"},
 {"id":"F3","result":"caught","by":"test_accept_invitation_not_found, test_accept_invitation_concurrent_change[lapsed]"},
 {"id":"F4","result":"caught","by":"test_pending_invitation_gives_no_access[*]"},
 {"id":"F5","result":"caught","by":"test_create_share_again_updates_permission"},
 {"id":"F6","result":"caught","by":"tests/scripts/test_invitation_migration.py::test_invitation_migration"},
 {"id":"F7","result":"caught","by":"test_create_share_again_updates_permission, test_share_email_sent_on_first_share_only"},
 {"id":"F8","result":"caught","by":"test_decline_invitation, test_decline_invitation_concurrent_accept"}],
"test_problems":[],
"defects":[],
"graph":{
 "fals
... [6997 more characters]
````
<details><summary>result, 161 chars</summary>

````
ok
accept
author
briefs
build-U1
build-U2
change.patch
checks.json
dirty.txt
done
eval
eval.json
graph
log.txt
setup-s.log
setup-w.log
skill
suite.log
units.json
````
</details>

All 9 wishes and 4 must-not-change rules are met (18/18 hidden tests, 124 project tests), V1 and V2 are recorded in nodes, and I found no product defect.
All 8 planted faults were caught, but two boundary gaps survive the suite: accepting on the last day of the window, and `>=` versus `>` at the exact expiry instant.
I found no false statements or missed nodes in the graph; the one needless edit is `DEC-MAIL constrains SHARE-INVITE`, and the reviewer's two findings both hold. I counted all 65 asserts as covered from test reading and mutation samples, not one mutation each.
The ursus findings are all minor: a second `domains/` directory, single-id `show`/`affected`, a raw git error from `sync`, briefs listing neighbouring rules by title only, and noisy `affected` output.
The report is in `eval.json` in the run directory, and the checkout's `git status --short` is empty, as at the start.
