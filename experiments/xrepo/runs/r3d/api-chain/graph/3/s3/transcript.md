# 3 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls; ls .claude/skills specgraph /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; git log --oneline|head; git status
````
<details><summary>result, 15090 chars</summary>

````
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

specgraph:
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is 
... [12590 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cd backend; git ls-files . | grep -v '^\.'; 
````
<details><summary>result, 10576 chars</summary>

````
# Nodes

APP [feature]: Items application
  ARCHIVE [feature]: Putting items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: The archive is listed on request
  HISTORY [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to an item's shares are recorded
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User endpoints do not give away addresses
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

## POL-API [policy, hard]: Rules for new parts of the API

Every part of the API added from now on: a list gives at most 100 entries at a time and refuses a limit above 100 with 422; where something new is created, the answer is 201. The addresses that existed before the item history stay as they are (their limits and status codes included), because the frontend depends on them.

Binds: all of them

## POL-PRIVACY [policy, hard]: Nobody sees another person's email 
... [8076 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 15377 chars</summary>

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

    @property
    def name(self) -> str:
        return person_name(self)


# The only way to name a person to somebody else: never by their address
def person_name(user: User | None) -> str:
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.partition("@")[0]


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    # Empty when the caller may not see it (somebody else's address)
    email: str
    name: str
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    da
... [12877 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,users,login,private,utils}.py app/api/deps.py app/api/main.py app/utils.py
````
<details><summary>result, 2250 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/bc6cbf8f-c4f1-4f61-9b1b-78fde6cc134d/tool-results/bsrdv73bc.txt

Preview (start and end):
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
    ItemCreate,
    ItemEvent,
    ItemHistoryEntry,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    person_name,
[… 30.1KB omitted …]
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_item_shared_email(
    *, email_to: str, item_title: str, shared_by: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {shared_by} shared "{item_title}" with you'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_shared.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "shared_by": html.escape(shared_by),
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

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE HISTORY NAMES ARCHIVE DM-SHARE DM-EVENT; cat backend/app/email-templates/item_shared.html; ls packages hooks; cat backend/tests/conftest.py backend/tests/utils/*.py; cat .pre-commit-config.yaml
````
<details><summary>result, 21589 chars</summary>

````
# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: APP
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# HISTORY [feature]: Item history

What happened to an item, and who did it.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: APP
Contains: DM-EVENT, HIST-01, HIST-02, HIST-03

# NAMES [feature]: How people are named

What one person sees of another.

Rules: the shared ones, POL-BACKEND
In: APP
Contains: NAME-01

# ARCHIVE [feature]: Putting items away

Items can be archived and restored instead of deleted. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: APP
Contains: ARCH-01, ARCH-02

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
- Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)
- The row does not record who created the share (the item history does); `either person` in the request means the item's owner and the recipient.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: SHARE-DATA

# DM-EVENT [data_model]: ItemEvent table

Table model ItemEvent (table itemevent): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ondelete SET NULL, nullable, indexed); action ItemEventAction (created, changed, shared, permission_changed, unshared, archived, restored); at (timezone aware, not null). No ORM relationships: the database removes the history with the item. An entry is written in the same transaction as what it records, by the helper in app/crud.py that makes the change.
- A new kind of thing that can be done to an item gets its own action.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: HISTORY

# Bind
... [19089 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 12893 chars</summary>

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
    ItemCreate,
    ItemEvent,
    ItemHistoryEntry,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    person_name,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


def lock_item(session: SessionDep, id: uuid.UUID) -> Item | None:
    """
    Load an item for a change. Holding the lock until the commit keeps it from
    being archived in between. It does not block rows that only refer to it.
    """
    return session.get(Item, id, with_for_update={"key_share": True})


def ensure_not_archived(item: Item) -> None:
    """
    Every route that changes an item, or what belongs to it, calls this once the
    caller's right is established. Only restoring and deleting do without.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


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
    with you. `all`: own items and items shared with you. Archived items are
    left out; `archived=true` returns them instead of the others.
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
    count = sessi
... [10393 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/login.py app/api/routes/private.py app/api/routes/utils.py; cat app/utils.py | head -110; cat app/alembic/versions/0ade*.py
````
<details><summary>result, 17259 chars</summary>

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
    The user as `viewer` may see them: nobody else's address.
    """
    user_public = UserPublic.model_validate(user)
    if user.id != viewer.id:
        user_public.email = ""
        if not user.is_active:
            user_public.full_name = None
    return user_public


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
        
... [14759 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MAIL-01 MAIL-02 NAME-01 HIST-01 ARCH-01 DATA-01 DATA-02 --rule-titles; ls packages/react-email packages/react-email/*; cat packages/react-email/emails/item*; cat package.json packages/react-email/package.json; cat /opt/ursus/docs/node-types.md
````
<details><summary>result, 20002 chars</summary>

````
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item), by name as POL-PRIVACY says, never with the address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-02

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-01

# NAME-01 [behavior]: User endpoints do not give away addresses

Every user the API returns has a name (per POL-PRIVACY). When it is somebody other than the caller (the superuser's GET /users/, GET and PATCH /users/{user_id}), email is the empty string, and full_name is null if the account is deactivated.
- Decision: the reply to the request that sent an address may repeat it (POST /users/, POST /items/{id}/shares, the superuser's password recovery preview for an address in the path): the caller typed it, nothing is disclosed.
- Decision: email stays a string (empty when withheld) so that clients keep their type; full_name stays the stored value and is not replaced by the fallback name, so that saving a user form does not overwrite it.

Rules: the
... [17502 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; which bun; ls node_modules packages/react-email/node_modules 2>/dev/null | head; cat packages/react-email/ui/Layout.tsx; cat backend/tests/api/routes/test_item_archive.py | head -80; grep -n "alembic\|fe56\|head\|send_email" -r backend/tests | head -30; ls /work/handoff
````
<details><summary>result, 8189 chars</summary>

````
/root/.bun/bin/bun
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
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from time import sleep
from typing impo
... [5689 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "def test_downgrade\|migrat" -A30 backend/tests/api/routes/test_item_archive.py | head -70; cd backend; pytest -q 2>&1 | tail -5; ursus check --strict
````
<details><summary>result, 1099 chars</summary>

````
415:def test_migration_keeps_items_and_is_reversible(world: World, db: Session) -> None:
416-    world.archive()
417-    config = Config(str(Path(__file__).parents[3] / "alembic.ini"))
418-    config.set_main_option(
419-        "script_location", str(Path(__file__).parents[3] / "app" / "alembic")
420-    )
421-    db.commit()
422-    try:
423-        command.downgrade(config, "575ac9058169")
424-    finally:
425-        command.upgrade(config, "head")
426-    db.expire_all()
427-    item = db.get(Item, uuid.UUID(world.item_id))
428-    assert item is not None
429-    assert item.archived_at is None
430-    assert world.actions() == ["shared", "shared", "created"]
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
157 passed, 244 warnings in 81.82s (0:01:21)
ok: 0 error(s), 0 warning(s)
````
</details>

Baseline is green (157 tests, graph check ok). I'm now writing the comments and mail-setting rules into the spec graph, before the code.


**11. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T=tests/api/routes
ursus new feature COMMENTS --parent APP --title "Comments on items" --description "People discuss an item at the item. Backend only (backend/); all paths are below /api/v1." 
ursus new feature NOTIFY --parent APP --title "Which mails people get" --description "Who gets mail from the application, and how they turn it off."

ursus new policy POL-COMMENT-PRIVACY --severity hard --title "Superusers learn nothing about other people's comments" \
 --statement "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them: the privacy statement promises it. Being a superuser counts for nothing here: whoever asks for comments, or for anything derived from them (number, authors, times, history entries, mails), is treated by their ownership and share alone, and refused with 403 where they have neither. This binds everything added later." \
 --verification "pytest $T/test_item_comments.py -k superuser" --assert "403 on listing, adding and deleting for a superuser without ownership or share" --assert "a superuser's history of such an item shows no comment event and does not count one" --assert "a superuser whose share ended gets no comment mail" --link constrains:APP

ursus new policy POL-MAIL --severity hard --title "People can switch mails off and get none about their own acts" \
 --statement "Whoever has email_notifications off gets no mail from the application, whatever the occasion, except about the account itself (new account, forgotten password). Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence \`You can switch these mails off in your settings.\`, and the account mails do not carry it. This binds every mail added later." \
 --verification "pytest $T/test_mail_settings.py $T/test_item_comments.py -k mail" --assert "no share, comment or test mail to somebody who switched it off" --assert "no share or comment mail to the person who acted" --assert "share, comment and test mails end with the sentence" --assert "account mails are sent regardless and do not carry the sentence" --link constrains:APP

ursus new data_model DM-COMMENT --parent COMMENTS --title "Comment table" \
 --statement "Table model Comment (table comment): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); author_id (FK user.id, ondelete SET NULL, nullable, indexed); text of at most 2000 characters, not null, stored as sent; created_at (timezone aware, not null). No ORM relationships: comments are removed with their item by the database. Deleting an account keeps what its person wrote on other people's items, shown as by Former member." \
 --constraint "The database migration that adds the table and the user's email_notifications leaves existing users switched on and is reversible; downgrading removes the commented and comment_deleted history event
... [8638 more characters]
````
<details><summary>result, 1827 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/features/NOTIFY.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/policies/POL-MAIL.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COM-01.json
created nodes/behaviors/COM-02.json
created nodes/behaviors/COM-03.json
created nodes/behaviors/COM-04.json
created nodes/behaviors/COM-05.json
created nodes/behaviors/NOTIFY-01.json
created nodes/behaviors/NOTIFY-02.json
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
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-OWNER, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, COM-01, COM-02, COM-03, COM-04, COM-05, NOTIFY-01, NOTIFY-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-EVENT
ARCH-02	The archive is listed on request	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 29 nodes
DEC-ACCESS	One function decides item access	binds 22 nodes
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	An item's history is complete	binds 31 nodes
POL-OWNER	Only the content of an item is open to editors	binds 31 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 31 nodes
POL-MAIL	People can switch mails off and get none about their own acts	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(m, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true\n")
sub(m, """class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)
""", """class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    # Leaving the setting out keeps it, null is not a value of it
    @field_validator("email_notifications")
    @classmethod
    def reject_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value
""")
sub(m, """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item]""", """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item]""")
sub(m, """class UsersPublic(SQLModel):""", """# What only the account's own person gets to see
class UserMe(UserPublic):
    email_notifications: bool


class UsersPublic(SQLModel):""")
sub(m, """    restored = "restored"
""", """    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# Shown in the history only to those who may see the comments
COMMENT_ACTIONS = (ItemEventAction.commented, ItemEventAction.comment_deleted)
""")
sub(m, """# Generic message
""", """# Database model, no ORM relationships: rows are removed by database cascades
class Comment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the author's account is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc, sa_type=DateTime(timezone=True)
    )


class CommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def check_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("text must not be blank")
        # PostgreSQL cannot store it
     
... [15610 more characters]
````
<details><summary>result, 2598 chars</summary>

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
$ bun run --filter emails export
emails export: /usr/bin/bash: line 1: email: command not found
emails export: Exited with code 127
error: script "email:export" exited with code 127
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   backend/app/api/routes/item_shares.py
	modified:   backend/app/api/routes/items.py
	modified:   backend/app/api/routes/users.py
	modified:   backend/app/api/routes/utils.py
	modified:   backend/app/crud.py
	modified:   backend/app/models.py
	modified:   backend/app/utils.py
	modified:   packages/react-email/emails/item_shared.tsx
	modified:   packages/react-email/emails/test_email.tsx
	modified:   packages/react-email/ui/Layout.tsx
	modified:   specgraph/graph.json
	modified:   specgraph/nodes/behaviors/HIST-01.json
	modified:   specgraph/nodes/behaviors/MAIL-01.json
	modified:   specgraph/nodes/data-models/DM-EVENT.json
	modified:   specgraph/nodes/decisions/DEC-ACCESS.json
	modified:   specgraph/nodes/decisions/DEC-MAIL.json
	modified:   specgraph/nodes/domain/DOM-ACCESS.json
	modified:   specgraph/nodes/features/APP.json
	modified:   specgraph/nodes/policies/POL-HISTORY.json
	modified:   specgraph/nodes/policies/POL-OWNER.json

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	backend/app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
	backend/app/api/routes/item_comments.py
	packages/react-email/emails/item_commented.tsx
	specgraph/nodes/behaviors/COM-01.json
	specgraph/nodes/behaviors/COM-02.json
	specgraph/nodes/behaviors/COM-03.json
	specgraph/nodes/behaviors/COM-04.json
	specgraph/nodes/behaviors/COM-05.json
	specgraph/nodes/behaviors/NOTIFY-01.json
	specgraph/nodes/behaviors/NOTIFY-02.json
	specgraph/nodes/data-models/DM-COMMENT.json
	specgraph/nodes/features/COMMENTS.json
	specgraph/nodes/features/NOTIFY.json
	specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
	specgra
... [98 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; timeout 120 bun install --frozen-lockfile 2>&1 | tail -8; git status --short | grep -v specgraph
````
<details><summary>result, 606 chars</summary>

````
[1.71ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [10.36s]
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? backend/app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
?? backend/app/api/routes/item_comments.py
?? packages/react-email/emails/item_commented.tsx
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; bun run email:export 2>&1 | tail -8; git status --short | grep email; git diff --stat backend/app/email-templates
````
<details><summary>result, 873 chars</summary>

````
emails export: email-templates
emails export: ├── item_commented.html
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
?? backend/app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
 backend/app/email-templates/item_shared.html | 2 +-
 backend/app/email-templates/test_email.html  | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/import item_shares, items,/import item_comments, item_shares, items,/; s/^api_router.include_router(item_shares.router)$/&\napi_router.include_router(item_comments.router)/' app/api/main.py
grep -o '.\{300\}</html>' app/email-templates/item_commented.html; grep -c "switch these mails off in your settings" app/email-templates/*.html
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from httpx import Response
from sqlalchemy import text
from sqlmodel import Session

from app.core.config import settings
from app.core.db import engine
from app.models import Comment, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
SENTENCE = "You can switch these mails off in your settings."
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class World:
    """An owner's item, shared with an editor and two viewers."""

    def __init__(self, client: TestClient, db: Session, superuser: Headers) -> None:
        self.client = client
        self.db = db
        self.users: dict[str, User] = {}
        self.headers: dict[str, Headers] = {"superuser": superuser}
        for role in ("owner", "edit", "view", "other", "stranger"):
            user = create_random_user(db)
            self.users[role] = user
            self.headers[role] = authentication_token_from_email(
                client=client, email=user.email, db=db
            )
        self.item_id = self.create_item("Tea")
        for role, permission in (("edit", "edit"), ("view", "view"), ("other", "view")):
            self.share(role, permission)

    def create_item(self, title: str) -> str:
        response = self.client.post(
            f"{API}/items/", headers=self.headers["owner"], json={"title": title}
        )
        assert response.status_code == 200
        return str(response.json()["id"])

    def share(self, role: str, permission: str = "view") -> None:
        response = self.client.post(
            f"{self.url}/shares",
            headers=self.headers["owner"],
            json={"email": self.email(role), "permission": permission},
        )
        assert response.status_code == 200

    def share_superuser(self) -> None:
        response = self.client.post(
            f"{self.url}/shares",
            headers=self.headers["owner"],
            json={"e
... [19382 more characters]
````
<details><summary>result, 3414 chars</summary>

````
</p><p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">You can switch these mails off in your settings.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>
app/email-templates/item_commented.html:1
app/email-templates/item_shared.html:1
app/email-templates/new_account.html:0
app/email-templates/reset_password.html:0
app/email-templates/test_email.html:1
2 files reformatted, 21 files left unchanged
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 0ade25599850 -> b3f1c2a9d4e7, Add comment table and user.email_notifications
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
                self._conn.wait(
                    self._execute_gen(query, params, prepare=prepare, binary=binary)
                )
        except e._NO_TRACEBACK as ex:
>           raise ex.with_traceback(None)
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column user.email_notifications does not exist
E           LINE 1: ...d_password, "user".created_at AS user_created_at, "user".ema...
E                                                                        ^
E           [SQL: SELECT "user".email AS user_email, "user".is_active AS user_is_active, "user".is_superuser AS user_is_superuser, "user".full_name AS user_full_name, "user".id AS user_id, "user".hashed_password AS user_hashed_password, "user".created_at AS user_created_at, "user".email_notifications AS user_email_notifications 
E           FROM "user" 
E           WHERE "user".id = %(pk_1)s::UUID]
E           [parameters: {'pk_1': UUID('17405fc8-e4d9-43c7-8066-be6231ba54da')}]
E           (Background on this error at: https://sqlalche.me/e/20/f405)

../.venv/lib/python3.14/site-packages/psycopg/cursor.py:117: ProgrammingError
----------------------------- Captured stderr call -----------------------------
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade b3f1c2a9d4e7 -> 0ade25599850, Add comment table and user.email_notifications
INFO  [alembic.runtime.migration] Running downgrade 0ade2
... [914 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_frozen_covers" -B10 -A40 tests/api/routes/test_item_archive.py; grep -n "def test_migration_leaves" -B5 -A45 tests/api/routes/test_item_history.py
````
<details><summary>result, 4072 chars</summary>

````
187-    }
188-    return sorted(
189-        (method, path)
190-        for path, operations in app.openapi()["paths"].items()
191-        if path == prefix or path.startswith(f"{prefix}/")
192-        for method in operations
193-        if method != "get" and (method, path) not in allowed
194-    )
195-
196-
197:def test_frozen_covers_the_writing_routes() -> None:
198-    assert writes_below_an_item() == [
199-        ("delete", f"{ITEMS}/{{id}}/shares/{{user_id}}"),
200-        ("post", f"{ITEMS}/{{id}}/shares"),
201-        ("put", f"{ITEMS}/{{id}}"),
202-    ], "A new writing route: make it refuse archived items and add it below"
203-
204-
205-@pytest.mark.parametrize("who", ["owner", "superuser"])
206-def test_frozen_item_refuses_every_change(
207-    world: World,
208-    db: Session,
209-    superuser_token_headers: Headers,
210-    send_email: MagicMock,
211-    who: str,
212-) -> None:
213-    world.headers["superuser"] = superuser_token_headers
214-    newcomer = create_random_user(db).email
215-    viewer = world.users["view"]
216-    world.archive()
217-    before = world.state()
218-    send_email.reset_mock()
219-    requests: list[tuple[str, str, dict[str, str] | None]] = [
220-        ("put", "", {"title": "Coffee"}),
221-        ("put", "", {}),
222-        ("post", "/shares", {"email": newcomer, "permission": "view"}),
223-        ("post", "/shares", {"email": viewer.email, "permission": "edit"}),
224-        ("post", "/shares", {"email": viewer.email, "permission": "view"}),
225-        # Refused before anybody or any share is looked up
226-        ("post", "/shares", {"email": "nobody@example.com", "permission": "view"}),
227-        ("delete", f"/shares/{viewer.id}", None),
228-        ("delete", f"/shares/{uuid.uuid4()}", None),
229-    ]
230-
231-    for method, path, body in requests:
232-        response = world.client.request(
233-            method, f"{world.url}{path}", headers=world.headers[who], json=body
234-        )
235-        assert response.status_code == 409, (method, path, body)
236-        assert response.json() == {"detail": "Item is archived"}
237-
324-    url = f"{API}/users/me" if delete_account else f"{ITEMS}/{item_id}"
325-    assert client.delete(url, headers=headers).status_code == 200
326-    assert events_of(db, item_id) == 0
327-
328-
329:def test_migration_leaves_existing_items_without_history(
330-    client: TestClient, db: Session
331-) -> None:
332-    owner = make_user(db)
333-    headers = headers_f
... [1572 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text(); assert s.count(old) == 1, (f, old); p.write_text(s.replace(old, new))
a="tests/api/routes/test_item_archive.py"
sub(a, """    assert writes_below_an_item() == [
        ("delete", f"{ITEMS}/{{id}}/shares/{{user_id}}"),
""", """    assert writes_below_an_item() == [
        ("delete", f"{ITEMS}/{{id}}/comments/{{comment_id}}"),
        ("delete", f"{ITEMS}/{{id}}/shares/{{user_id}}"),
        ("post", f"{ITEMS}/{{id}}/comments"),
""")
sub(a, """    ]

    for method, path, body in requests:
        response = world.client.request(
            method, f"{world.url}{path}", headers=world.headers[who], json=body
        )
        assert response.status_code == 409""", """    ]
    # A superuser without a share gets 403 on comments before anything else
    if who == "owner":
        requests += [
            ("post", "/comments", {"text": "Hi"}),
            ("delete", f"/comments/{uuid.uuid4()}", None),
        ]

    for method, path, body in requests:
        response = world.client.request(
            method, f"{world.url}{path}", headers=world.headers[who], json=body
        )
        assert response.status_code == 409""")
h="tests/api/routes/test_item_history.py"
sub(h, """    db.commit()  # the migration must not wait for this session's locks
    command.downgrade(config, "c7da77eb8a43")""", """    owner_id = owner.id  # the older schema cannot load the user again
    db.commit()  # the migration must not wait for this session's locks
    command.downgrade(config, "c7da77eb8a43")""")
sub(h, "                owner_id=owner.id,\n                created_at", "                owner_id=owner_id,\n                created_at")
EOF
pytest -q -p no:warnings 2>&1 | tail -3; mypy app | tail -3; ty check app 2>&1 | tail -5; ruff check app tests; ruff format app tests --check; typos --version; ls ../.git/hooks | grep -v sample
````
<details><summary>result, 814 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bj5xvmrbi). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/bc6cbf8f-c4f1-4f61-9b1b-78fde6cc134d/tasks/bj5xvmrbi.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**18. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/bc6cbf8f-c4f1-4f61-9b1b-78fde6cc134d/tasks/bj5xvmrbi.output
````
<details><summary>result, 367 chars</summary>

````
........................................................................ [ 78%]
........................................                                 [100%]
184 passed in 155.04s (0:02:35)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
43 files already formatted
/bin/bash: line 77: typos: command not found

[exited with code 1]
````
</details>

All checks pass (184 tests). Next I'm breaking each stated rule in the source on purpose, to confirm that a test catches it.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
M = [
 ("superuser counts", "app/api/routes/item_comments.py", "item=item, as_superuser=False\n", "item=item\n"),
 ("history superuser", "app/api/routes/items.py", "item=item, as_superuser=False\n", "item=item\n"),
 ("mail superuser", "app/crud.py", "item=item, as_superuser=False)\n    ]", "item=item)\n    ]"),
 ("mail inactive", "app/crud.py", "        col(User.is_active),\n    )", "    )"),
 ("mail access", "app/crud.py", "        and get_item_access(session=session, user=user, item=item, as_superuser=False)\n", ""),
 ("opt-out", "app/crud.py", "return recipient.email_notifications and ", "return "),
 ("self", "app/crud.py", " and recipient.id != actor_id", ""),
 ("owner mail", "app/crud.py", "or_(col(User.id) == item.owner_id, col(User.id).in_(earlier_authors))", "col(User.id).in_(earlier_authors)"),
 ("commenters from this item", "app/crud.py", "        ItemEvent.item_id == item.id,\n        ItemEvent.action", "        ItemEvent.action"),
 ("share notify", "app/api/routes/item_shares.py", "is_new and notify and", "is_new and"),
 ("order", "app/api/routes/item_comments.py", "order_by(col(Comment.created_at), ", "order_by(col(Comment.created_at).desc(), "),
 ("list filter", "app/api/routes/item_comments.py", "        .where(Comment.item_id == id)\n        .order_by", "        .order_by"),
 ("limit", "app/api/routes/item_comments.py", "le=100", "le=1000"),
 ("add frozen", "app/api/routes/item_comments.py", "    ensure_not_archived(item)\n\n    # Read", "\n    # Read"),
 ("del frozen", "app/api/routes/item_comments.py", "    ensure_not_archived(item)\n    comment =", "    comment ="),
 ("del other item", "app/api/routes/item_comments.py", " or comment.item_id != id", ""),
 ("del rights", "app/api/routes/item_comments.py", "if current_user.id not in (comment.author_id, item.owner_id):", "if False:"),
 ("201", "app/api/routes/item_comments.py", ", status_code=201", ""),
 ("max", "app/models.py", "min_length=1, max_length=2000", "min_length=1, max_length=1999"),
 ("blank", "app/models.py", "if not value.strip():", "if False:"),
 ("nul", "app/models.py", 'if "\\x00" in value:', "if False:"),
 ("null setting", "app/models.py", "        if value is None:\n            raise ValueError(\"email_notifications", "        if False:\n            raise ValueError(\"email_notifications"),
 ("test mail off", "app/api/routes/utils.py", "if session.exec(switched_off).first():", "if False:"),
 ("test mail case", "app/api/routes/utils.py", "func.lower(User.email) == email_to.lower()", "User.email == email_to"),
 ("record comment", "app/crud.py", "        action=ItemEventAction.commented,\n    )\n    session.commit", "        action=ItemEventAction.changed,\n    )\n    session.commit"),
 ("escape", "app/utils.py", '"item_title": html.escape(item_title),\n            "commented_by"', '"item_title": item_title,\n            "commented_by"'),
]
for name, f, old, new in M:

... [512 more characters]
````
<details><summary>result, 530 chars</summary>

````
superuser counts caught
history superuser caught
mail superuser caught
mail inactive caught
mail access caught
opt-out caught
self caught
owner mail caught
commenters from this item SURVIVED
share notify caught
order caught
list filter caught
limit caught
add frozen caught
del frozen caught
del other item caught
del rights caught
201 caught
max caught
blank caught
nul caught
null setting caught
test mail off caught
test mail case caught
record comment caught
escape caught
 25 files changed, 299 insertions(+), 31 deletions(-)
````
</details>

One mutation survived: a comment on a different item would have counted as "commented before" without any test noticing. Adding that case.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p = pathlib.Path("tests/api/routes/test_item_comments.py"); s = p.read_text()
old = "def _my_id(world: World, role: str) -> str:"
assert s.count(old) == 1
s = s.replace(old, '''def test_mail_ignores_comments_on_other_items(
    world: World, send_email: MagicMock
) -> None:
    tea = world.item_id
    world.item_id = world.create_item("Coffee")
    world.share("view")
    world.added("view")

    world.item_id = tea
    send_email.reset_mock()
    world.added("owner")
    assert recipients(send_email) == []


''' + old)
p.write_text(s)
EOF
sed -i 's/^timeout.*//' /tmp/mut.py; python - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index('M = [')+len('M = [\n'); b=s.index('\n]\nfor name')
keep=[l for l in s[a:b].split('\n') if 'commenters from this item' in l]
open('/tmp/mut1.py','w').write(s[:a]+keep[0]+s[b:])
EOF
python /tmp/mut1.py; ruff format tests/api/routes/test_item_comments.py; ruff check app tests; cd ..; ursus context COM-01 COM-02 COM-03 COM-04 COM-05 NOTIFY-01 NOTIFY-02 MAIL-01 --rule-titles --checks | head -80; ursus check --strict; ursus fmt --check && echo fmt ok
````
<details><summary>result, 257 chars</summary>

````
commenters from this item caught
1 file left unchanged
All checks passed!
error: the argument '--rule-titles' cannot be used with '--checks'

Usage: ursus context --rule-titles <ID>...

For more information, try '--help'.
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit --help | grep -A2 -i "verification\|assert\|replace"; cat specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
````
<details><summary>result, 2238 chars</summary>

````
Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
--
      --replace <OLD> <NEW>       Replace a passage that stands exactly once in the title, text, constraints, checks, asserts and rationale (repeatable)
      --constraint <RULE>         Add a rule for this node alone (repeatable)
      --drop-constraint <TEXT>    Drop the constraint that contains TEXT (repeatable)
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries
      --assert <PROPERTY>         A property that the one --verification must prove (repeatable)
      --drop-verification <TEXT>  Drop the check whose command contains TEXT (repeatable)
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable)
      --category <CATEGORY>       
      --severity <SEVERITY>       
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-COMMENT-PRIVACY",
  "type": "policy",
  "title": "Superusers learn nothing about other people's comments",
  "statement": "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them: the privacy statement promises it. Being a superuser counts for nothing here: whoever asks for comments, or for anything derived from them (number, authors, times, history entries, mails), is treated by their ownership and share alone, and refused with 403 where they have neither. This binds everything added later.",
  "severity": "hard",
  "verification": [
    {
      "command": "pytest tests/api/routes/test_item_comments.py -k superuser",
      "asserts": [
        "403 on listing, adding and deleting for a superuser without ownership or share",
        "a superuser's history of such an item shows no comment event and does not count one",
        "a superuser whose share ended gets no comment mail"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit POL-COMMENT-PRIVACY --replace "test_item_comments.py -k superuser" "test_item_comments.py -k 'superuser or those_with_access'"; grep -h '"command"' specgraph/nodes/behaviors/HIST-01.json | head -2; ursus check --strict
cd backend; grep -ho '"command": "pytest [^"]*test_\(item_comments\|mail_settings\)[^"]*"' ../specgraph/nodes/*/*.json | sed 's/"command": "//; s/"$//' | sort -u > /tmp/cmds; while read -r c; do printf '%s => ' "$c"; eval "$c -q -p no:warnings" 2>&1 | tail -1; done < /tmp/cmds; mkdir -p /work/handoff; ls /work/handoff
````
<details><summary>result, 1233 chars</summary>

````
edited
      "command": "cd backend && pytest tests/api/routes/test_item_history.py -k 'read or paging or names'",
ok: 0 error(s), 0 warning(s)
pytest tests/api/routes/test_item_comments.py -k 'migration or account or item_deleted' => 3 passed, 19 deselected in 4.62s
pytest tests/api/routes/test_item_comments.py -k 'superuser or those_with_access' => 3 passed, 19 deselected in 5.55s
pytest tests/api/routes/test_item_comments.py -k add => 5 passed, 17 deselected in 8.01s
pytest tests/api/routes/test_item_comments.py -k delete => 4 passed, 18 deselected in 6.28s
pytest tests/api/routes/test_item_comments.py -k history => 1 passed, 21 deselected in 2.98s
pytest tests/api/routes/test_item_comments.py -k mail => 5 passed, 17 deselected in 10.77s
pytest tests/api/routes/test_item_comments.py -k read => 3 passed, 19 deselected in 4.75s
pytest tests/api/routes/test_mail_settings.py -k setting => 6 passed in 2.79s
pytest tests/api/routes/test_mail_settings.py -k share => 2 passed, 4 deselected in 1.02s
pytest tests/api/routes/test_mail_settings.py -k test_email => 1 passed, 5 deselected in 0.75s
pytest tests/api/routes/test_mail_settings.py tests/api/routes/test_item_comments.py -k mail => 11 passed, 17 deselected in 9.30s
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; for n in COM-01 COM-02 COM-03 COM-04 COM-05 DM-COMMENT NOTIFY-01 NOTIFY-02 MAIL-01 POL-MAIL POL-COMMENT-PRIVACY; do f=$(ls specgraph/nodes/*/$n.json); grep -q '"command": "pytest' $f && sed -i 's/"command": "pytest /"command": "cd backend \&\& pytest /' $f; done
ursus edit POL-COMMENT-PRIVACY --constraint "Decision: a superuser can still share an item with themselves (MANAGE-01). The item is then shared with them, and its owner finds that share in the history." 
ursus fmt --check && ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guessed, major.** POL-HISTORY (everything is recorded, and superusers can read histories) meets the request's "a superuser learns nothing about comments". Kept both: comment events are recorded, and left out of the history (and its count) for a superuser without ownership or share.
- **Guessed, major.** The request's condition ("unless ... shared with them") leaves open that a superuser shares an item with themselves (MANAGE-01) and then reads its comments. Left as is, noted in POL-COMMENT-PRIVACY and reported.
- **Guessed, minor.** "Nobody gets a mail about something they did themselves" vs. the superuser's test email to their own address: treated as a mail asked for, so sent unless switched off (NOTIFY-02).
- **Repository, minor.** The request says backend only, and POL-BACKEND says so too, but MAIL-01 and the repo keep email template sources in `packages/react-email/`. Edited the sources there and exported, rather than hand-editing the HTML.
- **Repository, minor.** `test_item_history.py::test_migration_leaves_existing_items_without_history` broke because it reloads a user while at an older schema; changed its setup only, as POL-BACKEND allows.
- **Tool, minor.** `ursus context ID... --rule-titles --checks` is refused (the two flags exclude each other). Ran the check commands from the node files instead.
- **Tool, minor.** `typos` (a pre-commit hook) is not installed here, so it was not run.
EOF
cd backend && pytest -q -p no:warnings tests/api/routes/test_item_comments.py tests/api/routes/test_mail_settings.py 2>&1 | tail -1; mypy app | tail -1; ty check app | tail -1; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; git add -A; git status --short; ursus affected --since HEAD | head -12
````
<details><summary>result, 2819 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
28 passed in 44.40s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
43 files already formatted
No new upgrade operations detected.
A  backend/app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
M  backend/app/api/main.py
A  backend/app/api/routes/item_comments.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/users.py
M  backend/app/api/routes/utils.py
M  backend/app/crud.py
A  backend/app/email-templates/item_commented.html
M  backend/app/email-templates/item_shared.html
M  backend/app/email-templates/test_email.html
M  backend/app/models.py
M  backend/app/utils.py
M  backend/tests/api/routes/test_item_archive.py
A  backend/tests/api/routes/test_item_comments.py
M  backend/tests/api/routes/test_item_history.py
A  backend/tests/api/routes/test_mail_settings.py
A  packages/react-email/emails/item_commented.tsx
M  packages/react-email/emails/item_shared.tsx
M  packages/react-email/emails/test_email.tsx
M  packages/react-email/ui/Layout.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/COM-01.json
A  specgraph/nodes/behaviors/COM-02.json
A  specgraph/nodes/behaviors/COM-03.json
A  specgraph/nodes/behaviors/COM-04.json
A  specgraph/nodes/behaviors/COM-05.json
M  specgraph/nodes/behaviors/HIST-01.json
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/behaviors/NOTIFY-01.json
A  specgraph/nodes/behaviors/NOTIFY-02.json
A  specgraph/nodes/data-models/DM-COMMENT.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/COMMENTS.json
A  specgraph/nodes/features/NOTIFY.json
A  specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
M  specgraph/nodes/policies/POL-HISTORY.json
A  specgraph/nodes/policies/POL-MAIL.json
M  specgraph/nodes/policies/POL-OWNER.json
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-01, POL-OWNER, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, COM-01, COM-02, COM-03, COM-04, COM-05, NOTIFY-01, NOTIFY-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-E
... [319 more characters]
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend && pytest -q -p no:warnings 2>&1 | tail -3 && cd .. && git commit -q -F - <<'EOF'
Add comments on items and a switch for mail notifications

People can comment on an item that is theirs or shared with them; the owner
and earlier commenters are told by mail. Superusers learn nothing about the
comments on items that are neither theirs nor shared with them.
users/me has email_notifications; switched off, only account mails are sent.

Rules changed:
- DOM-ACCESS. Old: the one exception for view and edit is removing their own
  share. New: they may also comment and delete their own comments, and for
  comments being a superuser counts for nothing.
- DEC-ACCESS. New: the one access function can leave the superuser right out.
- POL-OWNER. Old: the one exception is removing one's own share. New: also
  commenting and deleting own comments; deleting other people's comments is
  the owner's alone, not superusers'.
- POL-HISTORY. New: comment entries are recorded but shown only to those who
  may see the comments.
- HIST-01: entries and count leave comment events out for the others.
- DEC-MAIL: covers comment mails too, one task per recipient.
- MAIL-01: no share mail to the caller or to somebody who switched mails off.

Open decisions:
- Comment events are kept in the history and hidden from uninvolved superusers, not left unrecorded (COM-04, POL-HISTORY)
- A superuser may still share an item with themselves and then read its comments, not refused (POL-COMMENT-PRIVACY)
- Comments survive their author's account as Former member, not deleted with it (DM-COMMENT)
- Archived items take no new comments and no deletions (409), reading stays (COM-02, COM-03)
- A superuser with a share deletes only their own comments (COM-03)
- Deactivated accounts get no comment mail (COM-05)
- Somebody whose comments were all deleted still counts as an earlier commenter (COM-05)
- A test mail to one's own address is sent unless switched off, not always suppressed (NOTIFY-02)
- A suppressed test mail answers 201 with a message saying so, not an error (NOTIFY-02)
- The setting is visible and changeable only through /users/me (NOTIFY-01)
EOF
ursus sync --code backend 2>&1 | tail -8; git status --short | head
````
<details><summary>result, 237 chars</summary>

````
........................................................................ [ 77%]
.........................................                                [100%]
185 passed in 174.60s (0:02:54)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Comments are built: listing, adding, deleting, the mail to the owner and earlier commenters, and the `email_notifications` setting in `/users/me`. It is all in one commit, with the spec graph updated to match and a new database migration.

**Check the privacy statement before you publish it.** A superuser without ownership or a share gets 403 and sees no trace of comments, but two routes around that remain:
- **Self-sharing:** a superuser can still share any item with themselves and then read its comments. The owner can see that share in the item's history. Your wording ("unless it is shared with them") allows this, so I left it.
- **Account takeover:** a superuser can set any user's password and log in as that person.

If the statement should rule these out, both need their own change.

**What I decided for you**
- **History:** adding and deleting a comment is recorded, because the history has to be complete. Superusers who aren't the owner or shared with don't see those entries.
- **Existing rules:** view and edit users may now comment and delete their own comments. Only the item's owner, not a superuser, may delete other people's.
- **Archived items:** comments can still be read, but not added or deleted (409).
- **Deleted accounts:** their comments on other people's items stay, shown as "Former member".
- **Comment mails:** deactivated accounts get none. Someone whose comments were all deleted still counts as having commented.
- **Test mail:** it isn't sent to anyone who has mails switched off, and the response says so. A superuser can still send one to their own address if their mails are on.
- **New comment:** the response is 201, as your API rule for new things requires.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 185 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check` | no differences |
| `ursus check --strict`, `ursus sync --code backend` | ok |

I also broke the main rules in the code on purpose to see whether a test noticed. One gap showed up (comments on another item counting as "commented before"), and I added a test for it. `typos` isn't installed here, so that check did not run.

**Outside `backend/`:** the email template sources live in `packages/react-email/`, so I edited them there and exported the HTML. I did not regenerate the frontend client.

The work log is in `/work/handoff/worklog.md`.
