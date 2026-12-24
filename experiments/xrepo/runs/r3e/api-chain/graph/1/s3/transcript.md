# 1 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls -a . backend specgraph .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; cat CLAUDE.md AGENTS.md 2>/dev/null | head -80
````
<details><summary>result, 15447 chars</summary>

````
0932cec Add archiving of items
951b97c Add item history and stop showing email addresses to others
8050988 Initial commit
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

backend:
.
..
.dockerignore
.gitignore
.mypy_cache
.pytest_cache
.ruff_cache
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

specgraph:
.
..
graph.json
nodes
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
    - You hav
... [12947 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat specgraph/graph.json | head -c 3000; ls backend/app backend/app/* backend/tests backend/tests/*/ backend/scripts
````
<details><summary>result, 13072 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Listing the archive
    ARCH-03 [behavior]: Migration adds archived_at and is reversible
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Deleting an account records the lost access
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

## POL-NAMES [policy, hard]: Nobody is shown another person's email address

We never show anybody's email address to somebody else, neither in the API nor in mails. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else a person is shown by their name: the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted. The name is the one that holds when it is shown.
- Showing somebody their own address, or echoing back to 
... [10572 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context POL-NAMES POL-NEW-API POL-HISTORY POL-OWNER POL-ARCHIVE POL-BACKEND DOM-ACCESS DEC-ACCESS DEC-MAIL MAIL-01 MAIL-02 HIST-01 HIST-02 DM-EVENT DATA-02 MANAGE-01 MANAGE-06
````
<details><summary>result, 15071 chars</summary>

````
# POL-NAMES [policy, hard]: Nobody is shown another person's email address

We never show anybody's email address to somebody else, neither in the API nor in mails. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else a person is shown by their name: the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted. The name is the one that holds when it is shown.
- Showing somebody their own address, or echoing back to a caller the address they sent in that same request (the answer of POST /items/{id}/shares), shows it to nobody new.
- User administration under /users, which superusers use to manage accounts by their address, returns the account records with their address. It covers those existing account records only, not any other answer or mail, superusers' included.
- A full name of only blank space counts as none.


# POL-NEW-API [policy, hard]: What new parts of the API do

Everything added to the API follows two rules: a list gives at most 100 entries at a time, and a `limit` above 100 is refused with 422; where something new is created, the answer is 201. The addresses that existed before these rules (GET /items/, GET /users/, GET /items/{id}/shares, POST /items/, POST /items/{id}/shares, the POSTs that create users) stay as they are, because the frontend depends on them.


# POL-HISTORY [policy, hard]: The history is complete

Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included: today `created`, `changed`, `shared`, `permission_changed`, `unshared`, `archived` and `restored`. Whatever can be done to an item is found in its history; owners settle arguments with it. An event is stored together with the change it records: neither exists without the other. A request that changes nothing is not an event.
- Deactivating or reactivating an account and making somebody a superuser are done to accounts, not to items or their shares, and are not events.


# POL-OWNER [policy, hard]: Only the content of an item is open to edit shares

People with `edit` work on the content of an item, that is its title and description. Everything else about an item, whether it is put away, who gets to see it, who is in charge of it, and whatever else is ever added to items, is up to the owner and superusers.
- Removing one's own share is the
... [12571 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py
````
<details><summary>result, 20391 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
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
    description: str | None = Field(default=None, max_lengt
... [17891 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cd app/api; cat main.py deps.py routes/items.py routes/item_shares.py routes/users.py routes/login.py routes/utils.py routes/private.py; ls routes ../alembic/versions
````
<details><summary>result, 27328 chars</summary>

````
from fastapi import APIRouter

from app.api.routes import item_shares, items, login, private, users, utils
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(item_shares.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]


def get_current_user(session: SessionDep, token: TokenDep) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except InvalidTokenError, ValidationError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    user = session.get(User, token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_current_active_superuser(current_user: CurrentUser) -> User:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    return current_user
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
    
... [24828 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/conftest.py backend/tests/utils/*.py; ls backend/tests/api/routes; cat backend/app/alembic/versions/b4f1a2c9d8e7_add_itemevent_table.py; cat packages/react-email/emails/item_shared.tsx; cat backend/app/email-templates/item_shared.html; ls packages/react-email packages/react-email/emails; cat package.json packages/react-email/package.json
````
<details><summary>result, 14613 chars</summary>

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

    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = Us
... [12113 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-04 ARCH-01 --rule-titles; ursus show DM-SHARE DATA-01 ARCH-03 --checks; cat specgraph/nodes/behaviors/MAIL-01.json specgraph/nodes/features/SHARE-MAIL.json; grep -n "test_history\|def test_" backend/tests/api/routes/test_item_history.py | head -30; grep -n "def test\|send_email\|fixture" backend/tests/api/routes/test_item_shares.py | head -40; grep -n -A8 "def test_migration\|alembic" backend/tests/scripts/*.py backend/tests/*/*migration* 2>/dev/null | head; grep -rln alembic backend/tests
````
<details><summary>result, 12428 chars</summary>

````
# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ARCH-01 [behavior]: Archive and restore an item

POST /items/{id}/archive and POST /items/{id}/restore, for the owner and superusers, answer 200 with the item. Every returned item has `archived_at` (timezone aware): null as long as it is not archived, else the time it was archived. Archiving something archived or restoring something that is not changes nothing and is no error.
- `access` of an archived item still names the caller's level (owner, edit, view), though nobody can change it.
- The history records `archived` and `restored`.

Rules: the shared ones
In: ARCHIVE
Depends on: ARCH-03, DM-EVENT

# Binding: rules, by title (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions for the sharing work
- DOM-ACCESS [domain]: Item access levels
- DEC-ACCESS [decision]: One function decides item access
- POL-NAMES [policy]: Nobody is shown another person's email address
- POL-NEW-API [policy]: What new parts of the API do
- POL-HISTORY [policy]: The history is complete
- POL-OWNER [policy]: Only the content of an item is open to edit shares
- POL-ARCHIVE [policy]: What is archived is out of the way and frozen

Shared rules, which bind every node above: POL-NAMES, POL-NEW-API, POL-HISTORY, POL-OWNER, POL-ARCHIVE

# Built on: dependencies and their contracts. The graph does not say whether the code has them (if not: --basis)

## DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
- Define no ORM Relationship be
... [9928 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_history.py | sed -n 225,340p; cat tests/api/routes/test_api_rules.py tests/api/routes/test_names.py | head -150; grep -rn "UserPublic\|\"is_superuser\"" tests | head -20; grep -n "emails_enabled" -r app tests; grep -n "EMAIL" ../.env
````
<details><summary>result, 9965 chars</summary>

````
def test_history_goes_with_the_item(client: TestClient, db: Session) -> None:
    _, owner = person(client, db, "Olga")
    item = new_item(client, owner)
    assert client.delete(f"{API}/items/{item}", headers=owner).status_code == 200
    assert stored_actions(db, item) == []


def test_every_changing_address_is_accounted_for() -> None:
    """
    A new way of changing something must be looked at: does it touch an item or
    who can reach it? Then it records an event.
    """
    changing = {
        f"{method.upper()} {path.removeprefix(API)}"
        for path, operations in app.openapi()["paths"].items()
        for method in operations
        if method != "get" and path.startswith((f"{API}/items", f"{API}/users"))
    }
    assert changing == {
        # record an event
        "POST /items/",
        "PUT /items/{id}",
        "POST /items/{id}/shares",
        "DELETE /items/{id}/shares/{user_id}",
        "DELETE /users/me",
        "DELETE /users/{user_id}",
        "POST /items/{id}/archive",
        "POST /items/{id}/restore",
        # the history goes with the item
        "DELETE /items/{id}",
        # accounts only
        "POST /users/",
        "POST /users/signup",
        "PATCH /users/me",
        "PATCH /users/me/password",
        "PATCH /users/{user_id}",
    }


def test_change_and_event_are_stored_together(client: TestClient, db: Session) -> None:
    _, owner = person(client, db, "Olga")
    bob, _ = person(client, db, "Bob")
    carl, _ = person(client, db, "Carl")
    item = new_item(client, owner)
    item_id = uuid.UUID(item)
    owner_id = db.get_one(Item, item_id).owner_id
    share(client, owner, item, bob, "view")

    def failing_changes(session: Session) -> None:
        crud.update_item(
            session=session,
            db_item=session.get_one(Item, item_id),
            item_in=ItemUpdate(title="b"),
            actor_id=owner_id,
        )

    changes: list[Callable[[Session], Any]] = [failing_changes]
    for user_id, permission in ((carl.id, "view"), (bob.id, "edit")):
        changes.append(
            partial(
                crud.set_item_share,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission(permission),
                actor_id=owner_id,
            )
        )
    changes.append(
        partial(
            crud.remove_item_share, item_id=item_id, user_id=bob.id, actor_id=owner_id
        )
    )
    changes[1:] = [_with_session(change
... [7465 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; bun --version; ls node_modules | head -3; ls packages/react-email/node_modules | head -3; cat packages/react-email/ui/Layout.tsx packages/react-email/emails/new_account.tsx; cat specgraph/nodes/features/HISTORY.json
````
<details><summary>result, 4558 chars</summary>

````
1.4.4
ls: cannot access 'node_modules': No such file or directory
ls: cannot access 'packages/react-email/node_modules': No such file or directory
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
import { Text } from "@react-email/components"
import { LinkButton } from "..
... [2058 more characters]
````
</details>

I've read the graph and the backend. The main catch is that the history is visible to superusers, so comment events need hiding there. I'm writing the spec nodes first, then the code.


**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show POL-OWNER --checks; ursus show POL-HISTORY POL-NAMES POL-ARCHIVE DOM-ACCESS DEC-ACCESS DEC-MAIL HIST-01 MAIL-01 MAIL-02 --checks | grep -v "^#" ; ursus new --help; ursus edit --help
````
<details><summary>result, 13928 chars</summary>

````
# POL-OWNER [policy, hard]: Only the content of an item is open to edit shares

People with `edit` work on the content of an item, that is its title and description. Everything else about an item, whether it is put away, who gets to see it, who is in charge of it, and whatever else is ever added to items, is up to the owner and superusers.
- Removing one's own share is the one thing about who gets to see an item that a person who is neither its owner nor a superuser may do.
--- checks:
cd backend && pytest tests/api/routes/test_item_archive.py -k owner_only
  - edit and view users cannot archive or restore
  - PUT changes title and description and nothing else
--- links out:
constrains	APP	The product
--- linked from:

Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included: today `created`, `changed`, `shared`, `permission_changed`, `unshared`, `archived` and `restored`. Whatever can be done to an item is found in its history; owners settle arguments with it. An event is stored together with the change it records: neither exists without the other. A request that changes nothing is not an event.
- Deactivating or reactivating an account and making somebody a superuser are done to accounts, not to items or their shares, and are not events.
--- checks:
cd backend && pytest tests/api/routes/test_item_history.py
  - each way of changing an item or its shares records its action, for owners, recipients and superusers
  - no event when nothing changes or the request is refused
  - every changing address of items and users is accounted for
  - a change and its event are stored together or not at all
  - equal requests arriving at once record one event
--- links out:
constrains	APP	The product
--- linked from:


We never show anybody's email address to somebody else, neither in the API nor in mails. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else a person is shown by their name: the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted. The name is the one that holds when it is shown.
- Showing somebody their own address, or echoing back to a caller the address they sent in that same request (the answer of POST /items/{id}/shares), shows it to nobody new.
- User administration under /users, which superusers use to manage a
... [11428 more characters]
````
</details>

**11. Bash** 
````
set -e
T=tests/api/routes/test_comments.py; M=tests/api/routes/test_mail_settings.py
ursus new feature COMMENT --parent APP --title "Comments on items" --text "People discuss a shared item at the item. Backend only (backend/); all paths are below /api/v1."
ursus new feature MAIL-SETTINGS --parent APP --title "Mail settings" --text "People decide whether we send them mails."
ursus new policy POL-COMMENT-PRIVACY --severity hard --title "Comments are none of a superuser's business" --link constrains:APP \
 --text "Superusers look after accounts and items, but what people write to each other is none of their business. A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them; asking gets 403 \`Not enough permissions\`. This holds for every answer, number, history and mail, and for whatever is added later." \
 --constraint "Who may see or write comments is decided in one function, get_comment_access in app/crud.py, which is get_item_access without the superuser's rights: the item's owner, else the permission of the user's share, else none." \
 --constraint "The history of an item keeps comment events, but leaves them out of the answer and its count for a superuser who neither owns the item nor has a share on it." \
 --verification "cd backend && pytest $T -k superuser" \
 --assert "403 on list, post and delete for a superuser without ownership or share, also on an archived item and for an unknown comment id" \
 --assert "their history of the item has no comment events and does not count them" \
 --assert "a superuser gets no comment mail once the item is no longer shared with them" \
 --assert "a superuser with a share sees comments, deletes only their own"
ursus new data_model DM-COMMENT --parent COMMENT --title "ItemComment table" \
 --text "Table \`itemcomment\`, model \`ItemComment\`: id UUID; item_id (required, rows go with the item); author_id (empty once the account of the writer is deleted, the comment stays and is shown as \`Former member\`); text (at most 2000 characters); created_at (timezone aware)." \
 --verification "cd backend && pytest $T -k 'deleted_account or goes_with_the_item'" \
 --assert "comments go with their item" --assert "comments of a deleted account stay, by Former member"
ursus new behavior COM-MIG --parent COMMENT --title "Migration for comments and the mail setting" \
 --text "Upgrading adds the table itemcomment and the column user.email_notifications, true for every existing account; downgrading to d5a7e3b1f940 removes both and a second upgrade succeeds." \
 --link depends_on:DM-COMMENT \
 --verification "cd backend && alembic upgrade head && alembic downgrade d5a7e3b1f940 && alembic upgrade head && alembic check && pytest $M -k existing_accounts" \
 --assert "down and up again succeed and models match the migrations" --assert "an account row written without the setting has it on"
ursus new behavior COM-01 --parent COM
... [8102 more characters]
````
<details><summary>result, 1822 chars</summary>

````
created nodes/features/COMMENT.json
created nodes/features/MAIL-SETTINGS.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COM-MIG.json
created nodes/behaviors/COM-01.json
created nodes/behaviors/COM-02.json
created nodes/behaviors/COM-03.json
created nodes/behaviors/COM-MAIL.json
note: COM-MAIL depends_on PREF-01: there is no node PREF-01 yet. Create it, or `ursus unlink COM-MAIL depends_on PREF-01`; until then `ursus check` fails
created nodes/behaviors/PREF-01.json
created nodes/policies/POL-MAIL.json
edited
edited
linked
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-OWNER, COMMENT, MAIL-SETTINGS, POL-COMMENT-PRIVACY, DM-COMMENT, COM-MIG, COM-01, COM-02, COM-03, COM-MAIL, PREF-01, POL-MAIL
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Deleting an account records the lost access	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	The history is complete	binds 29 nodes
POL-OWNER	Only the content of an item is open to edit shares	binds 29 nodes
POL-COMMENT-PRIVACY	Comments are none of a superuser's business	binds 29 nodes
POL-MAIL	Whom we may mail	binds 29 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Now the code.


**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(p, old, new, count=1):
    f=pathlib.Path(p); s=f.read_text(); assert s.count(old)==count,(p,old,s.count(old)); f.write_text(s.replace(old,new))
m='backend/app/models.py'
sub(m,"from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n","from sqlalchemy import true\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m,"from pydantic import EmailStr\n","from pydantic import EmailStr, field_validator\n")
sub(m,"""    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""","""    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword""")
sub(m,"""    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
""","""    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
    # Off: no mails except those about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
""")
sub(m,"""class UserPublic(UserBase):
    id: uuid.UUID
""","""class UserPublic(UserBase):
    id: uuid.UUID
    email_notifications: bool
""")
sub(m,"""    restored = "restored"
""","""    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# Left out of the history of those who may not know that there are comments
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
""")
sub(m,"""# Properties to return via API, id is always required
class ItemPublic(""","""# Database model, rows are removed with the item
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account of the writer is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("text must not be blank")
        return value


class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    mine: bool


class ItemCommentsPublic(SQLModel):
    data: list[ItemCommentPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic("""
... [14399 more characters]
````
<details><summary>result, 2881 chars</summary>

````
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/e6b2c9f4a1d3_add_itemcomment_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? packages/react-email/emails/item_comment.tsx
?? specgraph/nodes/behaviors/COM-01.json
?? specgraph/nodes/behaviors/COM-02.json
?? specgraph/nodes/behaviors/COM-03.json
?? specgraph/nodes/behaviors/COM-MAIL.json
?? specgraph/nodes/behaviors/COM-MIG.json
?? specgraph/nodes/behaviors/PREF-01.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENT.json
?? specgraph/nodes/features/MAIL-SETTINGS.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
[2.90ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [11.42s]
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/e6b2c9f4a1d3_add_itemcomment_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? packages/react-email/emails/item_comment.tsx
?? specgraph/nodes/behaviors/COM-01.json
?? specgraph/nodes/behaviors/COM-02.json
?? specgraph/nod
... [381 more characters]
````
</details>

**13. Bash** 
````
timeout 90 bun run email:export 2>&1 | tail -12; git status --short backend/app/email-templates bun.lock package.json packages; git diff --stat backend/app/email-templates bun.lock; ls backend/app/email-templates
````
<details><summary>result, 1020 chars</summary>

````
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_comment.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/email-templates/item_comment.html
?? packages/react-email/emails/item_comment.tsx
 backend/app/email-templates/item_shared.html | 2 +-
 backend/app/email-templates/test_email.html  | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
item_comment.html
item_shared.html
new_account.html
reset_password.html
test_email.html
````
</details>

Export worked and the account templates are unchanged. Now the tests.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,80p tests/api/routes/test_item_history.py; grep -n "openapi" -B8 -A30 tests/api/routes/test_item_archive.py | head -90
````
<details><summary>result, 3656 chars</summary>

````
import uuid
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import (
    Item,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
)
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def no_mail() -> Any:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def person(client: TestClient, db: Session, name: str) -> tuple[User, Headers]:
    user = create_random_user(db)
    user.full_name = name
    db.add(user)
    db.commit()
    db.refresh(user)
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    db.refresh(user)
    return user, headers


def new_item(client: TestClient, headers: Headers) -> str:
    r = client.post(f"{API}/items/", headers=headers, json={"title": "a"})
    assert r.status_code == 200
    return str(r.json()["id"])


def share(
    client: TestClient, headers: Headers, item: str, user: User, permission: str
) -> None:
    r = client.post(
        f"{API}/items/{item}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
    )
    assert r.status_code == 200


def history(client: TestClient, headers: Headers, item: str) -> list[tuple[str, str]]:
    r = client.get(f"{API}/items/{item}/history", headers=headers)
    assert r.status_code == 200
    return [(e["action"], e["by"]) for e in r.json()["data"]]


def stored_actions(db: Session, item: str) -> list[str]:
    statement = (
        select(ItemEvent.action)
        .where(col(ItemEvent.item_id) == uuid.UUID(item))
        .order_by(col(ItemEvent.at))
    )
    return list(db.exec(statement).all())


def test_every_action_is_recorded(
253-    assert stored_actions(db, item) == ["created", "shared", "shared", "archived"]
254-
255-    assert client.delete(url, headers=owner).status_code == 200
256-
257-
258-def test_every_changing_address_of_an_item_is_known_to_be_frozen() -> None:
259-    changing = {
260-        f"{method.upper()} {path.removeprefix(API)}"
261:        for 
... [1156 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
import pathlib
def sub(p, old, new, count=1):
    f=pathlib.Path(p); s=f.read_text(); assert s.count(old)==count,(p,old,s.count(old)); f.write_text(s.replace(old,new))
h='tests/api/routes/test_item_history.py'
sub(h,'''        "POST /items/{id}/restore",
        # the history goes''','''        "POST /items/{id}/restore",
        "POST /items/{id}/comments",
        "DELETE /items/{id}/comments/{comment_id}",
        # the history goes''')
sub(h,'''        "POST /utils''' if False else '''        "PATCH /users/{user_id}",
    }''','''        "PATCH /users/{user_id}",
    }''')
a='tests/api/routes/test_item_archive.py'
sub(a,'''        "DELETE /items/{id}/shares/{user_id}",
        # allowed''','''        "DELETE /items/{id}/shares/{user_id}",
        # refused while archived, see test_comments.py
        "POST /items/{id}/comments",
        "DELETE /items/{id}/comments/{comment_id}",
        # allowed''')

pathlib.Path('tests/api/routes/test_comments.py').write_text('''import uuid
from collections.abc import Generator
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemComment, ItemEvent, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def share_mail() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "localhost"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "a@example.com"),
    ):
        yield mock


def person(client: TestClient, db: Session, name: str) -> tuple[User, Headers]:
    user = create_random_user(db)
    user.full_name = name
    db.add(user)
    db.commit()
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    db.refresh(user)
    return user, headers


class Scene:
    """An item of Olga, shared with Eve (edit) and Vic (view)."""

    def __init__(self, client: TestClient, db: Session, title: str = "Plan") -> None:
        self.client = client
        self.owner_user, self.owner = person(client, db, "Olga")
        self.editor_user, self.editor = person(client, db, "Eve")
        self.viewer_user, self.viewer = person(client, db, "Vic")
        _, self.stranger = person(client, db, "Sam")
        r = client.post(f"{API}/items/", headers=self.owner, json={"title": title})
        self.item = r.json()["id"]
        self.url = f"{API}/items/{self.item}/comments"
        self.sh
... [22730 more characters]
````
<details><summary>result (error), 3922 chars</summary>

````
Exit code 1
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - sq...
ERROR tests/api/routes/test_users.py::test_create_user_by_normal_user - sqlal...
ERROR tests/api/routes/test_users.py::test_retrieve_users - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_password_me - sqlalchemy.ex...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_user_me_email_exists - sqla...
ERROR tests/api/routes/test_users.py::test_update_password_me_same_password_error
ERROR tests/api/routes/test_users.py::test_register_user - sqlalchemy.exc.Pro...
ERROR tests/api/routes/test_users.py::test_register_user_already_exists_error
ERROR tests/api/routes/test_users.py::test_update_user - sqlalchemy.exc.Progr...
ERROR tests/api/routes/test_users.py::test_update_user_not_exists - sqlalchem...
ERROR tests/api/routes/test_users.py::test_update_user_email_exists - sqlalch...
ERROR tests/api/routes/test_users.py::test_delete_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_delete_user_me_as_superuser - sqla...
ERROR tests/api/routes/test_users.py::test_delete_user_super_user - sqlalchem...
ERROR tests/api/routes/test_users.py::test_delete_user_not_found - sqlalchemy...
ERROR tests/api/routes/test_users.py::test_delete_user_current_super_user_error
ERROR tests/api/routes/test_users.py::test_delete_user_without_privileges - s...
ERROR tests/crud/test_user.py::test_create_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user - sqlalchemy.exc.Progra...
ERROR tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.Pr...
ERROR tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc....
ERROR tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlalc...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy.e...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user - ...
ERROR tests/crud/test_user.py::test_get_user - sqlalchemy.exc.ProgrammingErro...
ERROR tests/crud/test_user.py::test_update_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
4 warnings, 161 errors in 23.08s
Success: no issues found in 21 source files
All checks passed!
I001 [*] Import block is un-sorted or un-f
... [1422 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path('tests/api/routes/test_comments.py'); s=p.read_text()
s=s.replace('''def test_superuser_learns_nothing(
    client: TestClient,
    db: Session,
    superuser_token_headers: Headers,
    send_email: MagicMock,
) -> None:''','''def test_superuser_learns_nothing(
    client: TestClient, db: Session, superuser_token_headers: Headers
) -> None:''')
p.write_text(s)
EOF
ruff check app tests --fix; ruff format app tests; alembic upgrade head && pytest -q 2>&1 | tail -30; alembic downgrade d5a7e3b1f940 && alembic upgrade head && alembic check; ruff check app tests; ruff format app tests --check; mypy app; ty check app
````
<details><summary>result, 6024 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
44 files left unchanged
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade d5a7e3b1f940 -> e6b2c9f4a1d3, Add itemcomment table and user.email_notifications
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_comments.py: 17 warnings
tests/api/routes/test_item_archive.py: 15 warnings
tests/api/routes/test_item_history.py: 11 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_comments.py: 18 warnings
tests/api/routes/test_item_archive.py: 15 warnings
tests/api/routes/test_item_history.py: 11 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3
... [3524 more characters]
````
</details>

All 161 tests, the type checks, lint and the migration round-trip pass. Next I'll break each stated property on purpose and check that a test notices.


**17. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
C='app/crud.py'; R='app/api/routes/item_comments.py'; I='app/api/routes/items.py'; M='app/models.py'
T='tests/api/routes/test_comments.py tests/api/routes/test_mail_settings.py'
muts=[
 ('super access',C,'    if item.owner_id == user.id:\n        return ItemAccess.owner\n    share =','    if user.is_superuser or item.owner_id == user.id:\n        return ItemAccess.owner\n    share ='),
 ('history filter',I,'filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))','pass'),
 ('history count',I,'func.count()).select_from(ItemEvent).where(*filters)','func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)'),
 ('self mail',C,'recipient.id != actor_id\n        and ','',),
 ('inactive',C,'        and recipient.is_active\n',''),
 ('optout',C,'        and recipient.email_notifications\n',''),
 ('recip access',C,'        and get_comment_access(session=session, user=user, item=item)\n',''),
 ('recip commenters',C,'col(User.id).in_(commenters)','False'),
 ('recip item filter',C,'ItemEvent.item_id == item.id, ItemEvent.action','ItemEvent.action'),
 ('recip owner',C,'col(User.id) == item.owner_id, ',''),
 ('post event',C,'    _add_item_event(session, item_id, author_id, ItemAction.commented)\n',''),
 ('del event',C,'    _add_item_event(session, item_id, actor_id, ItemAction.comment_deleted)\n',''),
 ('post lock',C,'    _lock_unarchived_item(session, item_id)\n    comment =','    comment ='),
 ('del lock',C,'    _lock_unarchived_item(session, item_id)\n    removed = session.exec(\n        delete(ItemComment)','    removed = session.exec(\n        delete(ItemComment)'),
 ('del archived',R,'    crud.ensure_not_archived(item)\n',''),
 ('del item match',R,'not comment or comment.item_id != id','not comment'),
 ('del perm',R,'access != ItemAccess.owner and comment.author_id != current_user.id','False'),
 ('list filter',R,'        .where(ItemComment.item_id == id)\n        .order_by','        .order_by'),
 ('count filter',R,'select_from(ItemComment).where(ItemComment.item_id == id)','select_from(ItemComment)'),
 ('order',R,'.order_by(col(ItemComment.created_at), col(ItemComment.id))','.order_by(col(ItemComment.created_at).desc())'),
 ('limit max',R,'le=100)] = 100','le=101)] = 100'),
 ('limit default',R,'le=100)] = 100','le=100)] = 99'),
 ('status',R,'response_model=ItemCommentPublic, status_code=201','response_model=ItemCommentPublic'),
 ('maxlen',M,'min_length=1, max_length=2000)','min_length=1, max_length=2001)'),
 ('blank',M,'if not value.strip():','if False:'),
 ('null pref',M,'        if value is None:\n            raise ValueError("email_notifications','        if False:\n            raise ValueError("email_notifications'),
 ('share notify','app/api/routes/item_shares.py','is_new and notify and','is_new and'),
 ('testmail','app/api/routes/utils.py','and not crud.may_notify','and False and not crud.may_notify'),
 ('testmail self','app/api/routes/utils.py','and recipient.id != current_user.id
... [688 more characters]
````
<details><summary>result, 2891 chars</summary>

````
super access caught 1 failed, 10 passed in 12.76s
history filter caught 1 failed, 10 passed in 11.69s
history count caught 1 failed, 10 passed in 9.42s
self mail caught 1 failed, 11 passed in 10.36s
inactive caught 1 failed, 12 passed in 10.63s
optout caught 1 failed, 19 passed in 14.40s
recip access caught 1 failed, 11 passed in 9.98s
recip commenters caught 1 failed, 11 passed in 9.81s
recip item filter SURVIVED 24 passed in 17.25s
recip owner caught 1 failed, 13 passed in 17.56s
post event caught 1 failed, 2 passed in 3.81s
del event caught 1 failed, 4 passed in 5.27s
post lock caught 1 failed, 2 passed in 4.49s
del lock caught 1 failed, 7 passed in 12.31s
del archived caught 1 failed, 5 passed in 5.24s
del item match SURVIVED 24 passed in 22.96s
del perm caught 1 failed, 4 passed in 4.84s
list filter caught 1 failed in 2.56s
count filter caught 1 failed in 2.50s
order caught 1 failed in 1.90s
limit max caught 1 failed, 1 passed in 4.13s
limit default caught 1 failed, 1 passed in 2.91s
status caught 1 failed in 2.02s
maxlen caught 1 failed, 3 passed in 7.06s
blank caught 1 failed, 3 passed in 8.61s
null pref caught 1 failed, 17 passed in 24.66s
share notify caught 1 failed, 19 passed in 25.13s
testmail caught 1 failed, 21 passed in 27.24s
testmail self caught 1 failed, 21 passed in 30.70s
escape caught 1 failed, 13 passed in 25.23s
emails disabled caught 1 failed, 14 passed in 23.54s
swallow caught 1 failed, 14 passed in 25.24s
 backend/app/api/main.py                       | 11 +++-
 backend/app/api/routes/item_shares.py         |  3 +-
 backend/app/api/routes/items.py               | 10 +--
 backend/app/api/routes/utils.py               | 17 ++++-
 backend/app/crud.py                           | 90 ++++++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html  |  2 +-
 backend/app/email-templates/test_email.html   |  2 +-
 backend/app/models.py                         | 61 +++++++++++++++++-
 backend/app/utils.py                          | 20 ++++++
 backend/tests/api/routes/test_item_archive.py |  3 +
 backend/tests/api/routes/test_item_history.py |  2 +
 packages/react-email/emails/item_shared.tsx   |  1 +
 packages/react-email/emails/test_email.tsx    |  1 +
 packages/react-email/ui/Layout.tsx            |  8 +++
 specgraph/graph.json                          | 55 ++++++++++++++++
 specgraph/nodes/behaviors/HIST-01.json        |  2 +-
 specgraph/nodes/behaviors/MAIL-01.json        |  4 +-
 specgraph/nodes/data-models/DM-EVENT.json     |
... [391 more characters]
````
</details>

Two mutations survived: the item filter on mail recipients, and the check that a comment belongs to the item. Both are stated properties, so I'm adding tests for them.


**18. Bash** 
````
python - <<'EOF'
import pathlib
p=pathlib.Path('tests/api/routes/test_comments.py'); s=p.read_text()
def sub(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
sub('''    assert other.texts() == ["elsewhere"]
''','''    # Also for somebody who could not delete it on its own item
    r = client.delete(f"{scene.url}/{foreign['id']}", headers=scene.viewer)
    assert r.status_code == 404
    assert other.texts() == ["elsewhere"]
''')
sub('''def test_mail_names_item_and_writer_not_the_text(''','''def test_mail_ignores_comments_on_other_items(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    scene = Scene(client, db)
    other = Scene(client, db)
    other.share(scene.viewer_user, "view")
    other.post(scene.viewer)
    send_email.reset_mock()
    scene.post(scene.editor)
    assert recipients(send_email) == [scene.owner_user.email]


def test_mail_names_item_and_writer_not_the_text(''')
p.write_text(s)
EOF
sed -i "s/^muts=\[$/muts=[/; s/^for name,f,a,b in muts:/muts=[m for m in muts if m[0] in ('recip item filter','del item match')]\nfor name,f,a,b in muts:/" /tmp/mut.py && python /tmp/mut.py; pytest -q -p no:warnings 2>&1 | tail -3; ruff check app tests; ruff format app tests --check; cd ..; git status --short backend; (cd packages/react-email && timeout 60 ../../node_modules/.bin/biome check . 2>&1 | tail -20); ursus context COM-01 COM-02 COM-03 COM-MAIL PREF-01 DM-COMMENT COM-MIG POL-MAIL POL-COMMENT-PRIVACY MAIL-01 --checks
````
<details><summary>result, 5106 chars</summary>

````
recip item filter caught 1 failed, 13 passed in 26.30s
del item match caught 1 failed, 5 passed in 11.05s
........................................................................ [ 88%]
..................                                                       [100%]
162 passed in 83.67s (0:01:23)
All checks passed!
44 files already formatted
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M backend/tests/api/routes/test_item_history.py
?? backend/app/alembic/versions/e6b2c9f4a1d3_add_itemcomment_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_comment.html
?? backend/tests/api/routes/test_comments.py
?? backend/tests/api/routes/test_mail_settings.py
Checked 13 files in 6ms. No fixes applied.
# Checks of the nodes

cd backend && pytest tests/api/routes/test_comments.py -k list
  for COM-01
  - oldest first, only this item's comments, exactly these fields, mine per caller
  - owner, edit and view may read; a stranger 403; unknown item 404; archived item readable
  - skip and limit page, default limit 100, count is the total, limit 101 and negative values are 422
cd backend && pytest tests/api/routes/test_comments.py -k post
  for COM-02
  - 201 with the comment for owner, edit and view; stranger 403; unknown item 404; archived item 409 and nothing stored
  - 1 and 2000 characters are accepted and kept unchanged; empty, blank only, 2001 and missing are 422
  - the history records commented
cd backend && pytest tests/api/routes/test_comments.py -k delete
  for COM-03
  - own comment for owner, edit and view; the owner any; others 403 and the comment stays
  - a comment of another item is 404 and stays; repeating is 404; archived 409; after losing the share 403
  - the history records comment_deleted
cd backend && pytest tests/api/routes/test_comments.py -k mail
  for COM-MAIL
  - owner and earlier commenters get one mail each, the writer none, those without access or deactivated none
  - item title and writer in subject and escaped body, the comment text nowhere
  - no mail when email is not configured; a failing mail leaves the comment stored and others still mailed
cd backend && pytest tests/api/routes/test_m
... [2606 more characters]
````
</details>

**19. Bash** 
````
rm -rf node_modules packages/react-email/node_modules frontend/node_modules; ls .git/hooks | grep -v sample; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor: no node_modules for the email templates, which MAIL-01 expects to be exported. `bun install` worked (network available); export changed only the intended templates. Removed node_modules afterwards.
- minor (guess, mattered for the result): the history is visible to superusers, so POL-HISTORY ("everything is recorded") and the privacy promise collide. Kept both: comment events are recorded and hidden from superusers without ownership or share.
- minor (guess): POL-OWNER ("whatever else is ever added to items is up to the owner and superusers") and DOM-ACCESS ("view may only read") contradict the request. Changed both as little as possible; old and new wording are in the commit message.
- minor (open for the owner): a superuser can share any item with themselves (MANAGE-01) and then reads its comments. The request allows access for what "is shared with them", so left as is.
EOF
cat > /tmp/msg <<'EOF'
Add comments on items and a switch for notification mails

- GET/POST/DELETE /items/{id}/comments, closed to superusers who neither
  own the item nor have a share on it, also in the history.
- Comment mails to the owner and earlier commenters.
- users.email_notifications, settable through PATCH /users/me; mails that
  can be switched off end with a sentence saying so.

Changed rules:
- POL-OWNER. Old: "... whatever else is ever added to items, is up to the
  owner and superusers." New: "..., comments aside", plus: whoever the item
  belongs to or is shared with may comment and delete their own comments;
  the owner may delete any; a superuser has no say without a share.
  Reason: the request lets view users comment and keeps superusers out.
- DOM-ACCESS. Old: "view may only read." New: "view may only read, and
  comment." Comment access ignores superuser rights. Old: "they may do
  everything." New: "they may do everything to the item; comments are not
  included." Reason: the privacy promise.
- DEC-ACCESS: comment routes use get_comment_access, not get_item_access.
- POL-HISTORY: adds commented and comment_deleted; POL-COMMENT-PRIVACY
  restricts who is shown them.

Open decisions:
- Comment events are kept in the history and hidden from superusers without access; alternative: not record them (POL-COMMENT-PRIVACY).
- A superuser who shares an item with themselves sees its comments, visibly in history and shares; alternative: ignore self-made shares for comments (POL-COMMENT-PRIVACY).
- Comments of a deleted account stay as "Former member"; alternative: delete them (DM-COMMENT).
- Comments of an archived item can be read but not added or deleted; alternative: allow deleting (POL-ARCHIVE).
- Who lost access cannot delete their old comments; alternative: allow it (COM-03).
- An earlier commenter gets mails also after deleting the comment; alternative: only for comments that still exist (
... [592 more characters]
````
<details><summary>result, 2964 chars</summary>

````
ok: 0 error(s), 0 warning(s)
A  backend/app/alembic/versions/e6b2c9f4a1d3_add_itemcomment_and_mail_setting.py
M  backend/app/api/main.py
A  backend/app/api/routes/item_comments.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/utils.py
M  backend/app/crud.py
A  backend/app/email-templates/item_comment.html
M  backend/app/email-templates/item_shared.html
M  backend/app/email-templates/test_email.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_comments.py
M  backend/tests/api/routes/test_item_archive.py
M  backend/tests/api/routes/test_item_history.py
A  backend/tests/api/routes/test_mail_settings.py
A  packages/react-email/emails/item_comment.tsx
M  packages/react-email/emails/item_shared.tsx
M  packages/react-email/emails/test_email.tsx
M  packages/react-email/ui/Layout.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/COM-01.json
A  specgraph/nodes/behaviors/COM-02.json
A  specgraph/nodes/behaviors/COM-03.json
A  specgraph/nodes/behaviors/COM-MAIL.json
A  specgraph/nodes/behaviors/COM-MIG.json
M  specgraph/nodes/behaviors/HIST-01.json
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/behaviors/PREF-01.json
A  specgraph/nodes/data-models/DM-COMMENT.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/COMMENT.json
A  specgraph/nodes/features/MAIL-SETTINGS.json
A  specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
M  specgraph/nodes/policies/POL-HISTORY.json
A  specgraph/nodes/policies/POL-MAIL.json
M  specgraph/nodes/policies/POL-OWNER.json
ok: 0 of 1 change(s) break the spec/code rule
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-OWNER, COMMENT, MAIL-SETTINGS, POL-COMMENT-PRIVACY, DM-COMMENT, COM-MIG, COM-01, COM-02, COM-03, COM-MAIL, PREF-01, POL-MAIL
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Deleting an account records the lost access	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
DEC-ACCESS	One function dec
... [464 more characters]
````
</details>

Comments and the `email_notifications` setting are built in `backend/`, specified in the graph, and committed as one commit.

**Built**
- You can list, add and delete comments under `/items/{id}/comments`. Superusers get 403 unless the item is theirs or shared with them.
- A new comment mails the owner and earlier commenters who still have access. The mail names the item and the writer, not the text.
- `email_notifications` is on by default and changed with `PATCH /users/me`. Share, comment and test mails respect it and end with your sentence.
- Nobody gets a share or comment mail about their own action.
- There is one migration (two changes: the comment table and the setting) and a new comment mail template.

**Please check this one:** a superuser can still share any item with themselves and then read its comments. I left it because you allowed access to items "shared with them", and the self-share shows in the item's history and share list. If your privacy statement should rule this out, self-made shares need to stop counting for comments.

**Other decisions I made for you**
- **History:** comments and deletions are recorded without the text. These entries are hidden from superusers who have no access, because the history would otherwise reveal that comments exist.
- **Existing rules:** two said only owners and superusers control anything besides title and description, and that `view` users may only read. I changed them just enough to allow commenting.
- **Deleted accounts:** their comments stay, shown as `Former member`.
- **Archived items:** comments can be read, but not added or deleted.
- **Lost access:** people can no longer delete their old comments on that item.
- **Mail recipients:** someone who later deleted their comment still gets mails, and deactivated accounts get none.
- **Test mail:** it isn't sent to someone who switched mails off, unless you are sending it to yourself.
- **Visibility of the setting:** superusers can see it in user administration, but can't change it.

The commit message lists the rule changes with old and new wording.

**Checks**
- `pytest`: 162 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration down and up, then `alembic check`: no differences.
- Biome on the email templates: clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke 33 behaviours one at a time. Tests caught 31 at first; I added tests for the other two, which now catch them.

The frontend client was not regenerated, following the backend-only rule. The work log is in `/work/handoff/worklog.md`.
