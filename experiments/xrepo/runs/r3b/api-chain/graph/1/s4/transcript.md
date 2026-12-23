# 1 / s4


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls -a . specgraph specgraph/* .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 917 chars</summary>

````
Exit code 1
c6cc59a Add comments on items and a switch for email notifications
b56c85c Add an archive for items
04347d2 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
specgraph/graph.json

.:
.
..
.agents
.claude
.dockerignore
.env
.fastapicloudignore
.git
.gitattributes
.github
.gitignore
.pre-commit-config.yaml
.python-version
.venv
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
node_modules
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

.claude/skills:
.
..
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
data-models
decisions
domain
features
policies
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls -R /opt/ursus/docs; ursus --help
````
<details><summary>result, 14165 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committi
... [11665 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph && cat graph.json; for f in nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (68KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tool-results/brm0lhf2s.txt

Preview (start and end):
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
[… 66.1KB omitted …]
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-PRIVATE-COMMENTS",
  "type": "policy",
  "title": "What people write to each other is for the item's members only",
  "statement": "An item's members are its owner and the people it is shared with. Nobody else learns anything about its comments, superusers included: neither what they say nor that there are any. This is what the privacy statement promises, and it holds for everything added later, counts, flags, history entries, mails and exports too. Asking for an item's comments, or to add or remove one, is refused to others with 403 `Not enough permissions`, whether or not there are comments. Being a superuser gives no rights on comments: membership is decided by crud.is_item_member, never by crud.get_item_access.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_comments.py::test_non_members_learn_nothing tests/api/routes/test_item_comments.py::test_superuser_who_is_a_member tests/api/routes/test_item_comments.py::test_history_hides_comments_from_non_members",
      "asserts": [
        "stranger and superuser get 403 on every comment call, the same with and without comments, and nothing changes",
        "a superuser who owns or was shared the item reads and writes comments",
        "the history shows comment events, and counts them, only for members"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && ls . app app/* app/alembic/versions tests tests/*/ scripts; cat app/models.py app/api/deps.py app/api/routes/items.py app/api/routes/users.py app/crud.py
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tool-results/bw1oswd3l.txt

Preview (start and end):
app/__init__.py
app/crud.py
app/initial_data.py
app/main.py
app/models.py
app/utils.py

.:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

app:
__init__.py
alembic
api
core
crud.py
email-templates
frontend
initial_data.py
main.py
models.py
utils.py

app/alembic:
README
env.py
script.py.mako
versions

app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
737872b7e537_add_itemevent_table.py
7be89e03582b_add_item_comments_and_email_.py
[… 33.1KB omitted …]
def remove_item_share(
    *, session: Session, item_id: uuid.UUID, user_id: uuid.UUID, actor_id: uuid.UUID
) -> bool:
    """
    Remove the user's share on the item. Return False if there was none.
    """
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == user_id)
        .returning(col(ItemShare.item_id))
    )
    if session.exec(statement).first() is None:
        return False
    record_item_event(
        session=session,
        item_id=item_id,
        actor_id=actor_id,
        action=ItemAction.unshared,
    )
    session.commit()
    return True


