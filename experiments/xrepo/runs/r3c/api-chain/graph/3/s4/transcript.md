# 3 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline | head; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 855 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
e275990 Add comments on items and a switch for notification mails
1a56298 Add archiving of items
165c5e8 Add item history and stop showing email addresses to others
f050540 Initial commit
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
````
</details>

**2. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 12536 chars</summary>

````
# Nodes

APP [feature]: Items application
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: The archive is listed only on request
    ARCH-04 [behavior]: Migration adds archived_at and is reversible
    DM-ARCHIVE [data_model]: When an item was archived
  COMMENTS [feature]: Comments on items
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Delete a comment
    CMT-04 [behavior]: A comment mails the owner and earlier commenters
    CMT-05 [behavior]: Migration adds the comment table and is reversible
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-HISTORY [data_model]: ItemHistory table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Changes to an item and its shares are recorded
    HIST-03 [behavior]: Deleting an account records the shares it ends
    HIST-04 [behavior]: Migration adds the history table and is reversible
  NAMES [feature]: How people are shown to each other
    NAME-01 [behavior]: User addresses of others are left out
  NOTIFY [feature]: Mails and who gets them
    MAIL-03 [behavior]: The test mail respects the switch
    PREF-01 [behavior]: Switch mails off and on
  POL-ARCHIVE [policy]: What is archived is out of the way and frozen
  POL-HISTORY [policy]: An item's history is complete
  POL-NAMES [policy]: Nobody is shown somebody else's email address
  POL-NEW-API [policy]: Rules for new parts of the API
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
      ITEM-05 [behavior]: Listing without scope: own items, superusers all
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]:
... [10036 more characters]
````
</details>

**4. Skill** 
````
{
 "skill": "ursus-author"
}
````
<details><summary>result, 29 chars</summary>

````
Launching skill: ursus-author
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-02 ITEM-04 ITEM-05 ITEM-07 MANAGE-02 MANAGE-05 MANAGE-06 DATA-02 HIST-02 HIST-03 ARCH-01 PREF-01 CMT-04 MAIL-01 NAME-01
````
<details><summary>result, 23568 chars</summary>

````
# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, POL-BACKEND, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, POL-BACKEND, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope: own items, superusers all

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones) and a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set; archived items are left out or asked for as ARCH-02 says.
- Decision: items created at the same time are ordered by id desc (all scopes), so that pages are stable.

Rules: the shared ones, POL-BACKEND, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-ARCHIVE, DM-SHARE

# ITEM-07 [behavior]: scope=all lists own and shared items together

