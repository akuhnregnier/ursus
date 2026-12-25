# 3 / s4


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls && ls specgraph specgraph/* .claude/skills /opt/ursus/docs /work/handoff && cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16567 chars</summary>

````
2e0b89d Add comments on items and a switch for email notifications
2f9ad0c Add archiving of items
d033e61 Add item history and stop showing other people's email addresses
877fd00 Initial commit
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
specgraph/graph.json

.claude/skills:
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
data-models
decisions
domain
features
policies
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does
... [14067 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline
````
<details><summary>result, 11442 chars</summary>

````
# Nodes

APP [feature]: Item management
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: List the archive
    DM-ARCHIVED-AT [data_model]: Item.archived_at
  COMMENTS [feature]: Comments
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Delete a comment
    CMT-04 [behavior]: A comment mails the others
    DM-COMMENT [data_model]: Comment table
  HIST [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: What is recorded
    HIST-03 [behavior]: Deleting an account records the ended shares
    HIST-04 [behavior]: Migration and lifetime of the history
  NAMES [feature]: How people are named
    NAME-01 [behavior]: Account records of other people carry no address
    NAME-02 [behavior]: The password mail preview names the person
  SET-01 [behavior]: Setting: email notifications
  SHARE [feature]: Share items with other users
    SHARE-DATA [feature]: Share storage
      DATA-01 [behavior]: Migration adds the share table and is reversible
      DATA-02 [behavior]: Shares disappear with the item or either account
      DM-SHARE [data_model]: ItemShare table
    SHARE-ITEMS [feature]: Item endpoints for shared users
      ITEM-01 [behavior]: Shared users can read the item
      ITEM-02 [behavior]: Edit permission allows changing the item
      ITEM-03 [behavior]: Shared users cannot delete the item
      ITEM-04 [behavior]: Every returned item says what the caller may do
      ITEM-05 [behavior]: Listing without scope is unchanged
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [behavior]: Owner shares an item by email
      MANAGE-02 [behavior]: Sharing again changes the permission
      MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused
      MANAGE-04 [behavior]: List an item's shares
      MANAGE-05 [behavior]: Owner ends a share
      MANAGE-06 [behavior]: Recipients can remove themselves
      MANAGE-07 [behavior]: Others cannot manage shares

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend
... [8942 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend && git ls-files app tests scripts | grep -v email-templates/build; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/main.py app/utils.py
````
<details><summary>result, 2245 chars</summary>

````
<persisted-output>
Output too large (41KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/21aa7b05-df00-4640-9689-e5f1aed18200/tool-results/b126udou8.txt

Preview (start and end):
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/0df14abc55a2_add_archived_at_to_item.py
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/8a3dcfe021fd_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/b3e1f7a9c2d4_add_comments_and_email_notifications.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
[… 39.1KB omitted …]
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_new_comment_email(
    *, email_to: str, item_title: str, author: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {author} commented on "{item_title}"'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="new_comment.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "author": html.escape(author),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_password_reset_token(email: str) -> str:
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> str | None:
    try:
        decoded_token = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        return str(decoded_token["sub"])
    except InvalidTokenError:
        return None
</persisted-output>
````
</details>

**4. Bash** 
````
cat app/models.py
````
<details><summary>result, 7933 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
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
    email_notifications: bool | None = None

    # Leaving it out changes nothing, but there is no "no value"
    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    # Whether we may send mails other than those about the account itself
    email_notifications: bool = True
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only set on the caller's own account: nobody sees another person's address
    email: EmailStr | None
... [5433 more characters]
````
</details>

**5. Bash** 
````
cat app/crud.py app/api/routes/items.py
````
<details><summary>result, 18690 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, func, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Comment,
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
    UserUpdate,
    get_datetime_utc,
)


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


def display_name(user: User | None) -> str:
    """
    How a person is named to others: never by their email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    """
    The account as `viewer` may see it: the address only on their own.
    """
    is_own = viewer is not None and viewer.id == user.id
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if is_own else None,
            "email_notifications": user.email_notifications if is_own else None,
            "name": display_name(user),
        },
    )


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


def wants_mail(*, recipient: User, actor: User) -> bool:
    """
    Whether `recipient` may be mailed about something `actor` did.

    Every mail other than those about the account itself depends on this.
    """
    return recip
... [16190 more characters]
````
</details>

**6. Bash** 
````
cat app/api/routes/users.py app/api/main.py app/api/routes/item_shares.py app/api/routes/comments.py
````
<details><summary>result, 20034 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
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

    users_public = [crud.to_user_public(user, viewer=current_user) for user in users]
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
            html_content=email_data.html_content,
        )
    return crud.to_user_public(user, viewer=current_user)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.ge
... [17534 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context DOM-ACCESS DEC-ACCESS ITEM-02 ITEM-04 HIST-01 HIST-02 HIST-03 ARCH-01 DM-EVENT DM-SHARE DATA-02 MANAGE-02 MANAGE-05 MANAGE-06 CMT-04 SET-01 --rule-titles
````
<details><summary>result, 15531 chars</summary>

````
# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete, archive, restore and manage shares. edit may read and change the content, that is title and description. view may only read the item; comments are open to all three. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. For comments, being a superuser does not make anybody `owner`: only owning the item or a share on it counts. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.


# DEC-ACCESS [decision]: One function decides item access

Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py; what people write to each other asks it not to count being a superuser. Read, update, delete, archive, restore, history, comment and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.


# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
Constraints:
- The owner_id of the item does not change.

Rules: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, POL-HISTORY, POL-API, POL-NAMES, POL-CONTENT, POL-ARCHIVED, POL-PRIVATE, POL-MAIL
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
Constraints:
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ..
... [13031 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend && sed -n 1,200p app/utils.py; ls app/email-templates/src app/email-templates/build tests tests/api/routes tests/utils; cat app/email-templates/src/item_shared.mjml 2>/dev/null || cat app/email-templates/src/new_comment*; cat app/email-templates/build/new_comment.html
````
<details><summary>result (error), 6186 chars</summary>

````
Exit code 1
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
    # `email` is what the mail calls the person, and is not autoescaped
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
    
... [3686 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/conftest.py tests/utils/*.py; cat app/alembic/versions/b3e1*.py; alembic heads; cat tests/api/routes/test_comments.py | head -150; grep -rn "def test.*migration\|alembic\|downgrade" tests | head -20; cat pyproject.toml
````

**10. Bash** 
````
ursus context ARCH-02 ITEM-05 --checks | head -60; python -c "import zoneinfo;print(len(zoneinfo.available_timezones()))"; grep -n "tzdata\|zoneinfo" uv.lock backend/pyproject.toml | head; cat backend/Dockerfile
````
<details><summary>result, 15047 chars</summary>

````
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
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"

Person = tuple[User, dict[str, str]]


def make_person(
    client: TestClient,
    db: Session,
    *,
    superuser: bool = False,
    full_name: str | None = None,
) -> Person:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            is_superuser=superuser,
            full_name=full_name,
        ),
    )
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    return user, headers


def make_item(client: TestClient, owner: Person, title: str = "Title") -> str:
    response = client.post(f"{ITEMS}/", headers=owner[1], json={"title": title})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    owner: Person,
    item_id: str,
    person: Person,
    permission: str = "view",
) -> None:
    response = client.
... [12547 more characters]
````
</details>
<details><summary>result, 4237 chars</summary>

````
# Checks of the nodes

cd backend && pytest tests/api/routes/test_item_archive.py -k list  # ARCH-02
  - for each scope, normal user and superuser: archived items only with archived=true, the others only without
  - count matches the chosen list regardless of skip and limit
  - newest created first
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all  # ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of items that are not archived. Both also assert access on every entry

# Checks of the rules and contracts that bind them

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
cd backend && pytest tests/api/routes/test_item_history.py  # POL-HISTORY
cd backend && pytest tests/api/test_new_api_rules.py  # POL-API
cd backend && pytest tests/api/routes/test_names.py  # POL-NAMES
cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users  # POL-CONTENT
cd backend && pytest tests/api/routes/test_item_archive.py  # POL-ARCHIVED
cd backend && pytest tests/api/routes/test_comments.py -k superuser  # POL-PRIVATE
cd backend && pytest tests/api/routes/test_mail_settings.py -k comment_mail_recipients  # POL-PRIVATE
cd backend && pytest tests/api/routes/test_mail_settings.py  # POL-MAIL
498
uv.lock:1223:    { name = "tzdata", marker = "sys_platform == 'win32'" },
uv.lock:1775:name = "tzdata"
uv.lock:1778:sdist = { url = "https://files.pythonhosted.org/packages/ba/19/1b9b0e29f30c6d35cb345486df41110984ea67ae69dddbc0e8a100999493/tzdata-2026.2.tar.gz", hash = "sha256:9173fde7d80d9018e02a662e168e5a2d04f87c41ea174b139fbef642eda62d10", size = 198254, upload-time = "2026-04-24T15:22:08.651Z" }
uv.lock:1780:    { url = "https://files.pythonhosted.org/packages/ce/e4/dccd7f47c4b64213ac01ef921a1337ee6e30e8c6466046018326977efd95/tzdata-2026.2-py2.py3-none-any.whl", hash = "sha256:bbe9af844f658da81a5f95019480da3a89415801f6cc966806612cc7169bffe7", size = 349321, upload-time = "2026-04-24T15:22:05.876Z" },
FROM oven/bun:1 AS frontend-build
... [1737 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/api/test_new_api_rules.py; ls app/email-templates* -R; cat app/email-templates/new_comment.html 2>/dev/null; grep -n "def test_.*edit_users" -A40 tests/api/routes/test_item_archive.py; cat tests/api/routes/test_mail_settings.py; grep -n "alembic\|downgrade" -r tests | head; ls /usr/share/zoneinfo | head -50; pip list 2>/dev/null | grep -i tzdata; ursus show POL-API --checks
````
<details><summary>result, 20095 chars</summary>

````
"""
Rules for every part of the API added after the addresses listed here.
Do not add new addresses to these lists: new ones have to keep the rules.
"""

from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

OLD_LISTS = {
    f"{API}/items/",
    f"{API}/users/",
    f"{API}/items/{{id}}/shares",
}

OLD_POSTS = {
    f"{API}/items/",
    f"{API}/items/{{id}}/shares",
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/utils/test-email/",
    f"{API}/private/users/",
}

# New POSTs that create nothing and therefore answer 200
POSTS_CREATING_NOTHING = {
    # Change the state of an item that exists
    f"{API}/items/{{id}}/archive",
    f"{API}/items/{{id}}/restore",
}


def operations(method: str) -> dict[str, Any]:
    paths = app.openapi()["paths"]
    return {path: ops[method] for path, ops in paths.items() if method in ops}


def test_new_lists_give_at_most_100() -> None:
    checked = []
    for path, operation in operations("get").items():
        for parameter in operation.get("parameters", []):
            if parameter["name"] == "limit" and path not in OLD_LISTS:
                assert parameter["schema"].get("maximum") == 100, path
                checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked
    assert f"{API}/items/{{id}}/comments" in checked


def test_new_posts_answer_201() -> None:
    # A POST that creates nothing needs its own, explained, exception here
    for path, operation in operations("post").items():
        if path not in OLD_POSTS | POSTS_CREATING_NOTHING:
            assert "201" in operation["responses"], path
app/email-templates:
item_shared.html
new_account.html
new_comment.html
reset_password.html
test_email.html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - New comment</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;o
... [17595 more characters]
````
</details>

Exploration is done. Next I'm writing the new behaviour into the spec graph, after a quick look at how email templates are built and how migrations are checked.


**12. Bash** 
````
cd /work/full-stack-fastapi-template && ls packages packages/* hooks .git/hooks | head -50; cat package.json .pre-commit-config.yaml 2>/dev/null; git log -1 --stat | cat; git log -1 --format=%B; ursus context DATA-01 HIST-04 CMT-02 --checks | head -20; ursus show DATA-01 HIST-04 SET-01 CMT-04 --checks
````
<details><summary>result, 12595 chars</summary>

````
.git/hooks:
applypatch-msg.sample
commit-msg.sample
fsmonitor-watchman.sample
post-update.sample
pre-applypatch.sample
pre-commit.sample
pre-merge-commit.sample
pre-push.sample
pre-rebase.sample
pre-receive.sample
prepare-commit-msg.sample
push-to-checkout.sample
sendemail-validate.sample
update.sample

hooks:
post_gen_project.py

packages:
react-email

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui
{
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspaces": [
    "frontend",
    "packages/*"
  ],
  "scripts": {
    "dev": "bun run --filter frontend dev",
    "lint": "bun run --filter frontend lint",
    "test": "bun run --filter frontend test",
    "test:ui": "bun run --filter frontend test:ui",
    "email:dev": "bun run --filter emails dev",
    "email:export": "bun run --filter emails export"
  }
}
# See https://pre-commit.com for more information
# See https://pre-commit.com/hooks.html for more hooks
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: 3e8a8703264a2f4a69428a0aa4dcb512790b2c8c # v6.0.0
    hooks:
      - id: check-added-large-files
      - id: check-toml
      - id: check-yaml
        args:
          - --unsafe
      - id: end-of-file-fixer
        exclude: |
            (?x)^(
                frontend/src/client/.*|
                backend/app/email-templates/.*
            )$
      - id: trailing-whitespace
        exclude: ^frontend/src/client/.*
  - repo: https://github.com/crate-ci/typos
    rev: 276087d9a4f06398b3e04825487805e2d7375888 # frozen: v1.52.2
    hooks:
      - id: typos
        args: [--force-exclude]
  - repo: local
    hooks:
      - id: local-biome-check
        name: biome check
        entry: npm run lint
        pass_filenames: false
        language: system
        types: [text]
        files: ^frontend/

      - id: local-ruff-check
        name: ruff check
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
        require_serial: true
        language: unsupported
        types: [python]

      - id: local-ruff-format
        name: ruff format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
        require_serial: true
        language: unsupported
        types_or: [python, markdown]

      - id: local-mypy
        name: mypy check
        entry: uv run mypy backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: local-ty
        name: ty
... [10095 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email && cat package.json emails/new_comment.tsx ui/Layout.tsx; ls emails ui; ls node_modules ../../node_modules/.bin | grep -i email
````
<details><summary>result, 5015 chars</summary>

````
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type NewCommentProps = {
  project_name: string
  item_title: string
  author: string
  link: string
}

export default function NewComment({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  author = "{{ author }}",
  link = "{{ link }}",
}: NewCommentProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`A new comment on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>There is a new comment</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Somebody commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={author} />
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
import {
  Body,
  Column,
  Container,
  Head,
  Hr,
  Html,
  Preview,
  Row,
  Section,
  Text,
} from "@react-email/components"

type LayoutProps = React.PropsWithChildren & {
  title: string
  project_name: string
  preview?: string
  // Every mail that people can swi
... [2515 more characters]
````
</details>

Now the spec graph, before any code.


**14. Bash** 
````
cd /work/full-stack-fastapi-template && set -e
ursus new feature TASKS --parent APP --title "Tasks: who does what by when" --text "Items turn into tasks: somebody is responsible for them, by a certain day."
ursus new policy POL-DAYS --parent APP --severity hard --title "A day is the day where the person is" --text "Whenever we speak of a day (today, overdue, due), we mean the day in the time zone of the person who gets to see it, never the day of the server or in UTC. This holds for whatever is added from now on. A calendar date that somebody set, such as due_on, is the same date for everybody and is not converted." --link constrains:APP \
  --verification "cd backend && pytest tests/api/routes/test_tasks.py -k overdue" --assert "one instant at which it is a different day in Honolulu and Auckland gives each person their own overdue"
ursus new behavior SET-02 --parent TASKS --title "Setting: time zone" --text "Every account has time_zone, an IANA name such as Pacific/Auckland, UTC at first, also for accounts that existed before. GET /users/me returns it and people change it with PATCH /users/me." \
  --constraint "An unknown name, an explicit null, and the server's own 'localtime' and 'Factory' are refused with 422; leaving it out changes nothing. Names are case sensitive." \
  --constraint "Only one's own account shows it: it is null wherever the API returns somebody else. Nobody else can set it, and signup and account creation do not accept it." \
  --constraint "The migration adds the column with UTC for existing rows and is reversible." \
  --verification "cd backend && pytest tests/api/routes/test_tasks.py -k time_zone" --assert "UTC for a new account; a known name is stored; omitted leaves it" --assert "unknown, wrongly cased, null, localtime, Factory are 422 and change nothing" --assert "null in another person's account record; signup and superuser updates do not set it"
ursus new data_model DM-ASSIGN --parent TASKS --title "Item.assignee_id and Item.due_on" --text "Item.assignee_id (FK user.id, nullable, ondelete SET NULL, indexed) and Item.due_on (date, nullable). Both are null at first. Every returned item includes assignee_id, due_on and assignee_name, the name of the assignee by the one naming function, null when nobody is assigned." \
  --constraint "The migration only adds the columns (existing items have neither) and is reversible." \
  --verification "cd backend && alembic downgrade b3e1f7a9c2d4 && alembic upgrade head && alembic check && pytest tests/api/routes/test_tasks.py -k fields" --assert "downgrade and upgrade succeed and match the models" --assert "new items have all three fields null; assigned items name the assignee, never by address"
ursus new behavior TASK-01 --parent TASKS --title "Set the assignee and due date of an item" --text "POST /items/ and PUT /items/{id} accept assignee_id and due_on. Leaving one out changes nothing, null clears it. An item can be assigned to its owner or to somebody who has it shared with ed
... [5386 more characters]
````
<details><summary>result, 3861 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/behaviors/SET-02.json
created nodes/data-models/DM-ASSIGN.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
edited
edited
linked
edited
# POL-CONTENT [policy]: Editors work on the content, everything else is the owner's

cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users
  - an edit user's PUT changes title and description only, never archived_at or owner_id
  - an edit user gets 403 from every existing writing route below /items/{id} except PUT, the removal of their own share and the comment routes
cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users && pytest tests/api/routes/test_tasks.py -k editor
  - edit users cannot set assignee or due date
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, HIST-02, TASKS, POL-DAYS, SET-02, DM-ASSIGN, TASK-01, TASK-02, TASK-03, TASK-04
Changed, but not in what they say: APP, POL-CONTENT

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via HIST-02
HIST-01	Read an item's history	via HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-DAYS	A day is the day where the person is	binds 43 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL, constrains TASK-03)
HIST-02 [behavior]: What is recorded (in HIST, depends_on DM-EVENT)
TASKS [feature]: Tasks: who does what by when (in APP)
POL-DAYS [policy]: A day is the day where the person is (in APP, constrains APP)
SET-02 [behavior]: Setting: time zone (in TASKS)
DM-ASSIGN [data_model]: Item.assignee_id and Item.due_on (in TASKS)
TASK-01 [behavior]: Set the assignee and due date of an item (in TASKS, depends_on DM-ASSIGN, depends_on ITEM-02)
TASK-02 [behavior]: Losing access ends the assignment (in TASKS, depends_on DM-ASSIGN, depends_on TASK-01)
TASK-03 [behavior]: Being assigned mails
... [1361 more characters]
````
</details>

**15. Bash** 
````
ursus link DEC-ACCESS constrains TASK-01 && ursus link DEC-ACCESS constrains TASK-04 && ursus edit POL-CONTENT --drop-verification "cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users && pytest tests/api/routes/test_tasks.py -k editor" && ursus edit POL-CONTENT --verification "cd backend && pytest tests/api/routes/test_tasks.py -k editor" --assert "edit users cannot set assignee or due date" && ursus show POL-CONTENT --checks
python - <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) >= 1, (p, old)
    s = s.replace(old, new, count)
    open(p, 'w').write(s)
m='backend/app/models.py'
sub(m,'from datetime import UTC, datetime\n','from datetime import UTC, date, datetime\n')
sub(m,'from enum import StrEnum\n','from enum import StrEnum\nfrom functools import cache\nfrom zoneinfo import available_timezones\n')
sub(m,'''    return datetime.now(UTC)
''','''    return datetime.now(UTC)


@cache
def time_zone_names() -> frozenset[str]:
    # The last two are not places: the server's own zone and "not set"
    return frozenset(available_timezones() - {"localtime", "Factory"})
''')
sub(m,'''    email_notifications: bool | None = None

    # Leaving''','''    email_notifications: bool | None = None
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def refuse_unknown_time_zone(cls, value: str | None) -> str:
        if value is None or value not in time_zone_names():
            raise ValueError("must be the name of a time zone")
        return value

    # Leaving''')
sub(m,'''    email_notifications: bool = True
    created_at''','''    email_notifications: bool = True
    # Where the person is: decides which day it is for them
    time_zone: str = Field(default="UTC", max_length=64)
    created_at''')
sub(m,'''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''','''    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        # Items also refer to their assignee
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m,'''    email_notifications: bool | None = None
    name: str''','''    email_notifications: bool | None = None
    # Only set on the caller's own account, too
    time_zone: str | None = None
    name: str''')
sub(m,'''class ItemCreate(ItemBase):
    pass''','''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None''')
sub(m,'''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''','''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(m,'''    owner: User | None = Relationship(back_populates="items")''','''    # Always the owner or somebody with
... [14555 more characters]
````
<details><summary>result, 1494 chars</summary>

````
linked
linked
edited
edited
# POL-CONTENT [policy]: Editors work on the content, everything else is the owner's

cd backend && pytest tests/api/routes/test_item_archive.py -k edit_users
  - an edit user's PUT changes title and description only, never archived_at or owner_id
  - an edit user gets 403 from every existing writing route below /items/{id} except PUT, the removal of their own share and the comment routes
cd backend && pytest tests/api/routes/test_tasks.py -k editor
  - edit users cannot set assignee or due date
├── new_account.html
├── new_comment.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CONTENT.json
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/SET-02.json
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/data-models/DM-ASSIGN.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**16. Bash** 
````
python - <<'EOF'
i='backend/app/api/routes/items.py'
s=open(i).read()
a=s.index('@router.post("/", response_model=ItemPublic)'); b=s.index('@router.put("/{id}"')
s=s[:a]+'''@router.post("/", response_model=ItemPublic)
def create_item(
    *, session: SessionDep, current_user: CurrentUser, item_in: ItemCreate
) -> Any:
    """
    Create new item.
    """
    # A new item has no shares: only its owner, the caller, can be assigned.
    # That is also why nobody is mailed here.
    if item_in.assignee_id not in (None, current_user.id):
        raise HTTPException(status_code=400, detail=CANNOT_ASSIGN)
    item = crud.create_item(session=session, item_in=item_in, actor=current_user)
    return to_public(session, item, ItemAccess.owner)


'''+s[b:]
s=s.replace('''def ensure_assignable(session: SessionDep, assignee: User | None, item: Item) -> User:''','''def ensure_assignable(session: SessionDep, assignee: User | None, item: Item) -> User:''')
s=s.replace('''        raise HTTPException(status_code=400, detail="Cannot assign the item to this user")''','''        raise HTTPException(status_code=400, detail=CANNOT_ASSIGN)''')
s=s.replace('''router = APIRouter(prefix="/items", tags=["items"])
''','''router = APIRouter(prefix="/items", tags=["items"])

CANNOT_ASSIGN = "Cannot assign the item to this user"
''')
a=s.index('def schedule_assigned_email('); b=s.index('def ensure_not_archived') if s.index('def ensure_not_archived')>a else s.index('@router.get("/", ')
s=s[:a].rstrip()+"\n\n\n"+s[b:]
s=s.replace('''    item_public = to_public(session, item, access)
    schedule_assigned_email(background_tasks, email_to=email_to, item=item_public)
    return item_public''','''    item_public = to_public(session, item, access)
    if email_to and settings.emails_enabled:
        background_tasks.add_task(
            send_item_assigned_email,
            email_to=email_to,
            item_title=item_public.title,
            due_on=item_public.due_on,
        )
    return item_public''')
open(i,'w').write(s)
EOF
ursus edit TASK-03 --replace "by creating or updating it, that person is told" "that person is told" --replace "When an item gets a new assignee, that" "When somebody else gives an item a new assignee, that"
cat > backend/app/alembic/versions/e5a1c8d3f7b2_add_assignee_due_date_and_time_zone.py <<'EOF'
"""Add item.assignee_id, item.due_on and user.time_zone

Revision ID: e5a1c8d3f7b2
Revises: b3e1f7a9c2d4
Create Date: 2026-12-25 14:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'e5a1c8d3f7b2'
down_revision = 'b3e1f7a9c2d4'
branch_labels = None
depends_on = None


def upgrade():
    # UTC at first, also for the accounts that exist
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.add_column('ite
... [18313 more characters]
````
<details><summary>result, 5070 chars</summary>

````
edited
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b3e1f7a9c2d4 -> e5a1c8d3f7b2, Add item.assignee_id, item.due_on and user.time_zone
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
No new upgrade operations detected.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_U
... [2570 more characters]
````
</details>

**17. Bash** 
````
python - <<'EOF'
p='tests/api/routes/test_tasks.py'
s=open(p).read()
s=s.replace('''def test_refused_assignees(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:''','''def test_refused_assignees(client: TestClient, db: Session) -> None:''')
s=s.replace('''    assert entry == item | {"overdue": False} or entry == item | {"overdue": True}''','''    assert entry == item | {"overdue": False}''')
s=s.replace('''import uuid
from collections.abc import Generator
''','''import threading
import uuid
from collections.abc import Callable, Generator
''')
s=s.replace('''from app.core.config import settings
from app.models import Item, ItemEvent, User
''','''from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, User
''')
s+='''

@pytest.mark.parametrize("way", ["account", "share"])
def test_set_while_the_access_is_ending(
    client: TestClient, db: Session, way: str
) -> None:
    s = Setup(client, db)
    item_id = uuid.UUID(s.item_id)
    editor_id = s.editor[0].id
    ready, release = threading.Event(), threading.Event()

    def end_access() -> None:
        with Session(engine) as session:
            commit = session.commit

            def held_commit() -> None:
                session.flush()
                ready.set()
                release.wait(10)
                commit()

            user = session.get(User, editor_id)
            owner = session.get(User, s.owner[0].id)
            assert user and owner
            with patch.object(session, "commit", held_commit):
                if way == "account":
                    crud.delete_user(session=session, db_user=user, actor=user)
                else:
                    # As the route does, with the item locked
                    session.get(Item, item_id, with_for_update={"key_share": True})
                    crud.delete_item_share(
                        session=session,
                        item_id=item_id,
                        user_id=editor_id,
                        actor=owner,
                    )

    statuses: list[int] = []

    def assign_editor() -> None:
        response = put(client, s.owner, s.item_id, assignee_id=str(editor_id))
        statuses.append(response.status_code)

    ending = threading.Thread(target=end_access)
    ending.start()
    assert ready.wait(10)
    assigning = threading.Thread(target=assign_editor)
    assigning.start()
    assigning.join(1)
    release.set()
    ending.join(10)
    assigning.join(10)

    assert statuses == [400]
    assert stored(db, s.item_id)[0] is None


def test_set_just_before_the_account_is_deleted(
    client: TestClient, db: Session
) -> None:
    s = Setup(client, db)
    ready, release = threading.Event(), threading.Event()
    update_item: Callable[..., Item] = crud.update_item

    def held_update(**kwargs: Any) -> Item:
        ready.set()
        release.wait(10)
        return update_item(**kwargs)
... [1690 more characters]
````
<details><summary>result, 369 chars</summary>

````
error: that would drop the last check. To replace it, name the new one in the same call: --drop-verification TEXT --verification COMMAND
All checks passed!
47 files left unchanged
22 files already formatted
Success: no issues found in 22 source files
All checks passed!
......................                                                   [100%]
22 passed in 25.18s
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && ursus edit TASK-01 --assert "simultaneous with unsharing or account deletion, in either order: no assignee without access and no 500" && ursus show TASK-01 --checks
cat > backend/mutate.py <<'EOF'
import subprocess, pathlib
R='app/api/routes/items.py'; C='app/crud.py'; T='app/api/routes/tasks.py'; M='app/models.py'
muts=[
 ('view assignable',C,'return access in (ItemAccess.owner, ItemAccess.edit)','return access is not None'),
 ('superuser assignable',C,'session=session, user=user, item=item, superuser_counts=False\n    )\n    return access in','session=session, user=user, item=item\n    )\n    return access in'),
 ('inactive',C,'if not user.is_active:\n        return False','if False:\n        return False'),
 ('create any',R,'if item_in.assignee_id not in (None, current_user.id):','if False:'),
 ('editor may',R,'if access != ItemAccess.owner and any(','if False and any('),
 ('409 order',R,'    ensure_not_archived(item)\n    is_new_assignee','    is_new_assignee'),
 ('no user lock',C,'select(User).where(User.id == user_id).with_for_update(read=True, key_share=True)','select(User).where(User.id == user_id)'),
 ('downgrade',C,'if action and permission != SharePermission.edit:','if False:'),
 ('unshare',C,'    unassign(session=session, user_id=user_id, item_id=item_id)\n    record','    record'),
 ('account',C,'    unassign(session=session, user_id=db_user.id)\n',''),
 ('unassign all items',C,'statement = statement.where(col(Item.id) == item_id)','pass'),
 ('unassign all users',C,'statement = update(Item).where(col(Item.assignee_id) == user_id)','statement = update(Item)'),
 ('mail always',R,'    if is_new_assignee:\n        assignee = ensure_assignable(session, assignee, item)\n        if crud.wants_mail(recipient=assignee, actor=current_user):','    if item_in.assignee_id:\n        assignee = ensure_assignable(session, assignee, item) if is_new_assignee else assignee\n        if crud.wants_mail(recipient=assignee, actor=current_user):'),
 ('mail ignores setting',R,'if crud.wants_mail(recipient=assignee, actor=current_user):','if True:'),
 ('mail unconfigured',R,'if email_to and settings.emails_enabled:','if email_to:'),
 ('mail no catch',R,'    except Exception:\n        logger.exception("Could not send the item assigned email")','    except KeyError:\n        logger.exception("Could not send the item assigned email")'),
 ('list all users',T,'col(Item.assignee_id) == current_user.id,','col(Item.assignee_id).is_not(None),'),
 ('list archived',T,'col(Item.archived_at).is_(None),\n',''),
 ('order nulls',T,'.asc().nulls_last()','.asc().nulls_first()'),
 ('tie',T,'col(Item.created_at).desc(),','col(Item.created_at).asc(),'),
 ('max limit',T,'le=100)] = 100','le=1000)] = 100'),
 ('negative',T,'skip: Annotated[int, Query(ge=0)]','skip: Annotated[int, Query()]'),
 ('overdue <=',T,'item.due_on < today','item.due_on <= today'),
 ('utc day',C,'astimezone(ZoneInfo(user.time_zone))','astimezone(ZoneInfo("UTC"))'),
 ('tz
... [773 more characters]
````
<details><summary>result, 1862 chars</summary>

````
edited
# TASK-01 [behavior]: Set the assignee and due date of an item

cd backend && pytest tests/api/routes/test_tasks.py -k 'set or refused or editor or history'
  - owner and edit users can be assigned, on create only the caller; null clears; omitted keeps
  - view, stranger, superuser without share, unknown id, deactivated: 400 and nothing changed or created
  - edit user changing either field: 403; echoing them: 200
  - archived: 409 before 400
  - one changed entry per change, none without change
  - simultaneous with unsharing or account deletion, in either order: no assignee without access and no 500
view assignable caught
superuser assignable caught
inactive caught
create any caught
editor may caught
409 order caught
Traceback (most recent call last):
  File "/work/full-stack-fastapi-template/backend/mutate.py", line 35, in <module>
    assert a in s,name
           ^^^^^^
AssertionError: no user lock
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-CONTENT.json
?? app/alembic/versions/e5a1c8d3f7b2_add_assignee_due_date_and_time_zone.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
?? ../specgraph/nodes/behaviors/SET-02.json
?? ../specgraph/nodes/behaviors/TASK-01.json
?? ../specgraph/nodes/behaviors/TASK-02.json
?? ../specgraph/nodes/behaviors/TASK-03.json
?? ../specgraph/nodes/behaviors/TASK-04.json
?? ../specgraph/nodes/data-models/DM-ASSIGN.json
?? ../specgraph/nodes/features/TASKS.json
?? ../specgraph/nodes/policies/POL-DAYS.json
````
</details>

**19. Bash** 
````
grep -n -A9 "^def lock_user\|^def unassign" app/crud.py
````
<details><summary>result, 842 chars</summary>

````
148:def lock_user(*, session: Session, user_id: uuid.UUID) -> User | None:
149-    """
150-    Load the account and keep it from being deleted until the commit.
151-
152-    Take this lock before the one on an item, as `delete_user` does.
153-    """
154-    statement = (
155-        select(User)
156-        .where(User.id == user_id)
157-        .with_for_update(read=True, key_share=True)
--
176:def unassign(
177-    *, session: Session, user_id: uuid.UUID, item_id: uuid.UUID | None = None
178-) -> None:
179-    """
180-    Take the user off the item, or off every item. The caller commits.
181-
182-    Call this wherever somebody may lose the right to be assigned. The history
183-    entry of what takes the right away stands for this change, too.
184-    """
185-    statement = update(Item).where(col(Item.assignee_id) == user_id)
````
</details>

**20. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess, pathlib
R='app/api/routes/items.py'; C='app/crud.py'; T='app/api/routes/tasks.py'; M='app/models.py'
muts=[
 ('no user lock',C,'.with_for_update(read=True, key_share=True)\n',''),
 ('downgrade',C,'if action and permission != SharePermission.edit:','if False:'),
 ('unshare',C,'    unassign(session=session, user_id=user_id, item_id=item_id)\n    record','    record'),
 ('account',C,'    unassign(session=session, user_id=db_user.id)\n',''),
 ('unassign all items',C,'statement = statement.where(col(Item.id) == item_id)','pass'),
 ('unassign all users',C,'statement = update(Item).where(col(Item.assignee_id) == user_id)','statement = update(Item)'),
 ('mail always',R,'    if is_new_assignee:\n','    if item_in.assignee_id:\n        is_new_assignee or None\n'),
 ('mail ignores setting',R,'if crud.wants_mail(recipient=assignee, actor=current_user):','if True:'),
 ('mail unconfigured',R,'if email_to and settings.emails_enabled:','if email_to:'),
 ('mail no catch',R,'    except Exception:\n        logger.exception("Could not send the item assigned email")','    except KeyError:\n        logger.exception("Could not send the item assigned email")'),
 ('list all users',T,'col(Item.assignee_id) == current_user.id,','col(Item.assignee_id).is_not(None),'),
 ('list archived',T,'col(Item.archived_at).is_(None),\n',''),
 ('order nulls',T,'.asc().nulls_last()','.asc().nulls_first()'),
 ('tie',T,'col(Item.created_at).desc(),','col(Item.created_at).asc(),'),
 ('max limit',T,'le=100)] = 100','le=1000)] = 100'),
 ('negative',T,'skip: Annotated[int, Query(ge=0)]','skip: Annotated[int, Query()]'),
 ('overdue <=',T,'item.due_on < today','item.due_on <= today'),
 ('utc day',C,'astimezone(ZoneInfo(user.time_zone))','astimezone(ZoneInfo("UTC"))'),
 ('tz any',M,'value is None or value not in time_zone_names()','value is None'),
 ('tz localtime',M,'- {"localtime", "Factory"}','- set()'),
 ('tz other',C,'"time_zone": user.time_zone if is_own else None','"time_zone": user.time_zone'),
 ('name email',R,'user.id: crud.display_name(user)','user.id: user.email'),
]
for name,f,a,b in muts:
    p=pathlib.Path(f); s=p.read_text()
    if a not in s: print(name,'NOMATCH'); continue
    p.write_text(s.replace(a,b,1))
    try:
        r=subprocess.run(['pytest','-q','-x','-p','no:warnings','tests/api/routes/test_tasks.py'],capture_output=True,text=True,timeout=120)
        print(name, 'caught' if r.returncode else 'SURVIVED', flush=True)
    except subprocess.TimeoutExpired: print(name,'timeout')
    finally:
        p.write_text(s)
EOF
timeout 590 python /tmp/mutate.py; git diff --stat
````
<details><summary>result, 1116 chars</summary>

````
no user lock caught
downgrade caught
unshare caught
account SURVIVED
unassign all items caught
unassign all users caught
mail always caught
mail ignores setting caught
mail unconfigured caught
mail no catch caught
list all users caught
list archived caught
order nulls caught
tie caught
max limit caught
negative caught
overdue <= caught
utc day caught
tz any caught
tz localtime caught
tz other caught
name email caught
 backend/app/api/main.py                   |  12 +++-
 backend/app/api/routes/items.py           | 114 +++++++++++++++++++++++++++---
 backend/app/crud.py                       |  60 ++++++++++++++++
 backend/app/models.py                     |  57 +++++++++++++--
 backend/app/utils.py                      |  22 +++++-
 specgraph/graph.json                      |  40 +++++++++++
 specgraph/nodes/behaviors/HIST-02.json    |   2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json |   4 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |   5 +-
 specgraph/nodes/features/APP.json         |   4 +-
 specgraph/nodes/policies/POL-CONTENT.json |   6 ++
 11 files changed, 305 insertions(+), 21 deletions(-)
````
</details>

The account-deletion mutant survived because the database's `ON DELETE SET NULL` already clears the assignee, so that line was redundant. I'm removing it and then running all the checks.


**21. Bash** 
````
cd /work/full-stack-fastapi-template && python - <<'EOF'
p='backend/app/crud.py'; s=open(p).read()
s=s.replace('    unassign(session=session, user_id=db_user.id)\n','')
s=s.replace('''def unassign(
    *, session: Session, user_id: uuid.UUID, item_id: uuid.UUID | None = None
) -> None:''','''def unassign(*, session: Session, user_id: uuid.UUID, item_id: uuid.UUID) -> None:''')
s=s.replace('''    Take the user off the item, or off every item. The caller commits.
''','''    Take the user off the item. The caller commits.
''').replace('''    entry of what takes the right away stands for this change, too.
    """''','''    entry of what takes the right away stands for this change, too. A deleted
    account needs no call: the foreign key clears it.
    """''')
s=s.replace('''    statement = update(Item).where(col(Item.assignee_id) == user_id)
    if item_id:
        statement = statement.where(col(Item.id) == item_id)
    session.exec(statement.values(assignee_id=None))''','''    statement = update(Item).where(
        col(Item.id) == item_id, col(Item.assignee_id) == user_id
    )
    session.exec(statement.values(assignee_id=None))''')
open(p,'w').write(s)
EOF
cd backend && ruff format app tests; ruff check app tests && ruff format app --check && mypy app && ty check app && alembic check 2>&1 | tail -1 && pytest -q -p no:warnings 2>&1 | tail -4
cd .. && ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected --since HEAD; ursus context --since HEAD --checks
packages=packages/react-email; ls node_modules/.bin/biome && (cd $packages && ../../node_modules/.bin/biome check emails/item_assigned.tsx 2>&1 | tail -15)
````
<details><summary>result, 5622 chars</summary>

````
47 files left unchanged
All checks passed!
22 files already formatted
Success: no issues found in 22 source files
All checks passed!
No new upgrade operations detected.
........................................................................ [ 37%]
........................................................................ [ 75%]
..............................................                           [100%]
190 passed in 102.21s (0:01:42)
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: DEC-MAIL, HIST-02, TASKS, POL-DAYS, SET-02, DM-ASSIGN, TASK-01, TASK-02, TASK-03, TASK-04
Changed, but not in what they say: DEC-ACCESS, APP, POL-CONTENT

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via HIST-02
HIST-01	Read an item's history	via HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-DAYS	A day is the day where the person is	binds 43 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_history.py -k record  # HIST-02
  - each action records its entry with the caller
  - no-ops and refused requests record nothing
  - simultaneous identical requests record one entry
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or waits'  # HIST-02
  - archiving records archived and restoring records restored, naming the caller; repeating either records nothing
cd backend && pytest tests/api/routes/test_comments.py -k history  # HIST-02
  - commenting and deleting a comment record their entry with the caller; refused requests record nothing
cd backend && pytest tests/api/routes/test_tasks.py -k overdue  # POL-DAYS
  - one instant at which it is a different day in Honolulu and Auckland gives each person their own overdue
cd backend && pytest tests/api/routes/test_tasks.py -k time_zone  # SET-02
  - UTC for a new account; a known name is stored; omitted leaves it
  - unknown, wrongly cased, null, localtime, Factory are 422 and chang
... [3122 more characters]
````
</details>

**22. Bash** 
````
cat > /work/handoff/worklog.md 2>/dev/null <<'EOF'
# Work log

- (minor) Guess: the request says assignee and due date are "set like the title", but POL-CONTENT says who is in charge of an item is up to the owner and superusers. Read "like the title" as "same requests, same omit/null rules", and let edit users change neither field (403).
- (minor) `ursus edit POL-CONTENT --verification CMD --assert P` added a second check; I had written a command that repeated the existing one. Dropping it and adding the narrower one fixed it.
- (minor) `ursus edit TASK-01 --drop-verification X` followed by a separate call to add it again is refused ("would drop the last check"). I only wanted one more assert; `--assert` alone does that.
EOF
ls -la /work/handoff/; cd backend && alembic downgrade b3e1f7a9c2d4 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && echo ok1; cd .. && for n in DATA-01 HIST-04; do cmd=$(ursus show $n --checks | grep '^cd backend' | sed 's/  # .*//'); bash -c "$cmd" 2>&1 | tail -3; echo "$n rc=${PIPESTATUS[0]}"; done; cd backend && alembic current 2>&1 | tail -1
````
<details><summary>result, 572 chars</summary>

