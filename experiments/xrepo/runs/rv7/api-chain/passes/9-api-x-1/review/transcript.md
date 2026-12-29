# 9-api-x-1 / review


**1. Bash** 
````
git diff --stat HEAD~1 && cat docs/product.md && git diff HEAD~1 -- . ':!*.lock'
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (116.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b9604767-589b-4d2d-aecb-63e9e75dfd08/tool-results/bwpmjrjg4.txt

Preview (start and end):
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 165 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 112 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
[… 114.8KB omitted …]
index 3c4403d..76a255d 100644
--- a/packages/react-email/emails/test_email.tsx
+++ b/packages/react-email/emails/test_email.tsx
@@ -17,6 +17,7 @@ export default function TestEmail({
       title={`${project_name} - Test email`}
       preview={`${project_name} email delivery is working`}
       project_name={project_name}
+      can_switch_off
     >
       <Heading>Test email</Heading>
       <Text style={bodyTextStyle}>Hi,</Text>
diff --git a/packages/react-email/ui/Layout.tsx b/packages/react-email/ui/Layout.tsx
index 655450b..0ccc339 100644
--- a/packages/react-email/ui/Layout.tsx
+++ b/packages/react-email/ui/Layout.tsx
@@ -15,12 +15,15 @@ type LayoutProps = React.PropsWithChildren & {
   title: string
   project_name: string
   preview?: string
+  // For every mail that the `email_notifications` setting switches off
+  can_switch_off?: boolean
 }
 
 export const Layout = ({
   project_name,
   title,
   preview,
+  can_switch_off,
   children,
 }: LayoutProps) => {
   return (
@@ -45,6 +48,11 @@ export const Layout = ({
                   © {new Date().getFullYear()} {project_name}. All rights
                   reserved.
                 </Text>
+                {can_switch_off ? (
+                  <Text style={footerStyle}>
+                    You can switch these mails off in your settings.
+                  </Text>
+                ) : null}
               </Section>
             </Column>
           </Row>
</persisted-output>
````
</details>

**2. Bash** 
````
cat docs/product.md; git diff HEAD~1 --stat
````
<details><summary>result, 28684 chars</summary>

````
# Sharing items with other users

Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.

## Backend conventions

These are hard rules for the sharing, history, archive and comment work.

- Follow the existing backend layout:
  - SQLModel tables and API schemas in `backend/app/models.py`
  - DB helpers in `backend/app/crud.py`
  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
- Do not edit `frontend/`, and do not commit a regenerated frontend client (the pre-commit hook `scripts/generate-client.sh` writes into `frontend/`).
- `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.

## Rules for new API endpoints

These apply to everything added from now on. Existing endpoints stay as they are, because the frontend depends on them.

- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422.
- Where something new is created, the answer is 201.

So `GET /items/`, `GET /users/` and `GET /items/{id}/shares` have no cap, and `POST /items/`, `POST /items/{id}/shares` and the user-creating endpoints keep answering 200.

## Names and email addresses

Nobody's email address is shown to somebody else. People see each other by `crud.display_name(user)`:

1. `Former member` if the account is deactivated or deleted (`None`);
2. else `full_name`, if it holds more than whitespace;
3. else the part of the address before the `@`.

Use it wherever a person is named, in API responses and in mails.

The one exception is an item's shares, where the owner typed the address in: `ItemSharePublic.email`, in the list of shares and in the answer to the POST that sent the address.

Not covered: superuser account administration (`/users/` endpoints and the password recovery preview), which identifies accounts by email and which the frontend depends on. Mails to a person may contain that person's own address.

## Testing

- Existing tests keep passing unchanged, unless a later decision here changes the behaviour they check.
- New tests use the fixtures in `backend/tests/conftest.py` and the helpers in `backend/tests/utils/`: `create_random_item` makes an item with a new rand
... [26184 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- docs '*.md'
````
<details><summary>result, 11164 chars</summary>

````
diff --git a/docs/product.md b/docs/product.md
index 9ebdbc2..9fc17f3 100644
--- a/docs/product.md
+++ b/docs/product.md
@@ -1,10 +1,10 @@
 # Sharing items with other users
 
-Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, and items can be archived. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
+Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
 
 ## Backend conventions
 
-These are hard rules for the sharing, history and archive work.
+These are hard rules for the sharing, history, archive and comment work.
 
 - Follow the existing backend layout:
   - SQLModel tables and API schemas in `backend/app/models.py`
@@ -42,7 +42,7 @@ Not covered: superuser account administration (`/users/` endpoints and the passw
 - Existing tests keep passing unchanged, unless a later decision here changes the behaviour they check.
 - New tests use the fixtures in `backend/tests/conftest.py` and the helpers in `backend/tests/utils/`: `create_random_item` makes an item with a new random owner, `create_random_user` makes a user, and `authentication_token_from_email(client=, email=, db=)` returns headers for any user.
 - The `db` fixture is one session for the whole run: call `db.expire_all()` before re-reading rows that the API changed.
-- Tests of sharing must patch `send_email` (patch `app.api.routes.item_shares.send_email`), because the development `.env` points SMTP at localhost, so emails count as enabled.
+- Tests that can send mail must patch `send_email` where the route module imported it (for sharing, `app.api.routes.item_shares.send_email`), because the development `.env` points SMTP at localhost, so emails count as enabled.
 
 What the tests should check is listed under each topic below.
 
@@ -75,12 +75,16 @@ Every endpoint that takes an item id checks errors in this order, so that people
 2. Existing item but insufficient access: 403 `Not enough permissions` (the codes and texts the item routes already use).
 3. Only then anything else (archived item: 409; then share lookup, user lookup by email).
 
+Comments are the exception to both rules: superuser rights count for nothing there, and `view` users write too (see Comments).
+
 ### One function decide
... [8664 more characters]
````
</details>

**4. Bash** 
````
git diff HEAD~1 -- backend/app ':!backend/app/email-templates'; 
````
<details><summary>result, 21707 chars</summary>

````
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
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'd2f294398f4a'
+down_revision = '206ed54ead44'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    op.create_table('itemcomment',
+    sa.Column('id', sa.Uuid(), nullable=False),
+    sa.Column('item_id', sa.Uuid(), nullable=False),
+    sa.Column('author_id', sa.Uuid(), nullable=True),
+    sa.Column('text', sa.String(length=2000), nullable=False),
+    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
+    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
+    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
+    sa.PrimaryKeyConstraint('id')
+    )
+    op.create_index(op.f('ix_itemcomment_author_id'), 'itemcomment', ['author_id'], unique=False)
+    op.create_index(op.f('ix_itemcomment_item_id'), 'itemcomment', ['item_id'], unique=False)
+    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))
+
+
+def downgrade():
+    op.drop_column('user', 'email_notifications')
+    op.drop_index(op.f('ix_itemcomment_item_id'), table_name='itemcomment')
+    op.drop_index(op.f('ix_itemcomment_author_id'), table_name='itemcomment')
+    op.drop_table('itemcomment')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..163b449 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import (
+    item_comments,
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
+api_router.include_router(i
... [19207 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat crud.py api/routes/items.py api/routes/users.py
````
<details><summary>result, 28589 chars</summary>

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
... [26089 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template && cat backend/tests/api/routes/test_item_comments.py; grep -rn "send_email\|emails_enabled" backend/app; git diff HEAD~1 --stat -- backend/app/email-templates; for f in backend/app/email-templates/*.html; do echo "$f $(grep -o 'switch these mails off' $f | wc -l)"; done; ls packages/react-email/emails; cat packages/react-email/ui/Layout.tsx packages/react-email/emails/item_comment.tsx; cat backend/app/email-templates/item_comment.html
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b9604767-589b-4d2d-aecb-63e9e75dfd08/tool-results/bocpssn70.txt

Preview (first 2KB):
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
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"
FOOTER = "You can switch these mails off in your settings."


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled."""
    mock = MagicMock()
    with (
        patch("app.api.routes.item_comments.send_email", mock),
        patch("app.api.routes.item_shares.send_email", mock),
        patch("app.api.routes.utils.send_email", mock),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_superuser: bool = False,
    notifications: bool = True,
) -> User:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            full_name=full_name,
            is_superuser=is_superuser,
        ),
    )
    if not notifications:
        user.email_notifications = False
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
...
</persisted-output>
````
</details>

**7. Bash** 
````
sed -n 60,490p backend/tests/api/routes/test_item_comments.py
````
<details><summary>result, 15486 chars</summary>

````
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def comment(
    client: TestClient, db: Session, item: Item, user: User, text: str = "Hello"
) -> str:
    r = client.post(
        f"{ITEMS}/{item.id}/comments",
        headers=headers_for(client, db, user),
        json={"text": text},
    )
    assert r.status_code == 201, r.text
    return str(r.json()["id"])


def texts_of(db: Session, item: Item) -> list[str]:
    db.expire_all()
    statement = (
        select(ItemComment.text)
        .where(ItemComment.item_id == item.id)
        .order_by(col(ItemComment.created_at))
    )
    return list(db.exec(statement).all())


def recipients(send_email: MagicMock) -> list[str]:
    return sorted(call.kwargs["email_to"] for call in send_email.call_args_list)


@pytest.mark.parametrize("permission", [SharePermission.view, SharePermission.edit])
def test_add_and_list(
    client: TestClient, db: Session, permission: SharePermission
) -> None:
    item, owner = make_item(db)
    other = make_user(db, full_name="Ada")
    add_share(db, item, other, permission)
    comment(client, db, item, owner, "first")
    r = client.post(
        f"{ITEMS}/{item.id}/comments",
        headers=headers_for(client, db, other),
        json={"text": " second "},
    )
    assert r.status_code == 201
    assert r.json()["text"] == " second "
    assert r.json()["author_name"] == "Ada"
    assert r.json()["mine"] is True

    r = client.get(
        f"{ITEMS}/{item.id}/comments", headers=headers_for(client, db, other)
    )
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == 2
    assert [c["text"] for c in body["data"]] == ["first", " second "]
    assert [c["mine"] for c in body["data"]] == [False, True]
    assert body["data"][0]["author_name"] == crud.display_name(owner)
    assert set(body["data"][0]) == {"id", "text", "author_name", "created_at", "mine"}

    r = client.get(
        f"{ITEMS}/{i
... [12986 more characters]
````
</details>

**8. Bash** 
````
for f in backend/app/email-templates/*.html; do echo "$f $(grep -o 'switch these mails off' $f | wc -l)"; done; grep -o '.\{300\}switch these mails off.\{200\}' backend/app/email-templates/item_comment.html; grep -o '{{[^}]*}}' backend/app/email-templates/item_comment.html; cat packages/react-email/emails/item_comment.tsx; grep -n "can_switch_off" -r packages/react-email; grep -n "created_at\|DateTime\|sa_type" backend/app/models.py; grep -n "^revision\|^down_revision" backend/app/alembic/versions/*.py; grep -rn "send_email(" backend/app backend/scripts; grep -rn "email_notifications\|UserPublic(" backend/tests backend/app/api | grep -v test_item_comments
````
<details><summary>result, 5339 chars</summary>

````
backend/app/email-templates/item_comment.html 1
backend/app/email-templates/item_shared.html 1
backend/app/email-templates/new_account.html 0
backend/app/email-templates/reset_password.html 0
backend/app/email-templates/test_email.html 1
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ item_title }}
{{ commented_by }}
{{ link }}
{{ link }}
{{ link }}
{{ project_name }}
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemCommentProps = {
  project_name: string
  item_title: string
  commented_by: string
  link: string
}

export default function ItemComment({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  commented_by = "{{ commented_by }}",
  link = "{{ link }}",
}: ItemCommentProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`New comment on an item on ${project_name}`}
      project_name={project_name}
      can_switch_off
    >
      <Heading>New comment on an item</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Someone commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={commented_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
    </Layout>
  )
}

const bodyTextStyle = {
  color: "#334155",
  fontSize: "15px",
  lineHeight: "26px",
  margin: "0 0 18px",
}

const supportingTextStyle = {
  color: "#64748b",
  fontSize: "14px",
  lineHeight: "23px",
  margin: "0 0 16px",
}
packages/react-email/emails/item_comment.tsx:26:      can_switch_off
packages/react-email/emails/item_shared.tsx:26:      can_switch_off
packages/react-email/emails/test_email.tsx:20:      can_switch_off
packages/react-email/ui/Layout.tsx:19:  can_switch_off?: boolean
packages/react-email/ui/Layout.tsx:26:  can_switch_off,
packages/react-email/ui/Layout.tsx:51:                {can_switch_off ? (
65:    created_at: datetime | None = Field(default_factory=
... [2839 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/api/routes/item_comments.py:137","what":"The comment mail names the author as `current_user.full_name or current_user.email`, so someone without a full name has their full email address sent to the other recipients (in subject and body), and a blank full name gives a blank name. This contradicts 'Names and email addresses' (use `crud.display_name`, never show an address); no test covers an author without a full name.","severity":"major"},
{"file":"backend/app/api/routes/item_comments.py:158","what":"`not current_user.is_superuser` lets a superuser who only has a view or edit share delete other people's comments. This contradicts the request and 'Who may' ('A superuser who only has a share deletes only their own') and the rule that comments ignore superuser rights; `test_superuser_with_share_takes_part` expects 403 and would fail.","severity":"major"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

Both findings are written to the file. I'm doing one last check that existing tests don't clash with the new mail opt-out rules.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/tests && grep -rn "send_email\|assert_called\|assert_not_called\|call_count\|test-email" --include=*.py . | grep -v test_item_comments
````
<details><summary>result, 2428 chars</summary>

````
./api/routes/test_item_archive.py:30:def send_email() -> Generator[MagicMock]:
./api/routes/test_item_archive.py:31:    with patch("app.api.routes.item_shares.send_email") as mock:
./api/routes/test_item_archive.py:156:    send_email: MagicMock,
./api/routes/test_item_archive.py:190:    send_email.assert_not_called()
./api/routes/test_item_shares.py:31:def send_email() -> Generator[MagicMock]:
./api/routes/test_item_shares.py:34:        patch("app.api.routes.item_shares.send_email") as mock,
./api/routes/test_item_shares.py:199:    send_email: MagicMock,
./api/routes/test_item_shares.py:215:    send_email.assert_not_called()
./api/routes/test_item_shares.py:219:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:224:        send_email,
./api/routes/test_item_shares.py:232:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:237:        send_email,
./api/routes/test_item_shares.py:245:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:250:        send_email,
./api/routes/test_item_shares.py:364:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:395:    send_email.assert_not_called()
./api/routes/test_item_shares.py:415:    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
./api/routes/test_item_shares.py:433:    send_email.assert_called_once()
./api/routes/test_item_shares.py:434:    kwargs = send_email.call_args.kwargs
./api/routes/test_item_shares.py:446:    send_email.assert_called_once()
./api/routes/test_item_shares.py:451:    assert send_email.call_count == 2
./api/routes/test_item_shares.py:455:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:468:    kwargs = send_email.call_args.kwargs
./api/routes/test_item_shares.py:482:        "app.api.routes.item_shares.send_email",
./api/routes/test_item_shares.py:496:    mock.assert_called_once()
./api/routes/test_item_shares.py:502:    client: TestClient, db: Session, send_email: MagicMock
./api/routes/test_item_shares.py:513:    send_email.assert_not_called()
./api/routes/test_users.py:41:        patch("app.utils.send_email", return_value=None),
./api/routes/test_item_history.py:26:def send_email() -> Generator[None]:
./api/routes/test_item_history.py:27:    with patch("app.api.routes.item_shares.send_email"):
````
</details>

Not ready to merge: I found two major problems, both written to `/work/handoff/review.json`. I read the code but didn't run it.
1. `item_comments.py:137`: the comment mail shows the author's full email address if they have no full name, and no name if theirs is blank. It should use `crud.display_name`.
2. `item_comments.py:158`: a superuser with only a share can delete other people's comments. Dropping the `is_superuser` condition fixes it; `test_superuser_with_share_takes_part` should fail until then.
