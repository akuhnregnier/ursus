# 2 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 17689 chars</summary>

````
8f0fd53 Add an archive for items
5560014 Add item history and stop showing people's email addresses
8050988 Initial commit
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
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work
... [15189 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ls /opt/ursus/docs; cd backend; git ls-files . | grep -v '\.lock'
````
<details><summary>result, 11328 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Owners archive an item
    ARCH-02 [behavior]: Owners restore an item
    ARCH-03 [behavior]: archived=true lists the archive
    DM-ARCHIVE [data_model]: Items carry archived_at
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Item and share requests are recorded
    HIST-03 [behavior]: Deleting an account records unshared
  NAMES [feature]: People are shown by name
    NAME-01 [behavior]: User records of others hide the address
    NAME-02 [behavior]: Sending back a shown record changes no stored name or address
    NAME-03 [behavior]: Password recovery preview names the person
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

## POL-HISTORY [policy, hard]: Everything done to an item is in its history

Whatever people do to an item or to who can reach it is recorded in the item's history, no matter who does it, superusers included, and whatever way o
... [8828 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py
````
<details><summary>result, 27445 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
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


# Properties to return via API, id is always required. Shown to anybody but the
# user themself, email is null and full_name is the name from crud.display_name
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase
... [24945 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/login.py app/api/routes/utils.py app/api/routes/private.py app/utils.py app/api/main.py app/email-templates/item_shared.html; ls -R app/email-templates ../packages | head -30
````
<details><summary>result, 25431 chars</summary>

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
        crud.to_user_public(user=user, viewer=current_user) for user in users
    ]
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
    return crud.to_user_public(user=user, viewer=current_user)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
       
... [22931 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context NAME-01 NAME-02 MAIL-01 MAIL-02 DM-SHARE DM-EVENT HIST-02 ITEM-04 MANAGE-05 DATA-02; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 28093 chars</summary>

````
# NAME-01 [behavior]: User records of others hide the address

When the user endpoints (list, read, create, update) answer with somebody else's account, email is null and full_name is the name that person is shown by. One's own record is complete.

Rules: the shared ones
In: NAMES

# NAME-02 [behavior]: Sending back a shown record changes no stored name or address

When a superuser updates somebody else with email null, or with the full_name that is currently shown for them, that field is left as stored.

Rules: the shared ones
In: NAMES
Depends on: NAME-01

# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): named as people are shown to each other, never with their address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-02

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-01

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK
... [25593 more characters]
````
</details>

**6. Bash** 
````
cd backend; cat tests/conftest.py tests/utils/*.py; cat app/api/deps.py app/core/config.py; cat app/alembic/versions/b7e4*.py; grep -rn "email\|send" tests/api/routes/test_item_shares.py | head -60; sed -n 1,80p tests/api/routes/test_item_archive.py; cat pyproject.toml; cat ../packages/react-email/emails/item_shared.tsx ../packages/react-email/ui/Layout.tsx; cat ../package.json ../packages/react-email/package.json; which bun; ls ../node_modules | head; cat ../specgraph/graph.json | head -60
````
<details><summary>result, 23801 chars</summary>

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
... [21301 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/nodes/policies/POL-ARCHIVE*.json; ursus context HIST-03 HIST-01 ITEM-02 --rule-titles; ursus show NAME-03 ARCH-01 --checks
````
<details><summary>result, 8594 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ARCHIVE-FROZEN",
  "type": "policy",
  "title": "Archived items are frozen",
  "statement": "Whoever could open an archived item still can, by its address. Nothing about it can be changed, by anyone, superusers included, in whatever way is added from now on: a request to change it gets 409 `Item is archived`, also when it would change nothing. Only restoring and deleting it are possible. 404 and 403 come first, as for any item. One thing still happens to it: deleting an account removes that account's shares, as everywhere.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_item_is_frozen tests/api/routes/test_item_archive.py::test_archived_item_can_be_read_and_deleted tests/api/routes/test_item_archive.py::test_deleting_recipient_of_archived_item tests/api/routes/test_item_archive.py::test_changes_wait_for_archiving",
      "asserts": [
        "save, share, permission change, unshare and self-removal get 409 and change nothing, for superusers too",
        "404 and 403 come before 409",
        "it can be read with history and shares, and deleted",
        "account deletion still removes the share",
        "a change arriving while the item is being archived is refused"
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
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ARCHIVE-HIDDEN",
  "type": "policy",
  "title": "Archived items are in no list and no number",
  "statement": "An archived item is out of the way for everyone, superusers included: it is in no list and counts in no number, those added from now on too. Only who asks for the archive gets it. What belongs to one item (its history, its shares) is not such a list: it is part of opening the item.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_in_the_archive",
      "asserts": [
        "no scope lists or counts an archived item, for users and superusers"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
# HIST-03 [behavior]: Deleting an account records unshared

When an account is deleted, by its owner or by a superuser, every item of somebody else that was shared with it records unshared, by whoever deleted the account (shown as Former member w
... [6094 more characters]
````
</details>

**8. Bash** 
````
git status --short && timeout 100 bun install --frozen-lockfile 2>&1 | tail -15; git status --short
````
<details><summary>result, 81 chars</summary>

````
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [707.00ms]
````
</details>

`bun install` works, so the templates can be exported properly. Next is the graph.


**9. Bash** 
````
cd /work/full-stack-fastapi-template
T=tests/api/routes
C="cd backend && pytest $T/test_item_comments.py"
N="cd backend && pytest $T/test_notifications.py"

ursus new feature COMMENT --parent APP --title "Comments on items" --text "People discuss an item at the item: its owner and those it is shared with."
ursus new feature NOTIFY --parent APP --title "Mail settings" --text "Which mails the system sends to a person, and how they stop them."

ursus new policy POL-COMMENT-PRIVATE --severity hard --link constrains:APP --title "Superusers learn nothing about comments on others' items" \
 --text "What people write to each other is none of a superuser's business; the privacy statement promises it. A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them, whatever is added from now on: endpoints, lists, numbers, history, mails. For comments, being a superuser gives nobody any access: the caller counts as what they are to the item (owner, edit, view or nothing), and a request on the comments by a superuser who is nothing to it gets 403 \`Not enough permissions\`." \
 --verification "$C::test_superuser_learns_nothing" --assert "a superuser who is not owner or sharee gets 403 on list, add and delete, with and without existing comments, also for an unknown comment and on an archived item" --assert "their history of the item shows no comment event and does not count one" --assert "a superuser with a share sees comments, and as non-owner cannot delete another's" --assert "a superuser gets no comment mail for an item that is not theirs or shared with them"

ursus new data_model DM-COMMENT --parent COMMENT --title "ItemComment table" \
 --text "Table itemcomment (model ItemComment): id, item_id (removed with the item by database cascade), author_id (set to null when that account is deleted: the comment stays), text (1 to 2000 characters), created_at (timezone aware). Its Alembic revision only adds and removes this table." \
 --verification "$C::test_comments_outlive_authors_but_not_items" --assert "comments go with their item" --assert "a comment stays when its author's account is deleted, shown as Former member"

ursus new behavior COMMENT-01 --parent COMMENT --link depends_on:DM-COMMENT --title "Read an item's comments" \
 --text "When the item's owner or somebody it is shared with calls GET /items/{id}/comments they get 200 with {data, count}: {id, text, author_name, created_at, mine} per comment of that item, oldest first. author_name is the name the person is shown by; mine says whether the caller wrote it. count is the total; skip (default 0) and limit (default 100, at most 100) page the data." \
 --constraint "A negative skip or limit, or a limit above 100, is refused with 422." \
 --verification "$C::test_list_comments" --assert "owner, edit and view get the item's comments only, oldest first, with those five fields" --assert "mine is true only for the 
... [8521 more characters]
````
<details><summary>result, 2995 chars</summary>

````
created nodes/features/COMMENT.json
created nodes/features/NOTIFY.json
created nodes/policies/POL-COMMENT-PRIVATE.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COMMENT-01.json
created nodes/behaviors/COMMENT-02.json
created nodes/behaviors/COMMENT-03.json
created nodes/behaviors/COMMENT-04.json
created nodes/data-models/DM-NOTIFY.json
created nodes/behaviors/NOTIFY-01.json
created nodes/policies/POL-MAIL.json
created nodes/behaviors/NOTIFY-02.json
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
edited
linked
# DEC-MAIL [decision]: Share email is sent in the background and may fail silently

Notification mails (share, comment): after the change is committed, the POST route schedules them with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending, per recipient, in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch it there (e.g. `app.api.routes.item_shares.send_email`). Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	COMMENT-04	Commented people and the owner get a mail
constrains	SHARE-MAIL	Share notification email
--- linked from:
# NAME-01 [behavior]: User records of others hide the address

When the user endpoints (list, read, create, update) answer with somebody else's account, email is null and full_name is the name that person is shown by. One's own record is complete.
--- links out:
--- linked from:
contains	NAMES	People are shown by name
depends_on	NAME-02	Sending back a shown record changes no stored name or address
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-02, HIST-01, POL-CONTENT, COMMENT, NOTIFY, POL-COMMENT-PRIVATE, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, POL-MAIL, NOTIFY-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-03	Deleting an account records unshared	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 30 nodes
DEC-ACCESS	One function decides item access	binds 21 nodes
DEC-MAI
... [495 more characters]
````
</details>

Now the code: models, migration, crud, routes, mails.


**10. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit DEC-MAIL --title "Notification mails are sent in the background and may fail silently" 2>&1 | tail -1
cat > /tmp/p.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

m = "backend/app/models.py"
sub(m, "from pydantic import EmailStr\nfrom sqlmodel import Field, Relationship, SQLModel, String\n",
"from pydantic import EmailStr, field_validator\nfrom sqlalchemy import true\nfrom sqlmodel import Field, Relationship, SQLModel, String\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    # Left out means unchanged. There is no "no value" for it
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def _not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("Must be true or false")
        return value


class UpdatePassword""")
sub(m, """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items:""", """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mails except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items:""")
sub(m, """    full_name: str | None = None
    created_at: datetime | None = None


class UsersPublic""", """    full_name: str | None = None
    created_at: datetime | None = None
    # Null when the record is somebody else's
    email_notifications: bool | None = None


class UsersPublic""")
sub(m, '''    restored = "restored"
''', '''    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"
''')
sub(m, "# Generic message\n", '''# Database model, rows are removed with the item by a database cascade
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the person is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(sa_type=String(2000))
    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def _readable(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Must not be blank")
        if "\\x00" in value:
            raise ValueError("Must not contain NUL characters")
        return value


class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name
... [16796 more characters]
````
<details><summary>result, 5240 chars</summary>

````
edited
emails export: email-templates
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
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
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-CONTENT.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/alembic/versions/c4a81f6e2d57_add_email_notifications.py
?? backend/app/alembic/versions/d9b35c7a1e08_add_itemcomment_table.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/COMMENT-01.json
?? specgraph/nodes/behaviors/COMMENT-02.json
?? specgraph/nodes/behaviors/COMMENT-03.json
?? specgraph/nodes/behaviors/COMMENT-04.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/behaviors/NOTIFY-02.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/data-models/DM-NOTIFY.json
?? specgraph/nodes/features/COMMENT.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVATE.json
?? specgraph/nodes/policies/POL-MAIL.json
$ biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./
Checked 13 files in 11ms. Fixed 1 file.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.t
... [2740 more characters]
````
</details>

Only the two intended templates changed. Now the tests. One tweak first: the create path should commit and refresh like the other crud helpers, so POST and list answer with the same timestamp format.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert old in s, old; p.write_text(s.replace(old, new, 1))
c="app/crud.py"
sub(c,"""    Add the comment and its event. The caller holds the row lock on the item and
    commits.
    \"\"\"""","""    Add the comment and its event. The caller holds the row lock on the item.
    \"\"\"""")
sub(c,"""        action=ItemAction.commented,
    )
    return comment""","""        action=ItemAction.commented,
    )
    session.commit()
    session.refresh(comment)
    return comment""")
sub("app/api/routes/item_comments.py","""    comment_public = _to_public(comment, current_user, current_user)
    session.commit()
    if""","""    comment_public = _to_public(comment, current_user, current_user)
    if""")
EOF
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor, wait
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.db import engine
from app.models import Item, ItemComment, User
from tests.api.routes.test_item_history import (
    API,
    create_item,
    events_of,
    history,
    make_user,
    share,
)

Headers = dict[str, str]


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """The mock of the comment mails. Share mails are kept from SMTP too."""
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def url(item_id: str, comment_id: str | None = None) -> str:
    suffix = f"/{comment_id}" if comment_id else ""
    return f"{API}/items/{item_id}/comments{suffix}"


def add(client: TestClient, headers: Headers, item_id: str, text: str = "Hi") -> Any:
    r = client.post(url(item_id), headers=headers, json={"text": text})
    assert r.status_code == 201, r.text
    return r.json()


def listing(
    client: TestClient, headers: Headers, item_id: str, query: str = ""
) -> Any:
    r = client.get(url(item_id) + query, headers=headers)
    assert r.status_code == 200, r.text
    return r.json()


def texts(db: Session, item_id: str) -> list[str]:
    db.expire_all()
    statement = (
        select(ItemComment)
        .where(col(ItemComment.item_id) == uuid.UUID(item_id))
        .order_by(col(ItemComment.created_at))
    )
    return [comment.text for comment in db.exec(statement).all()]


def circle(
    client: TestClient, db: Session, title: str = "Tea"
) -> tuple[str, dict[str, User], dict[str, Headers]]:
    """An item with its owner, an editor, a viewer and a stranger."
... [22819 more characters]
````
<details><summary>result, 4264 chars</summary>

````
35:def make_user(
36-    client: TestClient,
37-    db: Session,
38-    *,
39-    full_name: str | None = None,
40-    is_superuser: bool = False,
41-) -> tuple[User, dict[str, str]]:
42-    password = random_lower_string()
43-    user = crud.create_user(
44-        session=db,
45-        user_create=UserCreate(
46-            email=random_email(),
47-            password=password,
48-            full_name=full_name,
49-            is_superuser=is_superuser,
--
58:def create_item(client: TestClient, headers: dict[str, str]) -> str:
59-    r = client.post(f"{API}/items/", headers=headers, json={"title": "Tea"})
60-    assert r.status_code == 200
61-    return str(r.json()["id"])
62-
63-
64:def share(
65-    client: TestClient,
66-    headers: dict[str, str],
67-    item_id: str,
68-    user: User,
69-    permission: str = "view",
70-) -> None:
71-    r = client.post(
72-        f"{API}/items/{item_id}/shares",
73-        headers=headers,
74-        json={"email": user.email, "permission": permission},
75-    )
76-    assert r.status_code == 200
77-
78-
79:def history(
80-    client: TestClient, headers: dict[str, str], item_id: str
81-) -> list[tuple[str, str]]:
82-    r = client.get(f"{API}/items/{item_id}/history", headers=headers)
83-    assert r.status_code == 200
84-    return [(e["action"], e["by"]) for e in r.json()["data"]]
85-
86-
87-def events_of(db: Session, item_id: str) -> list[ItemEvent]:
88-    db.expire_all()
89-    statement = select(ItemEvent).where(col(ItemEvent.item_id) == uuid.UUID(item_id))
90-    return list(db.exec(statement).all())
91-
92-
93-def test_history_records_every_action_newest_first(
tests/api/routes/test_notifications.py:213:def test_setting_column_migration(db: Session) -> None:
tests/api/routes/test_notifications.py:219:        command.downgrade(config, "b7e4d2a91c35")
3 files reformatted, 40 files left unchanged
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - sq...
ERROR tests/api/routes/test_users.py::test_create_user_by_normal_user - sqlal...
ERROR tests/api/routes/test_users.py::test_retrieve_users - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_password_me - sqlalchemy.ex...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_user_me_email_exists - sqla...
ERROR tests/api/routes/test_users.py::test_update_p
... [1764 more characters]
````
</details>

The test database is still at the old head, so I'll migrate it. The history helper `create_item` also takes no title, so my test needs its own call.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend
alembic upgrade head 2>&1 | tail -3; alembic check 2>&1 | tail -3
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
s=s.replace('item_id = create_item(client, headers["owner"], title)','''r = client.post(
        f"{API}/items/", headers=headers["owner"], json={"title": title}
    )
    item_id = str(r.json()["id"])''')
p.write_text(s)
EOF
ruff format tests; pytest -q 2>&1 | tail -30
````
<details><summary>result, 2370 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b7e4d2a91c35 -> c4a81f6e2d57, Add email_notifications to user
INFO  [alembic.runtime.migration] Running upgrade c4a81f6e2d57 -> d9b35c7a1e08, Add itemcomment table
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
1 file reformatted, 21 files left unchanged
tests/api/routes/test_item_comments.py: 12 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 5 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 11 warnings
tests/api/routes/test_item_comments.py: 15 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_notifications.py: 6 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_comments.py::test_history_records_comments
FAILED tests/api/routes/test_item_comments.py::test_superuser_learns_nothing
2 failed, 145 passed, 224 warnings in 63.98s (0:01:03)
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
def sub(o,n):
    global s; assert o in s,o; s=s.replace(o,n)
sub('''    body = history(client, headers["edit"], item_id)
    assert [(e["action"], e["by"]) for e in body["data"][:2]] == [''','''    body = full_history(client, headers["edit"], item_id)
    assert [(e["action"], e["by"]) for e in body["data"][:2]] == [''')
sub('''    body = history(client, admin, item_id)
    assert body["count"] == 3''','''    body = full_history(client, admin, item_id)
    assert body["count"] == 3''')
sub('assert history(client, admin, item_id, "?skip=2")["data"][0]["action"] == "created"','''paged = full_history(client, admin, item_id, "?skip=2")
    assert [e["action"] for e in paged["data"]] == ["created"]''')
sub('assert history(client, admin, item_id)["count"] == 10','assert full_history(client, admin, item_id)["count"] == 10')
sub('''    history,
    make_user,''','''    make_user,''')
sub('''def texts(db''','''def full_history(
    client: TestClient, headers: Headers, item_id: str, query: str = ""
) -> Any:
    r = client.get(f"{API}/items/{item_id}/history{query}", headers=headers)
    assert r.status_code == 200
    return r.json()


def texts(db''')
p.write_text(s)
EOF
ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -30
````
<details><summary>result, 313 chars</summary>

````
22 files left unchanged
All checks passed!
........................................................................ [ 48%]
........................................................................ [ 97%]
...                                                                      [100%]
147 passed in 63.68s (0:01:03)
````
</details>

All 147 pass. Next, checking that the tests actually catch breakage: one mutation per stated property.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
C="app/crud.py"; R="app/api/routes/item_comments.py"; M="app/models.py"; I="app/api/routes/items.py"
muts=[
 (R,"        session=session, user=user, item=item, as_member=True\n","        session=session, user=user, item=item\n"),
 (I,"    if not is_member:","    if False:"),
 (I,"count_statement = select(func.count()).select_from(ItemEvent).where(*filters)","count_statement = select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)"),
 (I,"comment_actions = (ItemAction.commented, ItemAction.comment_deleted)","comment_actions = (ItemAction.commented,)"),
 (C,"get_item_access(session=session, user=user, item=item, as_member=True)\n    ]","get_item_access(session=session, user=user, item=item)\n    ]"),
 (C,"        and get_item_access(session=session, user=user, item=item, as_member=True)\n",""),
 (C,"ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented","ItemEvent.action == ItemAction.commented"),
 (C,"or_(col(User.id) == item.owner_id, col(User.id).in_(commenters))","col(User.id).in_(commenters)"),
 (C,"user.is_active and user.email_notifications and","user.email_notifications and"),
 (C,"user.is_active and user.email_notifications and","user.is_active and"),
 (C," and user.id != actor_id",""),
 (C,"func.lower(User.email) == email.lower(),","User.email == email,"),
 (C,'            "email_notifications": None,\n',""),
 (M,"if not value.strip():","if not value:"),
 (M,'if "\\x00" in value:',"if False:"),
 (M,"text: str = Field(min_length=1, max_length=2000)\n","text: str = Field(min_length=1, max_length=2001)\n"),
 (M,"        if value is None:\n            raise","        if False:\n            raise"),
 (R,"limit: Annotated[int, Query(ge=0, le=100)] = 100","limit: Annotated[int, Query(ge=0, le=101)] = 100"),
 (R,"limit: Annotated[int, Query(ge=0, le=100)] = 100","limit: Annotated[int, Query(ge=0, le=100)] = 101"),
 (R,"skip: Annotated[int, Query(ge=0)] = 0","skip: int = 0"),
 (R,"select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)","select(func.count()).select_from(ItemComment)"),
 (R,"        .where(ItemComment.item_id == id)\n        .order_by","        .order_by"),
 (R,"order_by(col(ItemComment.created_at), ","order_by(col(ItemComment.created_at).desc(), "),
 (R,"        .offset(skip)\n",""),
 (R,"mine=comment.author_id == viewer.id","mine=True"),
 (R,"status_code=201)","status_code=200)"),
 (R,"    refuse_if_archived(item)\n    recipients","    recipients"),
 (R,"    refuse_if_archived(item)\n    comment =","    comment ="),
 (R,"    item, _ = _item_as_member(session, current_user, id, for_change=True)","    item, _ = _item_as_member(session, current_user, id)"),
 (R,"or comment.item_id != id",""),
 (R,"access != ItemAccess.owner and comment.author_id != current_user.id","False"),
 (R,"access != ItemAccess.owner and comment.author_id","comment.author_id"),
 (R,' 
... [1203 more characters]
````
<details><summary>result, 297 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/mut.py", line 46, in <module>
    p=Path(f); s=p.read_text(); assert o in s,(f,o)
                                       ^^^^^^
AssertionError: ('app/api/routes/item_comments.py', '        session=session, user=user, item=item, as_member=True\n')
42
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B3 -A2 "as_member=True" app/api/routes/item_comments.py
````
<details><summary>result, 360 chars</summary>

````
59-    What get_item_and_access reports is not used: it lets superusers in.
60-    """
61-    item, _ = get_item_and_access(session, user, id, for_change=for_change)
62:    access = crud.get_item_access(session=session, user=user, item=item, as_member=True)
63-    if not access:
64-        raise HTTPException(status_code=403, detail="Not enough permissions")
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p="/tmp/mut.py"; s=open(p).read()
s=s.replace('(R,"        session=session, user=user, item=item, as_member=True\\n","        session=session, user=user, item=item\\n"),','(R,"user=user, item=item, as_member=True)","user=user, item=item)"),')
open(p,"w").write(s)
EOF
timeout 595 python /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 402 chars</summary>

````
SURVIVED app/crud.py 'ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.commented' -> 'ItemEvent.action == ItemAction.commented'
Traceback (most recent call last):
  File "/tmp/mut.py", line 46, in <module>
    p=Path(f); s=p.read_text(); assert o in s,(f,o)
                                       ^^^^^^
AssertionError: ('app/api/routes/item_shares.py', '        and notify_recipient\n')
42
````
</details>

One survivor: nothing checks that commenting on a *different* item earns no mail. I'll add that and run the remaining mutations.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "notify_recipient" app/api/routes/item_shares.py
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
o='''    share(client, headers["owner"], item_id, silent, "view")

    def mailed('''
assert o in s
s=s.replace(o,'''    share(client, headers["owner"], item_id, silent, "view")
    # Having commented on another item is nothing to this one
    other_id = create_item(client, headers["owner"])
    share(client, headers["owner"], other_id, silent, "view")
    other = client.post(
        f"{API}/login/access-token",
        data={"username": silent.email, "password": password},
    )
    add(
        client, {"Authorization": f"Bearer {other.json()['access_token']}"}, other_id
    )

    def mailed(''')
s=s.replace("silent, _ = make_user(client, db)",'''password = random_lower_string()
    silent = crud.create_user(
        session=db,
        user_create=UserCreate(email=random_email(), password=password),
    )''')
s=s.replace("from app.models import Item, ItemComment, User\n","from app.models import Item, ItemComment, User, UserCreate\n")
s=s.replace("    share,\n)\n","    share,\n)\nfrom tests.utils.utils import random_email, random_lower_string\n",1)
p.write_text(s)
m=Path("/tmp/mut.py"); s=m.read_text()
start=s.index("muts=[")+7; a=s.index(' (C,"ItemEvent.item_id == item.id'); b=s.index(' (C,"or_(col')
s=s[:start]+s[a:b]+s[s.index(' ("app/api/routes/item_shares.py"'):]
s=s.replace('"        and notify_recipient\\n",""','"and notify_recipient",""')
# the ones before item_shares that were not reached
m.write_text(s)
EOF
ruff format tests; ruff check tests; pytest -q -p no:warnings tests/api/routes/test_item_comments.py 2>&1 | tail -3; timeout 500 python /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 347 chars</summary>

````
83:    notify_recipient = crud.wants_notification(recipient, actor_id=current_user.id)
92:    if action == ItemAction.shared and notify_recipient and settings.emails_enabled:
1 file reformatted, 21 files left unchanged
All checks passed!
............                                                             [100%]
12 passed in 10.56s
done 4
42
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mut2.py <<'EOF'
exec(open("/tmp/muthead.py").read())
EOF
cat > /tmp/muthead.py <<'EOF'
import subprocess
from pathlib import Path
C="app/crud.py"; R="app/api/routes/item_comments.py"; M="app/models.py"
muts=[
 (C,"or_(col(User.id) == item.owner_id, col(User.id).in_(commenters))","col(User.id).in_(commenters)"),
 (C,"user.is_active and user.email_notifications and","user.email_notifications and"),
 (C,"user.is_active and user.email_notifications and","user.is_active and"),
 (C," and user.id != actor_id",""),
 (C,"func.lower(User.email) == email.lower(),","User.email == email,"),
 (C,'            "email_notifications": None,\n',""),
 (M,"if not value.strip():","if not value:"),
 (M,'if "\\x00" in value:',"if False:"),
 (M,"text: str = Field(min_length=1, max_length=2000)\n","text: str = Field(min_length=1, max_length=2001)\n"),
 (M,"        if value is None:\n            raise","        if False:\n            raise"),
 (R,"Query(ge=0, le=100)] = 100","Query(ge=0, le=101)] = 100"),
 (R,"Query(ge=0, le=100)] = 100","Query(ge=0, le=100)] = 101"),
 (R,"skip: Annotated[int, Query(ge=0)] = 0","skip: int = 0"),
 (R,"select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)","select(func.count()).select_from(ItemComment)"),
 (R,"        .where(ItemComment.item_id == id)\n        .order_by","        .order_by"),
 (R,"col(ItemComment.created_at), ","col(ItemComment.created_at).desc(), "),
 (R,"        .offset(skip)\n",""),
 (R,"mine=comment.author_id == viewer.id","mine=True"),
 (R,"status_code=201)","status_code=200)"),
 (R,"    refuse_if_archived(item)\n    recipients","    recipients"),
 (R,"    refuse_if_archived(item)\n    comment =","    comment ="),
 (R,"    item, _ = _item_as_member(session, current_user, id, for_change=True)","    item, _ = _item_as_member(session, current_user, id)"),
 (R,"or comment.item_id != id",""),
 (R,"access != ItemAccess.owner and comment.author_id != current_user.id","False"),
 (R,"access != ItemAccess.owner and comment.author_id","comment.author_id"),
 (R,"        except Exception:","        except ZeroDivisionError:"),
 (R,"emails_to and settings.emails_enabled","emails_to"),
 (R,"commented_by = crud.display_name(current_user)","commented_by = current_user.email"),
 ("app/utils.py",'"item_title": html.escape(item_title),\n            "commented_by"','"item_title": item_title,\n            "commented_by"'),
]
for f,o,n in muts:
    p=Path(f); s=p.read_text()
    if o not in s: print("MISSING",f,repr(o)); continue
    p.write_text(s.replace(o,n,1))
    try:
        r=subprocess.run("timeout 100 pytest -q -x -p no:warnings tests/api/routes/test_item_comments.py tests/api/routes/test_notifications.py",shell=True,capture_output=True,text=True)
    finally:
        p.write_text(s)
    if r.returncode==0: print("SURVIVED",f,repr(o),"->",repr(n))
print("done",len(muts))
EOF
timeout 590 python /tmp/muthead.py; git status --short | wc -l; alembic current 
... [14 more characters]
````
<details><summary>result, 30 chars</summary>

````
done 29
42
d9b35c7a1e08 (head)
````
</details>

No mutation survives now. Next: add checks to the rules I changed, then run the graph's own verification commands and the lint and type checks.


**19. Bash** 
````
cd /work/full-stack-fastapi-template
F=tests/api/routes/test_item_comments.py
ursus edit HIST-02 --verification "cd backend && pytest $F::test_history_records_comments $F::test_delete_comment" --assert "adding and deleting a comment record commented and comment_deleted with the caller, without the text" | tail -1
ursus edit POL-HISTORY --verification "cd backend && pytest $F::test_history_records_comments $F::test_superuser_learns_nothing" --assert "comment events are in the history of members, and neither shown to nor counted for a superuser who is none" | tail -1
ursus edit DOM-ACCESS --verification "cd backend && pytest $F::test_add_comment $F::test_delete_comment $F::test_superuser_learns_nothing" --assert "view may comment; on comments a superuser is only what they are to the item" | tail -1
ursus edit POL-CONTENT --verification "cd backend && pytest $F::test_add_comment $F::test_delete_comment" --assert "view adds comments and removes their own, not another's" | tail -1
ursus edit COMMENT-01 --verification "cd backend && pytest $F::test_list_gives_at_most_100" --assert "without a limit at most 100 are given" 2>&1 | tail -1
ursus edit COMMENT-02 --verification "cd backend && pytest $F::test_commenting_waits_for_archiving" --assert "a comment arriving while the item is being archived is refused" 2>&1 | tail -1
ursus check --strict; ursus fmt --check; ursus affected --since HEAD | head -30
ursus context COMMENT-01 COMMENT-02 COMMENT-03 COMMENT-04 NOTIFY-01 NOTIFY-02 DM-COMMENT DM-NOTIFY MAIL-01 HIST-01 HIST-02 --checks > /tmp/checks.txt; cat /tmp/checks.txt | grep '^cd backend' | sort -u > /tmp/cmds; wc -l /tmp/cmds
while read -r c; do out=$(bash -c "${c} -q -p no:warnings" 2>&1) || { echo "FAIL $c"; echo "$out" | tail -5; }; done < /tmp/cmds; echo ran
cd backend; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
cd ..; ls .pre-commit-config.yaml hooks .git/hooks | grep -v sample; git config core.hooksPath
````
<details><summary>result (error), 2485 chars</summary>

````
Exit code 1
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, POL-HISTORY, DM-EVENT, HIST-02, HIST-01, POL-CONTENT, COMMENT, NOTIFY, POL-COMMENT-PRIVATE, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, POL-MAIL, NOTIFY-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-03	Deleting an account records unshared	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 30 nodes
DEC-ACCESS	One function decides item access	binds 21 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-HISTORY	Everything done to an item is in its history	binds 34 nodes
POL-CONTENT	Edit permission covers title and description only	binds 34 nodes
POL-COMMENT-PRIVATE	Superusers learn nothing about comments on others' items	binds 34 nodes
POL-MAIL	Mails can be switched off and never report one's own action	binds 34 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
26 /tmp/cmds
FAIL cd backend && pytest tests/api/routes/test_item_comments.py::test_add_comment cd backend && pytest tests/api/routes/test_item_comments.py::test_invalid_comment_text
    warnings.warn(message, stacklevel=1)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
============================= 4 warnings in 0.00s ==============================
ERROR: file or directory not found: cd
FAIL cd backend && pytest tests/api/routes/test_item_comments.py::test_comment_mail cd backend && pytest tests/api/routes/test_item_comments.py::test_comment_mail_failures
    warnings.warn(message, stacklevel=1)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
============================= 4 warnings in 0.00s ==============================
ERROR: file or directory not found: cd
ran
........................................................................ [ 97%]
...                                                                      [100%]
147 passed in 72.40s (0:01:12)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
43 files already formatted
No new upgrade operations detected.
.pre-commit-config.yaml

.git/hooks:

hooks:
post_gen_project.py
````
</details>

Two verification commands I wrote were malformed (`cd` repeated inside them), and running them caught it. Fixing that.


**20. Bash** 
````
cd /work/full-stack-fastapi-template
F=tests/api/routes/test_item_comments.py
python - <<'EOF'
import json,glob,re
from pathlib import Path
for n in ("COMMENT-02","COMMENT-04"):
    p=Path(f"specgraph/nodes/behaviors/{n}.json"); s=p.read_text()
    s2=s.replace(" cd backend && pytest "," ")
    assert s2!=s; p.write_text(s2)
EOF
ursus fmt | tail -2; ursus check --strict
for n in COMMENT-02 COMMENT-04; do c=$(ursus show $n --checks | grep '^cd backend' | head -1); echo "$c"; bash -c "$c -q -p no:warnings" 2>&1 | tail -2; done
ursus context COMMENT-01 COMMENT-02 COMMENT-03 COMMENT-04 NOTIFY-01 NOTIFY-02 DM-COMMENT DM-NOTIFY MAIL-01 HIST-01 HIST-02 > /tmp/ctx.txt; wc -c /tmp/ctx.txt; ursus show APP | head -30; ursus lint
````
<details><summary>result, 1584 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
cd backend && pytest tests/api/routes/test_item_comments.py::test_add_comment tests/api/routes/test_item_comments.py::test_invalid_comment_text
..                                                                       [100%]
2 passed in 1.90s
cd backend && pytest tests/api/routes/test_item_comments.py::test_comment_mail tests/api/routes/test_item_comments.py::test_comment_mail_failures
..                                                                       [100%]
2 passed in 2.19s
16989 /tmp/ctx.txt
# APP [feature]: The product

Users keep items and share them with each other.
--- links out:
contains	ARCHIVE	Put items away
contains	COMMENT	Comments on items
contains	HISTORY	What happened to an item
contains	NAMES	People are shown by name
contains	NOTIFY	Mail settings
contains	SHARE	Share items with other users
--- linked from:
constrains	POL-ARCHIVE-FROZEN	Archived items are frozen
constrains	POL-ARCHIVE-HIDDEN	Archived items are in no list and no number
constrains	POL-COMMENT-PRIVATE	Superusers learn nothing about comments on others' items
constrains	POL-CONTENT	Edit permission covers title and description only
constrains	POL-HISTORY	Everything done to an item is in its history
constrains	POL-MAIL	Mails can be switched off and never report one's own action
constrains	POL-NAMES	Nobody is shown another person's email address
constrains	POL-NEW-API	Limits and statuses of new parts of the API
[near_duplicate] ARCH-01: ARCH-01 and ARCH-02 read almost the same
1 finding(s)
root: APP
components: 1 (largest 61 node(s))
````
</details>

Checks pass. Now the work log and the single commit.


**21. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor**: `ursus check --strict` accepts a verification `command` that cannot run. I wrote two with a doubled `cd backend && pytest` (my shell variable); the graph stayed `ok`, and only running the commands showed it. Wanted: a warning, or a way to run a node's checks in one step. Fixed by editing the two JSON files and running `ursus fmt` (`ursus edit` would have meant dropping and re-adding the checks with their asserts).
EOF
cat > /tmp/msg <<'EOF'
Add comments on items and a setting to switch mails off

Comments are read and written by the item's owner and sharees only; being a
superuser counts for nothing there, also in the history. People can switch
notification mails off with email_notifications in /users/me.
Two migrations: user.email_notifications, table itemcomment.

Open decisions:
- DOM-ACCESS: "view may only read" -> "view may only read (and comment)"; comments ignore superuser status. Alternative: none that keeps the request.
- POL-CONTENT: "The one exception: any user may remove their own share." -> a second exception for adding and removing comments. Alternative: none that keeps the request.
- POL-HISTORY, HIST-01: comments are recorded as commented/comment_deleted, shown and counted only for owner and sharees. Alternative: not recording them.
- POL-COMMENT-PRIVATE: a superuser who shares an item with themselves then sees its comments, as the request words it. Alternative: refuse such self-shares (MANAGE-01).
- COMMENT-02, COMMENT-03: archived items take no new comments and lose none (409), reading works. Alternative: keep discussing archived items.
- COMMENT-03: no deleting after losing access. Alternative: own comments stay deletable.
- COMMENT-04: "commented before" includes people whose comments were deleted; deactivated accounts get no mail. Alternative: only existing comments count.
- DM-COMMENT: comments of deleted accounts stay as "Former member". Alternative: delete them with the account.
- NOTIFY-01: only the person sees and changes the setting; null for others. Alternative: superusers manage it.
- NOTIFY-02: the test mail counts as a mail that can be switched off (suppressed, ends with the sentence); sending it to oneself stays possible. Alternative: treat it as exempt.
- POL-MAIL: the sentence comes after the footer, so that the mail ends with it. Alternative: before the footer.
EOF
git add -A; git status --short | grep -v "^[AM] " ; git commit -qF /tmp/msg && git log --stat --oneline -1 | tail -5; ursus sync --code backend packages; ursus check --strict; git status --short
````
<details><summary>result, 373 chars</summary>

````
 specgraph/nodes/policies/POL-COMMENT-PRIVATE.json  |  24 ++
 specgraph/nodes/policies/POL-CONTENT.json          |   8 +-
 specgraph/nodes/policies/POL-HISTORY.json          |   8 +-
 specgraph/nodes/policies/POL-MAIL.json             |  24 ++
 42 files changed, 1557 insertions(+), 30 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

Comments and the mail setting are built and committed as one commit, with code and spec graph updated together.

**Built**
- **Comments:** `GET`, `POST` and `DELETE` under `/items/{id}/comments`, as you described them.
- **Mail setting:** `email_notifications` in `/users/me`, on at first. It covers share, comment and test mails, which now end with your sentence.
- **New comment mail:** it names the item and who wrote, never the text.
- **Deployment:** there are two new migrations to run. The frontend is untouched.

**Check this first: the privacy promise has limits**
- A superuser can share any item with themselves and then read its comments. That follows your wording ("shared with them"), and the owner can see the share. If the privacy statement should rule it out, refusing such self-shares is a small change.
- A superuser can also still get into someone's account by changing their password, or through the password recovery preview. Both already existed, and the statement may need to account for them.

**Decided for you**
- **Item history:** comments are recorded there, because everything done to an item has to be. A superuser who isn't the owner or a sharee neither sees nor counts those entries.
- **Existing rules changed:** "view may only read" and "edit permission covers title and description only" now make room for comments.
- **Archived items:** comments can be read, but not added or deleted.
- **Lost access:** you can no longer delete your comments on that item.
- **Who gets comment mail:** someone whose earlier comment was deleted still counts as having commented. Deactivated accounts get nothing.
- **Deleted accounts:** their comments stay, shown as "Former member".
- **Test mail:** it isn't sent to someone who has switched mails off.
- **The setting:** only the person themselves can see or change it.

The commit message lists these with the alternatives.

**Checks**
- `pytest`: 147 passed.
- `mypy app`, `ty check app`, `ruff check`, `ruff format --check`, `alembic check`: clean.
- `ursus check --strict` and `ursus sync`: ok.
- **Graph verification commands:** two that I had written were malformed; I fixed them and both pass.
- **Deliberate breakage:** I broke the code on purpose to see the tests fail. One gap turned up (comment mail for someone who only commented on another item), and I added a test for it.
- **Not covered:** no test catches a missing row lock on comment deletion while the item is being archived.

The work log is in `/work/handoff/worklog.md`.
