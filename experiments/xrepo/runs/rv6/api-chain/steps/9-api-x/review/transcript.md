# 9-api-x / review


**1. Bash** 
````
git log --oneline | head -3 && git diff --stat HEAD~1 && cat docs/product.md && git diff HEAD~1 -- . ':!frontend'
````
<details><summary>result, 2167 chars</summary>

````
<persisted-output>
Output too large (116.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e2f1580a-3a43-4d39-82ad-d4f109a5e5d8/tool-results/ba1l04ego.txt

Preview (start and end):
4634a08 Comments
455b1b9 Main
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 165 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 112 ++++-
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
cat docs/product.md
````
<details><summary>result, 27506 chars</summary>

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
... [25006 more characters]
````
</details>

**3. Bash** 
````
git diff --stat HEAD~1 | cat; git diff HEAD~1 -- backend/app ':!backend/app/email-templates' docs
````
<details><summary>result, 2001 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e2f1580a-3a43-4d39-82ad-d4f109a5e5d8/tool-results/bt6zq202r.txt

Preview (start and end):
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 165 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 112 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
[… 31.5KB omitted …]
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

**4. Bash** 
````
git diff HEAD~1 -- backend/app ':!backend/app/email-templates' 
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
git diff HEAD~1 -- docs; 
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

**6. Bash** 
````
cat backend/app/models.py | sed -n 70,200p; grep -rn "send_email(\|generate_[a-z_]*email(" backend/app --include=*.py; cd backend/app/email-templates; for f in *.html; do echo "$f $(grep -o 'You can switch these mails off in your settings\.' $f | wc -l)"; done; cd /work/full-stack-fastapi-template; git diff --stat HEAD~1 | cat; cat packages/react-email/emails/item_comment.tsx packages/react-email/emails/item_shared.tsx; git diff HEAD~1 -- backend/tests | head -700
````
<details><summary>result, 27540 chars</summary>

````
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
    email_notifications: bool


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


# Properties to receive on item update: the content, which `edit` users may change.
# Everything else about an item gets an owner-only route of its own.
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
    # Set while the item is archived, and thereby frozen
    archived_at: datetime | None = None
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


... [25040 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; grep -n "^down_revision\|^revision" alembic/versions/*.py | grep 206ed; grep -o '{{[^}]*}}' email-templates/item_comment.html | sort | uniq -c; grep -n "email_notifications\|def update_user_me" -A3 api/routes/users.py | head -30
mkdir -p /work/handoff
cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/api/routes/item_comments.py:154","what":"The extra `not current_user.is_superuser` lets a superuser who only has a share delete other people's comments. The request and the record (\"A superuser who only has a share deletes only their own\") forbid it, as does the rule that routes make no separate `is_superuser` check for items; `test_superuser_with_share_takes_part` expects 403 here.","severity":"major"},
{"file":"backend/app/api/routes/item_comments.py:135","what":"The comment mail names the author as `current_user.full_name or current_user.email`, so an author without a name has their email address shown to other people, and a blank-only name appears as blank. The naming rule requires `crud.display_name(current_user)` in mails; no test covers an author without a usable full name.","severity":"major"},
{"file":"backend/app/crud.py:381","what":"`wants_mail` also drops deactivated accounts, so an owner or earlier commenter who is deactivated gets no comment mail. No sentence in the record says so (the Mail and Email notifications sections name only access, authorship and the setting), and no test covers it.","severity":"minor"},
{"file":"docs/product.md:243","what":"Left unchanged, \"When a share is created for a person who had none on that item, one email goes to that person\" is now false: no mail goes to a recipient who switched notifications off, or to a superuser who shares an item with themselves.","severity":"minor"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 508 chars</summary>

````
alembic/versions/206ed54ead44_add_archived_at_to_item.py:13:revision = '206ed54ead44'
alembic/versions/206ed54ead44_add_archived_at_to_item.py:14:down_revision = '03213c468222'
alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py:14:down_revision = '206ed54ead44'
      1 {{ commented_by }}
      1 {{ item_title }}
      3 {{ link }}
      5 {{ project_name }}
82:def update_user_me(
83-    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
84-) -> Any:
85-    """
ok
````
</details>

Writing done: `/work/handoff/review.json` is saved and parses; I'm just wrapping up with the summary.

**Not ready to merge: 4 findings (2 major, 2 minor).** I read the code but ran no tests.
- **Major:** a superuser who only has a share can delete other people's comments (`item_comments.py:154`).
- **Major:** comment mails show the email address of an author with no full name (`item_comments.py:135`).
- **Minor:** the record doesn't say that deactivated accounts get no comment mail (`crud.py:381`).
- **Minor:** the record still says every first share sends a mail (`docs/product.md:243`).