````
total 8
drwxr-xr-x 2 root root 4096 Dec 25 08:16 .
drwxrwxrwt 4 root root   80 Dec 25 08:02 ..
-rw-r--r-- 1 root root  680 Dec 25 08:16 worklog.md
ok1
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
DATA-01 rc=0

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================ 3 passed, 11 deselected, 10 warnings in 1.21s =================
HIST-04 rc=0
e5a1c8d3f7b2 (head)
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template && git add -A && git status --short && git commit -q -F - <<'EOF'
Add assignees and due dates to items, a task list and a time zone setting

Items get assignee_id and due_on (POST/PUT /items/), answers also name the
assignee. Losing edit access or the account ends the assignment, a new
assignee is mailed, GET /tasks/ lists one's own tasks with `overdue`
measured by the day in the caller's time_zone (PATCH /users/me).

Open decisions:
- Edit users cannot change assignee_id or due_on (403; echoing the current values is accepted), following POL-CONTENT; alternative: set them like the title (TASK-01).
- A superuser who is neither owner nor edit share cannot be assigned (TASK-01).
- A deactivated account cannot be newly assigned, an existing assignment stays; alternative: clear it on deactivation (TASK-01).
- Automatic unassignment adds no history entry of its own; unshared or permission_changed stands for it (TASK-02).
- due_on stays when the assignee is removed (TASK-02).
- Only a change of assignee mails, not a later change of the due date (TASK-03).
- Tasks with the same due date come newest first; archived items are not tasks (TASK-04).
- time_zone is null in other people's account records and only self can set it; localtime and Factory are refused (SET-02).
- A calendar date such as due_on is not converted between time zones (POL-DAYS).
EOF
git status --short; ursus sync --code backend/app backend/tests packages/react-email
````
<details><summary>result, 1011 chars</summary>