def remove_shares_of_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Remove all shares of a user whose account is about to be deleted.

    The database would cascade them away without a trace in the items' histories.
    Does not commit: it belongs to the transaction that deletes the account.
    """
    # Locking the account keeps new shares for it out until it is gone
    session.refresh(user, with_for_update=True)
    statement = (
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    )
    for (item_id,) in session.exec(statement).all():
        record_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.unshared,
        )
    session.flush()
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context $(python -c "import json;d=json.load(open('specgraph/graph.json'));print(d['root'])") --subtree > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -c 25000 /tmp/ctx.txt
````
<details><summary>result, 25019 chars</summary>

````
70105 /tmp/ctx.txt
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Within: APP
Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)

# SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Within: SHARE, APP (2 hops)
Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)

# SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Within: SHARE, APP (2 hops)
Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

# SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Within: SHARE, APP (2 hops)
Contains: MANAGE-01 (Owner shares an item by email), MANAGE-02 (Sharing again changes the permission), MANAGE-03 (Sharing with the owner or an unknown person is ref
... [22519 more characters]
````
</details>

**6. Bash** 
````
head -c 50000 /tmp/ctx.txt | tail -c 25000
````
<details><summary>result, 24995 chars</summary>

````
e and sharer in subject and html",
        "none after a permission change",
        "a title and full_name containing <b> and & appear escaped in html",
        "none to someone with notifications off, or to the sharer"
      ]
    }
  ],
  "constraints": [
    "`Who shared it` is the caller (also when a superuser shares another's item), named as POL-NAMES defines it, without an address.",
    "Decision: sharing again after the share was removed is a first share and emails again.",
    "app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared \"{item_title}\" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Depends on: MANAGE-02, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MAIL, SHARE (2 hops), APP (3 hops)

# MAIL-02 [behavior]: A mail problem never fails sharing

{
  "expectation": "When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured",
      "asserts": [
        "first: send_email patched to raise",
        "second: SMTP_HOST patched to None, send_email not called"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [i
... [22495 more characters]
````
</details>

**7. Bash** 
````
tail -c +50001 /tmp/ctx.txt
````
<details><summary>result, 20103 chars</summary>

````
}
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Depends on: DM-COMMENT
Within: COMMENTS, APP (2 hops)

# CMT-03 [behavior]: Delete a comment

{
  "expectation": "When a member of an item sends DELETE /items/{id}/comments/{comment_id} for their own comment, or the item's owner for any, it is removed and the answer is 200 `Comment deleted successfully`; for somebody else's comment a member gets 403.",
  "constraints": [
    "`The owner` is the item's owner_id: being a superuser does not count (crud.can_delete_comment).",
    "Order: 404 item, 403 non-member, 409 archived, 404 comment, 403 somebody else's comment."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_comments.py::test_delete_comments tests/api/routes/test_item_comments.py::test_superuser_who_is_a_member tests/api/routes/test_item_comments.py::test_delete_unknown_and_former_member tests/api/routes/test_item_comments.py::test_archived_item tests/api/routes/test_item_comments.py::test_change_waiting_for_an_archive_is_refused tests/api/routes/test_item_comments.py::test_unknown_item",
      "asserts": [
        "authors delete their own; the owner any; view and edit no one else's",
        "a superuser who only has a share deletes no one else's",
        "a comment that is not on this item is 404 `Comment not found`",
        "someone who lost access cannot delete their old comment (403)",
        "archived item 409, also when racing; unknown item 404"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited]
Depends on: CMT-02, DM-COMMENT (2 hops)
Within: COMMENTS, APP (2 hops)

# CMT-04 [behavior]: A new comment emails the others in the conversation

{
  "expectation": "When a comment is added, one mail each goes to the item's owner and to everyone who commented on the item before and still has a share on it, naming the item title and who wrote, not what.",
  "constraints": [
    "`Commented before` is read from the history (ItemAction.commented), so it holds after the comme
... [17603 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/api/deps.py app/api/routes/items.py 
````
<details><summary>result, 15762 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRegister(SQLModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on update, all are optional
class UserUpdate(SQLModel):
    email: EmailStr | None = Field(default=None, max_length=255)
    is_active: bool | None = None
    is_superuser: bool | None = None
    full_name: str | None = Field(default=None, max_length=255)
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)
    # May be left out, but not be null
    email_notifications: bool = True


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mails but those about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # Null for everyone but the account itself
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    email_notifications: bool
    id: uuid.UUID
    created_at: datetime | None = None


class U
... [13262 more characters]
````
</details>

**9. Bash** 
````
cat app/api/routes/users.py app/crud.py; 
````
<details><summary>result, 18843 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router = APIRouter(prefix="/users", tags=["users"])


def to_public(user: User, viewer: User) -> UserPublic:
    """
    A user as `viewer` may see them: nobody else gets the email address.
    """
    if user.id == viewer.id:
        return UserPublic.model_validate(user)
    return UserPublic.model_validate(
        user, update={"email": None, "full_name": crud.display_name(user)}
    )


@router.get(
    "/",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=UsersPublic,
)
def read_users(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [to_public(user, current_user) for user in users]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(
    *, session: SessionDep, current_user: CurrentUser, user_in: UserCreate
) -> Any:
    """
    Create new user.
    """
    user = crud.get_user_by_email(session=session, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )

    user = crud.create_user(session=session, user_create=user_in)
    if settings.emails_enabled and user_in.email:
        email_data = generate_new_account_email(
            email_to=user_in.email, username=user_in.email, password=user_in.password
        )
        send_email(
            email_to=user_in.email,
            subject=email_data.subject,
            html_content
... [16343 more characters]
````
</details>

**10. Bash** 
````
cat app/utils.py app/api/main.py app/api/routes/private.py; ls app/email-templates/* app/alembic/versions tests tests/*/ tests/api/routes scripts ../scripts; cat scripts/lint.sh pyproject.toml; cat ../.pre-commit-config.yaml; cat Dockerfile
````
<details><summary>result, 14356 chars</summary>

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
      
... [11856 more characters]
````
</details>

**11. Bash** 
````
cat app/api/routes/item_shares.py; grep -n "def test_only_title_and_description_are_content" -B5 -A40 tests/api/routes/test_item_archive.py; cat tests/utils/*.py tests/conftest.py; sed -n 1,90p tests/api/routes/test_item_shares.py; ls ../packages/react-email ../packages/react-email/emails; cat ../packages/react-email/emails/item_shared.tsx ../packages/react-email/package.json ../package.json; which bun; python -c "import zoneinfo;s=zoneinfo.available_timezones();print(len(s),[z for z in s if '/' not in z])"
````
<details><summary>result, 17235 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    User,
)
from app.utils import generate_item_shared_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep,
    current_user: User,
    id: uuid.UUID,
    *,
    for_change: bool = False,
) -> tuple[Item, ItemAccess | None]:
    if for_change:
        item = crud.get_item_for_change(session=session, item_id=id)
    else:
        item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
    """
    Send the share notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to, item_title=item_title, shared_by=shared_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item shared email")


