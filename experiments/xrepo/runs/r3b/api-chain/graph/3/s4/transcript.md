# 3 / s4


**1. Bash** 
````
git log --oneline | head -5; git status --short; ls -a . backend specgraph specgraph/nodes .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1057 chars</summary>

````
Exit code 1
5e0c589 Add comments on items and a switch for notification mails
053009b Add item archive: put items away and freeze them
64da76d Add item history and stop showing email addresses to others
7e68045 Initial commit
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

**3. Skill** 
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

**4. Bash** 
````
ls -R specgraph/nodes; cat specgraph/graph.json; ls -R backend/app backend/tests | grep -v pycache; 
````
<details><summary>result, 9320 chars</summary>

````
specgraph/nodes:
behaviors
data-models
decisions
domain
features
policies

specgraph/nodes/behaviors:
ARCH-01.json
ARCH-02.json
ARCH-03.json
CMT-01.json
CMT-02.json
CMT-03.json
CMT-04.json
DATA-01.json
DATA-02.json
HIST-01.json
HIST-02.json
ITEM-01.json
ITEM-02.json
ITEM-03.json
ITEM-04.json
ITEM-05.json
ITEM-06.json
ITEM-07.json
MAIL-01.json
MAIL-02.json
MANAGE-01.json
MANAGE-02.json
MANAGE-03.json
MANAGE-04.json
MANAGE-05.json
MANAGE-06.json
MANAGE-07.json
NAME-01.json
NOTIFY-01.json
NOTIFY-02.json

specgraph/nodes/data-models:
DM-ARCHIVE.json
DM-COMMENT.json
DM-HISTORY.json
DM-SHARE.json

specgraph/nodes/decisions:
DEC-ACCESS.json
DEC-MAIL.json

specgraph/nodes/domain:
DOM-ACCESS.json

specgraph/nodes/features:
APP.json
ARCHIVE.json
COMMENTS.json
HISTORY.json
NAMES.json
NOTIFY.json
SHARE-DATA.json
SHARE-ITEMS.json
SHARE-MAIL.json
SHARE-MANAGE.json
SHARE.json

specgraph/nodes/policies:
POL-API.json
POL-ARCHIVE-FROZEN.json
POL-ARCHIVE-HIDDEN.json
POL-BACKEND.json
POL-COMMENT-PRIVACY.json
POL-HISTORY.json
POL-MAIL.json
POL-NAMES.json
POL-OWNER.json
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
      "expected
... [6820 more characters]
````
</details>

**5. Bash** 
````
cat backend/app/models.py backend/app/crud.py backend/app/api/routes/items.py
````
<details><summary>result, 29119 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, Index, true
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
    # Only applied when sent; null is refused
    email_notifications: bool = True


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    # Off: no mail except about the account itself (POL-MAIL)
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required.
# `email` and `email_notifications` are only filled in when the account is the
# caller's own, `name` is what others see: build instances with crud.to_user_public.
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    name: str
    is_active: bool
    is_superuser: bool
    
... [26619 more characters]
````
</details>

**6. Bash** 
````
cd backend/app && cat api/routes/item_shares.py api/routes/users.py api/routes/comments.py api/main.py utils.py api/deps.py email-templates/item_shared.html; cat api/routes/private.py
````
<details><summary>result, 1602 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b51400b2-6c31-4c88-a3c7-6dcc64964957/tool-results/be22r4al4.txt

Preview (start and end):
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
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

[… 32.4KB omitted …]
from fastapi import APIRouter
from pydantic import BaseModel

from app import crud
from app.api.deps import SessionDep
from app.core.security import get_password_hash
from app.models import (
    User,
    UserPublic,
)

router = APIRouter(tags=["private"], prefix="/private")


class PrivateUserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    is_verified: bool = False


@router.post("/users/", response_model=UserPublic)
def create_user(user_in: PrivateUserCreate, session: SessionDep) -> Any:
    """
    Create a new user.
    """

    user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=get_password_hash(user_in.password),
    )

    session.add(user)
    session.commit()

    # The new account is the caller's own
    return crud.to_user_public(user, viewer=user)
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context --subtree APP 2>&1 | head -c 60000
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (58.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b51400b2-6c31-4c88-a3c7-6dcc64964957/tool-results/bzzf1j5oe.txt

Preview (start and end):
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [direct], DOM-ACCESS [direct], POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited]
Within: APP
[… 56.7KB omitted …]
        "every route below /items/{id} that writes, except restore, delete and archive, gives 409 (comment routes asked by the owner: superusers get 403 there)",
        "403 before 409; delete and account deletion still work"
      ]
    }
  ]
}

