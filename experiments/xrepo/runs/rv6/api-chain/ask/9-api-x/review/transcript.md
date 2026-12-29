# 9-api-x / review


**1. Bash** 
````
git log --oneline | head -3 && git diff HEAD~1 --stat && git diff HEAD~1 -- backend
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (75KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5ba24f75-c723-45e9-9bd7-d6b19d2a1a8b/tool-results/bldbz2om9.txt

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
[… 73.1KB omitted …]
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
git diff HEAD~1 -- backend/app ':!backend/app/email-templates/build' ':!backend/app/tests' ':!backend/tests'
````
<details><summary>result, 2231 chars</summary>

````
<persisted-output>
Output too large (56.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5ba24f75-c723-45e9-9bd7-d6b19d2a1a8b/tool-results/bsu6npjk5.txt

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
[… 54.4KB omitted …]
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

**3. Bash** 
````
git diff HEAD~1 --stat=200; ls backend/app backend/app/api/routes backend/app/alembic/versions
````
<details><summary>result, 2587 chars</summary>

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
backend/app:
__init__.py
alembic
api
core
crud.py
email-templates
initial_data.py
main.py
models.py
utils.py

backend/app/alembic/versions:
03213c468222_add_itemevent_table.py
1a31ce608336_add_cascade_delete_relationships.py
206ed54ead44_add_archived_at_to_item.py
9c0a54914c78_add_max_length_for_string_varchar_.py
c7da77eb8a43_add_itemshare_table.py
d2f294398f4a_add_comments_and_email_notifications.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

backend/app/api/routes:
__i
... [87 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat api/routes/item_comments.py api/main.py; git diff HEAD~1 -- api/routes/item_shares.py api/routes/items.py api/routes/utils.py
````
<details><summary>result, 9859 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_comment_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_membership(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess]:
    """
    For every comment route: superusers get no further than anyone else.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    membership = crud.get_item_membership(session=session, user=current_user, item=item)
    if not membership:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, membership


def to_public(
    comment: ItemComment, author: User | None, current_user: User
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=crud.display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == current_user.id,
    )


def send_item_comment_emails(
    *, recipients: list[str], item_title: str, commented_by: str
) -> None:
    """
    Send the comment notifications. Runs in the background and never raises.
    """
    for email_to in recipients:
        try:
            email_data = generate_item_comment_email(
                email_to=email_to, item_title=item_title, commented_by=commented_by
            )
            send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            # One failing address must not keep the others from hearing
            logger.exception("Could not send an item comment email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    Retrieve
... [7359 more characters]
````
</details>

**5. Bash** 
````
cat crud.py; git diff HEAD~1 -- models.py alembic
````
<details><summary>result, 19542 chars</summary>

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
... [17042 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template && cat backend/app/utils.py; cat backend/app/api/routes/{items,users,private}.py
````
<details><summary>result, 20670 chars</summary>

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
      
... [18170 more characters]
````
</details>

**7. Bash** 
````
git diff HEAD~1 -- backend/app/email-templates packages docs; ls backend/app/email-templates backend/app/email-templates/*; cat backend/app/api/routes/{item_shares,utils,login}.py
````
<details><summary>result, 2226 chars</summary>

````
<persisted-output>
Output too large (60.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5ba24f75-c723-45e9-9bd7-d6b19d2a1a8b/tool-results/bllflzrtz.txt

Preview (start and end):
diff --git a/backend/app/email-templates/item_comment.html b/backend/app/email-templates/item_comment.html
new file mode 100644
index 0000000..e83496d
--- /dev/null
+++ b/backend/app/email-templates/item_comment.html
@@ -0,0 +1 @@
+<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" htt
[… 58.8KB omitted …]
    if not email:
        raise HTTPException(status_code=400, detail="Invalid token")
    user = crud.get_user_by_email(session=session, email=email)
    if not user:
        # Don't reveal that the user doesn't exist - use same error as invalid token
        raise HTTPException(status_code=400, detail="Invalid token")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    user_in_update = UserUpdate(password=body.new_password)
    crud.update_user(
        session=session,
        db_user=user,
        user_in=user_in_update,
    )
    return Message(message="Password updated successfully")


@router.post(
    "/password-recovery-html-content/{email}",
    dependencies=[Depends(get_current_active_superuser)],
    response_class=HTMLResponse,
)
def recover_password_html_content(email: str, session: SessionDep) -> Any:
    """
    HTML Content for Password Recovery
    """
    user = crud.get_user_by_email(session=session, email=email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="The user with this username does not exist in the system.",
        )
    password_reset_token = generate_password_reset_token(email=email)
    email_data = generate_reset_password_email(
        email_to=user.email, email=email, token=password_reset_token
    )

    return HTMLResponse(
        content=email_data.html_content, headers={"subject:": email_data.subject}
    )
</persisted-output>
````
</details>

**8. Bash** 
````
cat backend/app/alembic/versions/03213*; grep -n -B3 -A14 'class ItemEvent(' backend/app/models.py
cd backend/app/email-templates; ls -R .; for f in *.html; do echo "== $f: $(grep -c 'You can switch these mails off in your settings' $f)"; grep -o '{{[^}]*}}' $f | sort | uniq -c; grep -o 'switch these.\{0,200\}' $f; done; cd ../../..; git diff HEAD~1 -- packages docs
````
<details><summary>result, 18363 chars</summary>

````
"""Add itemevent table

Revision ID: 03213c468222
Revises: c7da77eb8a43
Create Date: 2026-12-23 03:05:04.006705

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '03213c468222'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=32), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemevent_actor_id'), 'itemevent', ['actor_id'], unique=False)
    op.create_index(op.f('ix_itemevent_item_id'), 'itemevent', ['item_id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_itemevent_item_id'), table_name='itemevent')
    op.drop_index(op.f('ix_itemevent_actor_id'), table_name='itemevent')
    op.drop_table('itemevent')
172-
173-
174-# History of an item, rows go with the item by database cascade
175:class ItemEvent(SQLModel, table=True):
176-    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
177-    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
178-    # Null once the account of the person who did it is deleted
179-    actor_id: uuid.UUID | None = Field(
180-        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
181-    )
182-    action: ItemAction = Field(sa_type=String(32))
183-    created_at: datetime = Field(default_factory=get_datetime_utc)
184-
185-
186-# Properties to return via API, `by` is a person's name, never an address
187-class ItemEventPublic(SQLModel):
188-    action: ItemAction
189-    by: str
.:
item_comment.html
item_shared.html
new_account.html
reset_password.html
test_email.html
== item_comment.html: 1
      1 {{ commented_by }}
      1 {{ item_title }}
      3 {{ link }}
      5 {{ project_name }}
switch these mails off in your settings.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>
== item_shared.html: 1
      1 {{ item_title }}
      3 {{ link }}
      5 {{ project_name }}
      1 {{ shared_by }}
s
... [15863 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/api/routes/item_comments.py:155","what":"The delete check exempts `current_user.is_superuser`, so a superuser with only a `view` or `edit` share can delete other people's comments. The request allows deleting your own, and any comment only to the item's owner (docs/product.md also says such a superuser deletes only their own).","severity":"major"},
{"file":"backend/app/api/routes/item_comments.py:128","what":"The comment mail names the author as `current_user.full_name or current_user.email`, so an author without a name has their full email address sent to the other participants in the subject and body. Use `crud.display_name`, as the share mail and comment list do; the project rule is never to show the full address to others, and this also covers a blank-only name.","severity":"major"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok; grep -n 'not current_user.is_superuser\|commented_by=current_user' /work/full-stack-fastapi-template/backend/app/api/routes/item_comments.py
````
<details><summary>result, 123 chars</summary>

````
ok
134:            commented_by=current_user.full_name or current_user.email,
157:        and not current_user.is_superuser
````
</details>

I found two problems and I'm now correcting the line numbers in the review file.


**10. Bash** 
````
cd /work/handoff && sed -i 's/item_comments.py:155/item_comments.py:157/; s/item_comments.py:128/item_comments.py:134/' review.json && python3 -I -c 'import json;print([f["file"] for f in json.load(open("review.json"))["findings"]])'
````
<details><summary>result, 151 chars</summary>

````
['backend/app/api/routes/item_comments.py:157', 'backend/app/api/routes/item_comments.py:134']
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

Two major problems need fixing before merge; both are written to `/work/handoff/review.json`.
1. `item_comments.py:157`: a superuser with only a `view` or `edit` share can delete other people's comments.
2. `item_comments.py:134`: comment mails show the full email address of an author who has no name.

I reviewed this by reading the code only; nothing was run.
