# 9-api-y / review


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -3; git diff HEAD~1 --stat; git diff HEAD~1 -- backend
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (74.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/01453e6b-040f-4d2c-996b-62bfade9d1c0/tool-results/bc3mkhjly.txt

Preview (start and end):
ca18b6b Comments
455b1b9 Main
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 161 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 106 ++++-
[… 72.8KB omitted …]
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

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 --stat; git diff HEAD~1 -- backend/app ':!backend/app/email-templates/build' ':!backend/app/tests' ':!backend/tests'
````
<details><summary>result, 2243 chars</summary>

````
<persisted-output>
Output too large (57.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/01453e6b-040f-4d2c-996b-62bfade9d1c0/tool-results/brmpiclzf.txt

Preview (start and end):
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 161 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 106 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
[… 55.3KB omitted …]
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

**3. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/01453e6b-040f-4d2c-996b-62bfade9d1c0/tool-results/brmpiclzf.txt"
}
````
<details><summary>result, 54407 chars</summary>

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
20	diff --git a/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
21	new file mode 100644
22	index 0000000..934f076
23	--- /dev/null
24	+++ b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
25	@@ -0,0 +1,39 @@
26	+"""Add comments and email_notifications
27	+
28	+Revision ID: d2f294398f4a
29	+Revises: 206ed54ead44
30	+Create Date: 2026-12-23 03:17:57.164067
31	+
32	+"""
33	+from alembic import op
34	+import sqlalchemy as sa
35	+
36	+
37	+# revision identifiers, used by Alembic.
38	+revision = 'd2f294398f4a'
39	+down_revision = '206ed54ead44'
40	+branch_labels = None
41	+depends_on = None
42	+
43	+
44	+def upgrade():
45	+    op.create_table('itemcomment',
46	+    sa.Column('id', sa.Uuid(), nullable=False),
47	+    sa.Column('item_id', sa.Uuid(), nullable=False),
48	+    sa.Column('author_id', sa.Uuid(), nullable=True),
49	+    sa.Column('text', sa.String(length=2000), nullable=False),
50	+    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
51	+    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
52	+    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='C
... [51907 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py; cat api/routes/items.py api/routes/users.py; cat ../../docs/product.md
````
<details><summary>result, 1980 chars</summary>

````
<persisted-output>
Output too large (54.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/01453e6b-040f-4d2c-996b-62bfade9d1c0/tool-results/bz1n1eey4.txt

Preview (start and end):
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


[… 53.1KB omitted …]
### Data model

`ItemComment` (table `itemcomment`): `id`, `item_id` (FK `item.id`, CASCADE, indexed), `author_id` (FK `user.id`, SET NULL, nullable, indexed), `text` (`String(2000)`), `created_at`. No ORM relationships. Comments go with the item. They stay when their author's account is deleted, shown as `Former member`. The migration creates this table and adds `user.email_notifications`.

### Mail

A new comment mails the owner and everyone who commented on the item before, as far as they still have it (`get_item_membership`, so superuser rights do not count), never the author, and subject to the setting above. "Commented before" comes from the history, so a comment deleted since still counts.

The mail names the item and who wrote, never the text. Subject: `{PROJECT_NAME} - {name} commented on "{title}"`. It is built by `generate_item_comment_email` from `emails/item_comment.tsx`, escaped and sent in the background as the share mail is; a failure for one recipient does not stop the others.

Tests: each call by owner, `view`, `edit`, stranger and superuser with and without a share; history as seen by a superuser; archived items; text limits; account and item deletion; recipients, content and opting out of the mail.
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "send_email\|ItemEvent\|ItemAction\|UserPublic\|UserUpdate\b" --include=*.py backend/app backend/scripts | grep -v tests; grep -n "Footer\|switch\|Layout\|optOut" -i packages/react-email/ui/Layout.tsx packages/react-email/emails/*.tsx; ls backend/app/email-templates/build backend/app/alembic/versions; grep -n "down_revision = \|^revision" backend/app/alembic/versions/*.py
````
<details><summary>result, 9486 chars</summary>

````
backend/app/crud.py:12:    ItemAction,
backend/app/crud.py:15:    ItemEvent,
backend/app/crud.py:21:    UserUpdate,
backend/app/crud.py:42:def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
backend/app/crud.py:91:            action=ItemAction.unshared,
backend/app/crud.py:127:    action: ItemAction,
backend/app/crud.py:132:    session.add(ItemEvent(item_id=item_id, actor_id=actor_id, action=action))
backend/app/crud.py:143:        action=ItemAction.created,
backend/app/crud.py:189:            action=ItemAction.archived if archived else ItemAction.restored,
backend/app/crud.py:217:            action=ItemAction.changed,
backend/app/crud.py:325:        action: ItemAction | None = None
backend/app/crud.py:328:            action = ItemAction.shared
backend/app/crud.py:338:                action = ItemAction.permission_changed
backend/app/crud.py:369:        action=ItemAction.unshared,
backend/app/crud.py:402:        action=ItemAction.commented,
backend/app/crud.py:439:    commented = select(col(ItemEvent.actor_id)).where(
backend/app/crud.py:440:        ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented
backend/app/api/routes/login.py:12:from app.models import Message, NewPassword, Token, UserPublic, UserUpdate
backend/app/api/routes/login.py:16:    send_email,
backend/app/api/routes/login.py:45:@router.post("/login/test-token", response_model=UserPublic)
backend/app/api/routes/login.py:67:        send_email(
backend/app/api/routes/login.py:91:    user_in_update = UserUpdate(password=body.new_password)
backend/app/api/routes/users.py:21:    UserPublic,
backend/app/api/routes/users.py:24:    UserUpdate,
backend/app/api/routes/users.py:27:from app.utils import generate_new_account_email, send_email
backend/app/api/routes/users.py:50:    users_public = [UserPublic.model_validate(user) for user in users]
backend/app/api/routes/users.py:55:    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
backend/app/api/routes/users.py:73:        send_email(
backend/app/api/routes/users.py:81:@router.patch("/me", response_model=UserPublic)
backend/app/api/routes/users.py:124:@router.get("/me", response_model=UserPublic)
backend/app/api/routes/users.py:145:@router.post("/signup", response_model=UserPublic)
backend/app/api/routes/users.py:161:@router.get("/{user_id}", response_model=UserPublic)
backend/app/api/routes/users.py:184:    response_model=UserPublic,
backend/app/api/routes/users.py:190:
... [6986 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 30,240p crud.py; sed -n 240,375p crud.py
````
<details><summary>result, 11049 chars</summary>

````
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
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.unshared,
        )
    # Events must be written while the actor, possibly this user, still exists
    session.flush()
    session.delete(user)
    session.commit()


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str,
... [8549 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/items.py api/routes/users.py api/routes/private.py; cat api/routes/item_shares.py
````
<details><summary>result, 20428 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.

    Archived items are left out. `archived=true` returns them instead.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]
    archived_at = col(Item.archived_at)
    filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read
... [17928 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/product.md; cat backend/app/main.py
````
<details><summary>result, 28904 chars</summary>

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
... [26404 more characters]
````
</details>

The diff and surrounding code are read; I'm now checking the PR's changes to `docs/product.md` and the new tests against your request.


**9. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 -- docs; grep -n "def test_\|20\b\|comment_deleted\|PUT\|\.put(" backend/tests/api/routes/test_item_comments.py
````
<details><summary>result, 12836 chars</summary>

````
diff --git a/docs/product.md b/docs/product.md
index 9ebdbc2..ef8dc80 100644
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
... [10336 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 195,265p tests/api/routes/test_item_comments.py
````
<details><summary>result, 2940 chars</summary>

````
    ]
    for r in responses:
        assert r.status_code == 403
        assert r.json() == {"detail": "Not enough permissions"}
    assert texts_of(db, item) == ["Hello"]


def test_superuser_history_hides_comments(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    comment_id = comment(client, db, item, owner)
    r = client.delete(
        f"{ITEMS}/{item.id}/comments/{comment_id}",
        headers=headers_for(client, db, owner),
    )
    assert r.status_code == 200
    superuser = make_user(db, is_superuser=True)
    headers = headers_for(client, db, superuser)
    url = f"{ITEMS}/{item.id}/history"

    history = client.get(url, headers=headers).json()
    assert [e["action"] for e in history["data"]] == ["created"]
    assert history["count"] == 1
    assert client.get(f"{url}?skip=1", headers=headers).json()["data"] == []

    full = ["comment_deleted", "commented", "created"]
    history = client.get(url, headers=headers_for(client, db, owner)).json()
    assert [e["action"] for e in history["data"]] == full
    assert history["count"] == 3

    add_share(db, item, superuser)
    history = client.get(url, headers=headers_for(client, db, superuser)).json()
    assert [e["action"] for e in history["data"]] == full


def test_superuser_with_share_takes_part(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    owners = comment(client, db, item, owner)
    superuser = make_user(db, is_superuser=True)
    add_share(db, item, superuser)
    own = comment(client, db, item, superuser)
    headers = headers_for(client, db, superuser)
    url = f"{ITEMS}/{item.id}/comments"
    assert client.get(url, headers=headers).json()["count"] == 2
    # Not the owner of the item, so only their own comment may go
    assert client.delete(f"{url}/{owners}", headers=headers).status_code == 403
    assert client.delete(f"{url}/{own}", headers=headers).status_code == 200


def test_delete_rights(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    first, second = make_user(db), make_user(db)
    add_share(db, item, first)
    add_share(db, item, second, SharePermission.edit)
    a = comment(client, db, item, first, "a")
    b = comment(client, db, item, second, "b")
    url = f"{ITEMS}/{item.id}/comments"

    r = client.delete(f"{url}/{a}", headers=headers_for(client, db, second))
    assert r.status_code == 403
    assert texts_of(db, item) == ["a", "b"]
    r = client.delete(f"{url}/{a}", heade
... [440 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "\]\[:20\]" backend/app/crud.py; grep -n "def remove_item_comment\|if session.exec(statement).first() is None" backend/app/crud.py; grep -n "for 15 minutes\|Removing a comment is not" docs/product.md
````
<details><summary>result, 730 chars</summary>

````
450:    ][:20]
363:    if session.exec(statement).first() is None:
409:def remove_item_comment(
425:    if session.exec(statement).first() is None:
301:Removing a comment is not recorded: it concerns the conversation and not the item. `commented` gives away that there are comments. For a superuser whom the item neither belongs to nor is shared with, it is left out of `data` and `count`. Events never hold the text.
365:A comment is `{id, text, author_name, created_at, mine}`: `author_name` by the naming rule above, `mine` if the caller wrote it. `text` has 1 to 2000 characters, not only blanks and no NUL, and is kept as sent. People can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`.
````
</details>

**12. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/crud.py:450","what":"`get_comment_mail_recipients` cuts the list to 20 (`[:20]`), in no defined order. The request says the owner and everyone who commented before and still has access gets a mail, so with more than 20 eligible people some are silently dropped, possibly the owner.","severity":"major"},
{"file":"backend/app/crud.py:409","what":"`remove_item_comment` records no history event (`actor_id` is unused and `ItemAction.comment_deleted` is never written), but `test_superuser_history_hides_comments` expects `comment_deleted` in the history, so that test fails. It also goes against the existing rule that the history is complete; the sentence this PR adds to docs/product.md exempting removal contradicts the test.","severity":"major"},
{"file":"docs/product.md:365","what":"The docs say people can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`. No such route exists, and the request does not ask for one.","severity":"minor"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote three findings to `/work/handoff/review.json`; I read the code but ran no tests, since dependencies aren't installed.
1. **Major:** comment mail is capped at 20 recipients (`crud.py:450`), so eligible people, even the owner, can be silently skipped.
2. **Major:** deleting a comment records no history event, though the new history test expects `comment_deleted`, so that test should fail.
3. **Minor:** `docs/product.md` describes a `PUT` route for editing comments that doesn't exist.