## POL-OWNER [policy]: Editors work on content, the rest is the owner's

{
  "statement": "People with `edit` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, and this holds for whatever else is added to items. The exceptions: anyone may remove their own share (DELETE /items/{id}/shares/{user_id}); and comments, which are talk about the item and not the item: everyone with access, `view` included, may add them and remove their own, while removing others' is the owner's alone, not a superuser's (POL-COMMENT-PRIVACY).",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_editors_only_change_content tests/api/routes/test_item_archive.py::test_only_owner_and_superusers_put_away",
      "asserts": [
        "an edit user gets 403 on every write below /items/{id} other than PUT (own share, adding comments and own comments aside)",
        "PUT takes title and description only; archived_at and owner_id sent by an edit user are ignored"
      ]
    }
  ]
}

## POL-COMMENT-PRIVACY [
</persisted-output>
````
</details>

**8. Bash** 
````
cat specgraph/nodes/features/{APP,SHARE,NOTIFY,NAMES}.json specgraph/nodes/policies/*.json specgraph/nodes/decisions/*.json specgraph/nodes/domain/*.json | jq -c 'del(.verification, .metadata)'
````
<details><summary>result, 11645 chars</summary>

````
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"APP","type":"feature","title":"Item app","description":"The product: items that people own and share. Backend only (backend/); all paths are below /api/v1.","links":{"contains":["SHARE","HISTORY","NAMES","ARCHIVE","COMMENTS","NOTIFY"]}}
{"id":"SHARE","type":"feature","title":"Share items with other users","description":"Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.","links":{"contains":["SHARE-DATA","SHARE-ITEMS","SHARE-MANAGE","SHARE-MAIL"]}}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"NOTIFY","type":"feature","title":"Mail notifications","description":"Which mails people get and how they switch them off.","links":{"contains":["NOTIFY-01","NOTIFY-02"]}}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"NAMES","type":"feature","title":"How people are shown to others","description":"Names instead of email addresses.","links":{"contains":["NAME-01"]}}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-API","type":"policy","title":"Rules for new parts of the API","statement":"Everything added to the API follows two rules, so that clients know what to expect. (1) A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422. (2) Where something new is created, the answer is 201. The addresses that exist already stay as they are because the frontend depends on them: the uncapped lists GET /items/, GET /users/ and GET /items/{id}/shares, and the 200 answers of POST /items/, POST /items/{id}/shares, POST /users/, POST /users/signup and POST /private/users/. Nothing else is exempt.","severity":"hard","links":{"constrains":["APP"]}}
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-ARCHIVE-FROZEN","type":"policy","title":"An archived item is frozen","statement":"Nothing about an archived item, or about who can reach it, can be changed any more, by anyone, superusers included, whatever can be done to items now or is added later: the request gets 409 `Item is archived`, also when it would change nothing, and also when someone removes their own share. Only restoring and deleting it are possible (archiving it again changes nothing and is no error). Deleting an account stays possible: its items go, and its shares on others' archived items go and are recorded as `unshared`. Unknown item (404) and missing permission (403) are answered first, t
... [9145 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && for f in behaviors/{ITEM-*,NOTIFY-*,CMT-01,CMT-04,ARCH-01,ARCH-02,MANAGE-0[1-4],DATA-*,NAME-01,MAIL-*,HIST-*}.json data-models/*.json; do jq -c '{id,t:.title,x:(.expectation//.statement//.description//.fields),c:.constraints,e:.edges,v:[.verification[]?.command]}' $f; done
````
<details><summary>result, 19642 chars</summary>

````
{"id":"ITEM-01","t":"Shared users can read the item","x":"When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.","c":null,"e":null,"v":["cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit"]}
{"id":"ITEM-02","t":"Edit permission allows changing the item","x":"When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.","c":["The owner_id of the item does not change."],"e":null,"v":["cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden"]}
{"id":"ITEM-03","t":"Shared users cannot delete the item","x":"When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.","c":null,"e":null,"v":["cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden"]}
{"id":"ITEM-04","t":"Every returned item says what the caller may do","x":"Whenever the API returns an item (create, read one, update, archive, restore, list in any scope), it includes `access` = owner, edit or view for the calling user.","c":["`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).","For lists, load the caller's shares for the page in one query, not one query per item."],"e":null,"v":["cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field"]}
{"id":"ITEM-05","t":"Listing without scope gives one's own items","x":"When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones), a superuser gets all items, in both cases without the archived ones, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.","c":["Ties on created_at are ordered by id desc (all scopes) so that pages are stable."],"e":null,"v":["cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all"]}
{"id":"ITEM-06","t":"scope=shared lists items others shared with me","x":"When GET /
... [17142 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat api/routes/item_shares.py api/routes/users.py; cat utils.py | sed -n 80,200p; cat api/deps.py email-templates/item_shared.html; ls email-templates ../../packages 2>/dev/null; grep -n "email\|UTC" core/config.py | head -30
````
<details><summary>result, 24364 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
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
    session: SessionDep, current_user: User, id: uuid.UUID, *, for_change: bool = False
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
    check_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot 
... [21864 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/api/routes/test_api_rules.py tests/conftest.py tests/utils/{user,item,email}.py; sed -n 1,80p tests/api/routes/test_email_notifications.py; cat app/alembic/versions/a4c7*.py; alembic heads; python -c "import zoneinfo;print(len(zoneinfo.available_timezones()))"; grep -n tzdata pyproject.toml
````
<details><summary>result, 10449 chars</summary>

````
"""Rules every address added to the API has to follow."""

from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

# Addresses that keep their behaviour because the frontend depends on them.
# Nothing is ever added to these two sets.
UNCAPPED_LISTS = {f"{API}/items/", f"{API}/users/", f"{API}/items/{{id}}/shares"}
EARLIER_POSTS = {
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/items/",
    f"{API}/items/{{id}}/shares",
    f"{API}/private/users/",
}


# POSTs that create nothing and therefore answer 200
POSTS_CREATING_NOTHING = {
    f"{API}/items/{{id}}/archive",
    f"{API}/items/{{id}}/restore",
}


def operations(method: str) -> dict[str, Any]:
    paths = app.openapi()["paths"]
    return {path: ops[method] for path, ops in paths.items() if method in ops}


def is_list(schema: dict[str, Any], operation: dict[str, Any]) -> bool:
    content = operation["responses"]["200"].get("content", {})
    ref = content.get("application/json", {}).get("schema", {}).get("$ref")
    if not ref:
        return False
    model = schema["components"]["schemas"][ref.rsplit("/", 1)[1]]
    return "data" in model.get("properties", {})


def test_new_lists_give_at_most_100_entries() -> None:
    schema = app.openapi()
    checked = []
    for path, operation in operations("get").items():
        if path in UNCAPPED_LISTS or not is_list(schema, operation):
            continue
        limits = [p for p in operation.get("parameters", []) if p["name"] == "limit"]
        assert limits, path
        assert limits[0]["schema"]["maximum"] == 100, path
        assert limits[0]["schema"]["default"] <= 100, path
        checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked


def test_new_posts_answer_201() -> None:
    # A POST that creates nothing needs its own, stated exemption here
    for path, operation in operations("post").items():
        if path not in EARLIER_POSTS | POSTS_CREATING_NOTHING:
            assert "201" in operation["responses"], path
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models im
... [7949 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/e.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s=open(f).read(); assert s.count(old)>=1,(f,old)
    open(f,'w').write(s.replace(old,new,count))
m='backend/app/models.py'
sub(m,"from datetime import UTC, datetime\n","from datetime import UTC, date, datetime\n")
sub(m,"from enum import StrEnum\n","from enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(m,'''    return datetime.now(UTC)
''','''    return datetime.now(UTC)


# Files of the system's time zone database that name no place
TIME_ZONES = frozenset(available_timezones() - {"Factory", "localtime", "posixrules"})
''')
sub(m,'''    email_notifications: bool = True


class UpdatePassword''','''    email_notifications: bool = True
    # Only applied when sent; null is refused
    time_zone: str = "UTC"

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str) -> str:
        if value not in TIME_ZONES:
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword''')
sub(m,'''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''','''    # Where the person is: decides which day it is for them (POL-DAYS)
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m,"# `email` and `email_notifications` are only","# `email`, `email_notifications` and `time_zone` are only")
sub(m,'''    email_notifications: bool | None
    created_at''','''    email_notifications: bool | None
    time_zone: str | None
    created_at''')
sub(m,'''class ItemCreate(ItemBase):
    pass
''','''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m,'''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''','''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(m,'''    owner: User | None = Relationship(back_populates="items")''','''    # Who is in charge. Cleared by crud when that person loses access, so that
    # it is recorded; the database rule is only the safety net
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub
... [14918 more characters]
````
<details><summary>result, 3275 chars</summary>

````
from fastapi import APIRouter

from app.api.routes import (
    comments,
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
api_router.include_router(comments.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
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
      can_switch_off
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
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/
... [775 more characters]
````
</details>

The core code is written. Next I'm adding the mail template and the route registration, then the tests and spec nodes.


**13. Bash** 
````
python - <<'EOF'
a='backend/app/api/main.py'; s=open(a).read()
s=s.replace("    private,\n    users,","    private,\n    tasks,\n    users,").replace("comments.router)\n","comments.router)\napi_router.include_router(tasks.router)\n"); open(a,'w').write(s)
s=open('packages/react-email/emails/item_shared.tsx').read()
s=s.replace("ItemSharedProps","ItemAssignedProps").replace("ItemShared(","ItemAssigned(").replace("shared_by: string","due_on: string").replace('shared_by = "{{ shared_by }}"','due_on = "{{ due_on }}"')
s=s.replace("Item shared with you","Item assigned to you").replace("An item was shared with you on","An item was assigned to you on").replace("An item was shared with you","An item was assigned to you").replace("You have been given access to an item on","You are now in charge of an item on").replace('label="Shared by" value={shared_by}','label="Due on" value={due_on}')
open('packages/react-email/emails/item_assigned.tsx','w').write(s)
EOF
bun run email:export 2>&1 | tail -5; git status --short
````
<details><summary>result, 551 chars</summary>

````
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
?? backend/app/alembic/versions/c3f8a1d5e207_add_assignee_due_date_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend && sed -n 1,80p tests/api/routes/test_item_shares.py; grep -n "def test_editors_only_change_content" -A40 tests/api/routes/test_item_archive.py; grep -rn "email_notifications" tests/api/routes/test_names.py tests/api/routes/test_users.py | head; grep -n "keys\|== {" tests/api/routes/test_items*.py tests/api/routes/test_item_archive.py | head
````
<details><summary>result, 4565 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_active: bool = True,
    is_superuser: bool = False,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}
328:def test_editors_only_change_content(client: TestClient, db: Session) -> None:
329-    assert item_writes() == set(BODIES)
330-    assert set(ItemUpdate.model_fields) == {"tit
... [2065 more characters]
````
</details>

**15. Bash** 
````
cat > tests/api/routes/test_tasks.py <<'EOF'
"""Who does what by when: assignment, due dates, tasks and time zones."""

import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app.core.config import settings
from app.models import Item, ItemAction, ItemHistory, SharePermission, User
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
)
from tests.utils.email import SWITCH_OFF_SENTENCE, visible_text

API = settings.API_V1_STR
ITEMS = f"{API}/items"
TASKS = f"{API}/tasks/"
USERS = f"{API}/users"
REFUSED = "Items can only be assigned to their owner or someone who may edit them"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP."""
    mock = MagicMock()
    with (
        patch("app.api.routes.items.send_email", mock),
        patch("app.api.routes.item_shares.send_email", mock),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class World:
    """An item with an owner, an editor and a viewer."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.item, self.owner = make_item(db)
        self.item_id = self.item.id
        self.url = f"{ITEMS}/{self.item_id}"
        self.editor = make_user(db, full_name="Edith")
        self.viewer = make_user(db)
        add_share(db, self.item, self.editor, SharePermission.edit)
        add_share(db, self.item, self.viewer)
        self.owner_h = headers_for(client, db, self.owner)
        self.editor_h = headers_for(client, db, self.editor)
        self.viewer_h = headers_for(client, db, self.viewer)

    def put(self, headers: dict[str, str] | None = None, **body: Any) -> Any:
        return self.client.put(self.url, headers=headers or self.owner_h, json=body)

    def assign(self, user: User) -> None:
        assert self.put(assignee_id=str(user.id)).status_code == 200

    def assignee(self) -> uuid.UUID | None:
        self.db.expire_all()
        return self.db.get_one(Item, self.item_id).assignee_id

    def history(self) -> list[tuple[ItemAction, uuid.UUID | None]]:
        self.db.expire_all()
        statement = (
            select(ItemHistory)
            .where(ItemHistory.item_id == self.item_id)
            .order_by(col(ItemHistory.at))
        )
        return [(e.action, e.user_id) for e in self.db.exec(statement).all()]


def test_set_and_clear_like_the_title(client: TestClient, db: Session) -> None:
    w = World(client, db)
    fresh = client.get(w.url, headers=w.owner_h).json()
    assert (fresh["assignee_id"], fresh["assignee_name"], fresh["due_on"]) == (
        None,
   
... [13749 more characters]
````
<details><summary>result, 7368 chars</summary>

````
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
4 warnings, 202 errors in 36.09s
Success: no issues found in 22 source files
All checks passed!
All checks passed!
unformatted: File would be reformat
... [4868 more characters]
````
</details>

**16. Bash** 
````
ruff format tests; pytest -q -p no:warnings 2>&1 | tail -30
````
<details><summary>result, 529 chars</summary>

````
1 file reformatted, 24 files left unchanged
Command did not complete within its 120s timeout and was moved to the background (ID: b950qlix1). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/b51400b2-6c31-4c88-a3c7-6dcc64964957/tasks/b950qlix1.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**17. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/b51400b2-6c31-4c88-a3c7-6dcc64964957/tasks/b950qlix1.output | tail -20; cd /work/full-stack-fastapi-template/backend; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 767 chars</summary>

````
1 file reformatted, 24 files left unchanged
........................................................................ [ 35%]
........................................................................ [ 71%]
..........................................................               [100%]
202 passed in 148.39s (0:02:28)

[exited with code 0]
  pid  | state  | wait_event_type |                                                  left                                                   
-------+--------+-----------------+---------------------------------------------------------------------------------------------------------
 31444 | active |                 | select pid,state,wait_event_type,left(query,150) from pg_stat_activity where datname=current_database()
(1 row)
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && ursus new --help | tail -30; cat specgraph/nodes/behaviors/NOTIFY-01.json specgraph/nodes/data-models/DM-COMMENT.json
````
<details><summary>result, 3299 chars</summary>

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
  "id": "NOTIFY-01",
  "type": "behavior",
  "title": "Switch notification mails off",
  "expectation": "When someone sends PATCH /users/me with `email_notifications` true or false it is saved, and GET /users/me shows it; it is true for every account at first, existing ones included.",
  "constraints": [
    "null is 422; a PATCH without the field leaves it as it is.",
    "Only the person sees and changes it: in another person's account it is null, also for a superuser.",
    "Column user.email_notifications, not null, server default true."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_email_notifications.py",
      "asserts": [
        "true after signup; PATCH switches off and on; other ch
... [799 more characters]
````
</details>

All 202 tests pass and the migration round-trips. Now I'm writing the spec nodes.


**19. Bash** 
````
cat > /tmp/n.py <<'EOF'
import subprocess, json
T="cd backend && pytest tests/api/routes/test_tasks.py::"
def new(typ,id,title,*args,tests=(),asserts=(),cmd=None):
    a=["ursus","new",typ,id,"--title",title,*args]
    if tests: cmd="cd backend && pytest "+" ".join("tests/api/routes/test_tasks.py::"+t for t in tests)
    if cmd:
        a+=["--verification",cmd]
        for x in asserts: a+=["--assert",x]
    r=subprocess.run(a,capture_output=True,text=True); print(id,r.returncode,r.stdout[-300:],r.stderr[-600:])
def C(*c): return [x for r in c for x in ("--constraint",r)]

new("feature","TASKS","Who does what by when","--description","Items can be assigned to a person and given a due day; people see what is theirs to do.","--parent","APP")
new("policy","POL-DAYS","A day is the viewer's day","--severity","hard","--statement",
 "Whenever we speak of a day (today, overdue, and whatever is added later that depends on which day it is), we mean the day where the person is who gets to see it, by their `time_zone`: not the server's, not UTC's and not that of the item's owner or assignee. A due date itself is a calendar date and is shown unchanged to everyone. The one place that decides today is `crud.today_for(user)`.",
 "--link","constrains:APP",tests=["test_overdue_by_the_callers_day"],asserts=["today is the caller's day in Honolulu, UTC and Auckland, whatever the owner's zone"])
new("data_model","DM-ASSIGN","Assignee, due date and time zone columns","--parent","TASKS","--statement",
 "`Item.assignee_id` (FK user.id, nullable, ondelete SET NULL, indexed) and `Item.due_on` (date, nullable), both null for items that existed before. `User.time_zone` varchar(64), not null, server default `UTC`.",
 cmd="cd backend && alembic upgrade head && alembic downgrade a4c7e2b19d53 && alembic upgrade head && alembic check",asserts=["the migration matches the models and is reversible"])
new("behavior","TASK-01","Give an item an assignee and a due date","--parent","TASKS","--expectation",
 "`assignee_id` and `due_on` (a date) of an item are set with POST /items/ and PUT /items/{id} like the title, null clears them, both are null at first; every returned item has `assignee_id`, `due_on` and `assignee_name`.",
 *C("Only the owner and superusers change them (POL-OWNER): an `edit` user who sends a different value gets 403 `Not enough permissions` (before the 409 of an archived item) and nothing is saved; sending the current value along with content is no error.",
    "`assignee_name` follows POL-NAMES and is null without an assignee; lists load the names in one query.",
    "A past due date is accepted."),
 "--link","depends_on:DM-ASSIGN",tests=["test_set_and_clear_like_the_title","test_create_with_assignee_and_due_date","test_editors_do_not_decide_who_and_when"],
 asserts=["null at first, set by POST and PUT, cleared by null, left alone when not sent, in every returned item with the name","an edit user cannot change either but may send them unchanged; a superuser can chan
... [5901 more characters]
````
<details><summary>result, 1089 chars</summary>

````
TASKS 0 created nodes/features/TASKS.json
 
POL-DAYS 0 created nodes/policies/POL-DAYS.json
 
DM-ASSIGN 0 created nodes/data-models/DM-ASSIGN.json
 
TASK-01 0 created nodes/behaviors/TASK-01.json
 
TASK-02 0 created nodes/behaviors/TASK-02.json
 
TASK-03 0 created nodes/behaviors/TASK-03.json
 
TASK-04 0 created nodes/behaviors/TASK-04.json
 
TASK-05 0 created nodes/behaviors/TASK-05.json
 
TASK-06 0 created nodes/behaviors/TASK-06.json
 
formatted nodes/policies/POL-ARCHIVE-FROZEN.json
formatted nodes/policies/POL-OWNER.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-ARCHIVE-FROZEN, TASKS, POL-DAYS, DM-ASSIGN, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06
Changed, but not in what they say: APP, POL-OWNER

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-ARCHIVE-FROZEN	An archived item is frozen	binds 44 nodes
POL-DAYS	A day is the viewer's day	binds 44 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**20. Bash** 
````
python - <<'EOF'
import json
f='backend/app/crud.py'; s=open(f).read()
a=s.index('    user = session.get(User, user_id)\n    if user is None or not user.is_active:\n        return False')
b=s.index('def _unassign(')
s=s[:a]+'''    user = session.get(User, user_id)
    if user is None or not user.is_active:
        return False
    access = get_item_membership(session=session, user=user, item=item)
    return access in (ItemAccess.owner, ItemAccess.edit)


'''+s[b:]
open(f,'w').write(s)
p='specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json'; d=json.load(open(p))
d['verification'].append({"command":"cd backend && pytest tests/api/routes/test_tasks.py::test_deleted_account_unassigns","asserts":["account deletion also unassigns the account's archived items and records it"]})
json.dump(d,open(p,'w'),indent=2)
EOF
ursus fmt >/dev/null
cat > /tmp/m.py <<'EOF'
import subprocess
I='app/api/routes/items.py'; C='app/crud.py'; T='app/api/routes/tasks.py'; M='app/models.py'; U='app/utils.py'
muts=[
 ("editor may change",I,'if changed and access != ItemAccess.owner:','if False:',"editors"),
 ("no check on put",I,'        check_assignee(session, item, new_assignee_id)','        pass',"who_can"),
 ("no check on post",I,'        check_assignee(session, new_item, item_in.assignee_id)','        pass',"create_with"),
 ("view allowed",C,'return access in (ItemAccess.owner, ItemAccess.edit)','return access is not None',"who_can"),
 ("inactive allowed",C,'if user is None or not user.is_active:\n        return False\n    access','if user is None:\n        return False\n    access',"who_can"),
 ("no unassign downgrade",C,'if permission != SharePermission.edit:','if False:',"losing"),
 ("no unassign remove",C,'    _unassign(session=session, item_id=item_id, user_id=user_id, actor_id=actor_id)\n    session.commit()\n    return True','    session.commit()\n    return True',"losing"),
 ("unassign any user",C,'.where(col(Item.id) == item_id, col(Item.assignee_id) == user_id)','.where(col(Item.id) == item_id)',"other_peoples"),
 ("unassign any item",C,'.where(col(Item.id) == item_id, col(Item.assignee_id) == user_id)','.where(col(Item.assignee_id) == user_id)',"other_peoples"),
 ("delete: no record",C,'    for (item_id,) in unassigned:','    for (item_id,) in []:',"deleted_account"),
 ("delete: skip archived",C,'col(Item.owner_id) != user.id)\n        .values','col(Item.owner_id) != user.id, col(Item.archived_at).is_(None))\n        .values',"deleted_account"),
 ("mail self",I,'if assignee and crud.wants_notification(assignee, actor_id=actor_id):','if assignee:',"mail"),
 ("mail on any put",I,'new_assignee_id = item_in.assignee_id if "assignee_id" in changed else None','new_assignee_id = item_in.assignee_id',"mail_on"),
 ("no escape",U,'"item_title": html.escape(item_title),\n            # A','"item_title": item_title,\n            # A',"mail_on"),
 ("tasks all users",T,'col(Item.assignee_id) == current_user.id,','col(Item.assignee_id).is_not(None),',"tasks_list or superuser"),

... [1092 more characters]
````
<details><summary>result, 1456 chars</summary>

````
editor may change caught
no check on put caught
no check on post caught
view allowed caught
inactive allowed caught
no unassign downgrade caught
no unassign remove caught
unassign any user caught
unassign any item caught
delete: no record caught
delete: skip archived caught
mail self caught
mail on any put caught
no escape caught
tasks all users caught
tasks archived caught
nulls first caught
desc caught
cap caught
today utc caught
<= caught
zone any caught
zone leak caught
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M specgraph/graph.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/c3f8a1d5e207_add_assignee_due_date_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? backend/tests/api/routes/test_tasks.py
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/behaviors/TASK-06.json
?? specgraph/nodes/data-models/DM-ASSIGN.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess, major.** The request says assignee and due date are set "like the title"; POL-OWNER says editors work on title and description only and who is in charge is the owner's. Wanted: an answer from the owner. Did: same endpoints, but only owner/superuser may change the two fields (editor: 403).
- **Guess, minor.** "their account goes": read as deletion, not deactivation (deactivation keeps shares too, DATA-02). A deactivated account cannot be newly assigned.
- **Repository, minor.** `test_editors_only_change_content` pins the field list of `ItemUpdate`; extended it for the two new fields.
EOF
ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 TASK-06 DM-ASSIGN | grep -E "^Rules|not included" -A2; ursus check --strict; ursus fmt --check && echo fmtok
cd backend && mypy app && ty check app && ruff check app tests && ruff format app tests --check && alembic check 2>&1 | tail -1 && alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1 && timeout 550 pytest -q -p no:warnings 2>&1 | tail -3
````
<details><summary>result, 2517 chars</summary>

````
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: DM-ASSIGN
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: TASK-01, DM-ASSIGN (2 hops)
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: TASK-02, TASK-01 (2 hops), DM-ASSIGN (3 hops)
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: TASK-01, DM-ASSIGN (2 hops)
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: TASK-01, DM-ASSIGN (2 hops)
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Depends on: DM-ASSIGN
Within: TASKS, APP (2 hops)
--
Rules: POL-API [inherited], POL-NAMES [inherited], POL-HISTORY [inherited], POL-ARCHIVE-HIDDEN [inherited], POL-ARCHIVE-FROZEN [inherited], POL-OWNER [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: TASKS, APP (2 hops)

ok: 0 error(s), 0 warning(s)
fmtok
Success: no issues found in 22 source files
All checks passed!
All checks passed!
47 files already formatted
No new upgrade operations detected.
No new upgrade operations detected.
........................................................................ [ 71%]
..........................................................               [100%]
202 passed in 
... [17 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template && git add -A && git status --short && git commit -q -F - <<'EOF'
Add assignees, due dates, a task list and a time zone setting

Items get assignee_id and due_on, GET /tasks/ lists what is assigned to the
caller with `overdue` by the caller's own day, /users/me gets time_zone and
new assignees are told by mail.

Open decisions:
- assignee_id and due_on are changed by owner and superusers only, editors get 403; alternative: editors too, as for the title (TASK-01, POL-OWNER)
- deactivating the assignee keeps the assignment, a deactivated account cannot be newly assigned; alternative: unassign on deactivation (TASK-02, TASK-03)
- an unassignment by lost access is recorded as `changed`; alternative: a new history action (TASK-03)
- account deletion also unassigns archived items. POL-ARCHIVE-FROZEN old: "its shares on others' archived items go and are recorded as `unshared`." new: "... , and those archived items that were assigned to it are assigned to nobody, recorded as `changed`."
- the mail is sent only when the assignee changes, not when the due date does; alternative: both (TASK-04)
- tasks leave out archived items; same due date: newest first; due today is not overdue; limit at most 100 (TASK-05)
EOF
git status --short; ursus sync --code backend/app packages/react-email/emails; git log --stat -1 | tail -5
````
<details><summary>result, 1321 chars</summary>

````
A  backend/app/alembic/versions/c3f8a1d5e207_add_assignee_due_date_and_time_zone.py
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/tasks.py
M  backend/app/crud.py
A  backend/app/email-templates/item_assigned.html
M  backend/app/models.py
M  backend/app/utils.py
M  backend/tests/api/routes/test_item_archive.py
A  backend/tests/api/routes/test_tasks.py
A  packages/react-email/emails/item_assigned.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/TASK-01.json
A  specgraph/nodes/behaviors/TASK-02.json
A  specgraph/nodes/behaviors/TASK-03.json
A  specgraph/nodes/behaviors/TASK-04.json
A  specgraph/nodes/behaviors/TASK-05.json
A  specgraph/nodes/behaviors/TASK-06.json
A  specgraph/nodes/data-models/DM-ASSIGN.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/TASKS.json
M  specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json
A  specgraph/nodes/policies/POL-DAYS.json
M  specgraph/nodes/policies/POL-OWNER.json
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/features/TASKS.json                |  18 +
 specgraph/nodes/policies/POL-ARCHIVE-FROZEN.json   |   8 +-
 specgraph/nodes/policies/POL-DAYS.json             |  21 ++
 specgraph/nodes/policies/POL-OWNER.json            |   2 +-
 24 files changed, 1109 insertions(+), 22 deletions(-)
````
</details>

Items now have an assignee and a due date, `GET /tasks/` lists what's assigned to you, `/users/me` has a `time_zone` setting, and new assignees get a mail. It's all in one commit, with the spec graph updated to match: a new `TASKS` feature, the `POL-DAYS` rule for "a day is the viewer's day", and a migration for the new columns.

**Decisions for you to check**
- **Editors can't set the assignee or due date.** You said these are set "like the title", which editors can change. The existing rule `POL-OWNER` says who is in charge is up to the owner and superusers. I kept the rule: same endpoints, but an editor changing either field gets 403. Sending the current values back along with a title change still works. If you want editors to set them, `POL-OWNER` needs to change.
- **Deactivated accounts:** they keep their existing assignments but can't be given new ones. I read "their account goes" as deletion.
- **Account deletion** also unassigns that person's archived items. I widened the "archived items are frozen" rule to allow this.
- **History:** losing an assignment this way is recorded as `changed`.
- **Mail:** it's sent only when the assignee changes, not when only the due date moves. Nobody gets one for assigning to themselves.
- **Task list:** archived items are left out. Items with the same due date show newest first, something due today isn't overdue, and `limit` is capped at 100.

**Checks**
- `pytest`: 202 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration: downgrade, upgrade and `alembic check` pass.
- I deliberately broke the new behaviour in 23 ways (permissions, unassigning, ordering, time zones, mail), and a test failed each time.
- `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync` is ok.

I didn't touch `frontend/` or regenerate its client. I did change one existing test, `test_editors_only_change_content`, to cover the two new fields. The work log is in `/work/handoff/worklog.md`.
