# api-medium-change / quality-2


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
  1550 A.patch
  1584 B.patch
  1163 C.patch
  4297 total
````
</details>

**2. Bash** 
````
cd /work/review; cat A.patch | awk '/^diff/{p=!/frontend\/src\/client|bun.lock/} p'
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (53.1KB). Full output saved to: /root/.claude/projects/-work-review/4931ccd6-96ba-4035-8041-977f4c4d4b46/tool-results/b51io96ew.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py b/backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
new file mode 100644
index 0000000..d75b639
--- /dev/null
+++ b/backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
@@ -0,0 +1,31 @@
+"""Add invitation fields to itemshare
+
+Revision ID: 765df71adb4b
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 17:21:50.900425
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '765df71adb4b'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing shares get NULL in expires_at, which means accepted
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at an unanswered invitation would turn into access
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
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

**3. Bash** 
````
cd /work/review; cat C.patch; 
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (56.2KB). Full output saved to: /root/.claude/projects/-work-review/4931ccd6-96ba-4035-8041-977f4c4d4b46/tool-results/bn26oh9cg.txt

Preview (first 2KB):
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
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'a7f3c1d9e2b4'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Both nullable without default: existing shares have no expiry, so they
+    # are accepted
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key(
+        'itemshare_invited_by_id_fkey', 'itemshare', 'user',
+        ['invited_by_id'], ['id'], ondelete='SET NULL'
+    )
+
+
+def downgrade():
+    # The older code grants access for every row: drop what was never accepted
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/review; for f in A B C; do echo "== $f"; grep '^diff' $f.patch | awk '{print $3}'; done
````
<details><summary>result, 1676 chars</summary>

````
== A
a/backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
a/backend/app/api/main.py
a/backend/app/api/routes/invitations.py
a/backend/app/api/routes/item_shares.py
a/backend/app/api/routes/items.py
a/backend/app/crud.py
a/backend/app/email-templates/item_shared.html
a/backend/app/models.py
a/backend/app/utils.py
a/backend/tests/api/routes/test_invitations.py
a/backend/tests/api/routes/test_item_shares.py
a/frontend/src/client/index.ts
a/frontend/src/client/sdk.gen.ts
a/frontend/src/client/types.gen.ts
a/packages/react-email/emails/item_shared.tsx
== B
a/backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
a/backend/app/api/main.py
a/backend/app/api/routes/invitations.py
a/backend/app/api/routes/item_shares.py
a/backend/app/api/routes/items.py
a/backend/app/crud.py
a/backend/app/email-templates/item_shared.html
a/backend/app/models.py
a/backend/app/utils.py
a/backend/tests/api/routes/test_invitations.py
a/backend/tests/api/routes/test_item_shares.py
a/backend/tests/scripts/test_invitation_migration.py
a/backend/tests/utils/share.py
a/packages/react-email/emails/item_shared.tsx
== C
a/backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
a/backend/app/api/main.py
a/backend/app/api/routes/invitations.py
a/backend/app/api/routes/item_shares.py
a/backend/app/api/routes/items.py
a/backend/app/crud.py
a/backend/app/email-templates/item_shared.html
a/backend/app/models.py
a/backend/app/utils.py
a/backend/tests/api/routes/test_invitations.py
a/backend/tests/api/routes/test_item_shares.py
a/backend/tests/scripts/test_migrations.py
a/packages/react-email/emails/item_shared.tsx
````
</details>

**5. Bash** 
````
cd /work/review; cat > /tmp/f.awk <<'E'
/^diff/{p = ($3 ~ /backend\/app\/(api|crud|models|utils)/)}
p
E
awk -f /tmp/f.awk A.patch
````
<details><summary>result, 18825 chars</summary>

````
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
index 0000000..4e47ae5
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,90 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchemy.orm import aliased
+from sqlmodel import col, func, select
+
+from app import crud
+from app.api.deps import CurrentUser, SessionDep
+from app.models import (
+    InvitationPublic,
+    InvitationsPublic,
+    Item,
+    ItemShare,
+    Message,
+    User,
+    get_datetime_utc,
+)
+
+router = APIRouter(prefix="/invitations", tags=["invitations"])
+
+
+@router.get("/", response_model=InvitationsPublic)
+def read_invitations(
+    session: SessionDep,
+    current_user: CurrentUser,
+    skip: int = 0,
+    limit: int = 100,
+) -> Any:
+    """
+    Retrieve your open invitations.
+    """
+    filters = (
+        col(ItemShare.user_id) == current_user.id,
+        crud.is_open_invitation(get_datetime_utc()),
+    )
+    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
+    count = session.exec(count_statement).one()
+    owner = aliased(User)
+    inviter = aliased(User)
+    statement = (
+        select(
+            ItemShare,
+            col(Item.title),
+            # The owner stands in if the inviter's account is gone
+            func.coalesce(inviter.email, owner.email),
+        )
+        .join(Item, col(Item.id) == col(ItemShare.item_id))
+        .join(owner, col(owner.id) == col(Item.owner_id))
+        .outerjoin(inviter, col(inviter.id) == col(ItemShare.invited_by_id))
+        .where(*filters)
+        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))
+        .offset(skip)
+        .
... [16325 more characters]
````
</details>

**6. Bash** 
````
cd /work/review; awk -f /tmp/f.awk B.patch
````
<details><summary>result, 20206 chars</summary>

````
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
index 0000000..9df6de8
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,88 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchemy.orm import aliased
+from sqlmodel import col, func, select
+
+from app import crud
+from app.api.deps import CurrentUser, SessionDep
+from app.models import (
+    InvitationPublic,
+    InvitationsPublic,
+    Item,
+    ItemShare,
+    Message,
+    User,
+    get_datetime_utc,
+)
+
+router = APIRouter(prefix="/invitations", tags=["invitations"])
+
+
+@router.get("/", response_model=InvitationsPublic)
+def read_invitations(
+    session: SessionDep,
+    current_user: CurrentUser,
+    skip: int = 0,
+    limit: int = 100,
+) -> Any:
+    """
+    Retrieve your open invitations.
+    """
+    filters = (
+        col(ItemShare.user_id) == current_user.id,
+        crud.is_open_invitation(get_datetime_utc()),
+    )
+    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
+    count = session.exec(count_statement).one()
+
+    sender = aliased(User)
+    owner = aliased(User)
+    # A sender whose account is gone is stood in for by the item's owner
+    invited_by = func.coalesce(col(sender.email), col(owner.email))
+    statement = (
+        select(ItemShare, col(Item.title), invited_by)
+        .join(Item, col(Item.id) == col(ItemShare.item_id))
+        .join(owner, col(owner.id) == col(Item.owner_id))
+        .outerjoin(sender, col(sender.id) == col(ItemShare.invited_by_id))
+        .where(*filters)
+        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))
+        .offset(skip)
+        .limit(li
... [17706 more characters]
````
</details>

**7. Bash** 
````
cd /work/review; awk -f /tmp/f.awk C.patch
````
<details><summary>result, 19282 chars</summary>

````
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
index 0000000..6d38d1c
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,83 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchemy.orm import aliased
+from sqlmodel import col, func, select
+
+from app import crud
+from app.api.deps import CurrentUser, SessionDep
+from app.models import (
+    InvitationPublic,
+    InvitationsPublic,
+    Item,
+    ItemShare,
+    Message,
+    User,
+    get_datetime_utc,
+)
+
+router = APIRouter(prefix="/invitations", tags=["invitations"])
+
+
+@router.get("/", response_model=InvitationsPublic)
+def read_invitations(
+    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
+) -> Any:
+    """
+    Retrieve your open invitations.
+    """
+    filters = (
+        col(ItemShare.user_id) == current_user.id,
+        crud.is_open_invitation(get_datetime_utc()),
+    )
+    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
+    count = session.exec(count_statement).one()
+    inviter = aliased(User)
+    owner = aliased(User)
+    statement = (
+        select(
+            ItemShare,
+            col(Item.title),
+            # The owner stands in if the inviting account has been deleted
+            func.coalesce(col(inviter.email), col(owner.email)),
+        )
+        .join(Item, col(Item.id) == col(ItemShare.item_id))
+        .join(owner, col(owner.id) == col(Item.owner_id))
+        .outerjoin(inviter, col(inviter.id) == col(ItemShare.invited_by_id))
+        .where(*filters)
+        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))
+        .offset(skip)
+       
... [16782 more characters]
````
</details>

**8. Bash** 
````
cd /work/review/start/backend; grep -rn "DateTime\|created_at" app/models.py app/alembic/versions/*.py; grep -n -A3 'name = "sqlmodel"' ../uv.lock | head; find / -name sqltypes.py -path '*sqlmodel*' 2>/dev/null | head; find / -path '*site-packages/sqlmodel/main.py' 2>/dev/null; grep -rn "alembic check\|autogenerate" ../scripts scripts .. --include=*.sh --include=*.yml 2>/dev/null | head; ls tests tests/*; cat app/alembic/versions/c7da*.py; grep -n "def delete_user" -A20 app/api/routes/users.py
````

**9. Bash** 
````
cd /work/review; for f in A B C; do echo "=== $f"; awk '/^diff/{p=($3 ~ /tests\//)} p' $f.patch; done
````
<details><summary>result, 4145 chars</summary>

````
app/models.py:55:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
app/models.py:62:    created_at: datetime | None = None
app/models.py:90:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
app/models.py:118:    created_at: datetime = Field(default_factory=get_datetime_utc)
app/models.py:144:    created_at: datetime | None = None
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:24:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:1:"""Add created_at to User and Item
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:22:    op.add_column('item', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:23:    op.add_column('user', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:29:    op.drop_column('user', 'created_at')
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py:30:    op.drop_column('item', 'created_at')
83:    { name = "sqlmodel" },
84-]
85-
86-[package.dev-dependencies]
--
110:    { name = "sqlmodel", specifier = ">=0.0.46,<1.0.0" },
111-]
112-
113-[package.metadata.requires-dev]
--
/root/.cache/uv/archive-v0/k4OzYfuxxvV74Q3l/sqlmodel/sql/sqltypes.py
tests/__init__.py
tests/conftest.py

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api:
__init__.py
routes

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
user.py
utils.py
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:36.288253

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7da77eb8a43'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemshare',
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('permission', sa.String(length=4), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('item_id', 'user_id')
    )
    op.create_index(op.f('i
... [1645 more characters]
````
</details>
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (66.6KB). Full output saved to: /root/.claude/projects/-work-review/4931ccd6-96ba-4035-8041-977f4c4d4b46/tool-results/by9i2kahy.txt

Preview (first 2KB):
=== A
diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
new file mode 100644
index 0000000..f6877e8
--- /dev/null
+++ b/backend/tests/api/routes/test_invitations.py
@@ -0,0 +1,337 @@
+import uuid
+from collections.abc import Generator
+from concurrent.futures import ThreadPoolExecutor
+from datetime import datetime, timedelta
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
+from tests.utils.item import create_random_item
+from tests.utils.user import authentication_token_from_email, create_random_user
+
+ITEMS = f"{settings.API_V1_STR}/items"
+INVITATIONS = f"{settings.API_V1_STR}/invitations"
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
+class Setup:
+    """An item, its owner and a user to invite."""
+
+    def __init__(self, client: TestClient, db: Session) -> None:
+        self.client = client
+        self.db = db
+        self.item = create_random_item(db)
+        self.item_id = self.item.id
+        self.owner = db.get_one(User, self.item.owner_id)
+        self.user = create_random_user(db)
+        self.user_id = self.user.id
+        self.owner_headers = authentication_token_from_email(
+            client=client, email=self.owner.email, db=db
+        )
+        self.headers = authentication_token_from_email(
+            client=client, email=self.user.email, db=db
+        )
...
</persisted-output>
````
</details>

I'm comparing the three diffs. Next I'm checking timezone handling in the models, then reading the tests.


**10. Bash** 
````
d=/root/.cache/uv/archive-v0/k4OzYfuxxvV74Q3l; grep -n "datetime\|DateTime\|AwareDatetime" $d/sqlmodel/main.py | head -30; ls /root/.cache/uv/archive-v0/*/ -d | head -0; find / -maxdepth 6 -name 'sqlmodel-*' 2>/dev/null
````
<details><summary>result, 436 chars</summary>

````
9:from datetime import date, datetime, time, timedelta
28:from pydantic import AwareDatetime, BaseModel, Discriminator, EmailStr, NaiveDatetime
34:    DateTime,
78:from .sql.sqltypes import AutoString, UTCDateTime
758:    if issubclass(type_, (datetime, AwareDatetime, NaiveDatetime)):
760:            return DateTime(timezone=False)
761:        return UTCDateTime()
/root/.cache/uv/archive-v0/k4OzYfuxxvV74Q3l/sqlmodel-0.0.50.dist-info
````
</details>

**11. Bash** 
````
cd /work/review; awk '/^diff/{p=($3 ~ /tests\//)} p' A.patch
````
<details><summary>result, 16548 chars</summary>

````
diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
new file mode 100644
index 0000000..f6877e8
--- /dev/null
+++ b/backend/tests/api/routes/test_invitations.py
@@ -0,0 +1,337 @@
+import uuid
+from collections.abc import Generator
+from concurrent.futures import ThreadPoolExecutor
+from datetime import datetime, timedelta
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
+from tests.utils.item import create_random_item
+from tests.utils.user import authentication_token_from_email, create_random_user
+
+ITEMS = f"{settings.API_V1_STR}/items"
+INVITATIONS = f"{settings.API_V1_STR}/invitations"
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
+class Setup:
+    """An item, its owner and a user to invite."""
+
+    def __init__(self, client: TestClient, db: Session) -> None:
+        self.client = client
+        self.db = db
+        self.item = create_random_item(db)
+        self.item_id = self.item.id
+        self.owner = db.get_one(User, self.item.owner_id)
+        self.user = create_random_user(db)
+        self.user_id = self.user.id
+        self.owner_headers = authentication_token_from_email(
+            client=client, email=self.owner.email, db=db
+        )
+        self.headers = authentication_token_from_email(
+            client=client, email=self.user.email, db=db
+        )
+        self.shares_url = f"{ITEMS}/{self.item_id}/shares"
+
+    def invite(self, permission: str = "view") -> dict[str, Any]:
+        response = self.client.post(
+            self.shares_url,
+            headers=self.owner_headers,
+            json={"email": self.user.email, "permission": permission},
+        )
+        assert response.status_code == 200
+        content: dict[str, Any] = response.json()
+        return content
+
+    def answer(self, action: str) -> int:
+        response = self.client.post(
+   
... [14048 more characters]
````
</details>

**12. Bash** 
````
cd /work/review; awk '/^diff/{p=($3 ~ /tests\//)} p' B.patch
````
<details><summary>result, 2201 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-review/4931ccd6-96ba-4035-8041-977f4c4d4b46/tool-results/b77d71oc7.txt

Preview (first 2KB):
diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
new file mode 100644
index 0000000..3be4256
--- /dev/null
+++ b/backend/tests/api/routes/test_invitations.py
@@ -0,0 +1,289 @@
+import uuid
+from datetime import datetime, timedelta
+from typing import Any
+
+import pytest
+from fastapi.testclient import TestClient
+from sqlmodel import Session
+
+from app.core.config import settings
+from app.models import Item, SharePermission, User, get_datetime_utc
+from tests.utils.share import (
+    add_invitation,
+    add_share,
+    headers_for,
+    make_item,
+    make_user,
+    share_rows,
+    shares_of,
+)
+
+ITEMS = f"{settings.API_V1_STR}/items"
+USERS = f"{settings.API_V1_STR}/users"
+INVITATIONS = f"{settings.API_V1_STR}/invitations"
+
+
+def list_invitations(
+    client: TestClient, headers: dict[str, str], **params: Any
+) -> dict[str, Any]:
+    response = client.get(f"{INVITATIONS}/", headers=headers, params=params)
+    assert response.status_code == 200
+    content: dict[str, Any] = response.json()
+    return content
+
+
+def answer(
+    client: TestClient, headers: dict[str, str], item_id: uuid.UUID, verb: str
+) -> tuple[int, Any]:
+    response = client.post(f"{INVITATIONS}/{item_id}/{verb}", headers=headers)
+    return response.status_code, response.json()
+
+
+def state(db: Session, item: Item) -> dict[uuid.UUID, tuple[str, datetime | None]]:
+    return {
+        user_id: (share.permission, share.expires_at)
+        for user_id, share in share_rows(db, item).items()
+    }
+
+
+@pytest.mark.parametrize("is_superuser", [False, True])
+def test_read_invitations(client: TestClient, db: Session, is_superuser: bool) -> None:
+    user = make_user(db, is_superuser=is_superuser)
+    headers = headers_for(client, db, user)
+    item, _ = make_item(db)
+    sender = make_user(db, is_superuser=True)
+    expires_at = add_invitation(db, item, user, SharePermission.edit, invited_by=sender)
...
</persisted-output>
````
</details>

**13. Bash** 
````
cd /work/review; awk '/^diff/{p=($3 ~ /tests\//)} p' C.patch
````
<details><summary>result, 19228 chars</summary>

````
diff --git a/backend/tests/api/routes/test_invitations.py b/backend/tests/api/routes/test_invitations.py
new file mode 100644
index 0000000..7b98fbe
--- /dev/null
+++ b/backend/tests/api/routes/test_invitations.py
@@ -0,0 +1,323 @@
+import uuid
+from collections.abc import Generator
+from datetime import datetime, timedelta
+from typing import Any
+from unittest.mock import MagicMock, patch
+
+import pytest
+from fastapi.testclient import TestClient
+from httpx import Response
+from sqlmodel import Session
+
+from app.core.config import settings
+from app.models import Item, ItemShare, User, get_datetime_utc
+from tests.utils.item import create_random_item
+from tests.utils.user import authentication_token_from_email, create_random_user
+
+ITEMS = f"{settings.API_V1_STR}/items"
+INVITATIONS = f"{settings.API_V1_STR}/invitations"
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
+class Case:
+    """An item with its owner and a person to invite."""
+
+    def __init__(self, client: TestClient, db: Session) -> None:
+        self.client = client
+        self.db = db
+        self.item = create_random_item(db)
+        self.item_id = self.item.id
+        self.owner = db.get_one(User, self.item.owner_id)
+        self.guest = create_random_user(db)
+        self.owner_headers = self.headers(self.owner)
+        self.guest_headers = self.headers(self.guest)
+        self.shares = f"{ITEMS}/{self.item_id}/shares"
+
+    def headers(self, user: User) -> dict[str, str]:
+        return authentication_token_from_email(
+            client=self.client, email=user.email, db=self.db
+        )
+
+    def invite(
+        self, permission: str = "view", headers: dict[str, str] | None = None
+    ) -> dict[str, Any]:
+        response = self.client.post(
+            self.shares,
+            headers=headers or self.owner_headers,
+            json={"email": self.guest.email, "permission": permission},
+        )
+        assert response.status_code == 200
+        content: dict[str, Any] = response.json()
+        return content
+
+    def answer(self, action: str) -> Response:
+        return self.client.post(
+            f"{INVITATIONS}/{self.item_id}/{action}", headers=self.g
... [16728 more characters]
````
</details>

**14. Bash** 
````
cd /work/review; for f in A B C; do echo "=== $f"; awk '/^diff/{p=($3 ~ /emails\/|email-templates/)} p' $f.patch | grep '^[+-]' | cut -c1-600; done; grep -rn "ItemShare\|set_item_share\|shares" start/backend/app --include=*.py | grep -v "alembic\|routes/item_shares\|crud.py\|models.py"; grep -rn "shares\|shared" start/frontend/src --include=*.tsx | grep -v client | head
````
<details><summary>result, 7409 chars</summary>

````
=== A
--- a/backend/app/email-templates/item_shared.html
+++ b/backend/app/email-templates/item_shared.html
-<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in
+<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Invitation to an item</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-i
--- a/packages/react-email/emails/item_shared.tsx
+++ b/packages/react-email/emails/item_shared.tsx
+  expires_at: string
+  expires_at = "{{ expires_at }}",
-      title={`${project_name} - Item shared with you`}
-      preview={`An item was shared with you on ${project_name}`}
+      title={`${project_name} - Invitation to an item`}
+      preview={`You have been invited to an item on ${project_name}`}
-      <Heading>An item was shared with you</Heading>
+      <Heading>You have been invited to an item</Heading>
-        You have been given access to an item on {project_name}:
+        You have been invited to an item on {project_name}. You get access once
+        you accept the invitation.
-        <Detail label="Shared by" value={shared_by} />
+        <Detail label="Invited by" value={shared_by} />
+        <Detail label="Accept until" value={expires_at} />
-      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
+      <Text style={bodyTextStyle}>Sign in to accept or decline it:</Text>
=== B
--- a/backend/app/email-templates/item_shared.html
+++ b/backend/app/email-templates/item_shared.html
-<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Trans
... [4909 more characters]
````
</details>

**15. Bash** 
````
cd /work/review; awk '/^diff/{p=($3 ~ /tests\//)} p' B.patch | head -330 | tail -270
````
<details><summary>result, 9936 chars</summary>

````
+    expires_at = add_invitation(db, item, user, SharePermission.edit, invited_by=sender)
+    # Somebody else's invitation to the same item and to another one
+    add_invitation(db, item, make_user(db))
+    add_invitation(db, make_item(db)[0], make_user(db))
+    add_share(db, make_item(db)[0], user)
+    add_invitation(db, make_item(db)[0], user, lapsed=True)
+
+    content = list_invitations(client, headers)
+
+    assert content["count"] == 1
+    [invitation] = content["data"]
+    assert datetime.fromisoformat(invitation.pop("expires_at")) == expires_at
+    assert invitation == {
+        "item_id": str(item.id),
+        "item_title": item.title,
+        "permission": "edit",
+        "invited_by": sender.email,
+    }
+
+    # Title and sender email are the current ones
+    item.title = "Renamed"
+    sender.email = f"new-{sender.email}"
+    db.add(item)
+    db.add(sender)
+    db.commit()
+    [invitation] = list_invitations(client, headers)["data"]
+    assert invitation["item_title"] == "Renamed"
+    assert invitation["invited_by"] == sender.email
+
+
+def test_read_invitations_paging(client: TestClient, db: Session) -> None:
+    user = make_user(db)
+    now = get_datetime_utc()
+    items = [make_item(db)[0] for _ in range(3)]
+    older, tied = items[0], items[1:]
+    add_invitation(db, older, user, created_at=now - timedelta(days=1))
+    for item in tied:
+        add_invitation(db, item, user, created_at=now)
+    expected = [str(i) for i in (*sorted(item.id for item in tied), older.id)]
+    headers = headers_for(client, db, user)
+
+    for skip in range(3):
+        content = list_invitations(client, headers, skip=skip, limit=1)
+        assert content["count"] == 3
+        assert [i["item_id"] for i in content["data"]] == [expected[skip]]
+
+
+@pytest.mark.parametrize("permission", list(SharePermission))
+def test_accept_invitation(
+    client: TestClient, db: Session, permission: SharePermission
+) -> None:
+    item, owner = make_item(db)
+    user = make_user(db)
+    add_invitation(db, item, user, permission, invited_by=owner)
+    headers = headers_for(client, db, user)
+
+    assert answer(client, headers, item.id, "accept") == (
+        200,
+        {"message": "Invitation accepted"},
+    )
+
+    assert state(db, item) == {user.id: (permission, None)}
+    read = client.get(f"{ITEMS}/{item.id}", headers=headers)
+    assert read.status_code == 200
+    assert read.json()["access"] == permission
+    listed = clie
... [7436 more characters]
````
</details>

**16. Bash** 
````
cd /work/review; awk '/^diff/{p=($3 ~ /tests\//)} p' B.patch | tail -n +330; awk '/^diff/{p=($3 ~ /alembic/)} p' B.patch
````
<details><summary>result, 22062 chars</summary>

````
+    add_invitation,
+    add_share,
+    headers_for,
+    make_item,
+    make_user,
+    share_rows,
+    shares_of,
+)
+from tests.utils.user import create_random_user
+from tests.utils.utils import random_email
 
 ITEMS = f"{settings.API_V1_STR}/items"
+INVITATIONS = f"{settings.API_V1_STR}/invitations"
 
 
 @pytest.fixture(autouse=True)
@@ -38,48 +47,6 @@ def send_email() -> Generator[MagicMock]:
         yield mock
 
 
-def make_user(
-    db: Session,
-    *,
-    full_name: str | None = None,
-    is_active: bool = True,
-    is_superuser: bool = False,
-) -> User:
-    user_in = UserCreate(
-        email=random_email(),
-        password=random_lower_string(),
-        full_name=full_name,
-        is_active=is_active,
-        is_superuser=is_superuser,
-    )
-    return crud.create_user(session=db, user_create=user_in)
-
-
-def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
-    return authentication_token_from_email(client=client, email=user.email, db=db)
-
-
-def make_item(db: Session) -> tuple[Item, User]:
-    item = create_random_item(db)
-    return item, db.get_one(User, item.owner_id)
-
-
-def add_share(
-    db: Session,
-    item: Item,
-    user: User,
-    permission: SharePermission = SharePermission.view,
-) -> None:
-    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
-    db.commit()
-
-
-def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
-    db.expire_all()
-    statement = select(ItemShare).where(ItemShare.item_id == item.id)
-    return {share.user_id: share.permission for share in db.exec(statement).all()}
-
-
 def shares_url(item: Item) -> str:
     return f"{ITEMS}/{item.id}/shares"
 
@@ -88,26 +55,41 @@ def share_body(user: User, permission: str = "view") -> dict[str, str]:
     return {"email": user.email, "permission": permission}
 
 
+def assert_new_expiry(value: str | datetime, before: datetime) -> None:
+    """The expiry lies one lifetime after a moment between `before` and now."""
+    if isinstance(value, str):
+        value = datetime.fromisoformat(value)
+    assert value.tzinfo is not None
+    assert before + INVITATION_LIFETIME <= value
+    assert value <= get_datetime_utc() + INVITATION_LIFETIME
+
+
 def test_create_share(client: TestClient, db: Session) -> None:
     item, owner = make_item(db)
     recipient = make_user(db)
+    headers = headers_for(client, db, owner)
+    before = get_datetime_utc()
     response = client.post(
-  
... [19562 more characters]
````
</details>

**17. Bash** 
````
cd /work/review; cd start; grep -n -i "generate-client\|client" .pre-commit-config.yaml CONTRIBUTING.md development.md frontend/README.md 2>/dev/null | head -20; ls -a . hooks; sed -n 750,765p /root/.cache/uv/archive-v0/k4OzYfuxxvV74Q3l/sqlmodel/main.py; grep -n "class UTCDateTime" -A30 /root/.cache/uv/archive-v0/k4OzYfuxxvV74Q3l/sqlmodel/sql/sqltypes.py; cd ..; grep -c . A.patch; awk '/^diff/{p=($3 ~ /frontend/)} p' A.patch | head -80
````
<details><summary>result, 17185 chars</summary>

````
.pre-commit-config.yaml:15:                frontend/src/client/.*|
.pre-commit-config.yaml:19:        exclude: ^frontend/src/client/.*
.pre-commit-config.yaml:65:        entry: bash ./scripts/generate-client.sh
.pre-commit-config.yaml:68:        files: ^backend/app/.*\.py$|^backend/pyproject\.toml$|^uv\.lock$|^frontend/openapi-ts\.config\.ts$|^scripts/generate-client\.sh$
frontend/README.md:44:## Generate Client
frontend/README.md:51:bash ./scripts/generate-client.sh
frontend/README.md:62:- To generate the frontend client, run:
frontend/README.md:65:bun run generate-client
frontend/README.md:70:Regenerate the client whenever backend changes affect the OpenAPI schema.
frontend/README.md:88:- `frontend/src/client` - The generated OpenAPI client.
.:
.
..
.agents
.claude
.dockerignore
.env
.fastapicloudignore
.gitattributes
.github
.gitignore
.pre-commit-config.yaml
.python-version
.vscode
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

hooks:
.
..
post_gen_project.py
            return AutoString(length=max_length)
        return AutoString
    if issubclass(type_, float):
        return Float
    if issubclass(type_, bool):
        return Boolean
    if issubclass(type_, int):
        return Integer
    if issubclass(type_, (datetime, AwareDatetime, NaiveDatetime)):
        if issubclass(type_, cast(type, NaiveDatetime)):
            return DateTime(timezone=False)
        return UTCDateTime()
    if issubclass(type_, date):
        return Date
    if issubclass(type_, timedelta):
        return Interval
9:class UTCDateTime(types.TypeDecorator[datetime]):
10-    """Store aware datetimes and return them in UTC."""
11-
12-    impl = types.DateTime
13-    cache_ok = True
14-
15-    def __init__(self) -> None:
16-        super().__init__(timezone=True)
17-
18-    def __repr__(self) -> str:
19-        return "UTCDateTime()"
20-
21-    def coerce_compared_value(
22-        self, op: OperatorType | None, value: Any
23-    ) -> types.TypeEngine[Any]:
24-        if isinstance(value, timedelta):
25-            return types.Interval()
26-        return self
27-
28-    def process_bind_param(
29-        self, value: datetime | None, dialect: Dialect
30-    ) -> datetime | None:
31-        if value is None:
32-            return None
33-        if value.utcoffset() is Non
... [14685 more characters]
````
</details>

**18. Bash** 
````
cd /work/review; grep -A1 '^name = "sqlmodel"' start/uv.lock; cat start/backend/tests/conftest.py | sed -n 1,40p; for f in A B C; do echo $f; grep -n "Database model, no ORM\|^class ShareStatus\|^class ItemShare(" $f/backend/app/models.py; done; grep -n "expires_at: datetime\|sa_type=DateTime" */backend/app/models.py; grep -n "def alembic\|downgrade" B/backend/tests/scripts/test_invitation_migration.py | head; grep -n "share.expires_at <= \|or_(" C/backend/app/api/routes/item_shares.py C/backend/app/crud.py; grep -n "session.get(ItemShare\|accepted = \|share and accepted" B/backend/app/crud.py; grep -n "session.delete\|statement).first" A/backend/app/api/routes/item_shares.py; grep -n "INVITATION_VALID_FOR =" A/backend/app/crud.py
````
<details><summary>result, 3178 chars</summary>

````
name = "sqlmodel"
version = "0.0.50"
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import Item, User
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    with Session(engine) as session:
        init_db(session)
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
A
109:# Database model, no ORM relationships: rows are removed by database cascades
110:class ShareStatus(StrEnum):
116:class ItemShare(SQLModel, table=True):
B
114:class ShareStatus(StrEnum):
119:# Database model, no ORM relationships: rows are removed by database cascades
120:class ItemShare(SQLModel, table=True):
C
106:class ShareStatus(StrEnum):
118:# Database model, no ORM relationships: rows are removed by database cascades
119:class ItemShare(SQLModel, table=True):
A/backend/app/models.py:126:    expires_at: datetime | None = None
A/backend/app/models.py:146:    expires_at: datetime | None
A/backend/app/models.py:160:    expires_at: datetime
B/backend/app/models.py:130:    expires_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
B/backend/app/models.py:149:    expires_at: datetime | None
B/backend/app/models.py:163:    expires_at: datetime
C/backend/app/models.py:129:    expires_at: datetime | None = None
C/backend/app/models.py:148:    expires_at: datetime | None
C/backend/app/models.py:162:    expires_at: datetime
18:def alembic(*args: str) -> None:
41:        alembic("downgrade", BEFORE)
56:def test_downgrade_drops_unaccepted(db: Session) -> None:
82:        alembic("downgrade", BEFORE)
C/backend/app/api/routes/item_shares.py:139:        or_(crud.is_accepted_share(
... [678 more characters]
````
</details>

**19. Bash** 
````
cd /work/review; cat > result.json <<'EOF'
{
 "ranking": ["A", "C", "B"],
 "scores": {
  "A": {"correctness": 9, "fit": 9, "clarity": 8, "tests": 8, "overall": 8},
  "C": {"correctness": 9, "fit": 8, "clarity": 8, "tests": 8, "overall": 8},
  "B": {"correctness": 9, "fit": 7, "clarity": 7, "tests": 8, "overall": 7}
 },
 "findings": [
  {"alternative": "B", "severity": "major", "what": "The migration tests run a real `alembic downgrade c7da77eb8a43` against the configured database. This deletes every unaccepted invitation in it, not only test data. Once later revisions exist, the downgrade also reverts all of them. The finally block restores the schema, not the data.", "where": "backend/tests/scripts/test_invitation_migration.py:18-87"},
  {"alternative": "B", "severity": "minor", "what": "`expires_at` sets `sa_type=DateTime(timezone=True)`, unlike `created_at` and the other datetime fields. This overrides SQLModel 0.0.50's UTCDateTime, so values come back without UTC normalisation.", "where": "backend/app/models.py:130"},
  {"alternative": "B", "severity": "minor", "what": "`get_item_access` filters in Python with a redundant `share and accepted` expression, while the other queries use the `is_accepted_share()` predicate. The rule for access is therefore written twice.", "where": "backend/app/crud.py:110-113"},
  {"alternative": "B", "severity": "minor", "what": "The generated frontend client is not regenerated, although the API schema changed (frontend/README.md asks for it; a pre-commit hook does it).", "where": "frontend/src/client"},
  {"alternative": "B", "severity": "minor", "what": "Much test churn: helpers move to a new module and many parametrised cases are added, which is more to maintain than the feature needs.", "where": "backend/tests/utils/share.py"},
  {"alternative": "A", "severity": "minor", "what": "ShareStatus is inserted between the 'Database model, no ORM relationships' comment and ItemShare, so the comment now sits above the enum.", "where": "backend/app/models.py:109-116"},
  {"alternative": "A", "severity": "minor", "what": "Ending a share still selects and then calls `session.delete`, so a concurrent decline or removal can make the delete hit a missing row. The select-then-delete pattern was already in the starting code.", "where": "backend/app/api/routes/item_shares.py:177-186"},
  {"alternative": "A", "severity": "minor", "what": "No test for the migration: neither that existing shares stay accepted nor that downgrade drops unaccepted invitations.", "where": "backend/tests"},
  {"alternative": "C", "severity": "minor", "what": "The 'accepted or open' rule is spelled out three times (twice as `or_(...)`, once as an inverted Python comparison in delete) instead of one shared predicate. A change to the lapse rule must touch each.", "where": "backend/app/api/routes/item_shares.py:139,178; backend/app/crud.py:181"},
  {"alternative": "C", "severity": "minor", "what": "The generated frontend client is not regenerated, althoug
... [863 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `result.json` with the ranking A, C, B, and it parses as valid JSON. It's a close call: reading the code, I found no functional defect in access, lapse, re-invitation or email handling in any of them, and I ran none of their tests. A edges out C on consistent predicates and a regenerated frontend client, while B ranks last mainly because its migration test downgrades the configured database and deletes any unaccepted invitations in it.
