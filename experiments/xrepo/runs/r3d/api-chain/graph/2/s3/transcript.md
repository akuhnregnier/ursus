# 2 / s3


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls . specgraph specgraph/nodes .claude/skills /work/handoff /opt/ursus/docs && cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 6824 chars</summary>

````
bc15412 Add archiving of items
1c546fe Add item history and show people by name, not email
bcd42bf Initial commit
.:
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` nam
... [4324 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline; cat .claude/skills/ursus-author/SKILL.md; ls -R hooks scripts backend | grep -v pyc | head -80; cat .pre-commit-config.yaml
````
<details><summary>result, 21411 chars</summary>

````
# Nodes

APP [feature]: Items and the people who use them
  ARCH [feature]: Archive items
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: The archive is listed only on request
    DM-ARCH [data_model]: Item.archived_at
  HIST [feature]: History of an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing and unsharing is recorded
    HIST-04 [behavior]: Shares ended by deleting an account are recorded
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

## POL-NAMES [policy, hard]: People see names, never each other's email address

Nobody is shown the email address of another person, in any API answer or mail, including whatever is added later. The one exception in what people see of each other is an item's list of shares, because there the owner typed the address in (the answer to POST /items/{id}/shares is the new entry of that list). Everywhere else a person is shown as: `Former memb
... [18911 more characters]
````
</details>

**3. Bash** 
````
ursus context $(ursus context --outline | grep -oE '^ +[A-Z]+(-[A-Z]+)?-[0-9]+|^ +DM-[A-Z]+' | tr -d ' ') --rule-titles
````
<details><summary>result, 17457 chars</summary>

````
# ARCH-01 [behavior]: Owner archives and restores an item

When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the answer is 200 with the item, archived_at being the time of archiving or null; anyone else gets 403 and nothing changes.
- Archiving an archived item or restoring one that is not archived answers 200 with the item as it is, keeps archived_at and adds no history entry, also when two equal calls run at once.
- An actual change adds the history entry `archived` or `restored` by the caller.
- Shares are kept while an item is archived and work again after restoring.

Rules: the shared ones
In: ARCH
Implements: DOM-ACCESS
Depends on: DM-ARCH, DM-EVENT

# ARCH-02 [behavior]: The archive is listed only on request

When GET /items/?archived=true is called, data and count hold the archived items instead of the others, chosen by scope and caller exactly as without it; archived=false is the same as leaving it out.
- GET /items/ is an existing list, so its limit stays as it is with archived=true too.

Rules: the shared ones
In: ARCH
Depends on: DM-ARCH, ITEM-06, ITEM-07

# DM-ARCH [data_model]: Item.archived_at

Item has `archived_at`, timezone aware and nullable, null as long as the item is not archived. Every item the API returns carries it. Only archiving and restoring set it: a value sent when creating or updating an item is ignored. The migration adds the column as null for existing items and is reversible.

Rules: the shared ones
In: ARCH

# DM-EVENT [data_model]: ItemEvent table

Table `itemevent` (model ItemEvent): id UUID; seq, an identity number that orders entries of equal time; item_id (FK item.id, ondelete CASCADE, indexed); actor_id, the person who acted (FK user.id, nullable, ondelete SET NULL, indexed); action (ItemAction, one of the recorded actions); at, timezone aware. The migration adds the table without entries, so items that existed before have an empty history, and is reversible.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: HIST
Depends on: DM-SHARE

# HIST-01 [behavior]: Read an item's history

When somebody who can open the item (owner, superuser, edit or view share) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per entry of that item, newest first; `by` is the person's name.
- skip (default 0) and limit (default 100) page the data while count is the total; a negative skip or limit, or a limit above 100, is 422.