When GET /items/?scope=all is called, `data` holds the caller's own items and those shared with them, each once, in one newest-first order across both, and `count` is the number of all of them regardless of skip and limit.
- `scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).
- Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page.

Rules: the shared ones, POL-BACKEND, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NO
... [21068 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/users.py app/api/main.py
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (41.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/33b6f8c6-6501-45a1-9504-13ef5665897c/tool-results/bsnw01o99.txt

Preview (start and end):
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
[… 39.3KB omitted …]
    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)
    # An address the caller sent in this request is not news to them
    show_email = db_user.id == current_user.id or user_in.email == db_user.email
    return crud.to_user_public(db_user, show_email=show_email)


@router.delete("/{user_id}", dependencies=[Depends(get_current_active_superuser)])
def delete_user(
    session: SessionDep, current_user: CurrentUser, user_id: uuid.UUID
) -> Message:
    """
    Delete a user.
    """
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user == current_user:
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    crud.delete_user(session=session, user=user, actor_id=current_user.id)
    return Message(message="User deleted successfully")
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shares,
    items,
    login,
    private,
    users,
    utils,
)
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(item_shares.router)
api_router.include_router(item_comments.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/item_comments.py app/api/routes/private.py; ls app/alembic/versions tests tests/* app/email-templates/*  ../packages/*; cat pyproject.toml
````
<details><summary>result, 13875 chars</summary>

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
      
... [11375 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/backend/app/models.py"
}
````
<details><summary>result, 8725 chars</summary>

````
1	import uuid
2	from datetime import UTC, datetime
3	from enum import StrEnum
4	
5	from pydantic import EmailStr, field_validator
6	from sqlalchemy import true
7	from sqlmodel import DateTime, Field, Relationship, SQLModel, String
8	
9	
10	def get_datetime_utc() -> datetime:
11	    return datetime.now(UTC)
12	
13	
14	# Shared properties
15	class UserBase(SQLModel):
16	    email: EmailStr = Field(unique=True, index=True, max_length=255)
17	    is_active: bool = True
18	    is_superuser: bool = False
19	    full_name: str | None = Field(default=None, max_length=255)
20	
21	
22	# Properties to receive via API on creation
23	class UserCreate(UserBase):
24	    password: str = Field(min_length=8, max_length=128)
25	
26	
27	class UserRegister(SQLModel):
28	    email: EmailStr = Field(max_length=255)
29	    password: str = Field(min_length=8, max_length=128)
30	    full_name: str | None = Field(default=None, max_length=255)
31	
32	
33	# Properties to receive via API on update, all are optional
34	class UserUpdate(SQLModel):
35	    email: EmailStr | None = Field(default=None, max_length=255)
36	    is_active: bool | None = None
37	    is_superuser: bool | None = None
38	    full_name: str | None = Field(default=None, max_length=255)
39	    password: str | None = Field(default=None, min_length=8, max_length=128)
40	
41	
42	class UserUpdateMe(SQLModel):
43	    full_name: str | None = Field(default=None, max_length=255)
44	    email: EmailStr | None = Field(default=None, max_length=255)
45	    # Not optional: sending null is refused
46	    email_notifications: bool = True
47	
48	
49	class UpdatePassword(SQLModel):
50	    current_password: str = Field(min_length=8, max_length=128)
51	    new_password: str = Field(min_length=8, max_length=128)
52	
53	
54	# Database model, database table inferred from class name
55	class User(UserBase, table=True):
56	    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
57	    hashed_password: str
58	    created_at: datetime | None = Field(default_factory=get_datetime_utc)
59	    # Off: no mails except those about the account itself
60	    email_notifications: bool = Field(
61	        default=True, sa_column_kwargs={"server_default": true()}
62	    )
63	    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
64	
65	
66	# Properties to return via API, id is always required
67	class UserPublic(SQLModel):
68	    # None unless the caller is this person or sent the address themselves
69	    email: 
... [6225 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/backend/app/crud.py"
}
````
<details><summary>result, 15372 chars</summary>

````
1	import uuid
2	from collections.abc import Sequence
3	from typing import Any
4	
5	from fastapi import HTTPException
6	from sqlalchemy.dialects.postgresql import insert
7	from sqlmodel import Session, and_, col, delete, or_, select
8	
9	from app.core.security import get_password_hash, verify_password
10	from app.models import (
11	    Item,
12	    ItemAccess,
13	    ItemAction,
14	    ItemComment,
15	    ItemCreate,
16	    ItemHistory,
17	    ItemShare,
18	    ItemUpdate,
19	    SharePermission,
20	    User,
21	    UserCreate,
22	    UserPublic,
23	    UserUpdate,
24	    get_datetime_utc,
25	)
26	
27	
28	def create_user(*, session: Session, user_create: UserCreate) -> User:
29	    db_obj = User.model_validate(
30	        user_create, update={"hashed_password": get_password_hash(user_create.password)}
31	    )
32	    session.add(db_obj)
33	    session.commit()
34	    session.refresh(db_obj)
35	    return db_obj
36	
37	
38	def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
39	    user_data = user_in.model_dump(exclude_unset=True)
40	    extra_data = {}
41	    if "password" in user_data:
42	        password = user_data["password"]
43	        hashed_password = get_password_hash(password)
44	        extra_data["hashed_password"] = hashed_password
45	    db_user.sqlmodel_update(user_data, update=extra_data)
46	    session.add(db_user)
47	    session.commit()
48	    session.refresh(db_user)
49	    return db_user
50	
51	
52	def get_display_name(user: User | None) -> str:
53	    """
54	    How other people see this person. Never the full email address.
55	    """
56	    if user is None or not user.is_active:
57	        return "Former member"
58	    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]
59	
60	
61	def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:
62	    """
63	    Whether to mail this person about something `actor_id` did.
64	
65	    Every mail asks this, except those about the account itself.
66	    """
67	    return user.id != actor_id and user.is_active and user.email_notifications
68	
69	
70	def to_user_public(user: User, *, show_email: bool) -> UserPublic:
71	    return UserPublic.model_validate(
72	        user,
73	        update={
74	            "email": user.email if show_email else None,
75	            "name": get_display_name(user),
76	        },
77	    )
78	
79	
80	def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
81	    """
82	    Delete an account with i
... [12872 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 12661 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemHistory,
    ItemHistoryEntryPublic,
    ItemHistoryPublic,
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

    Archived items are left out. `archived=true` returns them instead of the
    others, within the same `scope`.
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
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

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


@router.get("/{id
... [10161 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py | head -150; cat app/api/deps.py
````
<details><summary>result, 6275 chars</summary>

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

    users_public = [
        crud.to_user_public(user, show_email=user.id == current_user.id)
        for user in users
    ]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(*, session: SessionDep, user_in: UserCreate) -> Any:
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
    return crud.to_user_public(user, show_email=True)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud
... [3775 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py; ls tests/api/routes; cat app/alembic/versions/746f989ad17b*; alembic heads; cat ../packages/react-email/emails/item_commented.tsx ../packages/react-email/package.json; cat app/email-templates/item_commented.html; which bun; cat Dockerfile; ls ../hooks ../.pre-commit-config.yaml; python -c "import zoneinfo;print(len(zoneinfo.available_timezones()), zoneinfo.TZPATH)"; pip list 2>/dev/null | grep -i tzdata
````
<details><summary>result, 16974 chars</summary>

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
from sqlmodel import Session

from app import crud
from app.models import Item, ItemCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_lower_string


def create_random_item(db: Session) -> Item:
    user = create_random_user(db)
    owner_id = user.id
    assert owner_id is not None
    title = random_lower_string()
    description = random_lower_string()
    item_in = ItemCreate(title=title, description=description)
    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
import html
import re

SWITCH_OFF_SENTENCE = "You can switch these mails off in your settings."


def visible_text(html_content: str) -> str:
    """
    What a reader sees of a mail, with whitespace collapsed.
    """
    without_comments = re.sub(r"<!--.*?-->", "", html_content, flags=re.DOTALL)
    text = html.unescape(re.sub(r"<[^>]*>", " ", without_comments))
    return " ".join(text.split())
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> dict[str, str
... [14474 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json | head -60; ls specgraph/nodes | head -80; cat specgraph/nodes/CMT-05.json specgraph/nodes/DEC-MAIL.json specgraph/nodes/CMT-04.json; ursus new --help
````
<details><summary>result, 3368 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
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
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MAIL",
      "path": "nodes/features/SHARE-MAIL.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-BACKEND",
      "path": "nodes/policies/POL-BACKEND.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-ACCESS",
      "path": "nodes/domain/DOM-ACCESS.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-ACCESS",
      "path": "nodes/decisions/DEC-ACCESS.json",
      "expectedType": "decision"
    },
    {
      "id": "DM-SHARE",
      "path": "nodes/data-models/DM-SHARE.json",
      "expectedType": "data_model"
    },
    {
      "id": "DATA-01",
      "path": "nodes/behaviors/DATA-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "DATA-02",
      "path": "nodes/behaviors/DATA-02.json",
      "expectedType": "behavior"
    },
    {
behaviors
data-models
decisions
domain
features
policies
cat: specgraph/nodes/CMT-05.json: No such file or directory
cat: specgraph/nodes/DEC-MAIL.json: No such file or directory
cat: specgraph/nodes/CMT-04.json: No such file or directory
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
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --ver
... [868 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -rn "update_item\|create_item_comment\b" app tests | grep -v "def test" | head -20; grep -n "def test_.*migration" -A45 tests/api/routes/test_item_comments.py; sed -n 1,60p tests/api/routes/test_item_comments.py; cat tests/api/routes/test_api_rules.py | head -80; grep -rn "email_notifications" tests | head; ls ../node_modules/.bin | grep email; ls ../packages/react-email
````
<details><summary>result, 5914 chars</summary>

````
app/crud.py:192:def update_item(
app/crud.py:364:def create_item_comment(
app/api/routes/item_comments.py:106:def create_item_comment(
app/api/routes/item_comments.py:118:    comment = crud.create_item_comment(
app/api/routes/items.py:154:def update_item(
app/api/routes/items.py:170:    item = crud.update_item(
tests/api/routes/test_item_archive.py:363:            return lambda: crud.update_item(
tests/api/routes/test_item_comments.py:131:    crud.create_item_comment(
tests/api/routes/test_item_comments.py:155:        crud.create_item_comment(
tests/api/routes/test_item_comments.py:276:    comment = crud.create_item_comment(
tests/api/routes/test_item_comments.py:329:    kept = crud.create_item_comment(
tests/api/routes/test_item_comments.py:387:    crud.create_item_comment(
tests/api/routes/test_notifications.py:110:    crud.create_item_comment(
import uuid
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
)
from tests.api.routes.test_item_shares import headers_for, make_user
from tests.utils.mail import SWITCH_OFF_SENTENCE, visible_text
from tests.utils.utils import random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
SEND = "app.api.routes.item_comments.send_email"


class Scene:
    """
    An item with its owner, one recipient per permission and two outsiders.
    """

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.owner = make_user(db, full_name="Olga Owner")
        self.viewer = make_user(db, full_name="Vera Viewer")
        self.editor = make_user(db, full_name="Ed Editor")
        self.stranger = make_user(db)
        self.admin = make_user(db, is_superuser=True)
        self.item = self.new_item()
        self.share(self.viewer, SharePermission.view)
        self.share(self.editor, SharePermission.edit)

    def new_item(self, title: str = "Plan") -> Item:
        return crud.create_item(
            session=self.db,
            item_in=ItemCreate(title=title),
            owner_id=self.owner.id,
        )

    def share(self, user: User, permission: SharePermission) -> None:
        crud.set_item_share(
            sess
... [3414 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat nodes/domain/DOM-ACCESS.json nodes/decisions/DEC-MAIL.json nodes/behaviors/CMT-05.json nodes/behaviors/PREF-01.json nodes/policies/POL-BACKEND.json nodes/policies/POL-NEW-API.json nodes/policies/POL-ARCHIVE.json; grep -l test_api_rules -r nodes; python -c "
import json;g=json.load(open('graph.json'));print([k for k in g if k!='nodes'])"; cd ../backend; grep -rn "def test.*migration\|downgrade" tests | head; grep -n "migration" -B3 -A30 tests/api/routes/test_notifications.py | head -60
````
<details><summary>result, 10212 chars</summary>

````
{
  "id": "DOM-ACCESS",
  "type": "domain",
  "title": "Item access levels",
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete, manage shares, archive and restore. edit may read and change the item's content, that is its title and description, and nothing else. Everything else about an item, such as whether it is put away, who gets to see it and who is in charge of it, is up to owner alone, and so is whatever is added to items later. view may only read. The one exception are comments: the item's owner and everyone it is shared with, with `view` too, may read and add them and delete their own, only the item's owner may delete anybody's, and superuser powers give nothing there (POL-COMMENTS). Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share (unless the item is archived, see POL-ARCHIVE). Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (the archive check before any share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything with the item; its comments are not theirs to see.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py tests/api/routes/test_item_archive.py tests/api/routes/test_api_rules.py",
      "cwd": "backend",
      "asserts": [
        "view and edit cannot delete, manage shares, archive or restore",
        "an update takes title and description only"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Notification emails are sent in the background and may fail silently",
  "category": "pattern",
  "statement": "Mails about shares and comments are scheduled with FastAPI BackgroundTasks after the change is committed, only when settings.emails_enabled. A task gets plain strings (never the request session or ORM objects) and
... [7712 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 330,420p tests/api/routes/test_item_archive.py; timeout 100 pytest -q 2>&1 | tail -3
````
<details><summary>result, 2740 chars</summary>

````
def test_account_deletion_ends_shares_of_archived_items(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    item_id = item.id
    friend = make_user(db)
    friend_id = friend.id
    add_share(db, item, friend)
    archive(client, headers_for(client, db, owner), item_id)

    response = client.delete(f"{USERS}/{friend_id}", headers=superuser_token_headers)

    assert response.status_code == 200
    db.expire_all()
    assert db.get(User, friend_id) is None
    assert db.get(ItemShare, (item_id, friend_id)) is None
    assert actions(db, item_id)[-1][0] == "unshared"


@pytest.mark.parametrize("change", ["update", "share", "unshare"])
def test_change_waits_for_a_running_archiving(db: Session, change: str) -> None:
    item, owner = make_item(db)
    item_id, owner_id = item.id, owner.id
    friend = make_user(db)
    friend_id = friend.id
    add_share(db, item, friend)
    before = state(db, item_id)

    def run(session: Session) -> Callable[[], object]:
        # Read while the item is not archived yet, as a request would
        stale = session.get_one(Item, item_id)
        if change == "update":
            return lambda: crud.update_item(
                session=session,
                db_item=stale,
                item_in=ItemUpdate(title="new"),
                actor_id=owner_id,
            )
        if change == "share":
            return lambda: crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=friend_id,
                permission=SharePermission.edit,
                actor_id=owner_id,
            )
        return lambda: crud.remove_item_share(
            session=session, item_id=item_id, user_id=friend_id, actor_id=owner_id
        )

    with (
        Session(engine) as archiving,
        Session(engine) as changing,
        ThreadPoolExecutor(max_workers=1) as pool,
    ):
        call = run(changing)
        locked = crud.lock_item(session=archiving, item_id=item_id)
        locked.archived_at = get_datetime_utc()
        archiving.add(locked)
        archiving.flush()
        future = pool.submit(call)
        try:
            with pytest.raises(TimeoutError):
                future.result(timeout=0.5)
        finally:
            archiving.commit()
        with pytest.raises(HTTPException) as error:
            future.result(timeout=10)

    assert error.value.status_code == 409
    after = state(db
... [240 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(f, old, new, n=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) == n, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

M = "app/models.py"
sub(M, "from datetime import UTC, datetime\nfrom enum import StrEnum\n",
"from datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom functools import cache\nfrom zoneinfo import available_timezones\n")
sub(M, "    return datetime.now(UTC)\n", '''    return datetime.now(UTC)


@cache
def get_time_zone_names() -> frozenset[str]:
    # "localtime" is whatever the server is set to, not a place
    return frozenset(available_timezones() - {"localtime"})
''')
sub(M, '''    email_notifications: bool = True


class UpdatePassword''', '''    email_notifications: bool = True
    time_zone: str = "UTC"

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str) -> str:
        if value not in get_time_zone_names():
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword''')
sub(M, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # Where this person's days begin
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(M, '''    email_notifications: bool = True
    id: uuid.UUID
    created_at''', '''    email_notifications: bool = True
    time_zone: str = "UTC"
    id: uuid.UUID
    created_at''')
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
''', '''    # Who is to do it: the owner or someone with an edit share, else nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(M, '''    archived_at: datetime | None = None
    access: ItemAccess
''', '''    archived_at: datetime | None = No
... [15647 more characters]
````
<details><summary>result, 3046 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 746f989ad17b -> b3f1c8a2d5e7, Add assignee and due day to items, and the time zone of users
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
rendering item_shared.cjs
rendering new_account.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static 
... [546 more characters]
````
</details>

Code, migration and mail template are in place. Now the tests.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_api_rules.py"); s=p.read_text()
start=s.index("def test_edit_permission_covers")
s=s[:start]+'''def test_edit_permission_covers_title_and_description_only() -> None:
    # Whoever has `edit` can change exactly these. Anything else about an item
    # is for its owner and superusers. A field added to ItemUpdate is closed to
    # `edit` unless it is listed in CONTENT_FIELDS.
    assert CONTENT_FIELDS == {"title", "description"}
    assert set(ItemUpdate.model_fields) == CONTENT_FIELDS | {"assignee_id", "due_on"}
'''
s=s.replace("from app.core.config import settings\n","from app.core.config import settings\nfrom app.crud import CONTENT_FIELDS\n")
s=s.replace('''    assert f"{API}/items/{{id}}/comments" in lists
''','''    assert f"{API}/items/{{id}}/comments" in lists
    assert f"{API}/tasks/" in lists
''')
p.write_text(s)
EOF
cat > tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemCreate,
    ItemHistory,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
)
from tests.api.routes.test_item_shares import headers_for, make_user
from tests.utils.mail import SWITCH_OFF_SENTENCE, visible_text

API = settings.API_V1_STR
ITEMS = f"{API}/items"
TASKS = f"{API}/tasks/"
ME = f"{API}/users/me"
SEND = "app.api.routes.items.send_email"
NOW = "app.crud.get_datetime_utc"
REFUSED = "An item can only be assigned to its owner or someone who may edit it"


@pytest.fixture(autouse=True)
def send() -> Generator[MagicMock]:
    with patch(SEND) as mock, patch("app.core.config.settings.SMTP_HOST", "localhost"):
        yield mock


class Scene:
    """
    An item with its owner, an editor, a viewer, a stranger and a superuser.
    """

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.owner = make_user(db, full_name="Olga Owner")
        self.editor = make_user(db, full_name="Ed Editor")
        self.viewer = make_user(db, full_name="Vera Viewer")
        self.stranger = make_user(db)
        self.admin = make_user(db, is_superuser=True)
        self.item_id = self.new_item()

    def new_item(self, title: str = "Plan", **fields: Any) -> uuid.UUID:
        item = crud.create_item(
            session=self.db,
            item_in=ItemCreate(title=title, **fields),
            owner_id=self.owner.id,
        )
        item_id = item.id
        self.share(self.editor, SharePermission.edit, item_
... [17277 more characters]
````
<details><summary>result, 785 chars</summary>

````
1 file reformatted, 23 files left unchanged
All checks passed!
........................................................................ [ 34%]
........................................................................ [ 68%]
.................................................................        [100%]
209 passed in 91.27s (0:01:31)
Success: no issues found in 22 source files
All checks passed!
22 files already formatted
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_api_rules.py
?? app/alembic/versions/b3f1c8a2d5e7_add_assignee_due_day_and_time_zone.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
````
</details>

Everything passes on the first run, so next I'll write the spec nodes and then break the code on purpose to check that the tests catch it.


**19. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/graph.sh <<'EOF'
set -e
T='cd backend && pytest tests/api/routes/test_tasks.py'
ursus new feature TASKS --title "Who does what by when" --description "Items as tasks: somebody is responsible for an item, by a certain day. Backend only (backend/)." --parent APP
ursus new policy POL-DAYS --title "A day is the day where the reader is" --severity hard \
 --statement "Our people sit between Honolulu and Auckland, and a day does not start everywhere at once. Whenever the product speaks of a day (today, overdue, and whatever is added later), it means the day where the person is who gets to see it, by that person's \`time_zone\`." \
 --constraint "Which day it is for somebody comes from \`today_in\` in backend/app/crud.py, never from the server's or the UTC date." \
 --constraint "A stored day such as \`due_on\` is a calendar date without a time zone: it is shown as it is to everyone." \
 --verification "$T::test_overdue_goes_by_the_day_where_the_reader_is" --assert "the day is the reader's, both behind and ahead of UTC, not the server's or the item owner's" --link constrains:APP
ursus new data_model DM-TASK --title "Assignee, due day and time zone" --parent TASKS \
 --statement "In app/models.py: \`Item.assignee_id\` (UUID, FK user.id, ondelete SET NULL, nullable, indexed) and \`Item.due_on\` (date, nullable), both null unless set; \`User.time_zone\` (string of at most 64, not null, \`UTC\` at first). \`ItemPublic\` has assignee_id, assignee_name and due_on." \
 --verification "cd backend && alembic check" --assert "the migrated schema matches the models"
ursus new behavior TASK-01 --title "Set and read assignee and due day" --parent TASKS --link depends_on:DM-TASK \
 --expectation "When the owner or a superuser sends \`assignee_id\` or \`due_on\` with POST /items/ or PUT /items/{id}, it is saved like the title, null clearing it; every returned item has assignee_id, assignee_name and due_on." \
 --constraint "\`assignee_name\` is the assignee as POL-NAMES shows people, null when nobody is assigned. Deactivating an account keeps its assignments; the name is then \`Former member\`." \
 --constraint "A field left out of a PUT stays as it is. Any date may be a due day, a past one too." \
 --constraint "A change of assignee or due day by PUT is recorded in the history as \`changed\`." \
 --verification "$T::test_assignee_and_due_day_are_set_read_and_cleared $T_X tests/api/routes/test_tasks.py::test_changing_assignment_is_recorded" \
 --assert "both are null at first, set by POST and PUT, kept when left out, cleared by null" --assert "every returned item carries assignee_name" --assert "a change is recorded once, an unchanged value not at all"
ursus new behavior TASK-02 --title "Who may be assigned, and who decides" --parent TASKS --link depends_on:TASK-01 --link depends_on:DM-SHARE \
 --expectation "When an item is assigned to anyone but its owner or somebody who has it shared with \`edit\`, the request is ref
... [7535 more characters]
````
<details><summary>result, 688 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
error: no node TZ-01
Changed: TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-DAYS	A day is the day where the reader is	binds 51 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template; { echo "set -e"; echo "T='cd backend && pytest tests/api/routes/test_tasks.py'"; sed -n '/^ursus new behavior TZ-01/,/--verification/p' /tmp/graph.sh; sed -n '/^ursus new behavior TASK-05/,/^ursus new behavior TZ-01/p' /tmp/graph.sh | head -n -1; sed -n '/^ursus new behavior TASK-06/,$p' /tmp/graph.sh; } > /tmp/g2.sh; bash /tmp/g2.sh 2>&1; ursus affected --since HEAD; grep -c . /tmp/g2.sh
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) The request says assignee and due day are "set like the title"; DOM-ACCESS says an edit share changes title and description only and that who is in charge is the owner's. Read "like the title" as "through the same POST/PUT" and made both fields owner-only (403 for editors).
- (minor) tests/api/routes/test_api_rules.py pinned ItemUpdate to exactly {title, description}, so adding the fields had to change an existing guard test. It now pins CONTENT_FIELDS.
- (minor) A script of `ursus new` calls failed with `error: no node TZ-01` because a `--link` pointed to a node created later in the script. Reordered and ran the rest; no partial writes.
EOF
````
<details><summary>result, 763 chars</summary>

````
created nodes/behaviors/TZ-01.json
created nodes/behaviors/TASK-05.json
created nodes/behaviors/TASK-06.json
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TZ-01, TASK-05, TASK-06
Changed, but not in what they say: POL-BACKEND, DOM-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-DAYS	A day is the day where the reader is	binds 51 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
37
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 TASK-06 TZ-01 DM-TASK --checks
````
<details><summary>result, 4843 chars</summary>

````
cd backend && pytest tests/api/routes/test_tasks.py::test_assignee_and_due_day_are_set_read_and_cleared tests/api/routes/test_tasks.py::test_changing_assignment_is_recorded
  for TASK-01
  - both are null at first, set by POST and PUT, kept when left out, cleared by null
  - every returned item carries assignee_name
  - a change is recorded once, an unchanged value not at all
cd backend && pytest tests/api/routes/test_tasks.py::test_only_owner_and_editors_can_be_assigned tests/api/routes/test_tasks.py::test_only_the_owner_sets_assignee_and_due_day
  for TASK-02
  - owner and edit share are accepted; view share, stranger, superuser without a share and unknown id get 400 on POST and PUT, and nothing changes
  - an edit share gets 403 for changing either field, but not for sending current values
  - 403 comes before 409, 409 before 400
cd backend && pytest tests/api/routes/test_tasks.py::test_losing_access_unassigns tests/api/routes/test_tasks.py::test_owner_stays_assigned_when_a_share_ends tests/api/routes/test_tasks.py::test_deleting_an_account_unassigns_archived_items tests/api/routes/test_tasks.py::test_assigning_waits_for_a_running_loss_of_access
  for TASK-03
  - removing the share (by owner or assignee), lowering it, and deleting the account (by either) unassign
  - other people's shares, re-sharing with edit and other items are left alone
  - the owner stays assigned
  - archived items are unassigned by account deletion
  - assigning during a loss of access waits and is refused
cd backend && pytest tests/api/routes/test_tasks.py::test_the_new_assignee_is_mailed tests/api/routes/test_tasks.py::test_who_gets_no_assignment_mail tests/api/routes/test_tasks.py::test_no_assignment_mail_without_mail_settings
  for TASK-04
  - one mail to the new assignee with title, due day and the switch-off sentence, escaped, without the actor's address
  - no mail for an unchanged assignee, oneself, a switched-off or deactivated account, or without mail settings
cd backend && pytest tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me tests/api/routes/test_tasks.py::test_overdue_goes_by_the_day_where_the_reader_is tests/api/routes/test_tasks.py::test_undated_task_is_not_overdue
  for TASK-05
  - only the caller's assigned, unarchived items, superusers too
  - ordered by due day, undated last, with skip, limit and full count
  - limit above 100 gets 422
  - each entry is the item as elsewhere plus overdue
  - overdue only when due before today where the 
... [2343 more characters]
````
</details>

Now the mutation checks: break each stated property and confirm a test fails.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
C="app/crud.py"; R="app/api/routes/items.py"; T="app/api/routes/tasks.py"; M="app/models.py"; U="app/utils.py"
muts=[
 ("edit may set", C, "if access != ItemAccess.owner:\n            raise", "if access is None:\n            raise"),
 ("editor echo refused", C, "if changes.keys() - CONTENT_FIELDS:", "if update_dict.keys() - CONTENT_FIELDS:"),
 ("view assignable", C, "if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(\n            status_code=400", "if access is None:\n        raise HTTPException(\n            status_code=400"),
 ("superuser assignable", C, "get_item_membership(session=session, user=user, item=item) if user", "get_item_access(session=session, user=user, item=item) if user"),
 ("create unchecked", C, "    if db_item.assignee_id is not None:\n        ensure", "    if False:\n        ensure"),
 ("409 first", C, "    # Rights come before the archive\n", "    ensure_not_archived(db_item)\n"),
 ("400 before 409", C, "    ensure_not_archived(db_item)\n    assigned_to: uuid.UUID | None = changes.get(\"assignee_id\")\n    if assigned_to is not None:\n        ensure_assignable(session=session, item=db_item, user_id=assigned_to)\n", "    assigned_to: uuid.UUID | None = changes.get(\"assignee_id\")\n    if assigned_to is not None:\n        ensure_assignable(session=session, item=db_item, user_id=assigned_to)\n    ensure_not_archived(db_item)\n"),
 ("no lock on user", C, "        .with_for_update(read=True, key_share=True)\n", ""),
 ("remove keeps", C, "    unassign(session=session, item=item, user_id=user_id)\n    record", "    record"),
 ("lower keeps", C, "            unassign(session=session, item=item, user_id=user_id)\n", "            pass\n"),
 ("unassign anyone", C, "if item.assignee_id == user_id and item.owner_id", "if item.assignee_id and item.owner_id"),
 ("unassign owner", C, " and item.owner_id != user_id:", ":"),
 ("same is new", C, 'changes.get("assignee_id")', 'update_dict.get("assignee_id")'),
 ("mail self", R, "if assignee and crud.wants_mail(assignee, actor_id=current_user.id):", "if assignee:"),
 ("mail no setting", R, "if assigned_to and settings.emails_enabled:", "if assigned_to:"),
 ("mail raises", R, '        logger.exception("Could not send the item assigned email")', '        raise'),
 ("name missing", R, '"assignee_name": names.get(item.assignee_id)\n                if item.assignee_id\n                else None,', '"assignee_name": None,'),
 ("not escaped", U, '"item_title": html.escape(item_title),\n            # A day', '"item_title": item_title,\n            # A day'),
 ("no due in mail", U, 'due_on.isoformat() if due_on else', '"soon" if due_on else'),
 ("all users tasks", T, "col(Item.assignee_id) == current_user.id,", "col(Item.assignee_id).is_not(None),"),
 ("archived in tasks", T, "        col(Item.archived_at).is_(None),\n", ""),
 ("nulls first", T, "nulls_last
... [1028 more characters]
````
<details><summary>result, 4071 chars</summary>

````
edit may set caught ['FAILED tests/api/routes/test_tasks.py::test_only_the_owner_sets_assignee_and_due_day']
editor echo refused caught ['FAILED tests/api/routes/test_tasks.py::test_only_the_owner_sets_assignee_and_due_day']
view assignable caught ['FAILED tests/api/routes/test_tasks.py::test_only_owner_and_editors_can_be_assigned']
superuser assignable caught ['FAILED tests/api/routes/test_tasks.py::test_only_owner_and_editors_can_be_assigned']
create unchecked caught ['FAILED tests/api/routes/test_tasks.py::test_only_owner_and_editors_can_be_assigned']
409 first caught ['FAILED tests/api/routes/test_tasks.py::test_only_the_owner_sets_assignee_and_due_day']
400 before 409 caught ['FAILED tests/api/routes/test_tasks.py::test_only_the_owner_sets_assignee_and_due_day']
no lock on user caught ['FAILED tests/api/routes/test_tasks.py::test_assigning_waits_for_a_running_loss_of_access[account]']
remove keeps caught ['FAILED tests/api/routes/test_tasks.py::test_losing_access_unassigns[removed]']
lower keeps caught ['FAILED tests/api/routes/test_tasks.py::test_losing_access_unassigns[lowered]']
unassign anyone caught ['FAILED tests/api/routes/test_tasks.py::test_losing_access_unassigns[removed]']
unassign owner SURVIVED []
same is new caught ['FAILED tests/api/routes/test_tasks.py::test_the_new_assignee_is_mailed - Asse...']
mail self caught ['FAILED tests/api/routes/test_tasks.py::test_who_gets_no_assignment_mail - Ass...']
mail no setting caught ['FAILED tests/api/routes/test_tasks.py::test_no_assignment_mail_without_mail_settings']
mail raises caught ['FAILED tests/api/routes/test_tasks.py::test_assignment_mail_problem_does_not_fail_the_update']
name missing caught ['FAILED tests/api/routes/test_tasks.py::test_assignee_and_due_day_are_set_read_and_cleared']
not escaped caught ['FAILED tests/api/routes/test_tasks.py::test_the_new_assignee_is_mailed - Asse...']
no due in mail caught ['FAILED tests/api/routes/test_tasks.py::test_the_new_assignee_is_mailed - Asse...']
all users tasks caught ['FAILED tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me']
archived in tasks caught ['FAILED tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me']
nulls first caught ['FAILED tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me']
desc caught ['FAILED tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me']
no skip caught ['FAILED tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me
... [1571 more characters]
````
</details>

The one surviving mutant showed a redundant condition: an owner never has a share, so no path reaches it. I'll remove it and add tests for tie order and the default limit, which nothing checked yet.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("app/crud.py"); s=p.read_text()
a="if item.assignee_id == user_id and item.owner_id != user_id:"; assert a in s
p.write_text(s.replace(a,"if item.assignee_id == user_id:"))
p=Path("tests/api/routes/test_tasks.py"); s=p.read_text()
s=s.replace('''@pytest.mark.parametrize(
    ("time_zone", "overdue"),''','''def test_tasks_of_the_same_day_are_newest_first(
    client: TestClient, db: Session
) -> None:
    scene = Scene(client, db)
    created = datetime(2031, 1, 1, tzinfo=UTC)
    for due_on in ("2031-05-05", None):
        ids = [scene.new_item(due_on=due_on) for _ in range(3)]
        # The first two created at the same time, the third before them
        for item_id, day in zip(ids, (2, 2, 1), strict=True):
            scene.assign(scene.editor, item_id)
            item = scene.stored(item_id)
            item.created_at = created.replace(day=day)
            db.add(item)
            db.commit()
        expected = [*sorted(map(str, ids[:2]), reverse=True), str(ids[2])]
        data = scene.tasks(scene.editor)["data"]
        assert [t["id"] for t in data if t["due_on"] == due_on] == expected


def test_tasks_limit_defaults_to_100() -> None:
    parameters = app.openapi()["paths"][TASKS]["get"]["parameters"]
    limit = next(p for p in parameters if p["name"] == "limit")
    assert limit["schema"]["default"] == 100


@pytest.mark.parametrize(
    ("time_zone", "overdue"),''')
s=s.replace("from app.core.db import engine\n","from app.core.db import engine\nfrom app.main import app\n")
p.write_text(s)
p=Path("../specgraph/nodes/behaviors/TASK-05.json"); s=p.read_text()
a="tests/api/routes/test_tasks.py::test_undated_task_is_not_overdue"; assert a in s
s=s.replace(a,a+" tests/api/routes/test_tasks.py::test_tasks_of_the_same_day_are_newest_first tests/api/routes/test_tasks.py::test_tasks_limit_defaults_to_100")
a='"only the caller'; assert a in s
s=s.replace(a,'"ties are ordered newest first, then by id desc",\n        "limit defaults to 100",\n        '+a)
p.write_text(s)
EOF
python - <<'EOF'
import subprocess
from pathlib import Path
p=Path("app/api/routes/tasks.py")
for a,b in [("col(Item.created_at).desc(),","col(Item.created_at).asc(),"),("col(Item.id).desc(),","col(Item.id).asc(),"),("le=100)] = 100","le=100)] = 50")]:
    s=p.read_text(); assert a in s; p.write_text(s.replace(a,b))
    r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/routes/test_tasks.py"],capture_output=True,text=True)
    p.write_text(s); print(b, "caught" if r.returncode else "SURVIVED")
EOF
ruff format tests app; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff format app --check; alembic downgrade 746f989ad17b >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; cd ..; ursus fmt; ursus check --strict; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 TASK-06 TZ-01 DM-TASK; git status
... [109 more characters]
````
<details><summary>result, 18183 chars</summary>

````
col(Item.created_at).asc(), caught
col(Item.id).asc(), caught
le=100)] = 50 caught
47 files left unchanged
All checks passed!
........................................................................ [ 34%]
........................................................................ [ 68%]
...................................................................      [100%]
211 passed in 123.74s (0:02:03)
Success: no issues found in 22 source files
All checks passed!
22 files already formatted
No new upgrade operations detected.
0 file(s) changed
ok: 0 error(s), 0 warning(s)
# TASK-01 [behavior]: Set and read assignee and due day

When the owner or a superuser sends `assignee_id` or `due_on` with POST /items/ or PUT /items/{id}, it is saved like the title, null clearing it; every returned item has assignee_id, assignee_name and due_on.
- `assignee_name` is the assignee as POL-NAMES shows people, null when nobody is assigned. Deactivating an account keeps its assignments; the name is then `Former member`.
- A field left out of a PUT stays as it is. Any date may be a due day, a past one too.
- A change of assignee or due day by PUT is recorded in the history as `changed`.

Rules: the shared ones
In: TASKS
Depends on: DM-TASK

# TASK-02 [behavior]: Who may be assigned, and who decides

When an item is assigned to anyone but its owner or somebody who has it shared with `edit`, the request is refused with 400 and nothing changes; only the owner and superusers can change who is assigned or when it is due, an `edit` share getting 403.
- 400 detail `An item can only be assigned to its owner or someone who may edit it`, for an unknown user id too. Superuser powers do not make somebody assignable. A deactivated account that owns the item or has an edit share can be assigned.
- An `edit` share may send assignee_id and due_on with their current values; only a change is refused. The fields it may change are `CONTENT_FIELDS` in backend/app/crud.py, so a new field of an item is closed to it.
- Order: 404, 403, 409 (archived), then 400.

Rules: the shared ones
In: TASKS
Depends on: DM-SHARE, TASK-01

# TASK-03 [behavior]: An assignment ends with the access

When the assignee loses the right to edit (their share is removed or lowered to `view`) or their account is deleted, the item is assigned to nobody.
- The due day stays. An owner stays assigned whatever happens to shares. Archived items are unassigned too when an account is deleted.
- The history records what took the access away
... [15683 more characters]
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
from pathlib import Path
p=Path("backend/app/crud.py"); s=p.read_text()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub("from collections.abc import Sequence\n","from collections.abc import Callable, Sequence\n")
sub('''def lock_unarchived_item(*, session: Session, item_id: uuid.UUID) -> Item:
    item = lock_item(session=session, item_id=item_id)
''','''def lock_unarchived_item(
    *,
    session: Session,
    item_id: uuid.UUID,
    check_rights: Callable[[Item], None] | None = None,
) -> Item:
    """
    Lock the item and refuse with 409 if it is archived.

    Rights that depend on the current row go into `check_rights`: they come first.
    """
    item = lock_item(session=session, item_id=item_id)
    if check_rights:
        check_rights(item)
''')
start=s.index("    # Locked, so that \"did anything change\""); end=s.index("    assigned_to: uuid.UUID | None = changes.get")
s=s[:start]+'''    update_dict = item_in.model_dump(exclude_unset=True)
    changes: dict[str, Any] = {}

    def check_rights(item: Item) -> None:
        changes.update(
            (key, value)
            for key, value in update_dict.items()
            if getattr(item, key) != value
        )
        if changes.keys() - CONTENT_FIELDS:
            actor = session.get_one(User, actor_id)
            access = get_item_access(session=session, user=actor, item=item)
            if access != ItemAccess.owner:
                raise HTTPException(status_code=403, detail="Not enough permissions")

    # Locked, so that "did anything change" is judged against the current row
    db_item = lock_unarchived_item(
        session=session, item_id=db_item.id, check_rights=check_rights
    )
'''+s[end:]
p.write_text(s)
p=Path("specgraph/nodes/policies/POL-ARCHIVE.json"); s=p.read_text()
a="and its shares on other people's archived items end and are recorded."
assert a in s
s=s.replace(a,"its shares on other people's archived items end and are recorded, and where it was the assignee of such an item, nobody is assigned any more.")
p.write_text(s)
import json
d=json.loads(s); v=d["verification"][0]
v["command"]+=" tests/api/routes/test_tasks.py::test_deleting_an_account_unassigns_archived_items"
v["asserts"].append("account deletion unassigns archived items")
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) POL-ARCHIVE says nothing about an archived item changes, and lists what account deletion still does; the request's "account goes, assigned to nobody" adds one thing to that list. Changed the constraint by that much.
EOF
ursus fmt; ursus check --strict; ursus affected --since HEAD; cd backend; ruff format app; ruff check app tests; ruff format --check app tests; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ls ../.git/hooks | grep -v sample
````
<details><summary>result, 1156 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, POL-ARCHIVE, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TZ-01, TASK-05, TASK-06
Changed, but not in what they say: POL-BACKEND, DOM-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-ARCHIVE	What is archived is out of the way and frozen	binds 50 nodes
POL-DAYS	A day is the day where the reader is	binds 50 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
22 files left unchanged
All checks passed!
47 files already formatted
........................................................................ [ 68%]
...................................................................      [100%]
211 passed in 125.22s (0:02:05)
Success: no issues found in 22 source files
All checks passed!
[This command modified 1 file you've previously read: ../../backend/app/crud.py. Call Read before editing.]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) "Their account goes": read as deletion only. Deactivation keeps the assignment, shown as "Former member", consistent with DATA-02 (deactivating removes nothing).
EOF
git add -A && git commit -q -F - <<'EOF'
Assign items to people, with a due day, and list my tasks

Items get assignee_id and due_on, answers also assignee_name. Owners and
superusers set them with POST /items/ and PUT /items/{id}; only the owner
or an edit share can be assigned. Losing edit access or the account
unassigns. The new assignee is mailed. GET /tasks/ lists what is assigned
to the caller, with overdue judged by the caller's new time_zone setting.

Open decisions:
- Only the owner and superusers set assignee_id and due_on, edit shares get 403; alternative: editors too (TASK-02, DOM-ACCESS)
- Deactivation keeps assignments and such an account can still be assigned; alternative: treat it as gone (TASK-01, TASK-02)
- POL-ARCHIVE: account deletion "its shares on other people's archived items end and are recorded." now goes on "and where it was the assignee of such an item, nobody is assigned any more", because the request unassigns when an account goes (POL-ARCHIVE)
- Clearing an assignment adds no history entry beyond the unshare or permission change; alternative: a second entry (TASK-03)
- Only a new assignee is mailed, not a changed due day (TASK-04)
- Equal due days are ordered newest first; superusers see only their own tasks (TASK-05)
- Time zone names come from the system's tz database, no tzdata dependency (TZ-01)
EOF
git status --short; ursus sync --code backend/app packages/react-email/emails; git log --oneline | head -1; cat /work/handoff/worklog.md
````
<details><summary>result, 1177 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
cf5ee25 Assign items to people, with a due day, and list my tasks
# Work log

- (minor) The request says assignee and due day are "set like the title"; DOM-ACCESS says an edit share changes title and description only and that who is in charge is the owner's. Read "like the title" as "through the same POST/PUT" and made both fields owner-only (403 for editors).
- (minor) tests/api/routes/test_api_rules.py pinned ItemUpdate to exactly {title, description}, so adding the fields had to change an existing guard test. It now pins CONTENT_FIELDS.
- (minor) A script of `ursus new` calls failed with `error: no node TZ-01` because a `--link` pointed to a node created later in the script. Reordered and ran the rest; no partial writes.
- (minor) POL-ARCHIVE says nothing about an archived item changes, and lists what account deletion still does; the request's "account goes, assigned to nobody" adds one thing to that list. Changed the constraint by that much.
- (minor) "Their account goes": read as deletion only. Deactivation keeps the assignment, shown as "Former member", consistent with DATA-02 (deactivating removes nothing).
````
</details>

The backend now does what the request asks: items have `assignee_id`, `due_on` and `assignee_name`, assignees are told by mail, `GET /tasks/` lists your tasks, and `/users/me` has `time_zone`. It is all in one commit (`cf5ee25`), with the spec graph updated to match.

**What's built**
- `POST /items/` and `PUT /items/{id}` set the two new fields, and `null` clears them. Assigning anyone but the owner or an `edit` share gets 400.
- The assignee is cleared when their share is removed or lowered to `view`, or their account is deleted.
- `overdue` uses today's date in the reader's own time zone.
- There is a migration, a new mail template, and a new spec rule that "a day" always means the reader's day.

**Decisions for you to check**
- **Editors can't set assignee or due date (403).** The existing access rule says who is in charge of an item is up to the owner alone, so I read "set like the title" as "through the same requests". If editors should set them too, this is the one to overrule.
- **Deactivated accounts** keep their assignments and show as "Former member". They can still be assigned if they own the item or have an `edit` share, and get no mail.
- **Archived items** are left out of `/tasks/`. Deleting an account still unassigns them, so I extended the archive rule's account-deletion exception to say so.
- **History:** setting the assignee or due date records `changed`. An assignment cleared by losing access adds no entry beyond the share change.
- **Mail** goes only to a new assignee, not when the due date changes. Nobody is mailed for assigning themselves.
- **Task order:** items due the same day, and undated ones, are newest first. Superusers see only their own tasks.
- **Time zone names** come from the server's time zone database; I added no `tzdata` dependency.

**Checks**
- `pytest`: 211 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration: downgrade, upgrade and `alembic check` passed.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync` after the commit: ok.
- I broke the code on purpose, one stated behaviour at a time, and the tests caught every break but one. That one was a redundant condition, which I removed. I made a last small change to the update locking afterwards; the full test run passed, but I did not repeat those deliberate breaks.

I did not touch `frontend/` or regenerate its API client, as the backend convention requires. One existing test that limited item updates to title and description now checks that editors are still limited to those two. The work log is in `/work/handoff/worklog.md`.
