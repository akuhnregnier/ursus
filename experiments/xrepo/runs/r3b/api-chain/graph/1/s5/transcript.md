# 1 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 954 chars</summary>

````
Exit code 1
02f077d Add assignee and due date to items, task list and time zones
c6cc59a Add comments on items and a switch for email notifications
b56c85c Add an archive for items
04347d2 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 11821 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and name it as `"root"` in `graph.json`. `ursus new` and `ursus lint` then point out what it does not contain.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing the file afterwards. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule fo
... [9321 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls specgraph/nodes/*; python - <<'E'
import json,glob
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    print("=====",f); print(json.dumps(json.load(open(f)),separators=(',',':')))
E
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (75.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8ac9b808-90fb-4f41-9aac-3f78840cf3bf/tool-results/bx652b2ti.txt

Preview (first 2KB):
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
      "id": "ITEM-01",
      "path": "nodes/behaviors/ITEM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-02",
      "path": "nodes/behaviors/ITEM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-03",
      "path": "nodes/behaviors/ITEM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-04",
      "path": "nodes/behaviors/ITEM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-05",
      "path": "nodes/behaviors/ITEM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-06",
      "path": "nodes/behaviors/ITEM-06.json",
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls . app app/api app/api/routes app/core tests tests/* app/email-templates app/email-templates/*; cat app/models.py app/crud.py app/utils.py app/api/routes/items.py app/api/deps.py app/api/main.py; cat ../hooks/* 2>/dev/null | head -50; ls ../scripts scripts; cat ../.pre-commit-config.yaml
````
<details><summary>result, 2201 chars</summary>

````
<persisted-output>
Output too large (44.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8ac9b808-90fb-4f41-9aac-3f78840cf3bf/tool-results/by1yri5y8.txt

Preview (first 2KB):
app/email-templates/item_assigned.html
app/email-templates/item_commented.html
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
tests/__init__.py
tests/conftest.py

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

app/api:
__init__.py
deps.py
main.py
routes

app/api/routes:
__init__.py
item_comments.py
item_history.py
item_shares.py
items.py
login.py
private.py
tasks.py
users.py
utils.py

app/core:
__init__.py
config.py
db.py
security.py

app/email-templates:
item_assigned.html
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api:
__init__.py
routes

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
user.py
utils.py
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from functools import cache
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


@cache
def time_zone_names() -> frozenset[str]:
    # The two others are not places: the server's own zone and a placeholder
    return frozenset(available_timezones() - {"localtime", "Factory"})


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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import json,glob
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    d=json.load(open(f)); d.pop('verification',None) if False else None
    for v in d.get('verification',[]) if isinstance(d.get('verification'),list) else []: v.pop('asserts',None)
    print(f.split('/')[-1], json.dumps({k:v for k,v in d.items() if k not in('id',)},separators=(',',':')))
E
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
ARCH-01.json {"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"behavior","title":"Archive and restore an item","expectation":"When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, they get 200 with the item, archived_at set to the time of archiving or null again. Archiving something archived (archived_at keeps its first value) or restoring something that is not changes nothing and is no error. Anyone else gets 403, an unknown item 404.","constraints":["Both lock the item row before looking at archived_at, so that requests at the same time record one event.","Each actual change adds one history event by the caller: archived or restored."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore cd backend && pytest tests/api/routes/test_item_archive.py::test_only_owner_and_superuser_archive_and_restore cd backend && pytest tests/api/routes/test_item_archive.py::test_waiting_for_the_same_archive_change_records_nothing"}],"links":{"depends_on":["DM-ARCHIVE"]}}
ARCH-02.json {"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"behavior","title":"Lists hold either the archive or the rest","expectation":"When GET /items/ is called with archived=true, data and count hold only the archived items among those the same call would otherwise cover, for every scope and without; without it (or with false) they hold only the items that are not archived.","constraints":["Decision: the archive is ordered and paged like the other lists (created_at desc, id desc; not by archived_at)."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_listed_on_request"}],"links":{"depends_on":["DM-ARCHIVE"]}}
ARCH-03.json {"$schema":"https://ursus.invalid/schemas/node.schema.json","type":"behavior","title":"An archived item can be opened but not changed","expectation":"When an item is archived, GET /items/{id}, its history and (for owner and superusers) its shares answer as before, while PUT /items/{id}, POST /items/{id}/shares and DELETE /items/{id}/shares/{user_id} (also of the caller's own share) answer 409 `Item is archived` and change and record nothing. DELETE /items/{id} works as before.","constraints":["404 and 403 come first (DOM-ACCESS); 409 comes before any look at shares or users, and also when the request would change nothing.","Whatever changes an item or its shares reads it wit
... [7540 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(python -c "
import json;print(' '.join(n['id'] for n in json.load(open('specgraph/graph.json'))['nodes'] if n['expectedType'] in('policy','domain','decision','feature')))") > /tmp/ctx.txt 2>&1; wc -c /tmp/ctx.txt; head -c 19000 /tmp/ctx.txt
````
<details><summary>result, 19019 chars</summary>

````
23545 /tmp/ctx.txt
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: APP
Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)

# SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: SHARE, APP (2 hops)
Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)

# SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: SHARE, APP (2 hops)
Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

# SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], POL-HISTORY [inherited], POL-CONTENT [inherited], POL-ARCHIVED [inherited], POL-PRIVATE-COMMENTS [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: SHARE, APP (2 hops)
Contains: MANAGE-01 (Owner shares an item by email), MANAGE-02 (Sharing agai
... [16519 more characters]
````
</details>

**7. Bash** 
````
tail -c 4600 /tmp/ctx.txt
````
<details><summary>result, 4597 chars</summary>

````
Not enough permissions`, whether or not there are comments. Being a superuser gives no rights on comments: membership is decided by crud.is_item_member, never by crud.get_item_access.",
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
  ]
}


# POL-MAIL [policy]: People can switch our mails off, and get none about their own doing

{
  "statement": "A person whose email_notifications is off gets no mail from us, whatever the occasion, and nobody gets a mail about something they did themselves. The one exception to the switch is mail about the account itself, which today is new account and password recovery. Every mail that can be switched off ends with the sentence `You can switch these mails off in your settings.`; the account mails do not. This binds every mail added later.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_email_notifications.py::test_no_share_mail_when_switched_off tests/api/routes/test_email_notifications.py::test_no_share_mail_to_oneself tests/api/routes/test_email_notifications.py::test_test_mail_respects_the_setting tests/api/routes/test_email_notifications.py::test_password_recovery_is_sent_when_switched_off tests/api/routes/test_email_notifications.py::test_switchable_mails_end_with_the_sentence tests/api/routes/test_email_notifications.py::test_new_account_mail_has_no_switch_off_sentence tests/api/routes/test_item_comments.py::test_comment_mail_recipients",
      "asserts": [
        "no share, comment or test mail to someone who switched off",
        "password recovery is still sent",
        "nobody is mailed about their own share or comment",
        "switchable mails end with the sentence, account mails lack it"
      ]
    }
  ],
  "constraints": [
    "POST /utils/test-email/ to the address of an account with notifications off sends nothing and answers 409 `This person has switched email notific
... [2097 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py | sed -n 60,400p
````
<details><summary>result, 7421 chars</summary>

````
    def check_time_zone(cls, value: str) -> str:
        if value not in time_zone_names():
            raise ValueError("Unknown time zone")
        return value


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
    # Where the person is: decides which day it is for them
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # Null for everyone but the account itself
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    email_notifications: bool
    time_zone: str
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
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    own
... [4921 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/routes/items.py
````
<details><summary>result, 23299 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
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


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def display_name(us
... [20799 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/deps.py app/api/main.py app/api/routes/item_shares.py app/api/routes/item_comments.py app/utils.py
````
<details><summary>result, 19614 chars</summary>

````
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, Query, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import Item, TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]

# Paging of lists: at most 100 entries at a time
SkipQuery = Annotated[int, Query(ge=0)]
LimitQuery = Annotated[int, Query(ge=0, le=100)]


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


def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item or its shares.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_history,
    item_shares,
    items,
    login,
    private,
    tasks,
    users,
    utils,
)
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_r
... [17114 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; for i in DEC-MAIL MAIL-01 CMT-01 ASSIGN-02 ASSIGN-03 ASSIGN-04 ITEM-05 ITEM-06 ITEM-07; do f=$(ls specgraph/nodes/*/$i.json 2>/dev/null); [ -n "$f" ] && { echo "== $i"; python -c "
import json;d=json.load(open('$f'));[d.pop(k,None) for k in ('\$schema','verification')];print(json.dumps(d,separators=(',',':')))"; }; done; ls specgraph/nodes/*
````
<details><summary>result, 8500 chars</summary>

````
== DEC-MAIL
{"id":"DEC-MAIL","type":"decision","title":"Notification mails about items are sent in the background and may fail silently","category":"pattern","statement":"After the change (share, comment, assignment) is committed, the route that made it schedules one FastAPI BackgroundTasks task per mail, only when settings.emails_enabled and only to people POL-MAIL allows. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route modules import send_email from app.utils by name, so tests patch it there (e.g. `app.api.routes.item_shares.send_email`). Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.","metadata":{"rationale":"A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.","rejected_alternatives":[{"title":"Send inline like create_user does","reason":"An exception or a slow SMTP server would fail or stall the share request."},{"title":"Task queue with retries","reason":"No queue exists in the project and delivery guarantees were not requested."}]},"links":{"constrains":["SHARE-MAIL","COMMENTS","ASSIGN"]}}
== MAIL-01
{"id":"MAIL-01","type":"behavior","title":"First share emails the recipient","expectation":"When a share is created for a person who had none on that item, one email goes to that person (unless POL-MAIL forbids it: notifications off, or they shared it with themselves) naming the item title and who shared it; changing or repeating an existing share sends nothing.","constraints":["`Who shared it` is the caller (also when a superuser shares another's item), named as POL-NAMES defines it, without an address.","Decision: sharing again after the share was removed is a first share and emails again.","app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared \"{item_title}\" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.","render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).","Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported 
... [6000 more characters]
````
</details>

I've read the spec graph and the main code. Next I'll look at the task list logic, the existing tests and the mail templates, then design the three endpoints.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/app/api/routes/tasks.py; cat backend/app/email-templates/item_assigned.html | head -c 600; echo; ls packages/react-email packages/react-email/emails packages/react-email/components 2>/dev/null; cat packages/react-email/emails/item_assigned.tsx packages/react-email/package.json; cat package.json; which bun node
````
<details><summary>result, 5141 chars</summary>

````
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import APIRouter
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, LimitQuery, SessionDep, SkipQuery
from app.api.routes.items import to_public_list
from app.models import Item, TaskPublic, TasksPublic, get_datetime_utc

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: SkipQuery = 0,
    limit: LimitQuery = 100,
) -> Any:
    """
    Retrieve the items assigned to you, the earliest due first.
    """
    filters = (
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    )
    count = session.exec(select(func.count()).select_from(Item).where(*filters)).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(
            col(Item.due_on).asc().nulls_last(),
            col(Item.created_at).desc(),
            col(Item.id).desc(),
        )
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    today = get_datetime_utc().astimezone(ZoneInfo(current_user.time_zone)).date()
    tasks = [
        TaskPublic.model_validate(
            item,
            update={"overdue": item.due_on is not None and item.due_on < today},
        )
        for item in to_public_list(session, items, accesses)
    ]
    return TasksPublic(data=tasks, count=count)
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item assigned to you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-
packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_assigned.tsx
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
imp
... [2641 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_tasks.py | head -120; cat tests/conftest.py tests/utils/*.py; grep -n "def test_switchable_mails\|def test_new_account_mail" -A30 tests/api/routes/test_email_notifications.py; for i in ASSIGN-05 ASSIGN-06 CMT-04; do cat ../specgraph/nodes/behaviors/$i.json; done; cat ../specgraph/nodes/data-models/DM-ASSIGN.json; cat ../specgraph/nodes/features/APP.json
````
<details><summary>result, 14648 chars</summary>

````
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
        yield mock


class Person:
    def __init__(self, client: TestClient, db: Session, **fields: Any) -> None:
        user_in = UserCreate(
            email=random_email(), password=random_lower_string(), **fields
        )
        user = crud.create_user(session=db, user_create=user_in)
        self.id = str(user.id)
        self.email = user.email
        self.headers = authentication_token_from_email(
            client=client, email=user.email, db=db
        )


def make_item(client: TestClient, owner: Person, **fields: Any) -> str:
    body = {"title": "Tea"} | fields
    response = client.post(f"{ITEMS}/", headers=owner.headers, json=body)
    assert response.status_code == 200, response.text
    return str(response.json()["id"])


def share(
    client: TestClient, owner: Person, item_id: str, who: Person, permission: str
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=owner.headers,
        json={"email": who.email, "permission": permission},
    )
    assert response.status_code == 200


def put(client: TestClient, who: Person, item_id: str, **fields: Any) -> Any:
    return client.put(f"{ITEMS}/{item_id}", headers=who.headers, json=fields)


def read(client: TestClient, who: Person, item_id: str) -> Any:
    response = client.get(f"{ITEMS}/{item_id}", headers=who.headers
... [12148 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "delete" -B3 -A25 backend/app/api/routes/users.py | sed -n 1,90p; python - <<'E'
import inspect
from emails.backend.response import SMTPResponse, Response
print(inspect.getsource(Response)); print(inspect.getsource(SMTPResponse))
E
cat packages/react-email/ui/Callout.tsx packages/react-email/ui/Layout.tsx; (bun run email:export 2>&1 | tail -20); git status --short
````
<details><summary>result, 9003 chars</summary>

````
2-from typing import Any
3-
4-from fastapi import APIRouter, Depends, HTTPException
5:from sqlmodel import col, delete, func, select
6-
7-from app import crud
8-from app.api.deps import (
9-    CurrentUser,
10-    SessionDep,
11-    get_current_active_superuser,
12-)
13-from app.core.config import settings
14-from app.core.security import get_password_hash, verify_password
15-from app.models import (
16-    Item,
17-    Message,
18-    UpdatePassword,
19-    User,
20-    UserCreate,
21-    UserPublic,
22-    UserRegister,
23-    UsersPublic,
24-    UserUpdate,
25-    UserUpdateMe,
26-)
27-from app.utils import generate_new_account_email, send_email
28-
29-router = APIRouter(prefix="/users", tags=["users"])
30-
--
144-    return current_user
145-
146-
147:@router.delete("/me", response_model=Message)
148:def delete_user_me(session: SessionDep, current_user: CurrentUser) -> Any:
149-    """
150-    Delete own user.
151-    """
152-    if current_user.is_superuser:
153-        raise HTTPException(
154:            status_code=403, detail="Super users are not allowed to delete themselves"
155-        )
156-    crud.remove_shares_of_user(
157-        session=session, user=current_user, actor_id=current_user.id
158-    )
159:    session.delete(current_user)
160-    session.commit()
161:    return Message(message="User deleted successfully")
162-
163-
164-@router.post("/signup", response_model=UserPublic)
165-def register_user(session: SessionDep, user_in: UserRegister) -> Any:
166-    """
167-    Create new user without the need to be logged in.
168-    """
169-    user = crud.get_user_by_email(session=session, email=user_in.email)
170-    if user:
171-        raise HTTPException(
172-            status_code=400,
173-            detail="The user with this email already exists in the system",
174-        )
175-    user_create = UserCreate.model_validate(user_in)
176-    user = crud.create_user(session=session, user_create=user_create)
177-    return user
178-
179-
180-@router.get("/{user_id}", response_model=UserPublic)
181-def read_user_by_id(
182-    user_id: uuid.UUID, session: SessionDep, current_user: CurrentUser
183-) -> Any:
184-    """
185-    Get a specific user by id.
186-    """
--
230-    return to_public(db_user, current_user)
231-
232-
233:@router.delete("/{user_id}", dependencies=[Depends(get_current_active_superuser)])
234:def delete_user(
235-    session: SessionDep, current_user: CurrentUser, user_id: uuid.UUID
236-) -> Message:
237-    """
238- 
... [6503 more characters]
````
</details>

The template export works and leaves the existing files unchanged. Next I'll check how the tests freeze time.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_overdue_by" -B12 -A40 tests/api/routes/test_tasks.py
````
<details><summary>result, 1978 chars</summary>

````
350-    db.commit()
351-    assert len(tasks(client, me)["data"]) == 100
352-    for params in ({"limit": 101}, {"limit": -1}, {"skip": -1}):
353-        response = client.get(TASKS, headers=me.headers, params=params)
354-        assert response.status_code == 422
355-
356-
357-@pytest.mark.parametrize(
358-    "zone, today",
359-    # At 2030-03-10 11:30 UTC it is already the 11th in Auckland
360-    [("Pacific/Honolulu", 10), ("UTC", 10), ("Pacific/Auckland", 11)],
361-)
362:def test_overdue_by_the_callers_day(
363-    client: TestClient, db: Session, zone: str, today: int
364-) -> None:
365-    me = Person(client, db)
366-    client.patch(f"{API}/users/me", headers=me.headers, json={"time_zone": zone})
367-    for day in (9, 10, 11):
368-        make_item(client, me, assignee_id=me.id, due_on=f"2030-03-{day:02}")
369-    make_item(client, me, assignee_id=me.id)
370-    now = datetime(2030, 3, 10, 11, 30, tzinfo=UTC)
371-    with patch("app.api.routes.tasks.get_datetime_utc", return_value=now):
372-        data = tasks(client, me)["data"]
373-    assert [t["overdue"] for t in data] == [day < today for day in (9, 10, 11)] + [
374-        False
375-    ]
376-
377-
378-def test_time_zone_setting(client: TestClient, db: Session) -> None:
379-    me = Person(client, db)
380-    url = f"{API}/users/me"
381-    assert client.get(url, headers=me.headers).json()["time_zone"] == "UTC"
382-    response = client.patch(
383-        url, headers=me.headers, json={"time_zone": "Pacific/Auckland"}
384-    )
385-    assert response.json()["time_zone"] == "Pacific/Auckland"
386-    client.patch(url, headers=me.headers, json={"full_name": "Me"})
387-    for bad in ("Mars/Olympus", "pacific/auckland", "localtime", "Factory", "", None):
388-        response = client.patch(url, headers=me.headers, json={"time_zone": bad})
389-        assert response.status_code == 422, bad
390-    assert client.get(url, headers=me.headers).json()["time_zone"] == "Pacific/Auckland"
````
</details>

Now the implementation.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/impl.py <<'PY'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

p = "app/models.py"
sub(p, '    due_changed = "due_changed"\n', '    due_changed = "due_changed"\n    transferred = "transferred"\n')
sub(p, "# Generic message\n", '''class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# The morning overview, all numbers about the caller
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersPublic(SQLModel):
    sent: int


# Generic message
''')

p = "app/crud.py"
sub(p, "from typing import Any\n", "from datetime import date, datetime\nfrom typing import Any\nfrom zoneinfo import ZoneInfo\n")
sub(p, "def record_item_event(\n", '''def today_of(user: User, now: datetime) -> date:
    """
    The day it is at the instant `now` where the user is.
    """
    return now.astimezone(ZoneInfo(user.time_zone)).date()


def record_item_event(
''')
sub(p, "def _item_access(\n", '''def transfer_item(
    *, session: Session, item: Item, new_owner: User, actor_id: uuid.UUID
) -> None:
    """
    Give an item (read with get_item_for_change) to somebody who does not own it.

    The new owner's share goes, the previous owner gets one with edit. The
    assignee stays: whoever could be assigned before still can.
    """
    previous_owner_id = item.owner_id
    session.exec(
        delete(ItemShare).where(
            col(ItemShare.item_id) == item.id, col(ItemShare.user_id) == new_owner.id
        )
    )
    item.owner_id = new_owner.id
    session.add(item)
    session.add(
        ItemShare(
            item_id=item.id,
            user_id=previous_owner_id,
            permission=SharePermission.edit,
        )
    )
    record_item_event(
        session=session,
        item_id=item.id,
        actor_id=actor_id,
        action=ItemAction.transferred,
    )
    session.commit()
    session.refresh(item)


def _item_access(
''')

p = "app/api/routes/tasks.py"
sub(p, "from zoneinfo import ZoneInfo\n\n", "\n")
sub(p, "today = get_datetime_utc().astimezone(ZoneInfo(current_user.time_zone)).date()", "today = crud.today_of(current_user, get_datetime_utc())")

p = "app/api/routes/items.py"
sub(p, "    ItemShare,\n    ItemsPublic,\n", "    ItemShare,\n    ItemsPublic,\n    ItemTransfer,\n")
sub(p, "from app.utils import generate_item_assigned_email, send_email\n", '''from app.utils import (
    generate_item_assigned_email,
    generate_item_transferred_email,
    send_email,
)
''')
sub(p, "def _set_archived(\n", '''def send_item_transferred_email(
    *, email_to: str, item_title: str, transferred_by: str
) -> None:
    """
    Tell the new owner. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_transferred_email(
            email_to=email_to, item_titl
... [12699 more characters]
````
<details><summary>result, 791 chars</summary>

````
0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/task_reminder.html
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/task_reminder.tsx
rgin-bottom:18px;margin-left:0">These items are assigned to you and are due:</p>{% for task in tasks %}<table align="center" width="100%" border="0" cellPadding="0" c
2px;word-break:break-all">{{ task.due_on }}</span></p></td></tr></tbody></table>{% endfor %}<p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margi
Checked 8 files in 6ms. No fixes applied.
````
</details>

Next, the tests. I'm also making the transfer's recipient lock tolerate an account being deleted at the same moment.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'PY'
p="app/api/routes/items.py"; s=open(p).read()
old='''    if recipient:
        # Holds off the deletion of the account until the transfer is committed
        session.refresh(recipient, with_for_update={"read": True, "key_share": True})
'''
new='''    if recipient:
        # Holds off the deletion of the account until the transfer is committed
        recipient = session.get(
            User, recipient.id, with_for_update={"read": True, "key_share": True}
        )
'''
assert old in s; open(p,"w").write(s.replace(old,new))
p="tests/api/routes/test_email_notifications.py"; s=open(p).read()
s=s.replace('''        utils.generate_test_email("a@example.com"),
    ]''','''        utils.generate_test_email("a@example.com"),
        utils.generate_item_transferred_email(
            email_to="a@example.com", item_title="Tea", transferred_by="Ada"
        ),
        utils.generate_reminder_email(
            email_to="a@example.com", tasks=[("Tea", date(2030, 1, 1))]
        ),
    ]''')
s=s.replace("import uuid\n","import uuid\nfrom datetime import date\n",1); open(p,"w").write(s)
PY
cat > tests/api/routes/test_transfer.py <<'PY'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeout
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.core.db import engine
from app.models import Item, User
from tests.api.routes.test_tasks import (
    ITEMS,
    Person,
    actions,
    make_item,
    put,
    read,
    share,
)
from tests.utils.utils import random_email


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def transfer(client: TestClient, who: Person, item_id: str, email: str) -> Any:
    return client.post(
        f"{ITEMS}/{item_id}/transfer", headers=who.headers, json={"email": email}
    )


def shares(client: TestClient, who: Person, item_id: str) -> dict[str, str]:
    response = client.get(f"{ITEMS}/{item_id}/shares", headers=who.headers)
    assert response.status_code == 200
    return {s["user_id"]: s["permission"] for s in response.json()["data"]}


@pytest.mark.parametrize("permission_before", [None, "view", "edit"])
def test_transfer(
    client: TestClient, db: Session, permission_before: str | None
) -> None:
    owner, new, other = Person(client, db), Person(client, db), Person(client, db)
    item_id = make_item(client, owner, assignee_id=owner.id)
    share(client, owner, item_id, other, "view")
    if p
... [17741 more characters]
````
<details><summary>result, 1545 chars</summary>

````
I001 [*] Import block is un-sorted or un-formatted
  --> tests/api/routes/test_email_notifications.py:1:1
   |
 1 | / import html
 2 | | import re
 3 | | import uuid
 4 | | from datetime import date
 5 | | from collections.abc import Generator
 6 | | from unittest.mock import MagicMock, patch
 7 | |
 8 | | import pytest
 9 | | from fastapi.testclient import TestClient
10 | | from sqlalchemy import text
11 | | from sqlmodel import Session
12 | |
13 | | from app import utils
14 | | from app.core.config import settings
15 | | from tests.utils.item import create_random_item
16 | | from tests.utils.user import authentication_token_from_email, create_random_user
17 | | from tests.utils.utils import random_email
   | |__________________________________________^
18 |
19 |   API = settings.API_V1_STR
   |
help: Organize imports
  |
3 | import uuid
4 + from collections.abc import Generator
5 | from datetime import date
  - from collections.abc import Generator
6 | from unittest.mock import MagicMock, patch
  |

Found 1 error.
[*] 1 fixable with `--fix`.
Command did not complete within its 120s timeout and was moved to the background (ID: bj7m8r7ml). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/8ac9b808-90fb-4f41-9aac-3f78840cf3bf/tasks/bj7m8r7ml.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**18. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/8ac9b808-90fb-4f41-9aac-3f78840cf3bf/tasks/bj7m8r7ml.output; ps aux | grep -c "[p]ytest"; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 3491 chars</summary>

````
I001 [*] Import block is un-sorted or un-formatted
  --> tests/api/routes/test_email_notifications.py:1:1
   |
 1 | / import html
 2 | | import re
 3 | | import uuid
 4 | | from datetime import date
 5 | | from collections.abc import Generator
 6 | | from unittest.mock import MagicMock, patch
 7 | |
 8 | | import pytest
 9 | | from fastapi.testclient import TestClient
10 | | from sqlalchemy import text
11 | | from sqlmodel import Session
12 | |
13 | | from app import utils
14 | | from app.core.config import settings
15 | | from tests.utils.item import create_random_item
16 | | from tests.utils.user import authentication_token_from_email, create_random_user
17 | | from tests.utils.utils import random_email
   | |__________________________________________^
18 |
19 |   API = settings.API_V1_STR
   |
help: Organize imports
  |
3 | import uuid
4 + from collections.abc import Generator
5 | from datetime import date
  - from collections.abc import Generator
6 | from unittest.mock import MagicMock, patch
  |

Found 1 error.
[*] 1 fixable with `--fix`.
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_overview.py: 12 warnings
tests/api/routes/test_tasks.py: 19 warnings
tests/api/routes/test_transfer.py: 8 warnings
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
tests/api/routes/test_overview.py: 12 warnings
tests/api/routes/test_tasks.py: 24 warnings
tests/api/routes/test_transfer.py: 8 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_comple
... [991 more characters]
````
</details>

The suite takes about 150 s, so it wasn't hanging. There are two failures to look at.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff check --fix app tests; timeout 100 pytest -q -p no:warnings tests/api/routes/test_overview.py tests/api/routes/test_transfer.py 2>&1 | grep -E "^E|passed|failed|^>" | head -30
````
<details><summary>result, 10441 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
>       assert remind(client, superuser_token_headers) == 2
E       AssertionError: assert 3 == 2
E        +  where 3 = remind(<starlette.testclient.TestClient object at 0x7f16cf363620>, {'Authorization': 'Bearer <token of a local test login>'})
>       send_email.assert_not_called()
>           raise AssertionError(msg)
E           AssertionError: Expected 'send_email' to not have been called. Called 1 times.
E           Calls: [call(email_to='wojlvfzwlttrkrdbqftbptrpbqtqkpqq@ocumqiousldixvnsisqdaofbvnfumdkq.com', subject='Full Stack FastAPI Project - qxhvdkmcaxvpehcmojafqnpqlqbgtkch handed "Tea" over to you', html_content='<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>Full Stack FastAPI Project - An item is yours now</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was handed over to you on Full Stack FastAPI Project<div>\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u20
... [7941 more characters]
````
</details>

Both failures are a bug in my tests. `UserCreate` silently ignores `email_notifications`, so the person who should have had mail off still had it on. I'll switch it off through the API instead.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'PY'
p="tests/api/routes/test_tasks.py"
for f in ["tests/api/routes/test_overview.py","tests/api/routes/test_transfer.py"]:
    s=open(f).read()
    s=s.replace("quiet = Person(client, db, email_notifications=False)","quiet = Person(client, db)")
    s=s.replace('''    owner, quiet, new = (
        Person(client, db),
        Person(client, db, email_notifications=False),
        Person(client, db),
    )
''','''    owner, quiet, new = (Person(client, db) for _ in range(3))
    switch_mails_off(client, quiet)
''')
    if "test_overview" in f:
        s=s.replace("    gone = Person(client, db)\n","    switch_mails_off(client, quiet)\n    gone = Person(client, db)\n")
    s=s.replace("from tests.utils.utils import random_email\n","from tests.utils.utils import random_email\n") 
    open(f,"w").write(s)
s=open("tests/api/routes/test_overview.py").read()
s=s.replace("from tests.api.routes.test_tasks import API, ITEMS, Person, make_item, share\n",'''from tests.api.routes.test_tasks import API, ITEMS, Person, make_item, share
from tests.utils.user import switch_mails_off
''')
open("tests/api/routes/test_overview.py","w").write(s)
s=open("tests/api/routes/test_transfer.py").read()
s=s.replace("from tests.utils.utils import random_email\n","from tests.utils.user import switch_mails_off\nfrom tests.utils.utils import random_email\n")
open("tests/api/routes/test_transfer.py","w").write(s)
PY
cat >> tests/utils/user.py <<'PY'


def switch_mails_off(client: TestClient, who: Any) -> None:
    """`who` has the headers of the account, as test_tasks.Person does."""
    response = client.patch(
        f"{settings.API_V1_STR}/users/me",
        headers=who.headers,
        json={"email_notifications": False},
    )
    assert response.status_code == 200
PY
sed -i 's/^from fastapi.testclient import TestClient$/from typing import Any\n\nfrom fastapi.testclient import TestClient/' tests/utils/user.py
ruff check --fix app tests; ruff format app tests; timeout 100 pytest -q -p no:warnings tests/api/routes/test_overview.py tests/api/routes/test_transfer.py 2>&1 | grep -E "^E|passed|failed|^>" | cut -c1-200| head -30
````
<details><summary>result, 62 chars</summary>

````
All checks passed!
49 files left unchanged
22 passed in 26.02s
````
</details>

Code and new tests pass. Now the spec graph.


**21. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -30; cat specgraph/nodes/data-models/DM-HISTORY.json; grep -rn "due_changed\|set_item_share\|remove_shares_of_user\|owner_id" specgraph/nodes | cut -c1-300; grep -n "cd backend\|cwd" specgraph/nodes/features/*.json | head -3
````
<details><summary>result, 4249 chars</summary>

````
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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DM-HISTORY",
  "type": "data_model",
  "title": "ItemEvent table",
  "statement": "Table model `ItemEvent` (table `itemevent`) in app/models.py: id UUID primary key; item_id FK item.id, ondelete CASCADE, indexed; actor_id nullable FK user.id, ondelete SET NULL, indexed (who did it); action `ItemAction` stored as a string of 20; at, timezone aware. The person's name is not stored: it is determined when the history is read.",
  "verification": [
    "cd backend && alembic upgrade head && alembic check"
  ]
}
specgraph/nodes/policies/POL-HISTORY.json:6:  "statement": "Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and also when it happens as a 
... [1749 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature OVERVIEW --title "Morning overview" --description "People see in numbers where they stand (GET /api/v1/overview/) and are reminded by mail of what is due (POST /api/v1/overview/reminders, called by a scheduler every morning). Backend only (backend/)." --parent APP
ursus new feature HANDOVER --title "Handing over an item" --description "An item gets a new owner: POST /api/v1/items/{id}/transfer. Backend only (backend/)." --parent APP
T=tests/api/routes/test_overview.py
ursus new behavior OVER-01 --parent OVERVIEW --title "GET /overview/ tells where the caller stands" \
 --expectation "When people call GET /overview/, they get 200 with {items, overdue, due_this_week, new_comments}: items owned by or shared with them; items assigned to them due before today; items assigned to them due today or in the six days after; comments that others wrote on items of theirs in the last seven days. Archived items count in none of the four." \
 --constraint "\`Items\` are own and shared ones for superusers too, although they can open every item: comments are for members only (POL-PRIVATE-COMMENTS), so new_comments counts, for everyone, only those on items the caller owns or has a share on." \
 --constraint "Days are the caller's (POL-DAYS). The last seven days are today and the six days before, from midnight in the caller's time_zone." \
 --constraint "Others: every author but the caller, deleted and deactivated accounts included. A deleted comment is not counted. Routes in app/api/routes/overview.py." \
 --verification "cd backend && pytest $T::test_items_are_own_and_shared $T::test_superusers_count_only_what_is_theirs $T::test_due_numbers_by_the_callers_day $T::test_new_comments $T::test_new_comments_of_the_last_seven_days $T::test_overview_needs_a_login" \
 --assert "items: own and shared, once each, without archived ones" \
 --assert "a superuser gets no count of items or comments of others" \
 --assert "overdue: assigned to me, due before today; due_this_week: today up to six days after; by the caller's day" \
 --assert "new_comments: not my own, not on archived items or items I lost, deleted authors included" \
 --assert "seven calendar days in the caller's time zone" \
 --assert "401 without a login" --link depends_on:DM-ASSIGN --link depends_on:DM-SHARE --link depends_on:DM-COMMENT
ursus new behavior OVER-02 --parent OVERVIEW --title "The morning reminder" \
 --expectation "When a superuser calls POST /overview/reminders, every person with items assigned to them that are overdue or due today gets one mail listing their titles and days, and the answer is 200 {sent: number of mails the mail server took}; anyone else gets 403. A mail that fails does not keep the others from theirs." \
 --constraint "Today is the recipient's day (POL-DAYS). Archived items are left out. No mail to deactivated accounts or with notifications off (POL-MAIL). A superuser with due items, the caller included, is reminded 
... [5424 more characters]
````
<details><summary>result, 908 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
created nodes/behaviors/XFER-01.json
created nodes/behaviors/XFER-02.json
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-MAIL, POL-HISTORY, OVERVIEW, HANDOVER, OVER-01, OVER-02, XFER-01, XFER-02
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 52 nodes
DEC-MAIL	Notification mails about items are sent in the background and may fail silently	binds 18 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 56 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

The graph checks clean. Now I'll confirm the tests catch breakage: break one stated property at a time and expect a failure.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'PY'
import subprocess
O="app/api/routes/overview.py"; I="app/api/routes/items.py"; C="app/crud.py"
T="tests/api/routes/test_overview.py"; X="tests/api/routes/test_transfer.py"
M=[
 (O,"items=count_rows(session, Item, is_mine, not_archived)","items=count_rows(session, Item, is_mine)",T),
 (O,"        col(Item.owner_id) == current_user.id,\n        exists","        col(Item.owner_id).is_not(None),\n        exists",T),
 (O,"            col(ItemShare.user_id) == current_user.id,\n","",T),
 (O,"assigned = (col(Item.assignee_id) == current_user.id, not_archived)","assigned = (col(Item.assignee_id) == current_user.id,)",T),
 (O,"col(Item.due_on) < today","col(Item.due_on) <= today",T),
 (O,"timedelta(days=6)),\n","timedelta(days=7)),\n",T),
 (O,"today - timedelta(days=6), time.min","today - timedelta(days=7), time.min",T),
 (O,"time.min, ZoneInfo(current_user.time_zone)","time.min, ZoneInfo('UTC')",T),
 (O,"today = crud.today_of(current_user, now)","today = now.date()",T),
 (O,"col(ItemComment.author_id).is_distinct_from(current_user.id)","col(ItemComment.author_id) != current_user.id",T),
 (O,"is_mine, not_archived\n","is_mine\n",T),
 (O,"            col(Item.archived_at).is_(None),\n            # No","            # No",T),
 (O,"            col(User.is_active),\n","",T),
 (O,"            col(User.email_notifications),\n","",T),
 (O,"item.due_on <= crud.today_of(user, now)","item.due_on <= now.date()",T),
 (O,"item.due_on <= crud.today_of(user, now)","item.due_on < crud.today_of(user, now)",T),
 (O,".order_by(col(Item.due_on), ",".order_by(col(Item.due_on).desc(), ",T),
 (O,"    dependencies=[Depends(get_current_active_superuser)],\n","",T),
 (O,"            sent += send_email(","            sent += 1\n            send_email(",T),
 (O,"        try:\n","        if True:\n",None),
 ("app/utils.py","return bool(response and response.success)","return True",T),
 (C,"col(ItemShare.item_id) == item.id, col(ItemShare.user_id) == new_owner.id","col(ItemShare.item_id) == item.id, col(ItemShare.user_id) == None",X),
 (C,"permission=SharePermission.edit,\n        )\n    )","permission=SharePermission.view,\n        )\n    )",X),
 (C,"        action=ItemAction.transferred,","        action=ItemAction.changed,",X),
 (I,"    ensure_not_archived(item)\n    recipient","    recipient",X),
 (I,"    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n    if recipient.id == item","    if not recipient:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n    if recipient.id == item",X),
 (I,"recipient.id != current_user.id and recipient.email_notifications","recipient.email_notifications",X),
 (I,"recipient.id != current_user.id and recipient.email_notifications","recipient.id != current_user.id",X),
 (I,"item = crud.get_item_for_change(session=session, item_id=id)\n    if not item:\n        raise HTTPException(status_co
... [1053 more characters]
````
<details><summary>result, 3261 chars</summary>

````
caught app/api/routes/overview.py 'items=count_rows(session, Item, is_mine, not_archived)'
caught app/api/routes/overview.py '        col(Item.owner_id) == current_user.id,\n        exist'
caught app/api/routes/overview.py '            col(ItemShare.user_id) == current_user.id,\n'
caught app/api/routes/overview.py 'assigned = (col(Item.assignee_id) == current_user.id, not_ar'
caught app/api/routes/overview.py 'col(Item.due_on) < today'
caught app/api/routes/overview.py 'timedelta(days=6)),\n'
caught app/api/routes/overview.py 'today - timedelta(days=6), time.min'
caught app/api/routes/overview.py 'time.min, ZoneInfo(current_user.time_zone)'
caught app/api/routes/overview.py 'today = crud.today_of(current_user, now)'
caught app/api/routes/overview.py 'col(ItemComment.author_id).is_distinct_from(current_user.id)'
caught app/api/routes/overview.py 'is_mine, not_archived\n'
caught app/api/routes/overview.py '            col(Item.archived_at).is_(None),\n            # N'
caught app/api/routes/overview.py '            col(User.is_active),\n'
caught app/api/routes/overview.py '            col(User.email_notifications),\n'
caught app/api/routes/overview.py 'item.due_on <= crud.today_of(user, now)'
caught app/api/routes/overview.py 'item.due_on <= crud.today_of(user, now)'
caught app/api/routes/overview.py '.order_by(col(Item.due_on), '
caught app/api/routes/overview.py '    dependencies=[Depends(get_current_active_superuser)],\n'
caught app/api/routes/overview.py '            sent += send_email('
caught app/utils.py 'return bool(response and response.success)'
caught app/crud.py 'col(ItemShare.item_id) == item.id, col(ItemShare.user_id) =='
caught app/crud.py 'permission=SharePermission.edit,\n        )\n    )'
caught app/crud.py '        action=ItemAction.transferred,'
caught app/api/routes/items.py '    ensure_not_archived(item)\n    recipient'
caught app/api/routes/items.py '    if not recipient or not recipient.is_active:\n        rai'
caught app/api/routes/items.py 'recipient.id != current_user.id and recipient.email_notifica'
caught app/api/routes/items.py 'recipient.id != current_user.id and recipient.email_notifica'
caught app/api/routes/items.py 'item = crud.get_item_for_change(session=session, item_id=id)'
 M app/api/main.py
 M app/api/routes/items.py
 M app/api/routes/tasks.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_email_notifications.py
 M tests/utils/user.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/decisions/D
... [761 more characters]
````
</details>

All 28 deliberate breakages were caught. Next is the final full run, then the work log and the commit.


**24. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor, repo: `send_email` only logged SMTP failures and returned nothing, so "how many mails were sent" could not be answered. It now returns whether the server took the mail; other callers ignore it as before.
- minor, guess (graph vs request): "comments on items I can open" versus POL-PRIVATE-COMMENTS (superusers can open every item but learn nothing about comments). Followed the policy; recorded in OVER-01.
- minor, repo: the test helper `Person(..., email_notifications=False)` is accepted and silently ignored (UserCreate has no such field). Two new tests failed for that reason; added `switch_mails_off` in tests/utils/user.py.
- minor, tooling: the full test suite takes about 150 s, longer than the shell tool's default 120 s limit, and looked like a hang at first.
EOF
cd /work/full-stack-fastapi-template/backend; timeout 500 pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; (cd packages/react-email && npx biome check emails); ursus check --strict; ursus fmt --check && echo fmt-ok; ls .git/hooks | grep -v sample
````
<details><summary>result, 495 chars</summary>

````
........................................................................ [ 61%]
........................................................................ [ 91%]
....................                                                     [100%]
236 passed in 165.02s (0:02:45)
Success: no issues found in 24 source files
All checks passed!
All checks passed!
49 files already formatted
No new upgrade operations detected.
Checked 8 files in 15ms. No fixes applied.
ok: 0 error(s), 0 warning(s)
fmt-ok
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template && git add -A && git commit -q -F - <<'EOF'
Add the morning overview, reminders and handing an item over

GET /overview/ counts the caller's items, overdue and due-this-week tasks and
new comments. POST /overview/reminders mails everyone with items due or
overdue. POST /items/{id}/transfer gives an item a new owner and leaves the
previous one with edit.

send_email now returns whether the mail server took the mail. DELETE
/items/{id} locks the item row, since its owner can now change.

Spec: OVERVIEW, HANDOVER, OVER-01, OVER-02, XFER-01, XFER-02 (new);
DOM-ACCESS, DEC-MAIL, POL-HISTORY (extended).

Open decisions:
- new_comments counts only items the caller owns or has a share on, also for superusers (alternative: all they can open, against POL-PRIVATE-COMMENTS). OVER-01
- `items` is own plus shared for superusers too (alternative: every item). OVER-01
- Archived items count in none of the four numbers, comments included (POL-ARCHIVED). OVER-01
- "Last seven days" is today and the six before in the caller's time zone (alternative: the last 168 hours). OVER-01
- Reminders are sent within the request and `sent` counts accepted mails (alternative: background tasks, count of attempts). OVER-02
- Reminders are not remembered: a second call sends again. OVER-02
- A superuser with due items is reminded even when they make the call. OVER-02
- Archived items cannot be transferred (409, POL-ARCHIVED). XFER-01
- A deactivated address gets 404 like an unknown one. XFER-01
- A transfer records one `transferred` event, none for the shares it changes. XFER-01
- The mail names the caller, not the previous owner, when a superuser transfers; the previous owner gets no mail. XFER-02
- DOM-ACCESS: "may read, change, delete and manage shares" became "may read, change, delete, manage shares and hand the item over to a new owner"; edit and view may not hand over.
- POL-HISTORY: shares were written only through set_item_share, remove_item_share and remove_shares_of_user; transfer_item is now a fourth way, with `transferred` added to the actions.
EOF
git status --short; ursus sync --code backend/app backend/tests; git log --stat -1 | tail -5
````
<details><summary>result, 342 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/features/APP.json                  |   4 +-
 specgraph/nodes/features/HANDOVER.json             |  13 +
 specgraph/nodes/features/OVERVIEW.json             |  13 +
 specgraph/nodes/policies/POL-HISTORY.json          |   2 +-
 27 files changed, 1152 insertions(+), 12 deletions(-)
````
</details>

I built all three endpoints in the backend and committed them, with their spec nodes, as one commit.

**What you get**
- **`GET /api/v1/overview/`** returns `items`, `overdue`, `due_this_week` and `new_comments`.
- **`POST /api/v1/overview/reminders`** is superuser only and returns `{"sent": n}`. Each person gets one mail with their overdue and due-today titles and dates. A mail that fails doesn't stop the others and isn't counted.
- **`POST /api/v1/items/{id}/transfer`** makes the new person the owner, leaves the previous owner with `edit`, records `transferred` in the history and mails the new owner.
- **Two mail templates**, one for transfers and one for reminders.
- **Two related changes:** `send_email` now reports whether the mail server accepted the mail, and deleting an item now locks it first, so a previous owner can't delete something that is just being handed over.

**Decisions for you to overrule if you disagree**
- **Comments and superusers:** `new_comments` only counts items you own or that are shared with you. Superusers can open every item, but the existing privacy rule says they learn nothing about other people's comments, not even a count. `items` is counted the same way.
- **Archived items:** they count in none of the four numbers and get no reminders. Transferring one gives 409.
- **Days:** "today" is the recipient's own day. "Last seven days" means today and the six days before, not the last 168 hours.
- **Reminders:** they are sent while the scheduler waits, so set its timeout to allow for that. Nothing is remembered, so calling twice sends twice.
- **Transfers:** a deactivated address gets 404, like an unknown one. If a superuser transfers someone else's item, the mail names the superuser and the previous owner isn't told.
- **Rules I extended:** the access rule now says only the owner or a superuser can hand an item over. The history rule now allows the transfer to change shares and adds `transferred` to its actions.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 236 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` (`app`, `tests`) | clean |
| `alembic check` | no new migration needed |
| `biome check` on the mail templates | clean |
| `ursus check --strict`, `ursus fmt --check` | clean |
| `ursus sync` after the commit | ok |

I also broke the new logic on purpose in 28 places, and the tests caught every one. No real mail server was involved, so delivery itself is untested.

The work log is in `/work/handoff/worklog.md`, and the full list of decisions is in the commit message.