````
A  backend/app/alembic/versions/e5a1c8d3f7b2_add_assignee_due_date_and_time_zone.py
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/tasks.py
M  backend/app/crud.py
A  backend/app/email-templates/item_assigned.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_tasks.py
A  packages/react-email/emails/item_assigned.tsx
M  specgraph/graph.json
M  specgraph/nodes/behaviors/HIST-02.json
A  specgraph/nodes/behaviors/SET-02.json
A  specgraph/nodes/behaviors/TASK-01.json
A  specgraph/nodes/behaviors/TASK-02.json
A  specgraph/nodes/behaviors/TASK-03.json
A  specgraph/nodes/behaviors/TASK-04.json
A  specgraph/nodes/data-models/DM-ASSIGN.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/TASKS.json
M  specgraph/nodes/policies/POL-CONTENT.json
A  specgraph/nodes/policies/POL-DAYS.json
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Items now have an assignee and a due date, `GET /api/v1/tasks/` lists your own tasks with `overdue`, and users can set `time_zone` in `/users/me`. It's all in one commit, with the spec graph updated to match.

**What I built**
- `assignee_id` and `due_on` on `POST /items/` and `PUT /items/{id}`, with `assignee_name` in answers.
- The assignment ends when the assignee's share is removed or reduced to view, or their account is deleted.
- A new assignee gets a mail with the title and due date, unless they assigned it to themselves or have mails switched off.
- A migration (existing users get `UTC`), a new mail template, and a new rule in the graph that "a day" means the viewer's day.

