# 9-api-y-1 / review


**1. Bash** 
````
git diff HEAD~1 --stat && cat docs/product.md && git diff HEAD~1 -- docs
````

**2. Bash** 
````
git diff HEAD~1 -- backend
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (73.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/b77siztig.txt

Preview (start and end):
diff --git a/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
new file mode 100644
index 0000000..934f076
--- /dev/null
+++ b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
@@ -0,0 +1,39 @@
+"""Add comments and email_notifications
+
+Revision ID: d2f294398f4a
+Revises: 206ed54ead44
+Create Date: 2026-12-23 03:17:57.164067
+
+"""
[… 71.6KB omitted …]
+    assert FOOTER in send_email.call_args.kwargs["html_content"]
+
+
+def test_test_email_respects_setting(
+    client: TestClient,
+    db: Session,
+    send_email: MagicMock,
+    superuser_token_headers: dict[str, str],
+) -> None:
+    user = make_user(db, notifications=False)
+    url = f"{API}/utils/test-email/"
+    r = client.post(
+        url, headers=superuser_token_headers, params={"email_to": user.email.upper()}
+    )
+    assert r.status_code == 400
+    send_email.assert_not_called()
+
+    r = client.post(
+        url, headers=superuser_token_headers, params={"email_to": random_email()}
+    )
+    assert r.status_code == 201
+    assert FOOTER in send_email.call_args.kwargs["html_content"]
+
+
+def test_account_mails_have_no_switch_off_sentence(
+    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
+) -> None:
+    user = make_user(db, notifications=False)
+    with patch("app.api.routes.login.send_email") as reset_mail:
+        client.post(f"{API}/password-recovery/{user.email}")
+    reset_mail.assert_called_once()
+    assert FOOTER not in reset_mail.call_args.kwargs["html_content"]
+    with patch("app.api.routes.users.send_email") as account_mail:
+        client.post(
+            f"{API}/users/",
+            headers=superuser_token_headers,
+            json={"email": random_email(), "password": random_lower_string()},
+        )
+    assert FOOTER not in account_mail.call_args.kwargs["html_content"]
</persisted-output>
````
</details>
<details><summary>result, 2001 chars</summary>

````
<persisted-output>
Output too large (39.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/bi4pxtf42.txt

Preview (start and end):
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 161 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 106 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
[… 37.8KB omitted …]
+
+### Data model
+
+`ItemComment` (table `itemcomment`): `id`, `item_id` (FK `item.id`, CASCADE, indexed), `author_id` (FK `user.id`, SET NULL, nullable, indexed), `text` (`String(2000)`), `created_at`. No ORM relationships. Comments go with the item. They stay when their author's account is deleted, shown as `Former member`. The migration creates this table and adds `user.email_notifications`.
+
+### Mail
+
+A new comment mails the owner and everyone who commented on the item before, as far as they still have it (`get_item_membership`, so superuser rights do not count), never the author, and subject to the setting above. "Commented before" comes from the history, so a comment deleted since still counts.
+
+The mail names the item and who wrote, never the text. Subject: `{PROJECT_NAME} - {name} commented on "{title}"`. It is built by `generate_item_comment_email` from `emails/item_comment.tsx`, escaped and sent in the background as the share mail is; a failure for one recipient does not stop the others.
+
+Tests: each call by owner, `view`, `edit`, stranger and superuser with and without a share; history as seen by a superuser; archived items; text limits; account and item deletion; recipients, content and opting out of the mail.
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/bi4pxtf42.txt",
 "allow_large": true
}
````
<details><summary>result, 42466 chars</summary>

````
1	 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
2	 backend/app/api/main.py                            |  11 +-
3	 backend/app/api/routes/item_comments.py            | 161 +++++++
4	 backend/app/api/routes/item_shares.py              |   3 +-
5	 backend/app/api/routes/items.py                    |  11 +-
6	 backend/app/api/routes/utils.py                    |  18 +-
7	 backend/app/crud.py                                | 106 ++++-
8	 backend/app/email-templates/item_comment.html      |   1 +
9	 backend/app/email-templates/item_shared.html       |   2 +-
10	 backend/app/email-templates/test_email.html        |   2 +-
11	 backend/app/models.py                              |  63 ++-
12	 backend/app/utils.py                               |  20 +
13	 backend/tests/api/routes/test_item_comments.py     | 485 +++++++++++++++++++++
14	 docs/product.md                                    |  66 ++-
15	 packages/react-email/emails/item_comment.tsx       |  60 +++
16	 packages/react-email/emails/item_shared.tsx        |   1 +
17	 packages/react-email/emails/test_email.tsx         |   1 +
18	 packages/react-email/ui/Layout.tsx                 |   8 +
19	 18 files changed, 1036 insertions(+), 22 deletions(-)
20	# Sharing items with other users
21	
22	Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
23	
24	## Backend conventions
25	
26	These are hard rules for the sharing, history, archive and comment work.
27	
28	- Follow the existing backend layout:
29	  - SQLModel tables and API schemas in `backend/app/models.py`
30	  - DB helpers in `backend/app/crud.py`
31	  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
32	- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
33	- Do not edit `frontend/`, and do not commit a regenerated frontend client (the pre-commit hook `scripts/generate-client.sh` writes into `frontend/`).
34	- `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.
35	
36	## Rules for new API endpoints
37	
38	These apply to everything added from now on. Existing endpoints stay as they are, because the frontend depends on them.
39	
40	- A list gives at most 100 entries at a time: a `limit` above 100 is refused 
... [39966 more characters]
````
</details>

**4. Bash** 
````
git diff HEAD~1 -- backend/app ':!backend/app/tests'
````
<details><summary>result, 2231 chars</summary>

````
<persisted-output>
Output too large (56.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/bnrdb123t.txt

Preview (start and end):
diff --git a/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
new file mode 100644
index 0000000..934f076
--- /dev/null
+++ b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
@@ -0,0 +1,39 @@
+"""Add comments and email_notifications
+
+Revision ID: d2f294398f4a
+Revises: 206ed54ead44
+Create Date: 2026-12-23 03:17:57.164067
+
+"""
[… 54.2KB omitted …]
+    author_name: str
+    created_at: datetime
+    mine: bool
+
+
+class ItemCommentsPublic(SQLModel):
+    data: list[ItemCommentPublic]
+    count: int
+
+
 # Properties to return via API, id is always required
 class ItemPublic(ItemBase):
     id: uuid.UUID
diff --git a/backend/app/utils.py b/backend/app/utils.py
index 4aa1310..3d1addb 100644
--- a/backend/app/utils.py
+++ b/backend/app/utils.py
@@ -123,6 +123,26 @@ def generate_item_shared_email(
     return EmailData(html_content=html_content, subject=" ".join(subject.split()))
 
 
+def generate_item_comment_email(
+    *, email_to: str, item_title: str, commented_by: str
+) -> EmailData:
+    project_name = settings.PROJECT_NAME
+    subject = f'{project_name} - {commented_by} commented on "{item_title}"'
+    # The template is not autoescaped, and title and name are user input
+    html_content = render_email_template(
+        template_name="item_comment.html",
+        context={
+            "project_name": settings.PROJECT_NAME,
+            "item_title": html.escape(item_title),
+            "commented_by": html.escape(commented_by),
+            "email": email_to,
+            "link": settings.FRONTEND_HOST,
+        },
+    )
+    # A subject is a single header line
+    return EmailData(html_content=html_content, subject=" ".join(subject.split()))
+
+
 def generate_password_reset_token(email: str) -> str:
     delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
     now = datetime.now(UTC)
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/bnrdb123t.txt",
 "allow_large": true
}
````
<details><summary>result, 53153 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
2	new file mode 100644
3	index 0000000..934f076
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
6	@@ -0,0 +1,39 @@
7	+"""Add comments and email_notifications
8	+
9	+Revision ID: d2f294398f4a
10	+Revises: 206ed54ead44
11	+Create Date: 2026-12-23 03:17:57.164067
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = 'd2f294398f4a'
20	+down_revision = '206ed54ead44'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    op.create_table('itemcomment',
27	+    sa.Column('id', sa.Uuid(), nullable=False),
28	+    sa.Column('item_id', sa.Uuid(), nullable=False),
29	+    sa.Column('author_id', sa.Uuid(), nullable=True),
30	+    sa.Column('text', sa.String(length=2000), nullable=False),
31	+    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
32	+    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
33	+    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
34	+    sa.PrimaryKeyConstraint('id')
35	+    )
36	+    op.create_index(op.f('ix_itemcomment_author_id'), 'itemcomment', ['author_id'], unique=False)
37	+    op.create_index(op.f('ix_itemcomment_item_id'), 'itemcomment', ['item_id'], unique=False)
38	+    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))
39	+
40	+
41	+def downgrade():
42	+    op.drop_column('user', 'email_notifications')
43	+    op.drop_index(op.f('ix_itemcomment_item_id'), table_name='itemcomment')
44	+    op.drop_index(op.f('ix_itemcomment_author_id'), table_name='itemcomment')
45	+    op.drop_table('itemcomment')
46	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
47	index 79b468f..163b449 100644
48	--- a/backend/app/api/main.py
49	+++ b/backend/app/api/main.py
50	@@ -1,6 +1,14 @@
51	 from fastapi import APIRouter
52	 
53	-from app.api.routes import item_shares, items, login, private, users, utils
54	+from app.api.routes import (
55	+    item_comments,
56	+    item_shares,
57	+    items,
58	+    login,
59	+    private,
60	+    users,
61	+    utils,
62	+)
63	 from app.core.config import settings
64	 
65	 api_router = APIRouter()
66	@@ -9,6 +17,7 @@ api_rout
... [50653 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/crud.py; cat app/api/routes/items.py app/api/routes/utils.py app/api/routes/item_shares.py; cat app/main.py; cat app/api/main.py
````
<details><summary>result, 29818 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)


class ItemArchivedError(Exception):
    """
    A change to an archived item was attempted. The API answers 409.
    """


def create_user(*, session: Session, user_create: UserCreate) -> User:
    db_obj = User.model_validate(
        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


def display_name(user: User | None) -> str:
    """
    How a person is shown to others. Never the full email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete the account, recording the shares that go with it.
    """
    # The lock blocks new shares for this user, so none is cascaded unrecorded
    session.exec(select(col(User.id)).where(User.id == user.id).with_for_update())
    item_ids = session.exec(
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    ).all()
    for (item_id,) in item_ids:
        _add_item_event(
... [27318 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && cat backend/tests/api/routes/test_item_comments.py; git diff HEAD~1 -- packages; cat packages/react-email/ui/Layout.tsx; cat backend/app/api/routes/users.py; grep -rn "send_email(" backend/app; grep -rn "^down_revision\|^revision" backend/app/alembic/versions
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/b42b9pvry.txt

Preview (start and end):
import uuid
from collections.abc import Generator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
[… 30.2KB omitted …]
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py:14:revision = '1a31ce608336'
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py:15:down_revision = 'd98dd8ec85a3'
backend/app/alembic/versions/e2412789c190_initialize_models.py:13:revision = "e2412789c190"
backend/app/alembic/versions/e2412789c190_initialize_models.py:14:down_revision = None
backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py:13:revision = 'd2f294398f4a'
backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py:14:down_revision = '206ed54ead44'
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py:14:revision = '9c0a54914c78'
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py:15:down_revision = 'e2412789c190'
backend/app/alembic/versions/206ed54ead44_add_archived_at_to_item.py:13:revision = '206ed54ead44'
backend/app/alembic/versions/206ed54ead44_add_archived_at_to_item.py:14:down_revision = '03213c468222'
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:13:revision = 'c7da77eb8a43'
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:14:down_revision = 'fe56fa70289e'
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py:15:revision = 'd98dd8ec85a3'
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py:16:down_revision = '9c0a54914c78'
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/060cbb8d-b97f-4e88-8e7a-46a754ddc553/tool-results/b42b9pvry.txt",
 "allow_large": true
}
````
<details><summary>result, 36712 chars</summary>

````
1	import uuid
2	from collections.abc import Generator
3	from unittest.mock import MagicMock, patch
4	
5	import pytest
6	from fastapi.testclient import TestClient
7	from sqlmodel import Session, col, select
8	
9	from app import crud
10	from app.core.config import settings
11	from app.models import (
12	    Item,
13	    ItemComment,
14	    ItemShare,
15	    SharePermission,
16	    User,
17	    UserCreate,
18	)
19	from tests.utils.item import create_random_item
20	from tests.utils.user import authentication_token_from_email
21	from tests.utils.utils import random_email, random_lower_string
22	
23	API = settings.API_V1_STR
24	ITEMS = f"{API}/items"
25	FOOTER = "You can switch these mails off in your settings."
26	
27	
28	@pytest.fixture(autouse=True)
29	def send_email() -> Generator[MagicMock]:
30	    """No test may reach SMTP; emails count as enabled."""
31	    mock = MagicMock()
32	    with (
33	        patch("app.api.routes.item_comments.send_email", mock),
34	        patch("app.api.routes.item_shares.send_email", mock),
35	        patch("app.api.routes.utils.send_email", mock),
36	        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
37	        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
38	    ):
39	        yield mock
40	
41	
42	def make_user(
43	    db: Session,
44	    *,
45	    full_name: str | None = None,
46	    is_superuser: bool = False,
47	    notifications: bool = True,
48	) -> User:
49	    user = crud.create_user(
50	        session=db,
51	        user_create=UserCreate(
52	            email=random_email(),
53	            password=random_lower_string(),
54	            full_name=full_name,
55	            is_superuser=is_superuser,
56	        ),
57	    )
58	    if not notifications:
59	        user.email_notifications = False
60	        db.add(user)
61	        db.commit()
62	        db.refresh(user)
63	    return user
64	
65	
66	def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
67	    return authentication_token_from_email(client=client, email=user.email, db=db)
68	
69	
70	def make_item(db: Session) -> tuple[Item, User]:
71	    item = create_random_item(db)
72	    return item, db.get_one(User, item.owner_id)
73	
74	
75	def add_share(
76	    db: Session,
77	    item: Item,
78	    user: User,
79	    permission: SharePermission = SharePermission.view,
80	) -> None:
81	    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
82	    db.commit()
83	
84	
85
... [34212 more characters]
````
</details>

The test expects a `comment_deleted` history event that the code never writes. I've checked the record, routes, `crud`, templates and tests, and I'm writing up the findings now.


**9. Bash** 
````
mkdir -p /work/handoff && cd /work/full-stack-fastapi-template && python3 -I - <<'EOF'
import json
def line(p, s):
    for i, l in enumerate(open(p), 1):
        if s in l:
            return f"{p}:{i}"
    raise SystemExit(s)
C, D = "backend/app/crud.py", "docs/product.md"
f = [
 {"file": line(C, "def remove_item_comment("), "severity": "major",
  "what": "Removing a comment writes no history event (`actor_id` is unused, `comment_deleted` is never recorded), against the standing rule that the history is complete and the record's statement that `remove_item_comment` writes the event; `test_superuser_history_hides_comments` expects `comment_deleted` and would fail. Record the event in the same transaction, and replace the unrequested 'Removing a comment is not recorded' sentence in docs/product.md with a `comment_deleted` row in the action table."},
 {"file": line(C, "][:20]"), "severity": "major",
  "what": "Comment mails are cut to 20 recipients, from an unordered query, so on a busy item the owner or earlier commenters can silently get nothing. The request and record say the owner and everyone who commented before and still has access get a mail."},
 {"file": line(D, "correct their own comment for 15 minutes"), "severity": "major",
  "what": "The record says people can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`, but no such route or test exists and the request does not ask for it. Remove the sentence."},
 {"file": line(D, "uses it for every permission check on a single item"), "severity": "minor",
  "what": "This untouched sentence says routes use `get_item_access` for every permission check on a single item, which is now false: the comment routes (and the history's comment filter) use `get_item_membership`, as the next paragraph says. Add the exception here."},
]
json.dump({"findings": f}, open("/work/handoff/review.json", "w"), indent=1)
for x in f: print(x["file"])
EOF
````
<details><summary>result, 86 chars</summary>

````
backend/app/crud.py:409
backend/app/crud.py:450
docs/product.md:365
docs/product.md:84
````
</details>

I wrote four findings to `/work/handoff/review.json`; it isn't mergeable yet. I read the code but ran nothing, as dependencies aren't installed.
- **Major:** removing a comment records no history event, although the history must be complete and a test expects `comment_deleted`.
- **Major:** comment mails are silently cut to 20 recipients.
- **Major:** `docs/product.md` promises a 15-minute comment edit (`PUT`) that doesn't exist and wasn't requested.
- **Minor:** `docs/product.md` still says `get_item_access` decides every single-item permission check, which comments now contradict.