@router.post("/{id}/shares", response_model=ItemSharePublic)
def create_item_share(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    share_in: ItemShareCreate,
    background_tasks: BackgroundTasks,
) -> Any:
    """
    Share an item with a user, or change the permission of an existing share.
    """
    item, access = get_item_and_access(session, current_user, id, for_change=True)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    ensure_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=4
... [14735 more characters]
````
</details>

**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

M = "app/models.py"
sub(M, "import uuid\nfrom datetime import UTC, datetime\nfrom enum import StrEnum\n", "import uuid\nfrom datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom functools import cache\nfrom zoneinfo import available_timezones\n")
sub(M, '''    return datetime.now(UTC)
''', '''    return datetime.now(UTC)


@cache
def time_zone_names() -> frozenset[str]:
    # The two others are not places: the server's own zone and a placeholder
    return frozenset(available_timezones() - {"localtime", "Factory"})
''')
sub(M, '''    email_notifications: bool = True


class UpdatePassword''', '''    email_notifications: bool = True
    # May be left out, but not be null
    time_zone: str = "UTC"

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str) -> str:
        if value not in time_zone_names():
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword''')
sub(M, '''    items: list[Item]''', '''    # Where the person is: decides which day it is for them
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item]''')
sub(M, '''    email_notifications: bool
    id: uuid.UUID''', '''    email_notifications: bool
    time_zone: str
    id: uuid.UUID''')
