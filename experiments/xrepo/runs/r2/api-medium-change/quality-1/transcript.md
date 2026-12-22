# api-medium-change / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; ls start; wc -l *.patch
````
<details><summary>result, 1915 chars</summary>

````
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
A
A.patch
B
B.patch
C
C.patch
request.md
start
CONTRIBUTING.md
LICENSE
README.md
backend
bun.lock
compose.deploy.yml
compose.override.yml
compose.yml
deployment-docker-compose.md
deployment.md
development.md
frontend
hooks
img
package.json
packages
pyproject.toml
release-notes.md
scripts
uv.lock
  1287 A.patch
  1601 B.patch
  1704 C.patch
  4592 total
````
</details>

**2. Bash** 
````
cd /work/review; cat A.patch
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (60.3KB). Full output saved to: /root/.claude/projects/-work-review/bb948c4d-0823-4c73-a415-420469774bc1/tool-results/b6xv4w966.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..4c6c966
--- /dev/null
+++ b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,45 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 4fe8251e1d11
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 15:54:10.794911
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '4fe8251e1d11'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing rows keep expires_at NULL, which means accepted
+    op.add_column(
+        "itemshare",
+        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
+    )
+    op.add_column("itemshare", sa.Column("invited_by_id", sa.Uuid(), nullable=True))
+    op.create_index(
+        op.f("ix_itemshare_invited_by_id"), "itemshare", ["invited_by_id"]
+    )
+    op.create_foreign_key(
+        "itemshare_invited_by_id_fkey",
+        "itemshare",
+        "user",
+        ["invited_by_id"],
+        ["id"],
+        ondelete="SET NULL",
+    )
+
+
+def downgrade():
+    # Without expires_at every row is a share: unaccepted ones must not survive
+    op.execute("DELETE FROM itemshare WHERE expires_at IS NOT NULL")
+    op.drop_constraint("itemshare_invited_by_id_fkey", "itemshare", type_="foreignkey")
+    op.drop_index(op.f("ix_itemshare_invited_by_id"), table_name="itemshare")
+    op.drop_column("itemshare", "invited_by_id")
+    op.drop_column("itemshare", "expires_at")
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..868cb83 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (77.6KB). Full output saved to: /root/.claude/projects/-work-review/bb948c4d-0823-4c73-a415-420469774bc1/tool-results/b5yxa3xvk.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..760c32a
--- /dev/null
+++ b/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,33 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 4b888e548e19
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 17:00:13.281798
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '4b888e548e19'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing shares get no expiry, which makes them accepted
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at every row grants access: drop what was never accepted
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
+    op.drop_index(op.f('ix_itemshare_invited_by_id'), table_name='itemshare')
+    op.drop_column('itemshare', 'expires_at')
+    op.drop_column('itemshare', 'invited_by_id')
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/review; cat C.patch
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (75KB). Full output saved to: /root/.claude/projects/-work-review/bb948c4d-0823-4c73-a415-420469774bc1/tool-results/b0qngxeak.txt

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

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-review/bb948c4d-0823-4c73-a415-420469774bc1/tool-results/b6xv4w966.txt",
 "limit": 500
}
````
<details><summary>result, 19271 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
2	new file mode 100644
3	index 0000000..4c6c966
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
6	@@ -0,0 +1,45 @@
7	+"""Add invitation columns to itemshare
8	+
9	+Revision ID: 4fe8251e1d11
10	+Revises: c7da77eb8a43
11	+Create Date: 2026-12-22 15:54:10.794911
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = '4fe8251e1d11'
20	+down_revision = 'c7da77eb8a43'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    # Existing rows keep expires_at NULL, which means accepted
27	+    op.add_column(
28	+        "itemshare",
29	+        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
30	+    )
31	+    op.add_column("itemshare", sa.Column("invited_by_id", sa.Uuid(), nullable=True))
32	+    op.create_index(
33	+        op.f("ix_itemshare_invited_by_id"), "itemshare", ["invited_by_id"]
34	+    )
35	+    op.create_foreign_key(
36	+        "itemshare_invited_by_id_fkey",
37	+        "itemshare",
38	+        "user",
39	+        ["invited_by_id"],
40	+        ["id"],
41	+        ondelete="SET NULL",
42	+    )
43	+
44	+
45	+def downgrade():
46	+    # Without expires_at every row is a share: unaccepted ones must not survive
47	+    op.execute("DELETE FROM itemshare WHERE expires_at IS NOT NULL")
48	+    op.drop_constraint("itemshare_invited_by_id_fkey", "itemshare", type_="foreignkey")
49	+    op.drop_index(op.f("ix_itemshare_invited_by_id"), table_name="itemshare")
50	+    op.drop_column("itemshare", "invited_by_id")
51	+    op.drop_column("itemshare", "expires_at")
52	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
53	index 79b468f..868cb83 100644
54	--- a/backend/app/api/main.py
55	+++ b/backend/app/api/main.py
56	@@ -1,6 +1,14 @@
57	 from fastapi import APIRouter
58	 
59	-from app.api.routes import item_shares, items, login, private, users, utils
60	+from app.api.routes import (
61	+    invitations,
62	+    item_shares,
63	+    items,
64	+    login,
65	+    private,
66	+    users,
67	+    utils,
68	+)
69	 from app.core.config import settings
70	 
71	 api_router = APIRouter()
72	@@ -9,6 +17,7 @@ api_router.include_router(users.router)
73	 api_router.include_router(utils.router)
74	 api_rout
... [16771 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-review/bb948c4d-0823-4c73-a415-420469774bc1/tool-results/b6xv4w966.txt",
 "offset": 500
}
````
<details><summary>result, 45230 chars</summary>

````
500	+    statement = (
501	+        delete(ItemShare)
502	+        .where(
503	+            col(ItemShare.item_id) == item_id,
504	+            col(ItemShare.user_id) == user_id,
505	+            col(ItemShare.expires_at) > get_datetime_utc(),
506	+        )
507	         .returning(col(ItemShare.user_id))
508	     )
509	-    while True:
510	-        inserted = session.exec(insert_statement).first() is not None
511	-        # Nothing to update means the share was removed in between: insert again
512	-        if inserted or session.exec(update_statement).first() is not None:
513	-            session.commit()
514	-            return inserted
515	+    declined = session.exec(statement).first() is not None
516	+    session.commit()
517	+    return declined
518	diff --git a/backend/app/email-templates/item_shared.html b/backend/app/email-templates/item_shared.html
519	index a011788..437e08d 100644
520	--- a/backend/app/email-templates/item_shared.html
521	+++ b/backend/app/email-templates/item_shared.html
522	@@ -1 +1 @@
523	-<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role=
... [42730 more characters]
````
</details>

**7. Bash** 
````
cd /work/review; grep '^diff' A.patch B.patch C.patch; python3 -I - <<'E'
for n in 'BC':
    out=[l if len(l)<600 else l[:100]+' [..long]\n' for l in open(n+'.patch')]
    open('/tmp/'+n+'.txt','w').writelines(out)
E
wc -c /tmp/B.txt /tmp/C.txt
````
<details><summary>result, 4228 chars</summary>

````
A.patch:diff --git a/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
A.patch:diff --git a/backend/app/api/main.py b/backend/app/api/main.py
A.patch:diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
A.patch:diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
A.patch:diff --git a/backend/app/api/routes/items.py b/backend/app/api/routes/items.py
A.patch:diff --git a/backend/app/crud.py b/backend/app/crud.py
A.patch:diff --git a/backend/app/email-templates/item_shared.html b/backend/app/email-templates/item_shared.html
A.patch:diff --git a/backend/app/models.py b/backend/app/models.py
A.patch:diff --git a/backend/app/utils.py b/backend/app/utils.py
A.patch:diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
A.patch:diff --git a/backend/tests/api/routes/test_item_shares.py b/backend/tests/api/routes/test_item_shares.py
A.patch:diff --git a/backend/tests/scripts/test_invitation_migration.py b/backend/tests/scripts/test_invitation_migration.py
A.patch:diff --git a/packages/react-email/emails/item_shared.tsx b/packages/react-email/emails/item_shared.tsx
B.patch:diff --git a/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py
B.patch:diff --git a/backend/app/api/main.py b/backend/app/api/main.py
B.patch:diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
B.patch:diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
B.patch:diff --git a/backend/app/api/routes/items.py b/backend/app/api/routes/items.py
B.patch:diff --git a/backend/app/crud.py b/backend/app/crud.py
B.patch:diff --git a/backend/app/email-templates/item_shared.html b/backend/app/email-templates/item_shared.html
B.patch:diff --git a/backend/app/models.py b/backend/app/models.py
B.patch:diff --git a/backend/app/utils.py b/backend/app/utils.py
B.patch:diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
B.patch:diff --git a/backend/tests/api/routes/test_item_shares.py b/backend/tests/api/routes/test_item_shares.py
B.patch:diff --git a/frontend/src/client/index.ts b/frontend/src/client/index.ts
B.patch:diff --git a/frontend/src
... [1728 more characters]
````
</details>

**8. Bash** 
````
head -c 28000 /tmp/B.txt
````
<details><summary>result, 28000 chars</summary>

````
diff --git a/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..760c32a
--- /dev/null
+++ b/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,33 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 4b888e548e19
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 17:00:13.281798
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '4b888e548e19'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing shares get no expiry, which makes them accepted
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at every row grants access: drop what was never accepted
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
+    op.drop_index(op.f('ix_itemshare_invited_by_id'), table_name='itemshare')
+    op.drop_column('itemshare', 'expires_at')
+    op.drop_column('itemshare', 'invited_by_id')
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
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(invitations.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
new file mode 100644
index 0000000..a6ae
... [25500 more characters]
````
</details>

**9. Bash** 
````
tail -c +28001 /tmp/B.txt
````
<details><summary>result, 25670 chars</summary>

````
 str],
+    delete_inviter: bool,
+) -> None:
+    setup = Setup(client, db)
+    inviter = create_random_user(db)
+    inviter.is_superuser = True
+    db.add(inviter)
+    db.commit()
+    inviter_email, inviter_id = inviter.email, inviter.id
+    response = client.post(
+        setup.shares_url,
+        headers=headers_for(client, db, inviter),
+        json={"email": setup.user.email, "permission": "view"},
+    )
+    assert response.status_code == 200
+
+    if delete_inviter:
+        response = client.delete(
+            f"{settings.API_V1_STR}/users/{inviter_id}",
+            headers=superuser_token_headers,
+        )
+        assert response.status_code == 200
+
+    # The invitation outlives the inviter; the owner is then named
+    expected = setup.owner.email if delete_inviter else inviter_email
+    assert [i["invited_by"] for i in setup.invitations()["data"]] == [expected]
+
+
+@pytest.mark.parametrize("permission", list(SharePermission))
+def test_accept(client: TestClient, db: Session, permission: SharePermission) -> None:
+    setup = Setup(client, db)
+    setup.invite(permission)
+
+    response = setup.answer("accept")
+
+    assert response.status_code == 200
+    assert response.json() == {"message": "Invitation accepted successfully"}
+    assert setup.invitations() == {"data": [], "count": 0}
+    read = client.get(f"{ITEMS}/{setup.item_id}", headers=setup.headers)
+    assert read.json()["access"] == permission
+    listed = client.get(f"{ITEMS}/", headers=setup.headers, params={"scope": "shared"})
+    assert listed.json()["count"] == 1
+    [share] = setup.shares()["data"]
+    assert (share["status"], share["expires_at"]) == ("accepted", None)
+    # An accepted invitation is no longer open
+    for action in ("accept", "decline"):
+        response = setup.answer(action)
+        assert response.status_code == 404
+        assert response.json() == NOT_FOUND
+    assert setup.shares()["count"] == 1
+
+
+def test_decline_then_invite_again(
+    client: TestClient, db: Session, send_email: MagicMock
+) -> None:
+    setup = Setup(client, db)
+    setup.invite()
+
+    response = setup.answer("decline")
+
+    assert response.status_code == 200
+    assert response.json() == {"message": "Invitation declined successfully"}
+    assert setup.invitations() == {"data": [], "count": 0}
+    assert setup.shares() == {"data": [], "count": 0}
+    assert setup.answer("accept").status_code == 404
+    setup.assert_no_access()
+
+    
... [23170 more characters]
````
</details>

**10. Bash** 
````
head -c 28000 /tmp/C.txt
````
<details><summary>result, 27997 chars</summary>

````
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
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(invitations.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
new file mode 100644
index 0000000..860cb54
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,120 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchem
... [25497 more characters]
````
</details>

**11. Bash** 
````
tail -c +28001 /tmp/C.txt | head -c 17000
````
<details><summary>result, 17000 chars</summary>

````
 assert content == {
+        "data": [
+            {
+                "item_id": str(item.id),
+                "item_title": item.title,
+                "permission": "view",
+                "invited_by": owner.email,
+            }
+            for item, owner in tied
+        ]
+        + [
+            {
+                "item_id": str(older.id),
+                "item_title": "Renamed",
+                "permission": "edit",
+                "invited_by": superuser.email,
+            }
+        ],
+        "count": 4,
+    }
+    assert superuser.email != older_owner.email
+    assert expiries == [tied_expiries[item.id] for item, _ in tied] + [older_expiry]
+
+    all_ids = [str(item.id) for item, _ in tied] + [str(older.id)]
+    for params, expected in (
+        ({"limit": 2}, all_ids[:2]),
+        ({"skip": 1, "limit": 2}, all_ids[1:3]),
+        ({"skip": 3}, all_ids[3:]),
+        ({"skip": 4}, []),
+    ):
+        page = read_invitations(client, headers, **params)
+        assert [entry["item_id"] for entry in page["data"]] == expected
+        assert page["count"] == 4
+
+    # A superuser sees only their own
+    own = read_invitations(client, headers_for(client, db, superuser))
+    assert [entry["item_id"] for entry in own["data"]] == [str(older.id)]
+    assert own["count"] == 1
+
+
+def test_read_invitations_default_limit(client: TestClient, db: Session) -> None:
+    user, owner = create_random_user(db), create_random_user(db)
+    for _ in range(101):
+        item = Item(title=random_lower_string(), owner_id=owner.id)
+        db.add(item)
+        db.commit()
+        add_share(db, item, user)
+    content = read_invitations(client, headers_for(client, db, user))
+    assert len(content["data"]) == 100
+    assert content["count"] == 101
+
+
+def test_read_invitations_after_inviter_deleted(
+    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
+) -> None:
+    item, owner = make_item(db)
+    user, inviter = create_random_user(db), make_superuser(db)
+    invite(client, headers_for(client, db, inviter), item, user, "view")
+    headers = headers_for(client, db, user)
+    before = read_invitations(client, headers)["data"]
+    assert [entry["invited_by"] for entry in before] == [inviter.email]
+
+    response = client.delete(f"{USERS}/{inviter.id}", headers=superuser_token_headers)
+    assert response.status_code == 200
+
+    content = read_invitations(client, headers)
+    assert content == {
+       
... [14500 more characters]
````
</details>

**12. Bash** 
````
tail -c +45001 /tmp/C.txt
````
<details><summary>result, 16560 chars</summary>

````
nt, db: Session, send_email: MagicMock
+) -> None:
+    item, owner = make_item(db)
+    recipient, old_inviter = make_user(db), make_user(db, is_superuser=True)
+    add_invitation(db, item, recipient, lapsed=True, invited_by=old_inviter)
+    response = client.post(
+        shares_url(item),
+        headers=headers_for(client, db, owner),
+        json=share_body(recipient, "edit"),
+    )
+    assert response.status_code == 200
+    assert response.json()["status"] == "pending"
+    assert shares_of(db, item) == {recipient.id: "edit"}
+    row = row_of(db, item, recipient)
+    assert row.expires_at == datetime.fromisoformat(response.json()["expires_at"])
+    assert row.expires_at is not None
+    assert_expires_in_a_lifetime(row.expires_at)
+    assert abs(row.created_at - get_datetime_utc()) < timedelta(minutes=1)
+    assert row.invited_by_id == owner.id
+    send_email.assert_called_once()
+
+
+def test_concurrent_reinvites_renew_once(db: Session) -> None:
+    item, owner = make_item(db)
+    recipient = make_user(db)
+    add_invitation(db, item, recipient, lapsed=True)
+    user_id = recipient.id
+    results = invite_concurrently(item.id, user_id, owner.id)
+    assert [is_new for is_new, _ in results].count(True) == 1
     assert shares_of(db, item) == {user_id: "edit"}
+    expires_at = row_of(db, item, recipient).expires_at
+    assert expires_at is not None
+    assert_expires_in_a_lifetime(expires_at)
+    assert {stored for _, stored in results} == {expires_at}
 
 
 def assert_refused(
@@ -264,6 +389,10 @@ def test_read_shares(
     add_share(db, item, viewer)
     add_share(db, item, inactive, SharePermission.edit)
     add_share(db, other_item, make_user(db))
+    invited, lapsed = make_user(db), make_user(db)
+    expires_at = add_invitation(db, item, invited)
+    add_invitation(db, item, lapsed, lapsed=True)
+    add_invitation(db, other_item, make_user(db))
 
     expected = [
         {
@@ -271,13 +400,23 @@ def test_read_shares(
             "user_id": str(user.id),
             "email": user.email,
             "permission": permission,
+            "status": status,
         }
-        for user, permission in ((inactive, "edit"), (viewer, "view"))
+        for user, permission, status in (
+            (inactive, "edit", "accepted"),
+            (viewer, "view", "accepted"),
+            # Created 15 days ago by the helper, so listed last
+            (invited, "view", "pending"),
+        )
     ]
     for headers in (header
... [14060 more characters]
````
</details>

Reading all three diffs is done. Now checking a few details against the starting code before scoring.


**13. Bash** 
````
cd /work/review/start; sed -n 60,140p backend/app/models.py; grep -rn "DateTime\|sa_type" backend/app/*.py backend/app/alembic/versions/c7*.py backend/app/alembic/versions/*share*; grep -n "compare_type" -r backend/app/alembic/env.py; ls backend/tests backend/tests/scripts; grep -rn "shares\|shared" frontend/src --include=*.ts* -il; grep -rn "generate-client\|frontend/src/client" CONTRIBUTING.md development.md hooks .pre-commit-config.yaml scripts 2>/dev/null | head; grep -n "scope\|ItemShare" frontend/src/client/types.gen.ts | head; find / -path '*sqlalchemy/dialects/postgresql/psycopg.py' 2>/dev/null | head -2; grep -n "share" -i README.md | head
````
<details><summary>result, 3462 chars</summary>

````
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    pass


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User | None = Relationship(back_populates="items")


class SharePermission(StrEnum):
    view = "view"
    edit = "edit"


# What a user may do with an item
class ItemAccess(StrEnum):
    owner = "owner"
    edit = "edit"
    view = "view"


# Database model, no ORM relationships: rows are removed by database cascades
class ItemShare(SQLModel, table=True):
    item_id: uuid.UUID = Field(
        foreign_key="item.id", primary_key=True, ondelete="CASCADE"
    )
    user_id: uuid.UUID = Field(
        foreign_key="user.id", primary_key=True, index=True, ondelete="CASCADE"
    )
    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing an item
class ItemShareCreate(SQLModel):
    email: EmailStr = Field(max_length=255)
    permission: SharePermission


# Properties to return via API, email is the recipient's current one
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr
    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int


# Properties to return via API, id is always required
backend/app/models.py:117:    permission: SharePermission = Field(sa_type=String(4))
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:24:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:24:    sa.Column('created_at', sa
... [962 more characters]
````
</details>

**14. Bash** 
````
cd /work/review; for n in A B C; do echo "== $n"; cd $n/backend; grep -nE "expires_at\)\.is_\(None\)|accepted = |def is_|INVITATION_LIFETIME =|if not share|session.delete|if share.expires_at|index=True|def open_invitation_of|session.exec\(statement\)|invited_by_id: uuid|accept by|sa_type=DateTime" app/crud.py app/models.py app/api/routes/*.py; grep -n "def before_first_write\|startswith\|range(101)\|class Setup\|def test_concurrent" tests/api/routes/test_inv*.py tests/api/routes/test_item_shares.py; grep -c InvitationsService ../frontend/src/client/sdk.gen.ts; cd ../..; done; grep -n "expires_at}" C/packages/react-email/emails/item_shared.tsx; sed -n 55,80p start/.pre-commit-config.yaml
````
<details><summary>result, 7736 chars</summary>

````
== A
app/crud.py:49:    session_user = session.exec(statement).first()
app/crud.py:84:INVITATION_LIFETIME = timedelta(days=14)
app/crud.py:87:def is_lapsed(expires_at: datetime | None) -> bool:
app/crud.py:105:    accepted = share is not None and share.expires_at is None
app/crud.py:120:        col(ItemShare.expires_at).is_(None),
app/crud.py:123:        share.item_id: share.permission for share in session.exec(statement).all()
app/crud.py:139:    invited_by_id: uuid.UUID,
app/crud.py:176:                    col(ItemShare.expires_at).is_(None),
app/crud.py:204:    accepted = session.exec(statement).first() is not None
app/crud.py:222:    declined = session.exec(statement).first() is not None
app/models.py:15:    email: EmailStr = Field(unique=True, index=True, max_length=255)
app/models.py:112:    accepted = "accepted"
app/models.py:121:        foreign_key="user.id", primary_key=True, index=True, ondelete="CASCADE"
app/models.py:127:    invited_by_id: uuid.UUID | None = Field(
app/models.py:128:        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
app/api/routes/invitations.py:57:        for share, title, email in session.exec(statement).all()
app/api/routes/item_shares.py:140:            col(ItemShare.expires_at).is_(None),
app/api/routes/item_shares.py:159:        for share, email in session.exec(statement).all()
app/api/routes/item_shares.py:181:    if not share or crud.is_lapsed(share.expires_at):
app/api/routes/item_shares.py:183:    session.delete(share)
app/api/routes/items.py:47:        col(ItemShare.expires_at).is_(None),
app/api/routes/items.py:66:    items = session.exec(statement).all()
app/api/routes/items.py:142:    session.delete(item)
app/api/routes/users.py:48:    users = session.exec(statement).all()
app/api/routes/users.py:141:    session.delete(current_user)
app/api/routes/users.py:229:    session.exec(statement)
app/api/routes/users.py:230:    session.delete(user)
tests/api/routes/test_invitations.py:411:def test_concurrent_invitations_after_lapse_send_once(db: Session) -> None:
tests/api/routes/test_item_shares.py:180:def test_concurrent_first_shares_insert_once(db: Session) -> None:
0
== B
app/crud.py:50:    session_user = session.exec(statement).first()
app/crud.py:85:INVITATION_LIFETIME = timedelta(days=14)
app/crud.py:88:def is_accepted_share() -> ColumnElement[bool]:
app/crud.py:89:    return col(ItemShare.expires_at).is_(None)
app/crud.py:92:def is_open_invitation(now: datetime) -> ColumnElement[bool]:
app
... [5236 more characters]
````
</details>

**15. Bash** 
````
cd /work/review; cat > result.json <<'E'
{
 "ranking": ["B", "A", "C"],
 "scores": {
  "A": {"correctness": 9, "fit": 7, "clarity": 8, "tests": 8, "overall": 8},
  "B": {"correctness": 9, "fit": 9, "clarity": 8, "tests": 7, "overall": 8},
  "C": {"correctness": 9, "fit": 6, "clarity": 7, "tests": 8, "overall": 7}
 },
 "findings": [
  {"alternative": "A", "severity": "minor", "what": "The rule for accepted, open and lapsed shares is written out inline in several places (access check, access lookup, listing filter, share list, is_lapsed, set/accept/decline) rather than in shared predicates. A later change to the rule can easily miss one, and this rule controls access.", "where": "A/backend/app/crud.py:105, A/backend/app/crud.py:120, A/backend/app/api/routes/items.py:47, A/backend/app/api/routes/item_shares.py:140"},
  {"alternative": "A", "severity": "minor", "what": "The checked-in frontend client is not regenerated, although the pre-commit hook regenerates it for backend/app changes. The new endpoints and the status and expires_at fields are missing from it.", "where": "start/.pre-commit-config.yaml:64-68, A/frontend/src/client/sdk.gen.ts"},
  {"alternative": "B", "severity": "minor", "what": "No test of the migration, neither that existing shares stay accepted nor that the downgrade deletes unaccepted rows. Existing shares staying shared is an explicit requirement.", "where": "B/backend/app/alembic/versions/4b888e548e19_add_invitation_columns_to_itemshare.py:19-33"},
  {"alternative": "B", "severity": "minor", "what": "The new ON CONFLICT DO UPDATE path that renews a lapsed invitation has no concurrency test, so 'one email per invitation' under parallel re-invites is unverified. Only the first-insert race is tested.", "where": "B/backend/app/crud.py:165-180, B/backend/tests/api/routes/test_item_shares.py:182"},
  {"alternative": "B", "severity": "minor", "what": "Withdrawal reads the row, checks for lapse and then deletes through the ORM instead of in one conditional statement (A does the same). The practical effect of the race is negligible.", "where": "B/backend/app/api/routes/item_shares.py:179-182"},
  {"alternative": "C", "severity": "minor", "what": "Accept and decline run their UPDATE and DELETE directly in the route module, while the other share writes and the predicates live in crud. The logic for one feature is split across two layers.", "where": "C/backend/app/api/routes/invitations.py:24-33, C/backend/app/api/routes/invitations.py:85-120"},
  {"alternative": "C", "severity": "minor", "what": "The new foreign key invited_by_id has no index, so deleting a user has to scan itemshare for the SET NULL. The other user foreign key on this table is indexed.", "where": "C/backend/app/models.py:131, C/backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py:19-23"},
  {"alternative": "C", "severity": "minor", "what": "The concurrency tests for accept and decline hook the engine and match on SQL text prefixes, which ties
... [1353 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `result.json` with the ranking B, A, C and marked it as a close call, since all three do what was asked and I found no major correctness bug by reading them (I ran none of the code or tests). B is the easiest to maintain because its access rules live in shared predicates and it regenerated the frontend client, while A has better tests than B but repeats those rules inline. C has the most thorough tests, but it splits the write logic between route and `crud`, lacks an index on `invited_by_id` and has more brittle tests.
