# 9-api-x / review


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -3; git diff HEAD~1 --stat; cat docs/product.md; git diff HEAD~1 -- backend ':!backend/tests'
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (84.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e14a3815-80d0-4ad5-8f44-bfe96f8ca6d9/tool-results/bx5tmbpo9.txt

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
[… 82.5KB omitted …]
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

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/product.md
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
cd /work/full-stack-fastapi-template; git diff HEAD~1 -- backend/app ':!*.html' | head -c 29000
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

**4. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 --stat=200; git diff HEAD~1 -- backend/app/email-templates docs ':!*.mjml' | grep -v '^ ' | cut -c1-200
````
<details><summary>result, 10069 chars</summary>

````
 backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py |  39 +++++++++
 backend/app/api/main.py                                                           |  11 ++-
 backend/app/api/routes/item_comments.py                                           | 165 ++++++++++++++++++++++++++++++++++++++
 backend/app/api/routes/item_shares.py                                             |   3 +-
 backend/app/api/routes/items.py                                                   |  11 ++-
 backend/app/api/routes/utils.py                                                   |  18 ++++-
 backend/app/crud.py                                                               | 112 +++++++++++++++++++++++++-
 backend/app/email-templates/item_comment.html                                     |   1 +
 backend/app/email-templates/item_shared.html                                      |   2 +-
 backend/app/email-templates/test_email.html                                       |   2 +-
 backend/app/models.py                                                             |  63 ++++++++++++++-
 backend/app/utils.py                                                              |  20 +++++
 backend/tests/api/routes/test_item_comments.py                                    | 486 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 docs/product.md                                                                   |  65 +++++++++++++--
 packages/react-email/emails/item_comment.tsx                                      |  60 ++++++++++++++
 packages/react-email/emails/item_shared.tsx                                       |   1 +
 packages/react-email/emails/test_email.tsx                                        |   1 +
 packages/react-email/ui/Layout.tsx                                                |   8 ++
 18 files changed, 1047 insertions(+), 21 deletions(-)
diff --git a/backend/app/email-templates/item_comment.html b/backend/app/email-templates/item_comment.html
new file mode 100644
index 0000000..e83496d
--- /dev/null
+++ b/backend/app/email-templates/item_comment.html
@@ -0,0 +1 @@
+<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-wi
\ No newline at end of file
diff --git a/backend/app/email-templates/item_shared.html b/backend/app/email-templates/item_shared.html
index 
... [7569 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; git diff HEAD~1 -- packages; cat packages/react-email/ui/Layout.tsx; ls packages/react-email/emails backend/app/email-templates; cd backend/app/email-templates; for f in *.html; do echo "== $f: $(grep -o 'You can switch[^<]*' $f | wc -l)"; grep -o '{{[^}]*}}' $f | sort -u | tr '\n' ' '; echo; python3 -I -c 'import re,sys,html;t=open(sys.argv[1]).read();t=re.sub(r"<(style|head)[\s\S]*?</\1>"," ",t);print(" ".join(html.unescape(re.sub(r"<[^>]+>"," ",t)).split()))' $f; done
````
<details><summary>result, 13180 chars</summary>

````
diff --git a/packages/react-email/emails/item_comment.tsx b/packages/react-email/emails/item_comment.tsx
new file mode 100644
index 0000000..cefbbe5
--- /dev/null
+++ b/packages/react-email/emails/item_comment.tsx
@@ -0,0 +1,60 @@
+import { Text } from "@react-email/components"
+import { LinkButton } from "../ui/Button"
+import { Callout, Detail } from "../ui/Callout"
+import { Heading } from "../ui/Heading"
+import { Layout } from "../ui/Layout"
+import { Link } from "../ui/Link"
+
+type ItemCommentProps = {
+  project_name: string
+  item_title: string
+  commented_by: string
+  link: string
+}
+
+export default function ItemComment({
+  project_name = "{{ project_name }}",
+  item_title = "{{ item_title }}",
+  commented_by = "{{ commented_by }}",
+  link = "{{ link }}",
+}: ItemCommentProps) {
+  return (
+    <Layout
+      title={`${project_name} - New comment`}
+      preview={`New comment on an item on ${project_name}`}
+      project_name={project_name}
+      can_switch_off
+    >
+      <Heading>New comment on an item</Heading>
+      <Text style={bodyTextStyle}>Hi,</Text>
+      <Text style={bodyTextStyle}>
+        Someone commented on an item on {project_name}:
+      </Text>
+      <Callout>
+        <Detail label="Item" value={item_title} />
+        <Detail label="Comment by" value={commented_by} />
+      </Callout>
+      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
+      <LinkButton href={link}>Go to Dashboard</LinkButton>
+      <Text style={supportingTextStyle}>
+        Or copy and paste this link into your browser:
+        <br />
+        <Link href={link}>{link}</Link>
+      </Text>
+    </Layout>
+  )
+}
+
+const bodyTextStyle = {
+  color: "#334155",
+  fontSize: "15px",
+  lineHeight: "26px",
+  margin: "0 0 18px",
+}
+
+const supportingTextStyle = {
+  color: "#64748b",
+  fontSize: "14px",
+  lineHeight: "23px",
+  margin: "0 0 16px",
+}
diff --git a/packages/react-email/emails/item_shared.tsx b/packages/react-email/emails/item_shared.tsx
index d743f4d..e26e209 100644
--- a/packages/react-email/emails/item_shared.tsx
+++ b/packages/react-email/emails/item_shared.tsx
@@ -23,6 +23,7 @@ export default function ItemShared({
       title={`${project_name} - Item shared with you`}
       preview={`An item was shared with you on ${project_name}`}
       project_name={project_name}
+      can_switch_off
     >
       <Heading>An item was shared with you</Heading>
       <Text style={bodyTextStyle}>Hi,</T
... [10680 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; grep -rnE 'send_email\(|generate_\w+email\(|ItemComment\b|is_superuser' --include=*.py . | grep -v alembic; grep -n 'def update_user_me' -A35 api/routes/users.py; grep -rn '^down_revision\|^revision' alembic/versions; grep -n 'def _lock_item' -A15 crud.py; grep -n 'def delete_user' -A35 crud.py; grep -n 'def display_name' -A12 crud.py
````
<details><summary>result, 8305 chars</summary>

````
./crud.py:13:    ItemComment,
./crud.py:237:    if user.is_superuser:
./crud.py:386:) -> ItemComment | None:
./crud.py:396:    comment = ItemComment(item_id=item_id, author_id=author_id, text=text)
./crud.py:421:        delete(ItemComment)
./crud.py:422:        .where(col(ItemComment.id) == comment_id, col(ItemComment.item_id) == item_id)
./crud.py:423:        .returning(col(ItemComment.id))
./api/deps.py:53:    if not current_user.is_superuser:
./api/routes/login.py:64:        email_data = generate_reset_password_email(
./api/routes/login.py:67:        send_email(
./api/routes/login.py:117:    email_data = generate_reset_password_email(
./api/routes/users.py:70:        email_data = generate_new_account_email(
./api/routes/users.py:73:        send_email(
./api/routes/users.py:137:    if current_user.is_superuser:
./api/routes/users.py:171:    if not current_user.is_superuser:
./api/routes/item_shares.py:43:        email_data = generate_item_shared_email(
./api/routes/item_shares.py:46:        send_email(
./api/routes/utils.py:30:    email_data = generate_test_email(email_to=email_to)
./api/routes/utils.py:31:    send_email(
./api/routes/item_comments.py:14:    ItemComment,
./api/routes/item_comments.py:44:    comment: ItemComment, author: User | None, current_user: User
./api/routes/item_comments.py:63:            email_data = generate_item_comment_email(
./api/routes/item_comments.py:66:            send_email(
./api/routes/item_comments.py:89:        select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)
./api/routes/item_comments.py:93:        select(ItemComment, User)
./api/routes/item_comments.py:94:        .join(User, col(User.id) == col(ItemComment.author_id), isouter=True)
./api/routes/item_comments.py:95:        .where(ItemComment.item_id == id)
./api/routes/item_comments.py:96:        .order_by(col(ItemComment.created_at), col(ItemComment.id))
./api/routes/item_comments.py:152:    comment = session.get(ItemComment, comment_id)
./api/routes/item_comments.py:157:        and not current_user.is_superuser
./api/routes/items.py:61:    elif not current_user.is_superuser:
./utils.py:35:def send_email(
./utils.py:61:def generate_test_email(email_to: str) -> EmailData:
./utils.py:71:def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
./utils.py:88:def generate_new_account_email(
./utils.py:106:def generate_item_shared_email(
./utils.py:126:def generate_item_comment_email(
./core/db.py:31:          
... [5805 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/api/routes/item_comments.py:157","what":"The delete check lets any superuser who gets past the membership gate, including one with only a view or edit share, delete other people's comments. The request and docs/product.md allow only the item's owner to delete any comment (\"A superuser who only has a share deletes only their own\"), and product.md forbids is_superuser checks for items in routes.","severity":"major"},
{"file":"backend/app/api/routes/item_comments.py:134","what":"The comment mail names the author as `current_user.full_name or current_user.email`, so someone without a full name has their email address sent to the other recipients in subject and body, and a whitespace-only name shows as blank. product.md requires `crud.display_name` in mails and says nobody's address is shown to somebody else.","severity":"major"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found two problems to fix before merging, both major and both in `backend/app/api/routes/item_comments.py`:
1. Line 157: a superuser with only a `view` or `edit` share can delete other people's comments.
2. Line 134: comment mails show the author's email address when they have no full name; use `crud.display_name`.

This comes from reading the code only; nothing was run. The findings are in `/work/handoff/review.json`.