sub(M, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(M, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(M, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # The owner or someone with an edit share; see crud.get_assignable_user
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
''')
# Two foreign keys to user: say which one is the owner
sub(M, '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''', '''    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(M, '''    owner: User | None = Relationship(back_populates="items")''', '''    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub
... [14015 more characters]
````
<details><summary>result, 846 chars</summary>

````
emails export: rendering new_account.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
````
</details>

The feature code and the mail template are written. Next come the migration, the tests and the spec graph.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend && alembic revision --autogenerate -m "Add assignee and due date to item, time zone to user" && f=$(ls -t app/alembic/versions/*.py | head -1) && cat $f; cat app/email-templates/item_assigned.html | grep -c "switch these mails off"
````
<details><summary>result, 3854 chars</summary>

````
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
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/885a3116265e_add_assignee_and_due_date_to_item_time_.py ...  done
"""Add assignee and due date to item, time zone to user

Revision ID: 885a3116265e
Revises: 7be89e03582b
Create Date: 2026-12-23 15:14:58.021409


... [1354 more characters]
````
</details>

**14. Bash** 
````
f=$(ls app/alembic/versions/885a*.py) && python - "$f" <<'EOF'
import sys,re
p=sys.argv[1]; s=open(p).read()
s=s.replace("op.create_foreign_key(None, ","op.create_foreign_key('item_assignee_id_fkey', ").replace("op.drop_constraint(None, ","op.drop_constraint('item_assignee_id_fkey', ")
a=s.index("    # WARNING"); b=s.index("    op.drop_constraint")
s=s[:a]+s[b:]
s=s.replace("    # ### commands auto generated by Alembic - please adjust! ###\n","").replace("    # ### end Alembic commands ###\n","")
open(p,"w").write(s)
EOF
alembic upgrade head 2>&1 | tail -1; alembic downgrade 7be89e03582b 2>&1 | tail -1; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1
sed -i 's/    assert set(ItemUpdate.model_fields) == {"title", "description"}\n//' tests/api/routes/test_item_archive.py
python - <<'EOF'
p="tests/api/routes/test_item_archive.py"; s=open(p).read()
s=s.replace('''    assert set(ItemUpdate.model_fields) == {"title", "description"}
    owner''','''    content = {"title", "description"}
    owners_alone = {"assignee_id", "due_on"}
    assert set(ItemUpdate.model_fields) == content | owners_alone
    owner''')
s=s.replace('''    assert response.status_code == 200
    assert read(client, headers, item_id) == before


@pytest.mark.parametrize("what"''','''    assert response.status_code == 200
    assert read(client, headers, item_id) == before
    for change in ({"assignee_id": str(editor.id)}, {"due_on": "2030-01-01"}):
        response = client.put(
            f"{ITEMS}/{item_id}",
            headers=headers_for(client, db, editor),
            json={"title": "Sneaked in"} | change,
        )
        assert response.status_code == 403
        assert read(client, headers, item_id) == before


@pytest.mark.parametrize("what"''')
open(p,"w").write(s)
EOF
cat > tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeout
from datetime import UTC, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"
TASKS = f"{API}/tasks/"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yie
... [14934 more characters]
````
<details><summary>result, 922 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade 7be89e03582b -> 885a3116265e, Add assignee and due date to item, time zone to user
INFO  [alembic.runtime.migration] Running downgrade 885a3116265e -> 7be89e03582b, Add assignee and due date to item, time zone to user
INFO  [alembic.runtime.migration] Running upgrade 7be89e03582b -> 885a3116265e, Add assignee and due date to item, time zone to user
No new upgrade operations detected.
Command did not complete within its 120s timeout and was moved to the background (ID: bo5qqzpfb). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tasks/bo5qqzpfb.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**15. Bash** 
````
sleep 20; cat /tmp/claude-0/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tasks/bo5qqzpfb.output | tail -20; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start,left(query,200) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 1209 chars</summary>

````
    -         User, user_id, with_for_update={"read": True, "key_share": True}
    -     )
194 +     user = session.get(User, user_id, with_for_update={"read": True, "key_share": True})
195 |     if not user or not user.is_active:
    |

unformatted: File would be reformatted
   --> tests/api/routes/test_tasks.py:249:48
    |
248 |
    - def test_assignment_waits_for_account_deletion(
    -     client: TestClient, db: Session
    - ) -> None:
249 + def test_assignment_waits_for_account_deletion(client: TestClient, db: Session) -> None:
250 |     owner, editor = Person(client, db), Person(client, db)
    |

3 files would be reformatted, 43 files already formatted

[exited with code 1]
  pid  | state  | wait_event_type | ?column? |                                                           left                                                            
-------+--------+-----------------+----------+---------------------------------------------------------------------------------------------------------------------------
 29985 | active |                 | 00:00:00 | select pid,state,wait_event_type,now()-query_start,left(query,200) from pg_stat_activity where datname=current_database()
(1 row)
````
</details>

**16. Bash** 
````
head -60 /tmp/claude-0/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tasks/bo5qqzpfb.output; grep -nE "passed|failed|^FAILED|Success|error" /tmp/claude-0/-work-full-stack-fastapi-template/1c0005a8-46fe-4c9e-adff-458df7eb02fb/tasks/bo5qqzpfb.output | head -40; cd /work/full-stack-fastapi-template/backend; ruff format app tests; git status --short
````
<details><summary>result, 3766 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade 7be89e03582b -> 885a3116265e, Add assignee and due date to item, time zone to user
INFO  [alembic.runtime.migration] Running downgrade 885a3116265e -> 7be89e03582b, Add assignee and due date to item, time zone to user
INFO  [alembic.runtime.migration] Running upgrade 7be89e03582b -> 885a3116265e, Add assignee and due date to item, time zone to user
No new upgrade operations detected.
tests/api/routes/test_item_comments.py: 28 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_tasks.py: 19 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_email_notifications.py: 6 warnings
tests/api/routes/test_item_archive.py: 28 warnings
tests/api/routes/test_item_comments.py: 28 warnings
tests/api/routes/test_item_history.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 5 warnings
tests/api/routes/test_tasks.py: 24 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_tasks.py::test_losing_access_unassigns[view] - A...
1 failed, 213 passed, 344 warnings in 126.56s (0:02:06)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
unformatted: File would be reformatted
   --> app/api/routes/items.py:197:19
    |
196 |     changes = {
    -         key: value
    -         for key, value in update_dict.items()
  
... [1266 more characters]
````
</details>

**17. Bash** 
````
pytest -q tests/api/routes/test_tasks.py -p no:warnings -k "losing and view" 2>&1 | grep -E "^E|^>|test_tasks.py:" | head -30
````
<details><summary>result, 320 chars</summary>

````
>       assert actions(db, item_id)[-1] == "unassigned"
E       AssertionError: assert 'permission_changed' == 'unassigned'
E         
E         - unassigned
E         + permission_changed
tests/api/routes/test_tasks.py:217: AssertionError
FAILED tests/api/routes/test_tasks.py::test_losing_access_unassigns[view] - A...
````
</details>

**18. Bash** 
````
python - <<'EOF'
p="app/crud.py"; s=open(p).read()
a='''            if permission != SharePermission.edit:
                _unassign(
                    session=session,
                    user_id=user_id,
                    actor_id=actor_id,
                    item_id=item_id,
                )
'''
assert a in s; s=s.replace(a,"")
b='''            session=session, item_id=item_id, actor_id=actor_id, action=action
        )
    session.commit()
    return action == ItemAction.shared'''
assert b in s
s=s.replace(b,'''            session=session, item_id=item_id, actor_id=actor_id, action=action
        )
    # After the event of its cause, so that the history reads in that order
    if action == ItemAction.permission_changed and permission != SharePermission.edit:
        _unassign(
            session=session, user_id=user_id, actor_id=actor_id, item_id=item_id
        )
    session.commit()
    return action == ItemAction.shared''')
open(p,"w").write(s)
EOF
ruff format app tests; pytest -q -p no:warnings tests/api/routes/test_tasks.py tests/api/routes/test_item_archive.py 2>&1 | tail -4
````
<details><summary>result, 143 chars</summary>

````
1 file reformatted, 45 files left unchanged
..............................................                           [100%]
46 passed in 56.78s
````
</details>

The tasks and archive tests pass (46). Now I'm writing the spec graph nodes, then checking that the tests catch deliberately broken code.


**19. Bash** 
````
cd /work/full-stack-fastapi-template && ursus new --help; cat /opt/ursus/docs/node-types.md | head -80; cat specgraph/nodes/features/COMMENTS.json specgraph/nodes/policies/POL-CONTENT.json
````
<details><summary>result, 6645 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge
... [4145 more characters]
````
</details>

**20. Bash** 
````
cat > /tmp/g.py <<'EOF'
import subprocess, json
T="cd backend && pytest "
def t(*n): return T+" ".join("tests/api/routes/test_tasks.py::"+x for x in n)
def new(*a):
    r=subprocess.run(["ursus","new",*a],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stdout+r.stderr)
new("feature","ASSIGN","--title","Who does what by when","--parent","APP","--description","Items turn into tasks: someone is responsible for them, by a day. assignee_id and due_on on items, GET /api/v1/tasks/, and each person's time_zone. Backend only (backend/).")
def node(ty,id,title,flag,text,cmd,asserts,constraints=(),links=()):
    a=[ty,id,"--title",title,flag,text,"--parent","ASSIGN","--verification",cmd]
    for x in asserts: a+=["--assert",x]
    for x in constraints: a+=["--constraint",x]
    for x in links: a+=["--link",x]
    new(*a)
node("data_model","DM-ASSIGN","Item.assignee_id and Item.due_on","--statement",
 "`Item.assignee_id` (nullable FK user.id, ondelete SET NULL, indexed) and `Item.due_on` (nullable date, a calendar day without time or zone) in app/models.py. ItemPublic returns both wherever an item is returned, with `assignee_name`. One Alembic revision (down_revision 7be89e03582b) adds them and user.time_zone, and drops them on downgrade; existing items get null.",
 "cd backend && alembic downgrade 7be89e03582b && alembic upgrade head && alembic check",["the migration is reversible and matches the models"])
node("behavior","ASSIGN-01","Set and clear who does an item and by when","--expectation",
 "When the owner or a superuser sends `assignee_id` or `due_on` with PUT /items/{id}, or the creator with POST /items/, the value is saved, `null` clears it and a field left out stays; every returned item has assignee_id, assignee_name and due_on, null at first.",
 t("test_fields_are_set_and_cleared","test_only_owner_and_superuser_assign","test_archived_item_is_not_assigned")+" tests/api/routes/test_item_archive.py::test_only_title_and_description_are_content",
 ["null at first; set by POST and PUT, cleared by null, unchanged when left out","assignee_name is the assignee's name","view, edit and strangers get 403 and nothing changes; an editor who sends back the stored values is not refused","archived item 409","history: assigned, unassigned, due_changed (on create after created); the same value again records nothing"],
 ["Only owner and superusers change them (POL-CONTENT). For someone with edit, a PUT that would change either is 403 as a whole; sending the stored value is no change.",
  "assignee_name is crud.display_name of the assignee at the time of reading, null without one. Lists load the names in one query.",
  "Error order on PUT: 404, 403, 409 archived, then 400 (ASSIGN-02).",
  "History (POL-HISTORY): `assigned` when an assignee is set or replaced, `unassigned` when cleared, `due_changed` when due_on changes, beside `changed` for title or description."],
 ["depends_on:DM-ASSIGN"])
node("behavior","ASSIGN-02","Only the owner or an edit
... [8005 more characters]
````
<details><summary>result, 1212 chars</summary>

````
linked
linked
linked
formatted nodes/policies/POL-HISTORY.json
formatted nodes/behaviors/HIST-02.json
formatted nodes/policies/POL-CONTENT.json
formatted nodes/policies/POL-ARCHIVED.json
4 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 69 node(s))
Changed: DEC-ACCESS, DEC-MAIL, POL-HISTORY, HIST-02, POL-ARCHIVED, ASSIGN, DM-ASSIGN, ASSIGN-01, ASSIGN-02, ASSIGN-03, ASSIGN-04, ASSIGN-05, ZONE-01, ASSIGN-06, POL-DAYS
Changed, but not in what they say: DOM-ACCESS, APP, POL-CONTENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 34 nodes
DEC-MAIL	Notification mails about items are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENTS, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04
POL-HISTORY	Whatever is done to an item is in its history	binds 46 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 46 nodes
POL-DAYS	A day is the day where the person who sees it is	binds 46 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**21. Bash** 
````
python - <<'EOF'
import json
p="specgraph/nodes/policies/POL-ARCHIVED.json"; d=json.load(open(p))
d["verification"].append("cd backend && pytest tests/api/routes/test_tasks.py::test_account_deletion_unassigns tests/api/routes/test_tasks.py::test_archived_item_is_not_assigned")
json.dump(d,open(p,"w"),indent=2)
EOF
ursus fmt >/dev/null; ursus check --strict
cat > /tmp/mut.py <<'EOF'
import subprocess
M=[
("app/api/routes/items.py",'access != ItemAccess.owner and changes.keys()','False and changes.keys()'),
("app/api/routes/items.py",'if item_in.assignee_id not in (None, current_user.id):','if False:'),
("app/api/routes/items.py",'assignee.id != current_user.id and assignee.email_notifications','assignee.email_notifications'),
("app/api/routes/items.py",'assignee.id != current_user.id and assignee.email_notifications','assignee.id != current_user.id'),
("app/api/routes/items.py",'    ensure_not_archived(item)\n\n    mail','\n    mail'),
("app/crud.py",'if not user or not user.is_active:','if not user:'),
("app/crud.py",'share.permission != SharePermission.edit','False'),
("app/crud.py",'if user.id != item.owner_id:','if user.id != item.owner_id and not user.is_superuser:'),
("app/crud.py",'User, user_id, with_for_update={"read": True, "key_share": True}','User, user_id'),
("app/crud.py",'action == ItemAction.permission_changed and permission','False and permission'),
("app/crud.py",'    _unassign(session=session, user_id=user_id, actor_id=actor_id, item_id=item_id)\n    session.commit()','    session.commit()'),
("app/crud.py",'    _unassign(session=session, user_id=user.id, actor_id=actor_id)\n',''),
("app/crud.py",'        statement = statement.where(col(Item.id) == item_id)','        pass'),
("app/crud.py",'col(Item.assignee_id) == user_id, col(Item.owner_id) != user_id','col(Item.owner_id) != user_id'),
("app/api/routes/tasks.py",'col(Item.assignee_id) == current_user.id,\n',''),
("app/api/routes/tasks.py",'col(Item.archived_at).is_(None),\n',''),
("app/api/routes/tasks.py",'.asc().nulls_last()','.asc().nulls_first()'),
("app/api/routes/tasks.py",'item.due_on < today','item.due_on <= today'),
("app/api/routes/tasks.py",'ZoneInfo(current_user.time_zone)','ZoneInfo("UTC")'),
("app/api/routes/tasks.py",'limit: LimitQuery = 100','limit: LimitQuery = 50'),
("app/api/routes/tasks.py",'.offset(skip)',''),
("app/models.py",'if value not in time_zone_names():','if not value:'),
("app/utils.py",'"item_title": html.escape(item_title),\n            "due_on"','"item_title": item_title,\n            "due_on"'),
]
for f,a,b in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,"w").write(s.replace(a,b,1))
    try:
        r=subprocess.run("timeout 300 pytest -x -q -p no:warnings tests/api/routes/test_tasks.py",shell=True,capture_output=True,text=True)
    finally:
        open(f,"w").write(s)
    print("CAUGHT" if r.returncode else "SURVIVED", f, repr(a[:60]), "->", repr(b[:40]), flush=True)
EOF
cd backend && timeout 590 python /tmp/mut.py; git status --
... [5 more characters]
````
<details><summary>result, 3427 chars</summary>

````
ok: 0 error(s), 0 warning(s)
CAUGHT app/api/routes/items.py 'access != ItemAccess.owner and changes.keys()' -> 'False and changes.keys()'
CAUGHT app/api/routes/items.py 'if item_in.assignee_id not in (None, current_user.id):' -> 'if False:'
CAUGHT app/api/routes/items.py 'assignee.id != current_user.id and assignee.email_notificati' -> 'assignee.email_notifications'
CAUGHT app/api/routes/items.py 'assignee.id != current_user.id and assignee.email_notificati' -> 'assignee.id != current_user.id'
CAUGHT app/api/routes/items.py '    ensure_not_archived(item)\n\n    mail' -> '\n    mail'
CAUGHT app/crud.py 'if not user or not user.is_active:' -> 'if not user:'
CAUGHT app/crud.py 'share.permission != SharePermission.edit' -> 'False'
CAUGHT app/crud.py 'if user.id != item.owner_id:' -> 'if user.id != item.owner_id and not user'
CAUGHT app/crud.py 'User, user_id, with_for_update={"read": True, "key_share": T' -> 'User, user_id'
CAUGHT app/crud.py 'action == ItemAction.permission_changed and permission' -> 'False and permission'
CAUGHT app/crud.py '    _unassign(session=session, user_id=user_id, actor_id=act' -> '    session.commit()'
CAUGHT app/crud.py '    _unassign(session=session, user_id=user.id, actor_id=act' -> ''
SURVIVED app/crud.py '        statement = statement.where(col(Item.id) == item_id)' -> '        pass'
CAUGHT app/crud.py 'col(Item.assignee_id) == user_id, col(Item.owner_id) != user' -> 'col(Item.owner_id) != user_id'
CAUGHT app/api/routes/tasks.py 'col(Item.assignee_id) == current_user.id,\n' -> ''
CAUGHT app/api/routes/tasks.py 'col(Item.archived_at).is_(None),\n' -> ''
CAUGHT app/api/routes/tasks.py '.asc().nulls_last()' -> '.asc().nulls_first()'
CAUGHT app/api/routes/tasks.py 'item.due_on < today' -> 'item.due_on <= today'
CAUGHT app/api/routes/tasks.py 'ZoneInfo(current_user.time_zone)' -> 'ZoneInfo("UTC")'
CAUGHT app/api/routes/tasks.py 'limit: LimitQuery = 100' -> 'limit: LimitQuery = 50'
CAUGHT app/api/routes/tasks.py '.offset(skip)' -> ''
CAUGHT app/models.py 'if value not in time_zone_names():' -> 'if not value:'
CAUGHT app/utils.py '"item_title": html.escape(item_title),\n            "due_on"' -> '"item_title": item_title,\n            "d'
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 
... [927 more characters]
````
</details>

One mutation survived: if the per-item filter is dropped, removing one share would unassign that person from all their items. I'm adding a test for it.


**22. Bash** 
````
python - <<'EOF'
p="tests/api/routes/test_tasks.py"; s=open(p).read()
a='''    url = f"{ITEMS}/{item_id}/shares"
    # Somebody else's share'''
assert a in s
s=s.replace(a,'''    # Their assignment on another item stays
    elsewhere = make_item(client, owner)
    share(client, owner, elsewhere, editor, "edit")
    put(client, owner, elsewhere, assignee_id=editor.id)
    url = f"{ITEMS}/{item_id}/shares"
    # Somebody else's share''')
a='''    assert tasks(client, editor)["count"] == 0
    assert actions(db, item_id)[-1]'''
assert a in s
s=s.replace(a,'''    assert [t["id"] for t in tasks(client, editor)["data"]] == [elsewhere]
    assert actions(db, item_id)[-1]''')
open(p,"w").write(s)
p="../specgraph/nodes/behaviors/ASSIGN-03.json"; s=open(p).read()
assert "somebody else's share does not" in s
open(p,"w").write(s.replace("somebody else's share does not","somebody else's share does not; the person's other assignments stay"))
EOF
python - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M=['); b=s.index('for f,a,b in M')
open('/tmp/mut2.py','w').write(s[:a]+'''M=[("app/crud.py",'        statement = statement.where(col(Item.id) == item_id)','        pass')]
'''+s[b:])
EOF
python /tmp/mut2.py
ursus fmt; ursus check --strict; ursus fmt --check && echo fmtok
cat > /tmp/v.py <<'EOF'
# run every command verification in the graph once
import json,glob,subprocess
seen=set()
for p in glob.glob("specgraph/nodes/*/*.json"):
    d=json.load(open(p))
    for v in d.get("verification",[]):
        if isinstance(v,dict) and v.get("kind")=="observation": continue
        c=v if isinstance(v,str) else v["command"]
        if isinstance(v,dict) and v.get("cwd"): c=f"cd {v['cwd']} && {c}"
        if c in seen: continue
        seen.add(c)
        if c.endswith("ruff format app --check"): continue
        r=subprocess.run(["bash","-c",c],capture_output=True,text=True)
        if r.returncode: print("FAIL",d["id"],c[:200],"|",(r.stdout+r.stderr).strip().splitlines()[-1][:200],flush=True)
print("ran",len(seen))
EOF
cd .. && timeout 560 python /tmp/v.py
````
<details><summary>result, 669 chars</summary>

````
CAUGHT app/crud.py '        statement = statement.where(col(Item.id) == item_id)' -> '        pass'
0 file(s) changed
ok: 0 error(s), 0 warning(s)
fmtok
FAIL ARCH-01 cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore cd backend && pytest tests/api/routes/test_item_archive.py::test_only_owner_and_superuser_archive_and_restore cd ba | ERROR: file or directory not found: cd
FAIL ARCH-03 cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_item_can_still_be_opened cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_item_cannot_be_changed cd b | ERROR: file or directory not found: cd
ran 56
````
</details>

**23. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Verification commands in ARCH-01, ARCH-03, POL-CONTENT and POL-ARCHIVED are several `cd backend && pytest ...` glued into one string, so pytest fails with "file or directory not found: cd". `ursus check --strict` does not notice. Wanted: runnable commands. Fixed the two nodes I edited (POL-CONTENT, POL-ARCHIVED); ARCH-01 and ARCH-03 are left as they were (their tests pass in the full run).
- (minor) The full `pytest` run takes a bit over 2 minutes, above my tool's default timeout; it went to the background and I first took it for a hang. Re-ran with longer limits.
- (minor) `alembic revision --autogenerate` rendered an unnamed foreign key whose downgrade would fail; named it `item_assignee_id_fkey` by hand.
- (guess) POL-ARCHIVED named only shares and owned items as what account deletion changes on archived items; the request also needs the assignment cleared. Added "and assignments".
EOF
cd backend && alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1
timeout 560 pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; cd ..; ursus check --strict; git diff --check; which typos; git diff --stat
````
<details><summary>result, 1465 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
No new upgrade operations detected.
........................................................................ [ 33%]
........................................................................ [ 67%]
......................................................................   [100%]
214 passed in 123.66s (0:02:03)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
46 files already formatted
ok: 0 error(s), 0 warning(s)
 backend/app/api/main.py                       |   2 +
 backend/app/api/routes/items.py               | 126 ++++++++++++++++++++++----
 backend/app/crud.py                           |  84 ++++++++++++++++-
 backend/app/models.py                         |  62 ++++++++++++-
 backend/app/utils.py                          |  21 ++++-
 backend/tests/api/routes/test_item_archive.py |  12 ++-
 specgraph/graph.json                          |  50 ++++++++++
 specgraph/nodes/behaviors/HIST-02.json        |   2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json     |   5 +-
 specgraph/nodes/decisions/DEC-MAIL.json       |   5 +-
 specgraph/nodes/domain/DOM-ACCESS.json        |   3 +-
 specgraph/nodes/features/APP.json             |   3 +-
 specgraph/nodes/policies/POL-ARCHIVED.json    |   5 +-
 specgraph/nodes/policies/POL-CONTENT.json     |   2 +-
 specgraph/nodes/policies/POL-HISTORY.json     |   2 +-
 15 files changed, 347 insertions(+), 37 deletions(-)
````
</details>

**24. Bash** 
````
sed -i 's/crud.get_assignable_user decides and locks the account (FOR KEY SHARE) until the commit; the item is read with crud.get_item_for_change./On PUT, crud.get_assignable_user decides and locks the account (FOR KEY SHARE) until the commit; the item is read with crud.get_item_for_change. A new item has no shares, so on POST only the creator qualifies./' specgraph/nodes/behaviors/ASSIGN-02.json && ursus fmt && ursus check --strict && git add -A && git commit -q -F - <<'EOF'
Add assignee and due date to items, task list and time zones

Items get assignee_id, due_on and assignee_name; GET /api/v1/tasks/ lists
what is assigned to the caller with `overdue` by the caller's own day;
users set time_zone on /users/me. Assignees are told by mail and are
unassigned when they lose edit access or their account goes.

Open decisions:
- Only the owner and superusers set assignee_id and due_on, edit gets 403 (POL-CONTENT); alternative: editors too (ASSIGN-01)
- An editor's PUT that resends the stored values is accepted; alternative: 403 (ASSIGN-01)
- Lowering the assignee's share to view unassigns (ASSIGN-03)
- A deactivated account cannot be newly assigned but stays assigned (ASSIGN-02)
- History gets assigned, unassigned and due_changed events (ASSIGN-01, POL-HISTORY)
- POL-ARCHIVED old: "deleting an account ends that account's shares"; new: "... shares and assignments"; reason: the request unassigns when the account goes
- Archived items are not tasks (POL-ARCHIVED, ASSIGN-05)
- The mail names nobody, and a new due date alone sends none (ASSIGN-04)
- time_zone is part of UserPublic like email_notifications (ZONE-01)
EOF
ursus sync --code backend packages; git status --short; git log --oneline | head -1
````
<details><summary>result, 161 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
02f077d Add assignee and due date to items, task list and time zones
````
</details>

Items now have an assignee and a due date, `GET /api/v1/tasks/` lists what's assigned to you with `overdue`, and users can set `time_zone` on `/users/me`. Code, tests, migration, mail template and spec graph are in one commit (`02f077d`).

**What you get**
- `assignee_id` and `due_on` can be set and cleared with `POST /items/` and `PUT /items/{id}`. Answers also carry `assignee_name`.
- Only the owner or someone with `edit` can be assigned; anyone else gets 400.
- The assignee is unassigned when their share is removed or their account is deleted.
- The new assignee gets a mail with the title and due date.
- "Overdue" is judged by the day in the caller's time zone. I added this to the graph as a product-wide rule (`POL-DAYS`).

**Decisions I made for you**
- **Who may assign:** only the owner and superusers can change the assignee or due date. Editors get 403, because the existing rules give `edit` only the title and description. An editor who sends back the current values is not refused.
- **Downgrade to view:** lowering the assignee's share to view also unassigns them.
- **Deactivated accounts:** they can't be newly assigned, but existing assignments stay.
- **Archive:** archived items don't appear in `/tasks/`. Deleting an account still clears its assignments on archived items, so I widened the archive rule to say so.
- **History:** it now records `assigned`, `unassigned` and `due_changed`. The frontend may need to handle these.
- **Mail:** it doesn't say who assigned the item, and changing only the due date sends nothing.
- **Visibility:** `time_zone` appears in user answers, the same way `email_notifications` does.

**Checks**
- `pytest`: 214 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences, and the new migration downgrades and upgrades.
- `ursus check --strict` and `ursus sync`: ok.
- **Tests against broken code:** I broke 23 rules in the code on purpose. The tests missed one (removing one share could have unassigned the person from all their items), so I added a test that catches it.
- **Graph verification commands:** of 56, two fail, for `ARCH-01` and `ARCH-03`. Each command is several commands glued together, a fault that was there before. Their tests pass in the full run. I fixed the same fault only in the two rules I edited.

I didn't run the pre-commit hooks as a whole, including the `typos` check. I left `frontend/` alone, so its generated API client doesn't include the new fields yet. The work log is in `/work/handoff/worklog.md`.