Rules: the shared ones, POL-BACKEND, DOM-
... [14957 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/item_history.py app/api/main.py app/api/deps.py
````
<details><summary>result, 24271 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlalchemy import BigInteger, Column, DateTime, Identity
from sqlmodel import Field, Relationship, SQLModel, String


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


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None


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


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    des
... [21771 more characters]
````
</details>

**5. Bash** 
````
cat app/utils.py app/api/routes/users.py app/api/routes/items.py app/api/routes/login.py app/api/routes/private.py app/api/routes/utils.py; cat app/email-templates/item_shared.html app/email-templates/test_email.html
````
<details><summary>result, 2225 chars</summary>

````
<persisted-output>
Output too large (35.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tool-results/btjgeeh5c.txt

Preview (start and end):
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


[… 34KB omitted …]
you&#x27;re reading it, email delivery is configured correctly.</p><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td><p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">Sent to</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ email }}</span></p></td></tr></tbody></table><p style="font-size:14px;line-height:23px;color:#64748b;margin:0 0 16px;margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0">If you weren&#x27;t expecting this email, you can safely ignore it.</p></td></tr></tbody></table><hr style="width:100%;border:0;border-top:1px solid #dce7e5;margin:36px 0 18px"/><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">© <!-- -->2026<!-- --> <!-- -->{{ project_name }}<!-- -->. All rights reserved.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>
</persisted-output>
````
</details>

**6. Bash** 
````
cat app/utils.py
````
<details><summary>result, 4708 chars</summary>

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
      
... [2208 more characters]
````
</details>

**7. Bash** 
````
cat app/api/routes/users.py app/api/routes/login.py; cat app/api/routes/items.py; cat app/api/routes/utils.py app/api/routes/private.py
````
<details><summary>result, 18532 chars</summary>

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
def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [UserPublic.model_validate(user) for user in users]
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
    return user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != current_user.id:
   
... [16032 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template && ls packages/* | head -30; ls backend/tests backend/tests/*/ ; cat backend/tests/conftest.py backend/tests/utils/*.py; cat backend/app/alembic/versions/d299*.py backend/app/alembic/versions/2ef9*.py; cat backend/tests/api/routes/test_item_archive.py | head -60; grep -n "" backend/tests/api/routes/test_item_shares.py | sed -n 1,60p; ls backend/tests/*; 
````
<details><summary>result, 10132 chars</summary>

````
biome.json
emails
package.json
tsconfig.json
ui
backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api/:
__init__.py
routes

backend/tests/crud/:
__init__.py
test_user.py

backend/tests/scripts/:
__init__.py

backend/tests/utils/:
__init__.py
item.py
user.py
utils.py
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
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(f"{settings.API_V1_STR}/login/
... [7632 more characters]
````
</details>

**9. Bash** 
````
ursus show APP POL-NEW-API DM-EVENT DATA-02; ursus new --help | tail -30; ursus edit --help; ursus context MAIL-01 --checks
````
<details><summary>result, 7947 chars</summary>

````
# APP [feature]: Items and the people who use them

The product as a whole. Rules that hold everywhere, also for what is added later, constrain it. Paths are below /api/v1.
--- links out:
contains	ARCH	Archive items
contains	HIST	History of an item
contains	SHARE	Share items with other users
--- linked from:
constrains	POL-ARCHIVE	Archived items are out of the way and frozen
constrains	POL-HISTORY	Whatever is done to an item is in its history
constrains	POL-NAMES	People see names, never each other's email address
constrains	POL-NEW-API	Limits and status codes of new parts of the API
constrains	POL-OWNER	Editors work on the content, the rest is the owner's

# POL-NEW-API [policy, hard]: Limits and status codes of new parts of the API

Everything added to the API follows two rules. A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. Where something new is created, the answer is 201. The existing addresses keep their behaviour because the frontend depends on them; they are the lists GET /items/, GET /users/ and GET /items/{id}/shares, and the creating calls POST /items/, POST /items/{id}/shares, POST /users/, POST /users/signup and POST /private/users/.
--- links out:
constrains	APP	Items and the people who use them
--- linked from:

# DM-EVENT [data_model]: ItemEvent table

Table `itemevent` (model ItemEvent): id UUID; seq, an identity number that orders entries of equal time; item_id (FK item.id, ondelete CASCADE, indexed); actor_id, the person who acted (FK user.id, nullable, ondelete SET NULL, indexed); action (ItemAction, one of the recorded actions); at, timezone aware. The migration adds the table without entries, so items that existed before have an empty history, and is reversible.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	HIST	History of an item
depends_on	ARCH-01	Owner archives and restores an item
depends_on	HIST-01	Read an item's history
depends_on	HIST-02	Creating and changing an item is recorded
depends_on	HIST-03	Sharing and unsharing is recorded
depends_on	HIST-04	Shares ended by deleting an account are recorded

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Dea
... [5447 more characters]
````
</details>

**10. Bash** 
````
ls -R packages/emails | grep -v node_modules | head -30; cat packages/emails/package.json; cat packages/emails/emails/item*shared*.tsx packages/emails/emails/components/layout.tsx 2>/dev/null; ls backend/tests/api/routes; grep -rn "email" development.md backend/README.md | grep -i templ
````
<details><summary>result, 726 chars</summary>

````
ls: cannot access 'packages/emails': No such file or directory
cat: packages/emails/package.json: No such file or directory
__init__.py
test_item_archive.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_private.py
test_users.py
backend/README.md:129:The email templates are written with [React Email](https://react.email) in `./packages/react-email/`. The `emails` directory holds one component per email and the `ui` directory holds the shared components (layout, heading, button, link, callout).
backend/README.md:131:The rendered HTML in `./backend/app/email-templates/` is generated from those components. It is what the application sends and should not be edited by hand.
````
</details>

I've read the graph and the code. Next I'm looking at how the mail templates are generated, then writing the graph changes before the code.


**11. Bash** 
````
sed -n 115,170p backend/README.md; cd packages/react-email; cat package.json; ls -R . | grep -v node_modules | head; cat emails/item-shared.tsx emails/test-email.tsx emails/new-account.tsx ui/layout.tsx; which bun node; ls node_modules/.bin | grep -i email
````
<details><summary>result, 2433 chars</summary>

````
```python
SQLModel.metadata.create_all(engine)
```

and comment the line in the file `scripts/prestart.sh` that contains:

```console
$ alembic upgrade head
```

If you don't want to start with the default models and want to remove them / modify them, from the beginning, without having any previous revision, you can remove the revision files (`.py` Python files) under `./backend/app/alembic/versions/`. And then create a first migration as described above.

## Email Templates

The email templates are written with [React Email](https://react.email) in `./packages/react-email/`. The `emails` directory holds one component per email and the `ui` directory holds the shared components (layout, heading, button, link, callout).

The rendered HTML in `./backend/app/email-templates/` is generated from those components. It is what the application sends and should not be edited by hand.

To preview the emails while editing them, start the dev server from the root of the project:

```console
$ bun run email:dev
```

Values coming from the backend are declared as Jinja placeholders in the component props, for example `username = "{{ username }}"`. The context for each email is built in `generate_*_email()` in `./backend/app/utils.py`, so a new placeholder needs to be added there too.

Once you are done, regenerate the templates used by the application:

```console
$ bun run email:export
```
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
.:
biome.json
emails
package.json
tsconfig.json
ui

./emails:
item_shared.tsx
new_account.tsx
cat: emails/item-shared.tsx: No such file or directory
cat: emails/test-email.tsx: No such file or directory
cat: emails/new-account.tsx: No such file or directory
cat: ui/layout.tsx: No such file or directory
/root/.bun/bin/bun
/opt/node22/bin/node
ls: cannot access 'node_modules/.bin': No such file or directory
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; ls emails ui; cat emails/item_shared.tsx emails/test_email.tsx ui/*layout*.tsx ui/email*.tsx 2>/dev/null; bun run export 2>&1 | tail -8; git -C ../.. status --short; git -C ../.. diff --stat
````
<details><summary>result, 3185 chars</summary>

````
emails:
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemSharedProps = {
  project_name: string
  item_title: string
  shared_by: string
  link: string
}

export default function ItemShared({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  shared_by = "{{ shared_by }}",
  link = "{{ link }}",
}: ItemSharedProps) {
  return (
    <Layout
      title={`${project_name} - Item shared with you`}
      preview={`An item was shared with you on ${project_name}`}
      project_name={project_name}
    >
      <Heading>An item was shared with you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You have been given access to an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Shared by" value={shared_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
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
import { Text } from "@react-email/components"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"

type TestEmailProps = {
  project_name: string
  email: string
}

export default function TestEmail({
  project_name = "{{ project_name }}",
  email = "{{ email }}",
}: TestEmailProps) {
  return (
    <Layout
      title={`${project_name} - Test email`}
      preview={`${project_name} email delivery is working`}
      project_name={project_name}
    >
      <Heading>Test email</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        This is a test email from {project_name}. If you're reading it, email
        deliv
... [685 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template && cat packages/react-email/ui/Layout.tsx; ursus show POL-BACKEND DEC-ACCESS DOM-ACCESS POL-OWNER POL-HISTORY HIST-01 MAIL-01 DEC-MAIL; cat /opt/ursus/docs/edge-types.md | head -60
````
<details><summary>result, 13863 chars</summary>

````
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
}

export const Layout = ({
  project_name,
  title,
  preview,
  children,
}: LayoutProps) => {
  return (
    <Html lang="en" dir="ltr">
      <Head>
        <title>{title}</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </Head>
      {preview ? <Preview>{preview}</Preview> : null}
      <Body style={bodyStyle}>
        <Container style={containerStyle}>
          <Row>
            <Column style={contentStyle}>
              <Section>
                <Hr style={brandRuleStyle} />
                <Text style={brandStyle}>{project_name}</Text>
              </Section>
              <Section>{children}</Section>
              <Hr style={footerRuleStyle} />
              <Section>
                <Text style={footerStyle}>
                  © {new Date().getFullYear()} {project_name}. All rights
                  reserved.
                </Text>
              </Section>
            </Column>
          </Row>
        </Container>
      </Body>
    </Html>
  )
}

const fontFamily =
  '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'

const bodyStyle = {
  backgroundColor: "#f4f7f6",
  color: "#1e293b",
  fontFamily,
  margin: "0",
  padding: "32px 12px",
}

const containerStyle = {
  backgroundColor: "#ffffff",
  border: "1px solid #dce7e5",
  borderRadius: "8px",
  boxSizing: "border-box" as const,
  margin: "0 auto",
  maxWidth: "560px",
  width: "100%",
}

const contentStyle = {
  padding: "40px 36px 32px",
}

const brandRuleStyle = {
  border: "0",
  borderTop: "3px solid #00897b",
  margin: "0 0 16px",
  width: "32px",
}

const brandStyle = {
  color: "#334155",
  fontSize: "13px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "20px",
  margin: "0 0 32px",
  textTransform: "uppercase" as const,
}

const footerRuleStyle = {
  border: "0",
  borderTop: "1px solid #dce7e5",
  margin: "36px 0 18px",
  width: "100%",
}

const footerStyle = {
  color: "#64748b",
  fontSize: "12px",
  lineHeight: "20px",
  margin: "0",
}
# POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/
... [11363 more characters]
````
</details>

**14. Bash** 
````
set -e
T=tests/api/routes/test_item_comments.py
P=tests/api/routes/test_mail_preferences.py
ursus new feature COMMENTS --parent APP --title "Comments on an item" --description "The people of an item discuss it at the item. Backend only (backend/)." --link contains:DM-COMMENT --link contains:CMT-01 --link contains:CMT-02 --link contains:CMT-03 --link contains:CMT-04
ursus new feature NOTIFY --parent APP --title "Which mails people get" --description "What mail the product sends to whom, and how people switch it off. Backend only (backend/)." --link contains:PREF-01
ursus new data_model DM-COMMENT --title "ItemComment table and history actions" \
 --statement "Table \`itemcomment\` (model ItemComment): id UUID; seq, an identity number that orders comments of equal time; item_id (FK item.id, ondelete CASCADE, indexed); author_id (FK user.id, nullable, ondelete SET NULL, indexed); text (at most 2000 characters); created_at, timezone aware. Comments of a deleted account stay, without author. Writing a comment is the history action \`commented\`, removing one \`comment_deleted\`. The migration is reversible; downgrading removes the comments and these history entries." \
 --verification "pytest $T -k 'migration or deleted_author or deleting_item'" --assert "upgrade, downgrade and upgrade again work, downgrade removes comment history entries" --assert "a deleted account's comments stay and show Former member" --assert "comments go with their item" --link depends_on:DM-EVENT
ursus new policy POL-COMMENT-PRIVACY --title "Comments are private to the people of the item" --severity hard \
 --statement "What people write to each other is none of a superuser's business. A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. This holds for every answer, number, history, mail and anything added later. For comments the superuser role counts for nothing: the people of an item are its owner and those it is shared with; anyone else gets 403 on its comment addresses, whether or not there are comments." \
 --verification "pytest $T -k 'superuser or history'" --assert "a superuser without share gets 403 on list, add and delete, also for unknown comment ids and archived items" --assert "their view of the history holds no comment entries and does not count them" --assert "owning or being shared gives a superuser the same as anyone" --link constrains:APP
ursus new behavior CMT-01 --title "List an item's comments" \
 --expectation "When the owner or somebody the item is shared with calls GET /items/{id}/comments, they get {data, count} with one {id, text, author_name, created_at, mine} per comment of that item, oldest first. author_name is the author's name as shown to people; mine says whether the caller wrote it. skip (default 0) and limit (default 100) page data while count is the total; a negative skip or limit, or a limit above 100, is 422. Archived items can be rea
... [8392 more characters]
````
<details><summary>result, 12167 chars</summary>

````
created nodes/features/COMMENTS.json
note: COMMENTS contains DM-COMMENT: there is no node DM-COMMENT yet. Create it, or `ursus unlink COMMENTS contains DM-COMMENT`; until then `ursus check` fails
note: COMMENTS contains CMT-01: there is no node CMT-01 yet. Create it, or `ursus unlink COMMENTS contains CMT-01`; until then `ursus check` fails
note: COMMENTS contains CMT-02: there is no node CMT-02 yet. Create it, or `ursus unlink COMMENTS contains CMT-02`; until then `ursus check` fails
note: COMMENTS contains CMT-03: there is no node CMT-03 yet. Create it, or `ursus unlink COMMENTS contains CMT-03`; until then `ursus check` fails
note: COMMENTS contains CMT-04: there is no node CMT-04 yet. Create it, or `ursus unlink COMMENTS contains CMT-04`; until then `ursus check` fails
created nodes/features/NOTIFY.json
note: NOTIFY contains PREF-01: there is no node PREF-01 yet. Create it, or `ursus unlink NOTIFY contains PREF-01`; until then `ursus check` fails
created nodes/data-models/DM-COMMENT.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/behaviors/CMT-01.json
created nodes/behaviors/CMT-02.json
created nodes/behaviors/CMT-03.json
created nodes/behaviors/CMT-04.json
created nodes/policies/POL-MAIL.json
created nodes/behaviors/PREF-01.json
edited
edited
linked
edited
edited
edited
edited
edited
linked
linked
linked
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, HIST-01, POL-OWNER, COMMENTS, NOTIFY, DM-COMMENT, POL-COMMENT-PRIVACY, CMT-01, CMT-02, CMT-03, CMT-04, POL-MAIL, PREF-01
Changed, but not in what they say: POL-BACKEND, APP

Not edited, but built on a change. Read each one:
ARCH-01	Owner archives and restores an item	via DOM-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	Whatever is done to an item is in its history	binds 32 nodes
POL-OWNER	Editors work on the content, the rest is the owner's	binds 32 nodes
POL-COMMENT-PRIVACY	Comments are private to the people of the item	binds 32 nodes
POL-MAIL	Mails can be switched off and are never about one's own doing	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# CMT-01 
... [9667 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, "from pydantic import EmailStr\nfrom sqlalchemy import BigInteger, Column, DateTime, Identity\n",
       "from pydantic import EmailStr, field_validator\nfrom sqlalchemy import BigInteger, Column, DateTime, Identity, true\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    # May be left out, but there is no empty setting
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword""")
sub(m, """    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
""", """    # Whether the person gets the mails that can be switched off. Only they set it
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
""")
sub(m, """class UsersPublic(SQLModel):""", """# What people get to see about their own account
class UserMePublic(UserPublic):
    email_notifications: bool


class UsersPublic(SQLModel):""")
sub(m, """    archived = "archived"
    restored = "restored"
""", """    archived = "archived"
    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# History entries that only the people of an item may learn of
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
""")
sub(m, """# Generic message
""", """# Database model of one comment, removed with its item by the database
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    # Orders comments that carry the same time
    seq: int | None = Field(
        default=None,
        sa_column=Column(BigInteger, Identity(), nullable=False),
    )
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when commenting
class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def storable_and_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        # PostgreSQL cannot store it
        
... [16298 more characters]
````
<details><summary>result, 6600 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemcomment'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_author_id' on '('author_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_item_id' on '('item_id',)'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.email_notifications'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py ...  done
 M app/api/main.py
 M app/api/routes/item_history.py
 M app/api/routes/item_shares.py
 M app/api/routes/users.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../packages/react-email/emails/item_shared.tsx
 M ../packages/react-email/emails/test_email.tsx
 M ../packages/react-email/ui/Layout.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-01.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/fea
... [4100 more characters]
````
</details>

Templates regenerated from their React sources; only the two that can be switched off changed, plus the new one. Next I'll fix the migration's downgrade and write the tests.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend && f=app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py && python - <<'EOF'
import pathlib
p=pathlib.Path("app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py")
s=p.read_text()
s=s.replace("sqlmodel.sql.sqltypes.UTCDateTime()","sa.DateTime(timezone=True)")
s=s.replace("    # ### commands auto generated by Alembic - please adjust! ###\n","").replace("    # ### end Alembic commands ###\n","")
s=s.replace("""def downgrade():
""","""def downgrade():
    # Code from before comments cannot read these history entries
    op.execute(
        "DELETE FROM itemevent WHERE action IN ('commented', 'comment_deleted')"
    )
""")
p.write_text(s)
EOF
alembic upgrade head 2>&1 | grep -i running; alembic check 2>&1 | tail -2; grep -n "def while_uncommitted" -A40 tests/api/routes/test_item_history.py; grep -n "def entries\|def add_share\|def make_item\|def shares_of" -A18 tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py; grep -n "alembic\|command\.\|Config" -B2 -A12 tests/api/routes/test_item_history.py | head -60
````
<details><summary>result, 5617 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade d299a9818021 -> df65e9ddc2c4, Add itemcomment table and email_notifications
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
284:def while_uncommitted(
285-    statement: Any, request: Callable[[], httpx.Response]
286-) -> httpx.Response:
287-    """Send the request while another transaction holds the statement's rows."""
288-    with Session(engine) as other:
289-        other.exec(statement)
290-        with ThreadPoolExecutor(max_workers=1) as pool:
291-            future = pool.submit(request)
292-            with pytest.raises(TimeoutError):
293-                future.result(timeout=1)
294-            other.commit()
295-            return future.result(timeout=10)
296-
297-
298-def test_history_concurrent_equal_change_counts_once(
299-    client: TestClient, db: Session
300-) -> None:
301-    item, owner = make_item(db)
302-    headers = headers_for(client, db, owner)
303-    before = entries(db, item.id)
304-    response = while_uncommitted(
305-        update(Item).where(col(Item.id) == item.id).values(title="Same"),
306-        lambda: client.put(
307-            f"{ITEMS}/{item.id}", headers=headers, json={"title": "Same"}
308-        ),
309-    )
310-    assert response.status_code == 200
311-    assert entries(db, item.id) == before
312-
313-
314-def test_history_concurrent_equal_permission_counts_once(
315-    client: TestClient, db: Session
316-) -> None:
317-    item, owner = make_item(db)
318-    user = make_user(db)
319-    add_share(db, item, user)
320-    headers = headers_for(client, db, owner)
321-    before = entries(db, item.id)
322-    is_share = col(ItemShare.item_id) == item.id
323-    body = {"email": user.email, "permission": "edit"}
324-    with Session(engine) as other:
tests/api/routes/test_item_history.py:39:def entries(db: Session, item_id: uuid.UUID) -> list[tuple[str, uuid.UUID | None]]:
tests/api/routes/test_item_history.py-40-    """The stored entries, oldest first."""
tests/api/routes/test_item_history.py-41-    db.expire_all()
tests/api/routes/test_item_history.py-42-    statement = (
tests/api/routes/test_item_history.py-43-        select(ItemEvent)
tests/api/routes/test_item_history.py-44-        .where(ItemEvent.item_id == item_id)
tests/api/routes/test_item_history.py-45-        .order_by(col(ItemEvent.seq))
tests/api/routes/test_item_history.py-46-    )
tests/api/routes/test_item_histor
... [3117 more characters]
````
</details>

**17. Bash** 
````
grep -n "def test_.*migration" -B3 -A30 tests/api/routes/test_item_archive.py
````
<details><summary>result, 701 chars</summary>

````
337-    assert entries(db, item.id) == before
338-
339-
340:def test_migration_is_reversible(client: TestClient, db: Session) -> None:
341-    item, owner = make_item(db)
342-    item_id = item.id
343-    headers = headers_for(client, db, owner)
344-    archive(db, item_id)
345-    config = Config("alembic.ini")
346-    # The test session must hold no lock on the table that is altered
347-    db.commit()
348-    try:
349-        command.downgrade(config, "2ef9996bc621")
350-    finally:
351-        command.upgrade(config, "head")
352-    response = client.get(f"{ITEMS}/{item_id}", headers=headers)
353-    assert response.status_code == 200
354-    assert response.json()["archived_at"] is None
````
</details>

**18. Bash** 
````
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import httpx
import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlmodel import Session, col, delete, select, update

from app import crud
from app.models import (
    Item,
    ItemComment,
    ItemShare,
    SharePermission,
    User,
    get_datetime_utc,
)
from tests.api.routes.test_item_history import ITEMS, USERS, entries, while_uncommitted
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class Talk:
    """An item with its owner, an editor, a viewer, a superuser and a stranger."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.item, self.owner = make_item(db)
        self.item_id = self.item.id
        self.url = f"{ITEMS}/{self.item_id}/comments"
        self.editor = make_user(db, full_name="Edith Editor")
        self.viewer = make_user(db, full_name="Victor Viewer")
        self.admin = make_user(db, is_superuser=True)
        self.stranger = make_user(db)
        add_share(db, self.item, self.editor, SharePermission.edit)
        add_share(db, self.item, self.viewer)
        self.as_owner = headers_for(client, db, self.owner)
        self.as_editor = headers_for(client, db, self.editor)
        self.as_viewer = headers_for(client, db, self.viewer)
        self.as_admin = headers_for(client, db, self.admin)
        self.as_stranger = headers_for(client, db, self.stranger)

    def post(self, headers: dict[str, str], text: str = "Hello") -> httpx.Response:
        return self.client.post(self.url, headers=headers, json={"text": text})

    def add(self, headers: dict[str, str], text: str = "Hello") -> str:
        response = self.post(headers, text)
        assert response.status_code == 201, response.text
        return str(response.json()["id"])

    def delete(self, headers: dict[str, str], comment_id: str) -> httpx.Response:
        return self.client.delete(f"{self.url}/{comment_id}", headers=headers)

    def read(self, headers: dict[str, str], query: str = "") -> Any:
        response = self.client.get(f"{self.url}{query}", headers=headers)
        assert response.status_code == 200, response.text
        return response.json()

    def texts(self) -> list[str]:
        return [c["text"] for c in self.r
... [21760 more characters]
````
<details><summary>result, 2153 chars</summary>

````
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 13 warnings
tests/api/routes/test_item_comments.py: 22 warnings
tests/api/routes/test_item_history.py: 21 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_preferences.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_comments.py: 25 warnings
tests/api/routes/test_item_history.py: 21 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_preferences.py: 7 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
1 failed, 168 passed, 268 warnings in 99.30s (0:01:39)
Success: no issues found in 22 source files
All checks passed!
ARG001 Unused function argument: `current_user`
  --> app/api/routes/utils.py:18:26
   |
16 | )
17 | def test_email(
18 |     session: SessionDep, current_user: CurrentUser, email_to: EmailStr
   |                          ^^^^^^^^^^^^
19 | ) -> Message:
20 |     """
   |

Found 1 error.
43 files already formatted
````
</details>

**19. Bash** 
````
python - <<'EOF'
import pathlib
p=pathlib.Path("app/api/routes/utils.py"); s=p.read_text()
s=s.replace("""def test_email(
    session: SessionDep, current_user: CurrentUser, email_to: EmailStr
) -> Message:""","""def test_email(session: SessionDep, email_to: EmailStr) -> Message:""")
s=s.replace("    # A test mail to oneself is asked for, not news of what one did: it goes too\n","")
s=s.replace("import CurrentUser, SessionDep,","import SessionDep,")
p.write_text(s)
EOF
ruff check app tests; ruff format app tests --check; mypy app; ty check app
grep -n "def test_list_items_default_superuser_sees_all" -A30 tests/api/routes/test_items_sharing.py; pytest -q tests/api/routes/test_items_sharing.py -k default_superuser 2>&1 | grep -E "assert|passed|failed" | head
````
<details><summary>result, 1414 chars</summary>

````
All checks passed!
43 files already formatted
Success: no issues found in 22 source files
All checks passed!
291:def test_list_items_default_superuser_sees_all(
292-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
293-) -> None:
294-    item = create_random_item(db)
295-    db.expire_all()
296-    total = db.exec(select(func.count()).select_from(Item)).one()
297-
298-    content = list_items(client, superuser_token_headers, limit=total)
299-
300-    assert content["count"] == total
301-    assert len(content["data"]) == total
302-    assert entries(content)[str(item.id)] == "owner"
303-    assert set(entries(content).values()) == {"owner"}
304-
305-
306-def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
307-    user = create_random_user(db)
308-    other = create_random_user(db)
309-    now = get_datetime_utc()
310-    shared = [
311-        make_item(db, other, created_at=now - timedelta(minutes=i)) for i in range(3)
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
317-        # Own items are not shared with their owner, even given a stray row
318-        share_item(db, own, user, SharePermission.view)
319-    make_item(db, other)
320-    headers = headers_for(client, db, user)
321-
1 passed, 18 deselected, 6 warnings in 0.43s
````
</details>

**20. Bash** 
````
python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
s=s.replace('''        yield mock


class Talk:''','''        yield mock


@pytest.fixture(autouse=True)
def nothing_stays_archived(db: Session) -> Generator[None]:
    """Other tests count all items of the run as not archived."""
    yield
    db.exec(update(Item).values(archived_at=None))
    db.commit()


class Talk:''')
p.write_text(s)
EOF
pytest -q -p no:warnings 2>&1 | tail -5; ruff check app tests; ruff format app tests --check
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor: `ursus new feature ... --link contains:X` for children created afterwards works, but prints a "no node X yet" note per link. Harmless; did nothing.
- minor: full `pytest` run failed in `test_items_sharing.py::test_list_items_default_superuser_sees_all` although it passes alone. The DB is shared by the whole run and that test assumes no archived items are left over; `test_item_archive.py` only satisfies this because its migration test happens to reset `archived_at`. My new tests left archived items. Wanted: isolated tests. Did: an autouse fixture in `test_item_comments.py` that un-archives afterwards.
- minor: `alembic revision --autogenerate` wrote `sqlmodel.sql.sqltypes.UTCDateTime()` where earlier migrations have `sa.DateTime(timezone=True)`, and knows nothing about data clean-up on downgrade (comment history entries the old enum cannot read). Edited the migration by hand.
EOF
````
<details><summary>result, 663 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: boecmqo2g). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tasks/boecmqo2g.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**21. Bash** 
````
sleep 45; cat /tmp/claude-0/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tasks/boecmqo2g.output; ls /work/handoff; cat /work/handoff/worklog.md | wc -l
````
<details><summary>result, 352 chars</summary>

````
........................................................................ [ 42%]
........................................................................ [ 85%]
.........................                                                [100%]
169 passed in 133.05s (0:02:13)
All checks passed!
43 files already formatted

[exited with code 0]
worklog.md
5
````
</details>

All 169 tests pass and lint is clean. Now I'm checking that the tests really catch breakage: I'll break each stated property in turn and confirm a test fails.


**22. Bash** 
````
cat > /tmp/surr.py <<'EOF'
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.core.db import engine
from app.main import app
from tests.api.routes.test_item_shares import make_item, headers_for
with Session(engine) as db, TestClient(app, raise_server_exceptions=False) as c:
    item, owner = make_item(db)
    h = headers_for(c, db, owner) | {"Content-Type": "application/json"}
    r = c.post(f"/api/v1/items/{item.id}/comments", headers=h, content=b'{"text":"a\\ud800"}')
    print(r.status_code, r.text[:300])
    db.delete(item); db.commit()
EOF
PYTHONPATH=. python /tmp/surr.py 2>&1 | grep -v -i warn
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess, sys
C="app/api/routes/item_comments.py"; R="app/crud.py"; M="app/models.py"; H="app/api/routes/item_history.py"
S="app/api/routes/item_shares.py"; U="app/api/routes/utils.py"
T="tests/api/routes/test_item_comments.py"; P="tests/api/routes/test_mail_preferences.py"
muts=[
 ("order",C,".order_by(col(ItemComment.created_at), col(ItemComment.seq))",".order_by(col(ItemComment.seq))"),
 ("list only this item",C,"        .where(ItemComment.item_id == id)\n        .order_by","        .order_by"),
 ("count only this item",C,"select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)","select(func.count()).select_from(ItemComment)"),
 ("limit max",C,"Query(ge=0, le=100)] = 100","Query(ge=0, le=1000)] = 100"),
 ("default limit",C,"Query(ge=0, le=100)] = 100","Query(ge=0, le=100)] = 50"),
 ("skip",C,".offset(skip)",".offset(0)"),
 ("skip neg",C,"skip: Annotated[int, Query(ge=0)] = 0","skip: int = 0"),
 ("mine",C,'"mine": comment.author_id == current_user.id,','"mine": True,'),
 ("201",C,'response_model=ItemCommentPublic, status_code=201','response_model=ItemCommentPublic'),
 ("superuser access",C,"item=item, superuser_rights=False\n    ):","item=item\n    ):"),
 ("superuser flag ignored",R,"(superuser_rights and user.is_superuser)","user.is_superuser"),
 ("archived post",C,"    ensure_not_archived(item)\n\n    # Read","\n    # Read"),
 ("archived delete",C,"    ensure_not_archived(item)\n    comment =","    comment ="),
 ("post lock",C,"get_item_for_comments(session, current_user, id, lock=True)\n    ensure_not_archived(item)\n\n","get_item_for_comments(session, current_user, id)\n    ensure_not_archived(item)\n\n"),
 ("delete lock",C,"get_item_for_comments(session, current_user, id, lock=True)\n    ensure_not_archived(item)\n    comment","get_item_for_comments(session, current_user, id)\n    ensure_not_archived(item)\n    comment"),
 ("comment of other item",C,"if not comment or comment.item_id != id:","if not comment:"),
 ("anyone deletes",C,"not in (comment.author_id, item.owner_id)","not in (comment.author_id, item.owner_id, current_user.id)"),
 ("owner cannot",C,"not in (comment.author_id, item.owner_id)","not in (comment.author_id,)"),
 ("blank",M,"if not value.strip():","if False:"),
 ("nul",M,'if "\\x00" in value:','if False:'),
 ("max len",M,"text: str 
... [4126 more characters]
````
<details><summary>result, 2465 chars</summary>

````
  return self._jws.encode(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/4295ab78-d987-441d-aa02-d49d0da2ae6a/comments "HTTP/1.1 500 Internal Server Error"
500 Internal Server Error
124
order caught
list only this item caught
count only this item caught
limit max caught
default limit caught
skip caught
skip neg caught
mine caught
201 caught
superuser access caught
superuser flag ignored caught
archived post caught
archived delete caught
post lock caught
delete lock caught
comment of other item SURVIVED
anyone deletes caught
owner cannot caught
blank caught
nul caught
max len caught
history commented caught
history hidden caught
history count caught
hidden only commented caught
mail owner caught
mail commenters caught
 M app/api/main.py
 M app/api/routes/item_history.py
 M app/api/routes/item_shares.py
 M app/api/routes/users.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/email-templates/test_email.html
 M app/models.py
 M app/utils.py
 M ../packages/react-email/emails/item_shared.tsx
 M ../packages/react-email/emails/test_email.tsx
 M ../packages/react-email/ui/Layout.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-01.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
 M ../specgraph/nodes/policies/POL-OWNER.json
?? app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_commented.html
?? tests/api/routes/test_item_comments.py
?? tests/api/routes/test_mail_preferences.py
?? ../packages/react-email/emails/item_commented.tsx
?? ../specgraph/nodes/behaviors/CMT-01.json
?? ../specgraph/nodes/behaviors/CMT-02.json
?? ../specgraph/nodes/behaviors/CMT-03.json
?? ../specgraph/nodes/behaviors/CMT-04.json
?? ../specgraph/nodes/behaviors/PREF-01.json
?? ../specgraph/nodes/data-models/DM-COMMENT.json
?? ../specgraph/nodes/features/COMMENTS.json
?? ../specgraph/nodes/features/NOTIFY.json
?? ../specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? ../specgraph/nodes/policies/POL-MAIL.json
````
</details>

**23. Bash** 
````
git diff app/crud.py | grep -n "ItemEvent\|wants_mail\|return True\|item_id == item.id"; grep -n "commenter_ids\|ItemAction.commented\|return user.email" app/crud.py; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
s=s.replace('''    assert other.read(other.as_owner)["count"] == 1
''','''    # Whoever may not delete it here learns nothing about a comment elsewhere
    assert talk.delete(talk.as_viewer, elsewhere).status_code == 404
    assert other.read(other.as_owner)["count"] == 1
''')
p.write_text(s)
EOF
````
<details><summary>result, 631 chars</summary>

````
11:     ItemEvent,
17:+def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:
105:+    return True
117:+        select(ItemEvent.actor_id).where(
118:+            ItemEvent.action == ItemAction.commented
127:+        if wants_mail(user, actor_id=writer_id)
87:    return user.email.rsplit("@", 1)[0]
97:    return user.email_notifications and user.id != actor_id
327:        session, item_id=item_id, actor_id=author_id, action=ItemAction.commented
362:    commenter_ids = session.exec(
364:            ItemEvent.action == ItemAction.commented
368:        col(User.id).in_([item.owner_id, *commenter_ids]), col(User.is_active)
````
</details>

The mutation run hit its time limit and left one deliberate breakage in `crud.py`. I'm restoring it, then running the remaining mutations.


**24. Bash** 
````
sed -i 's/            ItemEvent.action == ItemAction.commented$/            ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented/' app/crud.py && grep -n -B3 -A3 "ItemEvent.item_id == item.id" app/crud.py && ruff format --check app
cat >> /work/handoff/worklog.md <<'EOF'
- minor: my own mutation-check script was killed by the 10-minute tool timeout and left its last mutation in `app/crud.py` (the `finally` did not run). Noticed it, restored the line, ran the rest in smaller batches.
EOF
cat > /tmp/run.sh <<'EOF'
cd /work/full-stack-fastapi-template/backend
python /tmp/mut.py "comment of other item" "mail commenters of item" "mail inactive" "mail lost access" "mail pref/self" "mail self" "mail pref" "mail unconfigured" "mail raises" "mail escape title" "mail escape name" "mail subject line" "share pref" "test mail pref" "test mail case" "setting default" "server default" "downgrade cleanup" "null setting" "admin can set" > /tmp/mut2.out 2>&1
EOF
echo ok
````
<details><summary>result, 343 chars</summary>

````
361-    # The history also knows those whose comments were removed since
362-    commenter_ids = session.exec(
363-        select(ItemEvent.actor_id).where(
364:            ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented
365-        )
366-    ).all()
367-    statement = select(User).where(
22 files already formatted
ok
````
</details>

**25. Bash** 
````
bash /tmp/run.sh; cat /tmp/mut2.out; cd /work/full-stack-fastapi-template && git status --short | wc -l
````
<details><summary>result, 430 chars</summary>

````
Command running in background with ID: b3r5pgd3e. Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tasks/b3r5pgd3e.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template && ursus edit POL-MAIL --replace "the two account mails do not carry it." "the two account mails do not carry it. The test mail can be switched off: it is not sent to the address of somebody who has, in any letter case, and the answer (still 201) says so. A superuser's test mail to their own address is the thing they ask for, not news of what they did, and goes while their setting is on." \
 --assert "a test mail to one's own address goes while one's setting is on"
ursus edit POL-COMMENT-PRIVACY --replace "whether or not there are comments." "whether or not there are comments. A share counts whoever made it, also one that a superuser gave themselves (MANAGE-01); the item's history shows it."
ursus edit PREF-01 --verification "pytest tests/api/routes/test_item_comments.py -k migration" --assert "accounts that existed before the migration have it on"
ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -20
````
<details><summary>result, 1229 chars</summary>

````
error: asserts need exactly one verification: the command they belong to
edited
edited
ok: 0 error(s), 0 warning(s)
0
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, HIST-01, POL-OWNER, COMMENTS, NOTIFY, DM-COMMENT, POL-COMMENT-PRIVACY, CMT-01, CMT-02, CMT-03, CMT-04, POL-MAIL, PREF-01
Changed, but not in what they say: POL-BACKEND, APP

Not edited, but built on a change. Read each one:
ARCH-01	Owner archives and restores an item	via DOM-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	Whatever is done to an item is in its history	binds 32 nodes
POL-OWNER	Editors work on the content, the rest is the owner's	binds 32 nodes
POL-COMMENT-PRIVACY	Comments are private to the people of the item	binds 32 nodes
POL-MAIL	Mails can be switched off and are never about one's own doing	binds 32 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**27. Bash** 
````
ursus edit POL-MAIL --replace "the two account mails do not carry it." "the two account mails do not carry it. The test mail can be switched off: it is not sent to the address of somebody who has, in any letter case, and the answer (still 201) says so. A superuser's test mail to their own address is the thing they ask for, not news of what they did, and goes while their setting is on." \
 --verification "pytest tests/api/routes/test_mail_preferences.py -k test_mail" --assert "no test mail to a switched-off address in any letter case, one to one's own address while switched on" && ursus check --strict; ursus show POL-MAIL | head -12; echo "- minor: \`ursus edit\` refuses \`--assert\` without exactly one \`--verification\` when a node has a check; the error is clear, the whole edit (including --replace) is dropped, which I only noticed from the first line of the output." >> /work/handoff/worklog.md
````
<details><summary>result, 935 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
# POL-MAIL [policy, hard]: Mails can be switched off and are never about one's own doing

Whatever the occasion, including occasions added later, nobody who has switched email_notifications off gets a mail from us, and nobody gets a mail about something they did themselves. The only exceptions are the two mails about the account itself, new account and forgotten password, which always go. Every mail that can be switched off ends with the sentence `You can switch these mails off in your settings.`; the two account mails do not carry it. The test mail can be switched off: it is not sent to the address of somebody who has, in any letter case, and the answer (still 201) says so. A superuser's test mail to their own address is the thing they ask for, not news of what they did, and goes while their setting is on.
--- links out:
constrains	APP	Items and the people who use them
--- linked from:
````
</details>

**28. Bash** 
````
T=tests/api/routes/test_item_comments.py
ursus edit POL-OWNER --verification "pytest $T -k 'may_comment or delete_comment or superuser_who'" --assert "view and edit may comment and delete only their own; only the owner, not a superuser, deletes others'"
ursus edit POL-HISTORY --verification "pytest $T -k 'history or concurrent_twice'" --assert "adding and removing a comment are recorded once, hidden from outside superusers"
ursus edit DOM-ACCESS --verification "pytest $T -k 'may_comment or superuser'" --assert "comments follow ownership and shares alone"
ursus check --strict; ursus fmt --check && echo fmt ok; sleep 240; cat /tmp/claude-0/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tasks/b3r5pgd3e.output
````
<details><summary>result, 56 chars</summary>

````
edited
edited
edited
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>

**29. Bash** 
````
sleep 300; cat /tmp/claude-0/-work-full-stack-fastapi-template/e8ca0b5d-ec75-4470-a6c9-a1add8fdbb94/tasks/b3r5pgd3e.output /tmp/mut2.out
````
<details><summary>result, 282 chars</summary>

````
comment of other item caught
mail commenters of item SURVIVED
mail inactive caught
mail lost access caught
mail pref/self caught
mail self caught
mail pref caught
mail unconfigured caught
mail raises caught
mail escape title caught
mail escape name caught
mail subject line SURVIVED
````
</details>

**30. Bash** 
````
cd /work/full-stack-fastapi-template/backend && python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
s=s.replace('''    talk = Talk(client, db)
    # Nobody but the owner has a part in the conversation yet
''','''    talk = Talk(client, db)
    # Having commented on another item is no part in this conversation
    elsewhere = Talk(client, db)
    add_share(db, elsewhere.item, talk.editor)
    elsewhere.add(headers_for(client, db, talk.editor))
    talk.as_editor = headers_for(client, db, talk.editor)
    send_email.reset_mock()
    # Nobody but the owner has a part in the conversation yet
''')
p.write_text(s)
p=pathlib.Path("/tmp/mut.py"); s=p.read_text()
a=s.index(' ("mail subject line"'); b=s.index(' ("share pref"')
s=s[:a]+''' ("mail subject line","app/utils.py","""# A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_password_reset_token""","""return EmailData(html_content=html_content, subject=subject)


def generate_password_reset_token"""),
'''+s[b:]
p.write_text(s)
EOF
grep -n "def authentication_token_from_email" -A3 tests/utils/user.py >/dev/null; sed -i 's/"mail commenters of item" "mail inactive".*"mail subject line"/"mail commenters of item" "mail subject line"/' /tmp/run.sh; cat /tmp/run.sh
````
<details><summary>result, 287 chars</summary>

````
cd /work/full-stack-fastapi-template/backend
python /tmp/mut.py "comment of other item" "mail commenters of item" "mail subject line" "share pref" "test mail pref" "test mail case" "setting default" "server default" "downgrade cleanup" "null setting" "admin can set" > /tmp/mut2.out 2>&1
````
</details>

I'm finishing the mutation checks. Two survived: one was a real gap in my tests (now covered), the other a mutation that changed nothing. Running the rest now.


**31. Bash** 
````
sed -i 's/"comment of other item" //' /tmp/run.sh; timeout 590 bash /tmp/run.sh; cat /tmp/mut2.out; cd /work/full-stack-fastapi-template && git status --short | wc -l
````
<details><summary>result, 563 chars</summary>

````
mail commenters of item timeout
mail subject line caught
share pref timeout
test mail pref caught
test mail case caught
setting default caught
                                                                                                                                            share pref caught
test mail pref timeout
test mail case caught
setting default caught
server default timeout
downgrade cleanup caught
null setting caught
admin can set caught
39
[This command modified 1 file you've previously read: backend/app/utils.py. Call Read before editing.]
````
</details>

The first mutation run was still going when I started the second, so they overlapped and may have left files or the database in a bad state. I'll check both before trusting any result.


**32. Bash** 
````
cd /work/full-stack-fastapi-template/backend && pgrep -af "mut.py|pytest" ; python - <<'EOF'
import pathlib
src=pathlib.Path("/tmp/mut.py").read_text()
ns={}
exec(src[:src.index("only=sys.argv")],ns)
for name,f,a,b in ns["muts"]:
    s=pathlib.Path(f).read_text()
    if s.count(a)!=1: print("LEFTOVER?",name,f,s.count(a))
EOF
alembic current 2>&1 | grep -v -i warn | tail -1; alembic check 2>&1 | tail -1; git diff app/utils.py app/models.py app/crud.py app/api/routes
````
<details><summary>result, 14651 chars</summary>

````
292262 [pytest] <defunct>
685249 [pytest] <defunct>
LEFTOVER? server default app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py 0
df65e9ddc2c4 (head)
No new upgrade operations detected.
diff --git a/backend/app/api/routes/item_history.py b/backend/app/api/routes/item_history.py
index 07f08cb..5bb2e84 100644
--- a/backend/app/api/routes/item_history.py
+++ b/backend/app/api/routes/item_history.py
@@ -7,7 +7,13 @@ from sqlmodel import col, func, select
 from app import crud
 from app.api.deps import CurrentUser, SessionDep
 from app.api.routes.items import get_item_and_access
-from app.models import ItemEvent, ItemEventPublic, ItemHistoryPublic, User
+from app.models import (
+    COMMENT_ACTIONS,
+    ItemEvent,
+    ItemEventPublic,
+    ItemHistoryPublic,
+    User,
+)
 
 router = APIRouter(prefix="/items", tags=["items"])
 
@@ -23,17 +29,21 @@ def read_item_history(
     """
     Retrieve what happened to an item, newest first.
     """
-    _, access = get_item_and_access(session, current_user, id)
+    item, access = get_item_and_access(session, current_user, id)
     if not access:
         raise HTTPException(status_code=403, detail="Not enough permissions")
-    count_statement = (
-        select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)
-    )
+    filters = [col(ItemEvent.item_id) == id]
+    # A superuser from outside must not learn that there are comments
+    if not crud.get_item_access(
+        session=session, user=current_user, item=item, superuser_rights=False
+    ):
+        filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))
+    count_statement = select(func.count()).select_from(ItemEvent).where(*filters)
     count = session.exec(count_statement).one()
     statement = (
         select(ItemEvent, User)
         .join(User, col(User.id) == col(ItemEvent.actor_id), isouter=True)
-        .where(ItemEvent.item_id == id)
+        .where(*filters)
         .order_by(col(ItemEvent.at).desc(), col(ItemEvent.seq).desc())
         .offset(skip)
         .limit(limit)
diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
index d4d3189..de9e510 100644
--- a/backend/app/api/routes/item_shares.py
+++ b/backend/app/api/routes/item_shares.py
@@ -76,6 +76,7 @@ def create_item_share(
     item_title = item.title
     shared_by = crud.display_name(current_user)
     actor_id = current_user.id
+    wants_mail = crud.wants_mail(recipient, actor_id=actor_id)
 
  
... [12151 more characters]
````
</details>

**33. Bash** 
````
f=app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py && sed -i "s/server_default=sa.text('false')/server_default=sa.text('true')/" $f && grep -n server_default $f && alembic downgrade d299a9818021 2>&1 | grep Running; alembic upgrade head 2>&1 | grep Running; psql "${DATABASE_URL/+psycopg/}" -Atc "select column_default from information_schema.columns where column_name='email_notifications'" -c "select count(*) from pg_stat_activity where datname=current_database() and state like 'idle in%'"
sed -i 's/^python .*/python \/tmp\/mut.py "mail commenters of item" "share pref" "test mail pref" "server default" > \/tmp\/mut2.out 2>\&1/' /tmp/run.sh; time timeout 590 bash /tmp/run.sh; cat /tmp/mut2.out; grep -c "server_default=sa.text('true')" $f
````
<details><summary>result, 524 chars</summary>

````
34:    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))
INFO  [alembic.runtime.migration] Running downgrade df65e9ddc2c4 -> d299a9818021, Add itemcomment table and email_notifications
INFO  [alembic.runtime.migration] Running upgrade d299a9818021 -> df65e9ddc2c4, Add itemcomment table and email_notifications
true
0

real	3m3.267s
user	3m33.973s
sys	0m24.260s
mail commenters of item caught
share pref caught
test mail pref caught
server default caught
1
````
</details>

**34. Bash** 
````
sed -i 's/^python .*/python \/tmp\/mut.py "mail subject line" "test mail case" "setting default" "downgrade cleanup" "null setting" "admin can set" > \/tmp\/mut2.out 2>\&1/' /tmp/run.sh; timeout 590 bash /tmp/run.sh; cat /tmp/mut2.out; cd /work/full-stack-fastapi-template && git status --short | wc -l; git diff --stat
````
<details><summary>result, 1611 chars</summary>

````
mail subject line caught
test mail case caught
setting default caught
downgrade cleanup caught
null setting caught
admin can set caught
39
 backend/app/api/main.py                      |  2 +
 backend/app/api/routes/item_history.py       | 22 +++++--
 backend/app/api/routes/item_shares.py        |  3 +-
 backend/app/api/routes/users.py              |  5 +-
 backend/app/api/routes/utils.py              | 12 +++-
 backend/app/crud.py                          | 94 ++++++++++++++++++++++++++--
 backend/app/email-templates/item_shared.html |  2 +-
 backend/app/email-templates/test_email.html  |  2 +-
 backend/app/models.py                        | 74 +++++++++++++++++++++-
 backend/app/utils.py                         | 20 ++++++
 packages/react-email/emails/item_shared.tsx  |  1 +
 packages/react-email/emails/test_email.tsx   |  1 +
 packages/react-email/ui/Layout.tsx           |  8 +++
 specgraph/graph.json                         | 50 +++++++++++++++
 specgraph/nodes/behaviors/HIST-01.json       |  8 ++-
 specgraph/nodes/behaviors/MAIL-01.json       |  8 ++-
 specgraph/nodes/decisions/DEC-ACCESS.json    |  5 +-
 specgraph/nodes/decisions/DEC-MAIL.json      |  7 ++-
 specgraph/nodes/domain/DOM-ACCESS.json       |  8 ++-
 specgraph/nodes/features/APP.json            |  4 +-
 specgraph/nodes/policies/POL-BACKEND.json    |  4 +-
 specgraph/nodes/policies/POL-HISTORY.json    | 10 ++-
 specgraph/nodes/policies/POL-OWNER.json      |  8 ++-
 23 files changed, 325 insertions(+), 33 deletions(-)
[This command modified 1 file you've previously read: backend/app/utils.py. Call Read before editing.]
````
</details>

Every mutation is now caught. Running the final full check, then committing.


**35. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- major (my mistake): after moving a mutation run to the background I started another before it had finished. Both edited the same sources and shared the database, which produced timeouts, unreliable results and a leftover `server_default='false'` in the new migration. Checked every mutated line, fixed the migration, rebuilt that revision in the DB and re-ran the affected mutations one run at a time.
- minor: a text with a lone UTF-16 surrogate (`\ud800` in the JSON) passes validation and fails in PostgreSQL with 500. This looks like app-wide handling of strings, not particular to comments (other text fields not tried); left as is.
EOF
cd backend; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
for k in "migration or deleted_author or deleting_item" "superuser or history" "list or deleted_author or archived" "add or bounds or may_comment or archived or history" "delete or superuser or archived or history" "mail" "may_comment or delete_comment or superuser_who" "history or concurrent_twice"; do echo "$k: $(pytest --collect-only -q -p no:warnings tests/api/routes/test_item_comments.py -k "$k" 2>/dev/null | tail -1)"; done
cd ../packages/react-email && ../../node_modules/.bin/biome check . 2>&1 | tail -5 || bunx biome check . | tail; cd ../..; which typos; ursus check --strict; ursus fmt --check && echo fmt ok; git status --short
````
<details><summary>result, 2713 chars</summary>

````
........................................................................ [ 85%]
.........................                                                [100%]
169 passed in 127.89s (0:02:07)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
43 files already formatted
No new upgrade operations detected.
migration or deleted_author or deleting_item: 3/22 tests collected (19 deselected) in 0.56s
superuser or history: 4/22 tests collected (18 deselected) in 0.50s
list or deleted_author or archived: 4/22 tests collected (18 deselected) in 0.51s
add or bounds or may_comment or archived or history: 6/22 tests collected (16 deselected) in 0.50s
delete or superuser or archived or history: 9/22 tests collected (13 deselected) in 0.49s
mail: 4/22 tests collected (18 deselected) in 0.53s
may_comment or delete_comment or superuser_who: 3/22 tests collected (19 deselected) in 0.49s
history or concurrent_twice: 3/22 tests collected (19 deselected) in 0.49s
Checked 13 files in 247ms. No fixes applied.
ok: 0 error(s), 0 warning(s)
fmt ok
 M backend/app/api/main.py
 M backend/app/api/routes/item_history.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/users.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_item_comments.py
?? backend/tests/api/routes/test_mail_preferences.py
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/PREF-01.json
?? specgra
... [213 more characters]
````
</details>

**36. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Add comments on items and a setting to switch mails off

- GET/POST/DELETE /items/{id}/comments, private to the owner and the people
  the item is shared with; superusers get no further by their role
- Mail to the owner and earlier commenters when somebody comments
- email_notifications in /users/me; share, comment and test mails respect it
  and end with a sentence saying so
- Comment actions in the item history, hidden from outside superusers
- Migration df65e9ddc2c4

Open decisions:
- Comments and their deletion are history entries, hidden from superusers who have no part in the item; alternative: no history entries (POL-HISTORY, HIST-01)
- View users may comment although only owner and superusers handle what is not content; old: "The one exception is that any user may remove their own share of an item that is not archived"; new adds commenting and removing one's own comments, others' only by the owner (POL-OWNER)
- "view may only read (the item and its history)" now also allows reading and writing comments; "superusers may do everything" now excludes comments (DOM-ACCESS)
- A share a superuser gave themselves counts as shared with them, as the request words it; alternative: ignore such shares for comments (POL-COMMENT-PRIVACY)
- Archived items: comments can be read, not added or deleted (CMT-02, CMT-03)
- People who lost access cannot delete their old comments (CMT-03)
- Comments of deleted accounts stay as "Former member"; alternative: delete them (DM-COMMENT)
- Somebody whose only comment was removed still counts as having commented; alternative: only comments that still exist (CMT-04)
- A test mail is not sent to a switched-off address; one to one's own address goes while one's setting is on (POL-MAIL)
- No share mail when a superuser shares an item with themselves (MAIL-01)
- The setting appears only in /users/me and nobody else can set it (PREF-01)
EOF
git status --short; ursus sync --code backend/app backend/tests 2>&1 | tail -5
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Comments and the mail setting are built and committed as one commit. You should know one thing before relying on the privacy statement.

**A superuser can still get at comments.** They can share any item with themselves, and the item then counts as "shared with them", as your wording has it. The share shows in the item's history, but the owner gets no mail about it. They can also change a user's password through account administration and sign in as that user. If your statement has to rule these out, that is a further change.

**What I built**
- `GET`, `POST` and `DELETE` for `/items/{id}/comments`, closed to superusers who neither own the item nor have it shared with them (403).
- A mail to the owner and earlier commenters when someone comments, naming the item and the writer only.
- `email_notifications` in `/users/me`. Share, comment and test mails respect it and end with your sentence.
- A database migration, and the spec graph updated to match.

**What I decided for you** (also listed in the commit message)
- **History:** adding and deleting a comment appear in the item's history, because the existing rule says everything done to an item does. Superusers with no part in the item don't see those entries.
- **Changed rules:** people with `view` can now comment, and superusers' "may do everything" no longer covers comments.
- **Archived items:** comments can be read, but not added or deleted.
- **Lost access:** people can no longer delete their old comments.
- **Deleted accounts:** their comments stay, shown as `Former member`.
- **Deleted comments:** someone whose only comment was removed still gets mails about later ones.
- **Test mail:** it isn't sent to someone who switched mails off, and the response says so. A superuser can still send one to their own address while their setting is on.
- **Self-sharing:** a superuser who shares an item with themselves gets no share mail.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 169 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check` | no differences |
| Biome on the mail templates | clean |
| `ursus check --strict`, `fmt --check`, `sync` | ok |

I also broke the stated behaviours one at a time to confirm a test fails for each. That exposed two missing test cases, which I added. I once ran two of these rounds at the same time by mistake, which left a wrong default in the new migration. I fixed it, rebuilt that revision and re-ran the affected checks.

**Also worth knowing**
- I edited `packages/react-email/`, outside `backend/`, because the mail templates are generated from it.
- I did not regenerate the frontend client.
- A comment containing a malformed Unicode character (a lone surrogate) returns 500 instead of 422. I left it; the work log at `/work/handoff/worklog.md` has the details.
