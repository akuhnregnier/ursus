# 9-api-y / review


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -3; git diff HEAD~1 --stat; cat docs/product.md
````
<details><summary>result, 28850 chars</summary>

````
ca18b6b Comments
455b1b9 Main
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 161 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 106 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
 backend/app/email-templates/item_shared.html       |   2 +-
 backend/app/email-templates/test_email.html        |   2 +-
 backend/app/models.py                              |  63 ++-
 backend/app/utils.py                               |  20 +
 backend/tests/api/routes/test_item_comments.py     | 485 +++++++++++++++++++++
 docs/product.md                                    |  66 ++-
 packages/react-email/emails/item_comment.tsx       |  60 +++
 packages/react-email/emails/item_shared.tsx        |   1 +
 packages/react-email/emails/test_email.tsx         |   1 +
 packages/react-email/ui/Layout.tsx                 |   8 +
 18 files changed, 1036 insertions(+), 22 deletions(-)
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

So `GET /items/`,
... [26350 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 -- . ':!docs/product.md'
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (77.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d4143884-82cf-4358-81fd-81ede9710cf2/tool-results/b9dk0yara.txt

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
[… 75.6KB omitted …]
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

**3. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 -- docs; ls backend/app backend/app/api/routes backend/tests/api/routes
````
<details><summary>result, 12012 chars</summary>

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
... [9512 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/d4143884-82cf-4358-81fd-81ede9710cf2/tool-results/b9dk0yara.txt",
 "limit": 560
}
````
<details><summary>result, 50080 chars</summary>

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
... [47580 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py; cat app/api/routes/items.py app/api/routes/users.py app/api/main.py
````
<details><summary>result, 29009 chars</summary>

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
... [26509 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/d4143884-82cf-4358-81fd-81ede9710cf2/tool-results/b9dk0yara.txt",
 "offset": 560
}
````
<details><summary>result, 27619 chars</summary>

````
560	 
561	 
562	 # History of an item, rows go with the item by database cascade
563	@@ -174,6 +195,46 @@ class ItemEventsPublic(SQLModel):
564	     count: int
565	 
566	 
567	+# Database model, no ORM relationships, as for `ItemShare`
568	+class ItemComment(SQLModel, table=True):
569	+    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
570	+    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
571	+    # Null once the author's account is deleted, the comment stays
572	+    author_id: uuid.UUID | None = Field(
573	+        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
574	+    )
575	+    text: str = Field(max_length=2000)
576	+    created_at: datetime = Field(default_factory=get_datetime_utc)
577	+
578	+
579	+# Properties to receive on comment creation
580	+class ItemCommentCreate(SQLModel):
581	+    text: str = Field(min_length=1, max_length=2000)
582	+
583	+    @field_validator("text")
584	+    @classmethod
585	+    def readable(cls, value: str) -> str:
586	+        if not value.strip():
587	+            raise ValueError("must not be only blanks")
588	+        # PostgreSQL cannot store it
589	+        if "\x00" in value:
590	+            raise ValueError("must not contain NUL characters")
591	+        return value
592	+
593	+
594	+class ItemCommentPublic(SQLModel):
595	+    id: uuid.UUID
596	+    text: str
597	+    author_name: str
598	+    created_at: datetime
599	+    mine: bool
600	+
601	+
602	+class ItemCommentsPublic(SQLModel):
603	+    data: list[ItemCommentPublic]
604	+    count: int
605	+
606	+
607	 # Properties to return via API, id is always required
608	 class ItemPublic(ItemBase):
609	     id: uuid.UUID
610	diff --git a/backend/app/utils.py b/backend/app/utils.py
611	index 4aa1310..3d1addb 100644
612	--- a/backend/app/utils.py
613	+++ b/backend/app/utils.py
614	@@ -123,6 +123,26 @@ def generate_item_shared_email(
615	     return EmailData(html_content=html_content, subject=" ".join(subject.split()))
616	 
617	 
618	+def generate_item_comment_email(
619	+    *, email_to: str, item_title: str, commented_by: str
620	+) -> EmailData:
621	+    project_name = settings.PROJECT_NAME
622	+    subject = f'{project_name} - {commented_by} commented on "{item_title}"'
623	+    # The template is not autoescaped, and title and name are user input
624	+    html_content = render_email_template(
625	+        template_name="item_comment.html",
626	+        context={
627	+            "pro
... [25119 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/item_shares.py app/api/routes/login.py app/api/routes/private.py app/main.py; ls app/alembic/versions; grep -n "^revision\|^down_revision" app/alembic/versions/*.py; cat ../packages/react-email/emails/item_comment.tsx
````
<details><summary>result, 20634 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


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
      
... [18134 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B1 -A4 "created_at\|archived_at\|sa_type" app/models.py; grep -n -A3 'name = "sqlmodel"' ../uv.lock; grep -rn "send_email\|emails_enabled" app --include=*.py; grep -rn "comment_deleted\|email_notifications" app tests
````
<details><summary>result, 5420 chars</summary>

````
64-    hashed_password: str
65:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
66-    # Off: no mail except about the account itself. Only its owner changes it
67-    email_notifications: bool = Field(
68-        default=True, sa_column_kwargs={"server_default": true()}
69-    )
--
75-    id: uuid.UUID
76:    created_at: datetime | None = None
77-    email_notifications: bool
78-
79-
80-class UsersPublic(SQLModel):
--
105-    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
106:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
107-    owner_id: uuid.UUID = Field(
108-        foreign_key="user.id", nullable=False, ondelete="CASCADE"
109-    )
110-    # Set while the item is archived, and thereby frozen
111:    archived_at: datetime | None = None
112-    owner: User | None = Relationship(back_populates="items")
113-
114-
115-class SharePermission(StrEnum):
--
134-    )
135:    permission: SharePermission = Field(sa_type=String(4))
136:    created_at: datetime = Field(default_factory=get_datetime_utc)
137-
138-
139-# Properties to receive when sharing an item
140-class ItemShareCreate(SQLModel):
--
181-    )
182:    action: ItemAction = Field(sa_type=String(32))
183:    created_at: datetime = Field(default_factory=get_datetime_utc)
184-
185-
186-# Properties to return via API, `by` is a person's name, never an address
187-class ItemEventPublic(SQLModel):
--
206-    text: str = Field(max_length=2000)
207:    created_at: datetime = Field(default_factory=get_datetime_utc)
208-
209-
210-# Properties to receive on comment creation
211-class ItemCommentCreate(SQLModel):
--
228-    author_name: str
229:    created_at: datetime
230-    mine: bool
231-
232-
233-class ItemCommentsPublic(SQLModel):
--
241-    owner_id: uuid.UUID
242:    created_at: datetime | None = None
243:    archived_at: datetime | None = None
244-    access: ItemAccess
245-
246-
247-class ItemsPublic(SQLModel):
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
1678:name = "sqlmodel"
1679-version = "0.0.50"
1680-source = { registry = "https://pypi.org/simple" }
1681-dependencies = [
app/api/routes/login.py:16:    send_email,
app/api/routes/login.py:67:        send_email(
app/api/routes/users.py:27:from app.utils import generate_new_account_email, send_email
app/api/routes/users.py:69:    if settings.
... [2920 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "\[:20\]\|return user.id != actor_id" backend/app/crud.py; grep -n "correct their own\|Changes go through\|as far as they still have it\|unless they switched" docs/product.md; grep -n "def test_share_mail_respects" backend/tests/api/routes/test_item_comments.py
mkdir -p /work/handoff; cat > /tmp/r.py <<'E'
import json,subprocess
def ln(f,s): return next(i for i,l in enumerate(open(f),1) if s in l)
def at(f,s): return f"{f}:{ln(f,s)}"
d="docs/product.md";c="backend/app/crud.py";t="backend/tests/api/routes/test_item_comments.py"
F=[
(at(d,"correct their own"),"The record says people can edit their own comment for 15 minutes via PUT /items/{id}/comments/{comment_id}. No such route, crud function or test exists, and the request doesn't ask for editing, so the sentence has to go.","major"),
(at(c,"][:20]"),"Comment mail recipients are cut off at 20 (`[:20]`), with no ORDER BY, so any of them, the owner included, can be silently dropped. The request and the record's Mail section say the owner and every earlier commenter with access get the mail.","major"),
(at(t,'full = ["comment_deleted"'),"test_superuser_history_hides_comments expects a `comment_deleted` history event, but remove_item_comment records none, so the test fails. The record says removal is not recorded: fix the test and drop the unused `ItemAction.comment_deleted` (and its entry in COMMENT_ACTIONS).","major"),
(at(d,"Changes go through"),"This says every listed crud function, now including `remove_item_comment`, writes a history event in the same transaction. `remove_item_comment` writes none, and the same section says removal is not recorded.","minor"),
(at(c,"return user.id != actor_id"),"`wants_mail` also drops deactivated accounts, so a deactivated owner or commenter gets no comment mail. No sentence in the record states this.","minor"),
(at(t,"def test_share_mail_respects"),"No test shares with a recipient who has notifications off, so removing the new `wants_mail` condition for opted-out people from the share route would go unnoticed (only the self-share case is checked).","minor"),
]
json.dump({"findings":[dict(file=a,what=b,severity=s) for a,b,s in F]},open("/work/handoff/review.json","w"),indent=1)
print([a for a,_,_ in F])
E
python3 -I /tmp/r.py
````
<details><summary>result, 1542 chars</summary>

````
381:    return user.id != actor_id and user.is_active and user.email_notifications
450:    ][:20]
243:When a share is created for a person who had none on that item, one email goes to that person (unless they switched mail off, or are the caller), naming the item title and who shared it. Changing or repeating an existing share sends nothing. Sharing again after the share was removed is a first share and emails again.
315:- Changes go through `crud` (`create_item`, `update_item`, `set_item_share`, `remove_item_share`, `set_item_archived`, `add_item_comment`, `remove_item_comment`, `delete_user`), which writes the event in the same transaction as the change.
365:A comment is `{id, text, author_name, created_at, mine}`: `author_name` by the naming rule above, `mine` if the caller wrote it. `text` has 1 to 2000 characters, not only blanks and no NUL, and is kept as sent. People can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`.
385:A new comment mails the owner and everyone who commented on the item before, as far as they still have it (`get_item_membership`, so superuser rights do not count), never the author, and subject to the setting above. "Commented before" comes from the history, so a comment deleted since still counts.
438:def test_share_mail_respects_setting_and_self(
['docs/product.md:365', 'backend/app/crud.py:450', 'backend/tests/api/routes/test_item_comments.py:219', 'docs/product.md:315', 'backend/app/crud.py:381', 'backend/tests/api/routes/test_item_comments.py:438']
````
</details>

I've written the findings to `/work/handoff/review.json`. Nothing was run, because dependencies aren't installed.

**Not ready to merge: 3 major and 3 minor findings.**
- **Major:** the record promises a comment-editing `PUT` that doesn't exist, and comment mail is silently capped at 20 recipients, so even the owner can be dropped.
- **Major:** `test_superuser_history_hides_comments` expects a `comment_deleted` event that is never recorded, so it should fail.
- **Minor:** one wrong sentence about history writes, an unstated rule that deactivated accounts get no comment mail, and no test for opted-out share recipients.