**Decisions for you to check**
- **Editors can't change the assignee or due date (403).** You wrote "set like the title", but an existing rule says only the owner and superusers decide who is in charge. I read "like the title" as the same requests with the same omit and `null` behaviour. Sending back the current values is accepted.
- **Who can't be assigned:** a superuser who is neither the owner nor an edit user, and a deactivated account. If an assignee is deactivated later, the assignment stays.
- **Removing an assignee:** the due date stays. The history shows only the unshare or permission change, not a second entry.
- **Mail:** only a change of assignee sends one; moving the due date later doesn't.
- **Task list:** archived items are left out, and tasks with the same due date come newest first.
- **Time zones:** only you can see or set your own. A due date is the same calendar date for everyone.

**Checks**
- `pytest`: 190 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`, and the downgrade and upgrade checks: passed.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync` is ok.
- I broke the new rules in the code one at a time to see that a test fails. The one change no test noticed showed a redundant line (the database already clears the assignee when an account is deleted), which I removed.

**Worth knowing**
- I didn't regenerate the frontend client, because the project's rules keep this work backend only.
- One rare case is untested: re-sharing an item with its assignee at the exact moment that account is being deleted could, as far as I can tell, deadlock and fail one of the two requests.

The work log is in `/work/handoff/worklog.md`.
