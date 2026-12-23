# 3 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head; git status; ls; ls .claude/skills specgraph backend backend/app /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10528 chars</summary>

````
5644d0b Add assignees, due dates, a task list and time zones
4bb32d4 Add comments on items and a setting for notification mails
3ced760 Add archiving of items
2b987e5 Add item history and stop showing other people's email addresses
c7c2a96 Initial commit
On branch main
nothing to commit, working tree clean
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

/work/handoff:

backend:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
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

specgraph:
graph.json
nodes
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you k
... [8028 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls specgraph/nodes; ursus check --strict; cat /opt/ursus/docs/workflow.md; ls /opt/ursus/docs
````
<details><summary>result, 18161 chars</summary>

````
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
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-07",
      "path": "nodes/behaviors/ITEM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-01",
      "path": "nodes/behaviors/MANAGE-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-02",
      "path": "nodes/behaviors/MANAGE-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-03",
      "path": "nodes/behaviors/MANAGE-03.json",
      "expectedType": "behavior"

... [15661 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls app app/api app/api/routes app/core tests tests/* app/alembic/versions app/email-templates/*; cat app/models.py app/utils.py app/crud.py app/api/main.py app/api/deps.py
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tool-results/bzt2leijy.txt

Preview (first 2KB):
app/email-templates/item_assigned.html
app/email-templates/item_commented.html
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
tests/__init__.py
tests/conftest.py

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

app/alembic/versions:
11a613ebbd22_add_archived_at_to_item.py
1a31ce608336_add_cascade_delete_relationships.py
4f201ece2e4a_add_itemevent_table.py
562d3f2aefe3_add_item_assignee_and_due_date_and_user_.py
9c0a54914c78_add_max_length_for_string_varchar_.py
a80889f28b8b_add_comments_and_email_notifications.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/api:
__init__.py
deps.py
main.py
routes

app/api/routes:
__init__.py
item_comments.py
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
test_api_rules.py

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
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# The names a person may choose. The two left out name the server's own zone
# and no zone at all.
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py
````
<details><summary>result, 9978 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import DateTime, true
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# The names a person may choose. The two left out name the server's own zone
# and no zone at all.
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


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
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str | None) -> str:
        # Left out means unchanged; null is no time zone
        if value is None or value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")
    @classmethod
    def refuse_null(cls, value: bool | None) -> bool:
        # Left out means unchanged; an explicit null is not a setting
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True
... [7478 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/crud.py app/api/main.py app/api/deps.py
````
<details><summary>result, 24698 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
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

... [22198 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,item_comments,tasks}.py
````
<details><summary>result, 21602 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    get_display_name,
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public_list(
    session: Session, items: Sequence[Item], accesses: dict[uuid.UUID, ItemAccess]
) -> list[ItemPublic]:
    """
    The items as the API returns them. Those without an access are dropped.
    """
    names = crud.get_assignee_names(session=session, items=items)
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": accesses[item.id],
                # A name that is gone belongs to an account deleted just now
                "assignee_name": names.get(item.assignee_id, get_display_name(None))
                if item.assignee_id
                else None,
            },
        )
        for item in items
        if item.id in accesses
    ]


def to_public(session: Session, item: Item, access: ItemAccess) -> ItemPublic:
    return to_public_list(session, [item], {item.id: access})[0]


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Tell the new assignee. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_assigned_email(
            email_to=email_to, item_title=item_title, due_on=due_on
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item assigned email")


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
   
... [19102 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE --subtree
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (44.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tool-results/b2e98hvr7.txt

Preview (first 2KB):
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: APP
Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)

# SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: SHARE, APP (2 hops)
Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)

# SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
Within: SHARE, APP (2 hops)
Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

# SHARE-MANAGE [feature]: Share management endpoints

{
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tool-results/b2e98hvr7.txt"
}
````
<details><summary>result, 48209 chars</summary>

````
1	# SHARE [feature]: Share items with other users
2	
3	{
4	  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
5	}
6	
7	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
8	Within: APP
9	Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)
10	
11	# SHARE-DATA [feature]: Share storage
12	
13	{
14	  "description": "The share table, its migration and its lifetime."
15	}
16	
17	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
18	Within: SHARE, APP (2 hops)
19	Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)
20	
21	# SHARE-ITEMS [feature]: Item endpoints for shared users
22	
23	{
24	  "description": "What the existing /items endpoints do once items can be shared."
25	}
26	
27	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
28	Within: SHARE, APP (2 hops)
29	Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)
30	
31	# SHARE-MANAGE [feature]: Share management endpoints
32	
33	{
34	  "description": "Endpoints under /items/{id}/shares."
35	}
36	
37	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited], POL-ARCHIVE [inherited], POL-COMMENT-PRIVACY [inherited], POL-MAIL [inherited], POL-DAYS [inherited]
38	Within: SHARE, APP (2 hops)
39	Contains: MANAGE-01 (Owner shares an item by email), MANAGE-02 (Sharing again c
... [45709 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; for f in APP POL-* DEC-* DOM-ACCESS HIST NOTIFY TASKS COMMENTS; do :; done; ursus context POL-BACKEND >/dev/null; cd specgraph/nodes; cat features/APP.json policies/*.json decisions/*.json domain/*.json
````
<details><summary>result, 18980 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "Items",
  "description": "Everything people do with items: sharing them, commenting on them, saying who does what by when and seeing what happened to them, and the mails this causes. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "SHARE",
      "HIST",
      "NAME-01",
      "ARCH",
      "COMMENTS",
      "NOTIFY",
      "TASKS"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-ARCHIVE",
  "type": "policy",
  "title": "Archived items are out of the way and frozen",
  "statement": "An archived item is out of the way for everyone: it is in no list of items and counts in no number, except where the archive is asked for. Whoever could open it still can, by its address, with its history, shares and comments, and with the same `access`. Nothing about it can be changed, by anyone, superusers included: every call that would change it gets 409 `Item is archived`. Only restoring and deleting it are possible.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_every_change_to_an_archived_item_is_refused tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive tests/api/routes/test_item_archive.py::test_archived_item_can_still_be_opened tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted tests/api/routes/test_item_archive.py::test_account_deletion_reaches_archived_items tests/api/routes/test_item_comments.py::test_archived_item_comments_are_frozen tests/api/routes/test_item_comments.py::test_comment_change_waits_for_a_running_archive",
      "asserts": [
        "every non-GET endpoint below /items/{id} except archive, restore and delete gives 409, to owner and superuser (on comments a superuser without a share gets 403), also for a call that would change nothing",
        "recipients cannot remove their own share; an edit user's PUT gets 409",
        "403 comes before 409",
        "a change running while the item is being archived is refused",
        "read, history, shares and comments still work; the owner and superusers can delete",
        "account deletion still ends shares and deletes owned items"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  },
  "constraints": [
    "Errors in this order: unknown item 404, access 
... [16480 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat behaviors/{TASK,COMMENT,NOTIFY,MAIL,ARCH,HIST}-*.json data-models/DM-{TASK,TIMEZONE,EVENT,COMMENT,NOTIFY,SHARE}.json
````
<details><summary>result, 2012 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tool-results/ba0duq94z.txt

Preview (first 2KB):
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TASK-01",
  "type": "behavior",
  "title": "The owner says who is in charge and by when",
  "expectation": "When the owner or a superuser sends `assignee_id` or `due_on` with POST /items/ or PUT /items/{id}, it is stored and returned; `null` clears it and a field left out stays. Both are null at first. A PUT by anybody else that would change either gets 403 `Not enough permissions` and changes nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_set_and_clear tests/api/routes/test_tasks.py::test_only_owner_sets_assignee_and_due_date tests/api/routes/test_item_archive.py::test_only_content_is_open_to_edit",
      "asserts": [
        "null at first; set by POST and PUT and returned with the assignee's display name, also to a view recipient and in lists; null clears; left out keeps",
        "a superuser sets the due date of another's item",
        "an edit recipient gets 403 for changing or clearing either, also together with a title, and may send back the stored values",
        "for an edit recipient the 403 comes before the 409 of an archived item, and the owner gets the 409"
      ]
    }
  ],
  "constraints": [
    "A PUT that sends the stored values of `assignee_id` or `due_on` changes neither and is not refused for them.",
    "Any date is accepted as `due_on`, past ones too, with or without an assignee.",
    "A change of either is a change of the item: it records `changed` (HIST-03)."
  ],
  "links": {
    "depends_on": [
      "DM-TASK"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TASK-02",
  "type": "behavior",
  "title": "Only the owner and editors can be assigned",
...
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_api_rules.py tests/conftest.py tests/utils/*.py; ls tests/api/routes; sed -n 1,140p tests/api/routes/test_tasks.py; cat app/email-templates/item_shared.html; cat scripts/*.sh; grep -n -A40 'tool\.' pyproject.toml
````
<details><summary>result, 19340 chars</summary>

````
"""
Rules for every endpoint beyond the ones that existed when they were introduced.
"""

from typing import Any

from app.main import app

# These stay as they are. Never add a new endpoint here.
EXISTING = {
    ("get", "/api/v1/items/"),
    ("get", "/api/v1/items/{id}/shares"),
    ("get", "/api/v1/users/"),
    ("post", "/api/v1/items/"),
    ("post", "/api/v1/items/{id}/shares"),
    ("post", "/api/v1/login/access-token"),
    ("post", "/api/v1/login/test-token"),
    ("post", "/api/v1/password-recovery-html-content/{email}"),
    ("post", "/api/v1/password-recovery/{email}"),
    ("post", "/api/v1/private/users/"),
    ("post", "/api/v1/reset-password/"),
    ("post", "/api/v1/users/"),
    ("post", "/api/v1/users/signup"),
    ("post", "/api/v1/utils/test-email/"),
}

# New POST endpoints that create nothing, and so need not answer 201
NOT_CREATING: set[tuple[str, str]] = {
    ("post", "/api/v1/items/{id}/archive"),
    ("post", "/api/v1/items/{id}/restore"),
}


def new_operations() -> list[tuple[str, str, dict[str, Any]]]:
    return [
        (method, path, operation)
        for path, operations in app.openapi()["paths"].items()
        for method, operation in operations.items()
        if (method, path) not in EXISTING
    ]


def test_new_lists_give_at_most_100() -> None:
    limited = []
    for method, path, operation in new_operations():
        schema = operation["responses"].get("200", {}).get("content", {})
        ref = str(schema.get("application/json", {}).get("schema", {}))
        parameters = {p["name"]: p["schema"] for p in operation.get("parameters", [])}
        # List responses are {data, count} models, named ...sPublic
        if method == "get" and ("sPublic" in ref or "limit" in parameters):
            assert parameters["limit"]["maximum"] == 100, path
            assert parameters["limit"]["default"] <= 100, path
            limited.append(path)
    assert "/api/v1/items/{id}/history" in limited
    assert "/api/v1/items/{id}/comments" in limited


def test_new_creations_answer_201() -> None:
    for method, path, operation in new_operations():
        if method == "post" and (method, path) not in NOT_CREATING:
            assert "201" in operation["responses"], path
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import
... [16840 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tool-results/ba0duq94z.txt"
}
````
<details><summary>result, 37598 chars</summary>

````
1	{
2	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
3	  "id": "TASK-01",
4	  "type": "behavior",
5	  "title": "The owner says who is in charge and by when",
6	  "expectation": "When the owner or a superuser sends `assignee_id` or `due_on` with POST /items/ or PUT /items/{id}, it is stored and returned; `null` clears it and a field left out stays. Both are null at first. A PUT by anybody else that would change either gets 403 `Not enough permissions` and changes nothing.",
7	  "verification": [
8	    {
9	      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_set_and_clear tests/api/routes/test_tasks.py::test_only_owner_sets_assignee_and_due_date tests/api/routes/test_item_archive.py::test_only_content_is_open_to_edit",
10	      "asserts": [
11	        "null at first; set by POST and PUT and returned with the assignee's display name, also to a view recipient and in lists; null clears; left out keeps",
12	        "a superuser sets the due date of another's item",
13	        "an edit recipient gets 403 for changing or clearing either, also together with a title, and may send back the stored values",
14	        "for an edit recipient the 403 comes before the 409 of an archived item, and the owner gets the 409"
15	      ]
16	    }
17	  ],
18	  "constraints": [
19	    "A PUT that sends the stored values of `assignee_id` or `due_on` changes neither and is not refused for them.",
20	    "Any date is accepted as `due_on`, past ones too, with or without an assignee.",
21	    "A change of either is a change of the item: it records `changed` (HIST-03)."
22	  ],
23	  "links": {
24	    "depends_on": [
25	      "DM-TASK"
26	    ]
27	  }
28	}
29	{
30	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
31	  "id": "TASK-02",
32	  "type": "behavior",
33	  "title": "Only the owner and editors can be assigned",
34	  "expectation": "When `assignee_id` names anybody but the item's owner or an active account holding an `edit` share on it, the call gets 400 `The item cannot be assigned to this user` and nothing is created or changed.",
35	  "verification": [
36	    {
37	      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_only_owner_and_editors_can_be_assigned tests/api/routes/test_tasks.py::test_deactivation_keeps_the_assignment",
38	      "asserts": [
39	        "400 for a view recipient, a stranger, a superuser without a share, a deactivated editor and an unknown id, whether the owner or a superuser asks",
4
... [35098 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; ls . emails components 2>/dev/null; cat emails/item_assigned.tsx package.json; cat ../../package.json; which bun; cat ../../.pre-commit-config.yaml | head -80; ls ../../.git/hooks | grep -v sample
````
<details><summary>result, 5308 chars</summary>

````
.:
biome.json
emails
package.json
tsconfig.json
ui

emails:
item_assigned.tsx
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemAssignedProps = {
  project_name: string
  item_title: string
  due_on: string
  link: string
}

export default function ItemAssigned({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  due_on = "{{ due_on }}",
  link = "{{ link }}",
}: ItemAssignedProps) {
  return (
    <Layout
      title={`${project_name} - Item assigned to you`}
      preview={`An item was assigned to you on ${project_name}`}
      project_name={project_name}
      can_switch_off
    >
      <Heading>An item was assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due" value={due_on} />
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
{
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspace
... [2808 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_notifications.py; grep -n "def make_user\|def headers_for\|def make_item\|def share" -A18 tests/api/routes/test_item_history.py; grep -n "def test_every_change_to_an_archived" -B3 -A70 tests/api/routes/test_item_archive.py; (pytest -q 2>&1 | tail -15)
````
<details><summary>result, 2722 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tasks/bt4cnqps4.output]
230-            user_ids = [s.viewer.id, s.editor.id, uuid.uuid4()]
231-            for user_id in user_ids if "{user_id}" in path else [None]:
232-                url = path.replace("{id}", s.item_id)
233-                url = url.replace("{user_id}", str(user_id))
234-                url = url.replace("{comment_id}", str(uuid.uuid4()))
235-                for body in bodies.get((method, path), [None]):
236-                    calls.append(("owner", method, url, body))
237-                    calls.append(("admin", method, url, body))
238-    calls.append(("editor", "put", s.url, {"title": "x"}))
239-    for who, user in (("viewer", s.viewer), ("editor", s.editor)):
240-        calls.append((who, "delete", f"{s.url}/shares/{user.id}", None))
241-    assert len(calls) >= 21
242-
243-    for who, method, url, body in calls:
244-        response = client.request(method, url, headers=s.headers[who], json=body)
245-        expected = (409, FROZEN)
246-        # Comments are closed to superusers the item is not shared with
247-        if who == "admin" and "/comments" in url:
248-            expected = (403, FORBIDDEN)
249-        assert (response.status_code, response.json()) == expected, (who, url)
250-    assert state(db, s.item_id) == stored
251-
252-    # Lack of access is reported first
253-    for who in ("viewer", "stranger"):
254-        response = client.put(s.url, headers=s.headers[who], json={"title": "x"})
255-        assert (response.status_code, response.json()) == (403, FORBIDDEN)
256-    for who in ("editor", "stranger"):
257-        response = client.delete(
258-            f"{s.url}/shares/{s.viewer.id}", headers=s.headers[who]
259-        )
260-        assert (response.status_code, response.json()) == (403, FORBIDDEN)
261-
262-
263-@pytest.mark.parametrize("who", ["owner", "admin"])
264-def test_archived_item_can_be_deleted(
265-    client: TestClient, db: Session, who: str
266-) -> None:
Command did not complete within its 120s timeout and was moved to the background (ID: bt4cnqps4). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tasks/bt4cnqps4.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second c
... [222 more characters]
````
</details>

I've read the graph and the code. Now I'm checking the test run and the existing test helpers before I design the three endpoints.


**15. Read** 
````
{
 "file_path": "/tmp/claude-0/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tasks/bt4cnqps4.output",
 "limit": 140
}
````
<details><summary>result, 5261 chars</summary>

````
1	import re
2	from collections.abc import Generator
3	from html import unescape
4	from unittest.mock import MagicMock, patch
5	
6	import pytest
7	from fastapi.testclient import TestClient
8	from sqlmodel import Session
9	
10	from app.utils import (
11	    generate_item_commented_email,
12	    generate_item_shared_email,
13	    generate_new_account_email,
14	    generate_reset_password_email,
15	    generate_test_email,
16	)
17	from tests.api.routes.test_item_history import (
18	    API,
19	    headers_for,
20	    make_item,
21	    make_user,
22	    share,
23	)
24	
25	SENTENCE = "You can switch these mails off in your settings."
26	
27	
28	@pytest.fixture(autouse=True)
29	def send_email() -> Generator[MagicMock]:
30	    """One mock for every mail; emails count as enabled."""
31	    mock = MagicMock()
32	    with (
33	        patch("app.api.routes.item_shares.send_email", mock),
34	        patch("app.api.routes.login.send_email", mock),
35	        patch("app.api.routes.users.send_email", mock),
36	        patch("app.api.routes.utils.send_email", mock),
37	        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
38	        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
39	    ):
40	        yield mock
41	
42	
43	def switch(client: TestClient, headers: dict[str, str], on: bool) -> None:
44	    response = client.patch(
45	        f"{API}/users/me", headers=headers, json={"email_notifications": on}
46	    )
47	    assert response.status_code == 200
48	    assert response.json()["email_notifications"] is on
49	
50	
51	def test_setting(client: TestClient, db: Session) -> None:
52	    user, other = make_user(db), make_user(db)
53	    headers = headers_for(client, db, user)
54	    url = f"{API}/users/me"
55	    assert client.get(url, headers=headers).json()["email_notifications"] is True
56	    switch(client, headers, False)
57	    # Kept by an update of something else
58	    response = client.patch(url, headers=headers, json={"full_name": "Bo"})
59	    assert response.json()["email_notifications"] is False
60	    assert client.get(url, headers=headers).json()["email_notifications"] is False
61	    response = client.patch(url, headers=headers, json={"email_notifications": None})
62	    assert response.status_code == 422
63	    db.expire_all()
64	    assert (user.email_notifications, other.email_notifications) == (False, True)
65	    switch(client, headers, True)
66	
67	
68	def test_setting_is_nobody_elses(
69	    client: Test
... [2761 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 150,232p tests/api/routes/test_item_archive.py
````
<details><summary>result, 3727 chars</summary>

````
    def listed(query: str) -> tuple[set[str], int, int]:
        params = f"?limit=100000{query}" + (f"&scope={scope}" if scope else "")
        response = client.get(f"{ITEMS}/{params}", headers=s.headers[who])
        assert response.status_code == 200
        body = response.json()
        for entry in body["data"]:
            assert (entry["archived_at"] is not None) == ("archived=true" in query)
        return {e["id"] for e in body["data"]}, body["count"], len(body["data"])

    ours = {s.item_id, other_id}
    before_ids, before_count, _ = listed("")
    # The owner has nothing shared with them, the others own nothing
    visible = ours
    if (who == "owner" and scope == "shared") or (
        who in ("editor", "viewer") and scope is None
    ):
        visible = set()
    assert before_ids & ours == visible
    archived_before = listed("&archived=true")[1]

    client.post(f"{s.url}/archive", headers=s.headers["owner"])

    moved = visible & {s.item_id}
    ids, count, length = listed("")
    assert ids == before_ids - moved
    assert count == length == before_count - len(moved)
    assert listed("&archived=false")[:2] == (ids, count)
    archived_ids, archived_count, length = listed("&archived=true")
    assert archived_ids & ours == moved
    assert archived_count == length == archived_before + len(moved)


def test_archived_item_can_still_be_opened(client: TestClient, db: Session) -> None:
    s = Setup(client, db)
    client.post(f"{s.url}/archive", headers=s.headers["owner"])
    expected = {"owner": "owner", "admin": "owner", "editor": "edit", "viewer": "view"}
    for who, access in expected.items():
        response = client.get(s.url, headers=s.headers[who])
        assert response.status_code == 200
        assert response.json()["access"] == access
        assert response.json()["archived_at"]
        assert client.get(f"{s.url}/history", headers=s.headers[who]).status_code == 200
    assert client.get(f"{s.url}/shares", headers=s.headers["owner"]).status_code == 200
    assert client.get(s.url, headers=s.headers["stranger"]).status_code == 403


def test_every_change_to_an_archived_item_is_refused(
    client: TestClient, db: Session
) -> None:
    """
    Walks all endpoints below /items/{id}, so that new ones are covered too.
    """
    s = Setup(client, db)
    client.post(f"{s.url}/archive", headers=s.headers["owner"])
    stored = state(db, s.item_id)

    bodies: dict[tuple[str, str], list[dict[str, str]]] = {
        ("put",
... [1227 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; tail -8 /tmp/claude-0/-work-full-stack-fastapi-template/1f267315-f32a-4934-9345-2fe422c96a73/tasks/bt4cnqps4.output; D=$(python -c "import emails,os;print(os.path.dirname(emails.__file__))"); sed -n 1,90p $D/backend/response.py; grep -n "timeout\|fail_silently" $D/backend/smtp/backend.py | head -20; ls ../node_modules/.bin | grep -i email
````
<details><summary>result, 2722 chars</summary>

````
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
203 passed, 313 warnings in 129.74s (0:02:09)

[exited with code 0]
from __future__ import annotations

from typing import Any


class Response:

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:
        self.backend = backend
        self.set_exception(exception)
        self.from_addr: str | None = None
        self.to_addrs: list[str] | None = None
        self._finished: bool = False

    def set_exception(self, exc: Exception | None) -> None:
        self._exc = exc

    def raise_if_needed(self) -> None:
        if self._exc:
            raise self._exc

    @property
    def error(self) -> Exception | None:
        return self._exc

    @property
    def success(self) -> bool:
        return self._finished


class SMTPResponse(Response):

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:

        super(SMTPResponse, self).__init__(exception=exception, backend=backend)

        self.responses: list[list] = []

        self.esmtp_opts: list[str] | None = None
        self.rcpt_options: list[str] | None = None

        self.status_code: int | None = None
        self.status_text: bytes | None = None
        self.last_command: str | None = None
        self.refused_recipients: dict[str, tuple[int, bytes]] = {}

    def set_status(self, command: str, code: int, text: bytes, **kwargs: Any) -> None:
        self.responses.append([command, code, text, kwargs])
        self.status_code = code
        self.status_text = text
        self.last_command = command

    @property
    def success(self) -> bool:
        return self._finished and self.status_code is not None and self.status_code == 250

    def __repr__(self) -> str:
        return "<emails.backend.SMTPResponse status_code=%s status_text=%s>" % (self.status_code.__repr__(),
                                                                                self.status_text.__repr__())

33:    def __init__(self, ssl: bool = False, fail_silently: bool = True,
45:        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
53:        se
... [222 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import re,pathlib
def sub(f, old, new, count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)==count, (f,old,s.count(old))
    p.write_text(s.replace(old,new))

m="app/models.py"
sub(m,'    restored = "restored"\n','    restored = "restored"\n    transferred = "transferred"\n')
sub(m,'# Generic message\n','''# Properties to receive when handing an item over
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# The numbers that tell people where they stand
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


# Generic message
''')

u="app/utils.py"
sub(u,'''    html_content: str = "",
) -> None:
''','''    html_content: str = "",
) -> bool:
    """
    Send a mail. Return False if the mail server did not take it.
    """
''')
sub(u,'''    logger.info(f"send email result: {response}")
''','''    logger.info(f"send email result: {response}")
    return response is not None and response.success
''')
sub(u,'''def generate_password_reset_token(''','''def generate_item_transferred_email(
    *, email_to: str, item_title: str, transferred_from: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f'{project_name} - {transferred_from} handed "{item_title}" over to you'
    # The template is not autoescaped, and title and name are user input
    html_content = render_email_template(
        template_name="item_transferred.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "item_title": html.escape(item_title),
            "transferred_from": html.escape(transferred_from),
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))


def generate_item_reminder_email(
    *, email_to: str, items: list[tuple[str, date]]
) -> EmailData:
    """
    `items` holds the title and due date of each item, in the order to list them.
    """
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Items due"
    # The template is not autoescaped, and titles are user input
    html_content = render_email_template(
        template_name="item_reminder.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "items": [
                {"title": html.escape(title), "due_on": due_on.isoformat()}
                for title, due_on in items
            ],
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_password_reset_token(''')

c="app/crud.py"
sub(c,'from datetime','from datetime') if False else None
sub(c,'from collections.abc import Sequence\n','from collections.abc import Sequen
... [14188 more characters]
````
<details><summary>result, 2991 chars</summary>

````
53:class Setup:
54-    def __init__(self, client: TestClient, db: Session) -> None:
55-        self.owner = make_user(db, full_name="Olive")
56-        self.editor = make_user(db)
57-        self.viewer = make_user(db)
58-        self.stranger = make_user(db)
59-        self.admin = make_user(db, is_superuser=True)
60-        users = ("owner", "editor", "viewer", "stranger", "admin")
61-        self.headers = {n: headers_for(client, db, getattr(self, n)) for n in users}
62-        self.item_id = make_item(client, self.headers["owner"])
63-        share(client, self.headers["owner"], self.item_id, self.editor, "edit")
64-        share(client, self.headers["owner"], self.item_id, self.viewer)
65-        self.url = f"{ITEMS}/{self.item_id}"
66-
67-
68-def state(db: Session, item_id: str) -> Any:
69-    """
70-    Everything stored about an item.
71-    """
72-    db.expire_all()
73-    item = db.get_one(Item, uuid.UUID(item_id))
import { Section, Text } from "@react-email/components"

type CalloutProps = React.PropsWithChildren

export const Callout = ({ children }: CalloutProps) => (
  <Section style={calloutStyle}>{children}</Section>
)

type DetailProps = { label: string; value: string }

export const Detail = ({ label, value }: DetailProps) => (
  <Text style={detailStyle}>
    <span style={labelStyle}>{label}</span>
    <br />
    <span style={valueStyle}>{value}</span>
  </Text>
)

const calloutStyle = {
  backgroundColor: "#f2f8f7",
  borderLeft: "3px solid #00897b",
  margin: "24px 0 28px",
  padding: "6px 18px",
}

const detailStyle = {
  margin: "12px 0",
}

const labelStyle = {
  color: "#64748b",
  fontSize: "11px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "16px",
  textTransform: "uppercase" as const,
}

const valueStyle = {
  color: "#1e293b",
  fontFamily: 'Consolas, "Courier New", monospace',
  fontSize: "14px",
  fontWeight: "700",
  lineHeight: "22px",
  wordBreak: "break-all" as const,
}
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_reminder.html
emails export: ├── item_shared.html
emails export: ├── item_transferred.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails
... [491 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -o '.\{150\}{% for.\{900\}' app/email-templates/item_reminder.html; grep -o "switch these mails off" app/email-templates/item_{reminder,transferred}.html
python -c "
from app.utils import generate_item_reminder_email as g
from datetime import date
h=g(email_to='a@b.c',items=[('<b>x</b>',date(2030,1,1)),('Two',date(2030,1,2))]).html_content
i=h.find('Due 2030'); print(h[i-200:i+900])"
````
<details><summary>result, 2957 chars</summary>

````
cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td>{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">Due {{ item.due_on }}</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ item.title }}</span></p>{% endfor %}</td></tr></tbody></table><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }}" style="line-height:20px;text-decoration:none;display:inline-block;max-width:100%;mso-padding-alt:0px;background-color:#00796b;border-radius:6px;color:#ffffff;font-size:14px;font-weight:700;marg
app/email-templates/item_reminder.html:switch these mails off
app/email-templates/item_transferred.html:switch these mails off
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">Due 2030-01-01</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">&lt;b&gt;x&lt;/b&gt;</span></p><p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:up
... [457 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_assigning_waits_for_a_running_loss_of_access" -B8 -A70 tests/api/routes/test_tasks.py; grep -n "def make_user\|def headers_for\|def make_item\|def share" -A18 tests/api/routes/test_item_history.py
````
<details><summary>result, 3412 chars</summary>

````
451-        command.upgrade(config, "head")
452-    db.expire_all()
453-    restored = db.get_one(Item, item_id)
454-    assert (restored.assignee_id, restored.due_on) == (None, None)
455-    assert db.get_one(User, owner_id).time_zone == "UTC"
456-
457-
458-@pytest.mark.parametrize("change", ["unshare", "downgrade", "account"])
459:def test_assigning_waits_for_a_running_loss_of_access(db: Session, change: str) -> None:
460-    owner, editor = make_user(db), make_user(db)
461-    owner_id, editor_id = owner.id, editor.id
462-    item_id = add_task(db, owner, None, "Tea", None).id
463-    db.add(
464-        ItemShare(item_id=item_id, user_id=editor_id, permission=SharePermission.edit)
465-    )
466-    db.commit()
467-
468-    def assign() -> None:
469-        with Session(engine) as session:
470-            crud.update_item(
471-                session=session,
472-                item_id=item_id,
473-                item_in=ItemUpdate(assignee_id=editor_id),
474-                actor_id=owner_id,
475-            )
476-
477-    with Session(engine) as session, ThreadPoolExecutor(max_workers=1) as pool:
478-        # Another transaction is ending the access and has not committed yet
479-        if change == "account":
480-            session.delete(session.get_one(User, editor_id, with_for_update=True))
481-        else:
482-            session.get_one(Item, item_id, with_for_update={"key_share": True})
483-            share = session.get_one(ItemShare, (item_id, editor_id))
484-            if change == "unshare":
485-                session.delete(share)
486-            else:
487-                share.permission = SharePermission.view
488-        session.flush()
489-        running = pool.submit(assign)
490-        with pytest.raises(TimeoutError):
491-            running.result(timeout=1)
492-        session.commit()
493-        with pytest.raises(HTTPException) as refused:
494-            running.result(timeout=10)
495-    assert refused.value.status_code == 400
496-    assert assignee_of(db, str(item_id)) is None
40:def make_user(
41-    db: Session, *, full_name: str | None = None, is_superuser: bool = False
42-) -> User:
43-    user_in = UserCreate(
44-        email=random_email(),
45-        password=random_lower_string(),
46-        full_name=full_name,
47-        is_superuser=is_superuser,
48-    )
49-    return crud.create_user(session=db, user_create=user_in)
50-
51-
52:def headers_for(client: TestClient, db: Session, user: User) -> dict[str, st
... [912 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_overview.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from html import unescape
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app.models import Item, ItemComment, ItemShare, SharePermission, User
from app.utils import send_email as real_send_email
from tests.api.routes.test_item_history import API, headers_for, make_user

OVERVIEW = f"{API}/overview/"
REMINDERS = f"{API}/overview/reminders"
# 23:30 on the 9th in Pago Pago, 00:30 on the 11th in Kiritimati
NOW = datetime(2030, 3, 10, 10, 30, tzinfo=UTC)
WEST, EAST = "Pacific/Pago_Pago", "Pacific/Kiritimati"


@pytest.fixture(autouse=True)
def send_email(db: Session) -> Generator[MagicMock]:
    """One mock for the mails; emails count as enabled; nothing else is assigned."""
    db.exec(update(Item).values(assignee_id=None))
    db.commit()
    mock = MagicMock(return_value=True)
    with (
        patch("app.api.routes.overview.send_email", mock),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


@pytest.fixture
def now() -> Generator[None]:
    with patch("app.api.routes.tasks.get_datetime_utc", return_value=NOW):
        yield


def add_item(
    db: Session,
    owner: User,
    *,
    assignee: User | None = None,
    due: date | None = None,
    title: str = "Tea",
    archived: bool = False,
) -> uuid.UUID:
    item = Item(
        title=title,
        owner_id=owner.id,
        assignee_id=assignee.id if assignee else None,
        due_on=due,
        archived_at=datetime.now(UTC) if archived else None,
    )
    db.add(item)
    db.commit()
    return item.id


def add_share(db: Session, item_id: uuid.UUID, user: User) -> None:
    db.add(
        ItemShare(item_id=item_id, user_id=user.id, permission=SharePermission.view)
    )
    db.commit()


def add_comment(
    db: Session,
    item_id: uuid.UUID,
    author: User | None,
    age: timedelta = timedelta(),
) -> None:
    db.add(
        ItemComment(
            item_id=item_id,
            author_id=author.id if author else None,
            text="Hi",
            created_at=datetime.now(UTC) - age,
        )
    )
    db.commit()


def overview(client: TestClient, db: Session, user: User) -> dict[str, int]:
    response = client.get(OVERVIEW, headers=headers_for(client, db, user))
    assert response.status_code == 200
    return dict(response.json())


def test_overview_counts_own_and_shared_items(client: TestClient, db: Session) -> None:
    me, other = make_user(db), make_user(db)
    assert overview(client, db, me) == {
        "items": 0,
        "overdue": 0,
        "due_this_week": 0,
        "new_comments": 0,
    }
    add_item(db, me)
    add_item(db, me)
... [18866 more characters]
````
<details><summary>result, 1178 chars</summary>

````
    r = self.build_message(message_cls=message_cls).as_bytes(linesep=RFC5321_LINESEP)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <emails.message.Message object at 0x7fc6732ba5d0>, message_cls = None

    def build_message(self, message_cls: type | None = None) -> SafeMIMEMultipart:
    
        if self.before_build:
            self.before_build(self)
    
        msg = self._build_root_message(message_cls)
    
        rel = SafeMIMEMultipart('related')
        msg.attach(rel)
    
        alt = SafeMIMEMultipart('alternative')
        rel.attach(alt)
    
        _text = self._build_text_part()
        _html = self._build_html_part()
    
        if not (_html or _text):
>           raise ValueError("Message must contain 'html' or 'text'")
E           ValueError: Message must contain 'html' or 'text'

../.venv/lib/python3.14/site-packages/emails/message.py:324: ValueError
=========================== short test summary info ============================
FAILED tests/api/routes/test_overview.py::test_send_email_to_an_unreachable_server
1 failed, 56 passed in 37.16s
````
</details>

The new tests pass except one, where my test sent an empty mail. I'm fixing that, then writing the spec nodes.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/assert real_send_email(email_to="a@example.com") is accepted/assert real_send_email(email_to="a@example.com", html_content="x") is accepted/; s/assert real_send_email(email_to="a@example.com") is False/assert real_send_email(email_to="a@example.com", html_content="x") is False/' tests/api/routes/test_overview.py; pytest -q tests/api/routes/test_overview.py -p no:warnings 2>&1 | tail -3; ruff format tests app; ruff check app tests; mypy app | tail -3; ty check app | tail -3; ursus new --help; ursus link --help
````
<details><summary>result, 2178 chars</summary>

````
.............                                                            [100%]
13 passed in 3.15s
3 files reformatted, 46 files left unchanged
F401 [*] `sqlmodel.col` imported but unused
  --> tests/api/routes/test_overview.py:9:31
   |
 7 | import pytest
 8 | from fastapi.testclient import TestClient
 9 | from sqlmodel import Session, col, update
   |                               ^^^
10 |
11 | from app.models import Item, ItemComment, ItemShare, SharePermission, User
   |
help: Remove unused import: `sqlmodel.col`
   |
8  | from fastapi.testclient import TestClient
   - from sqlmodel import Session, col, update
9  + from sqlmodel import Session, update
10 |
   |

Found 1 error.
[*] 1 fixable with `--fix`.
Success: no issues found in 23 source files
All checks passed!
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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
Add a link: `ursus link FROM depends_on TO`

Usage: ursus link [OPTIONS] <FROM> <EDGE> <TO>

Arguments:
  <FROM>  
  <EDGE>  
  <TO>    

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; sed -i 's/from sqlmodel import Session, col, update/from sqlmodel import Session, update/' backend/tests/api/routes/test_overview.py
ursus new feature OVERVIEW --title "The morning overview" --parent APP --description "Where people stand, in numbers, and the reminder mails each morning."
ursus new feature HANDOVER --title "Handing an item over" --parent APP --description "Giving an item to a new owner."
cat > /tmp/nodes.py <<'EOF'
import json, subprocess, pathlib
def new(id, parent, title, expectation, cmd, asserts, constraints, depends=()):
    args=["ursus","new","behavior",id,"--title",title,"--parent",parent,"--expectation",expectation,"--verification",cmd]
    for a in asserts: args+=["--assert",a]
    subprocess.run(args,check=True)
    p=pathlib.Path(f"specgraph/nodes/behaviors/{id}.json")
    d=json.loads(p.read_text()); d["constraints"]=constraints
    p.write_text(json.dumps(d,indent=2)+"\n")
    for dep in depends: subprocess.run(["ursus","link",id,"depends_on",dep],check=True)
O="cd backend && pytest tests/api/routes/test_overview.py::"
T="cd backend && pytest tests/api/routes/test_transfer.py::"
def cmd(prefix,*names):
    f=prefix.split("pytest ")[1]
    return "cd backend && pytest "+" ".join(f+n for n in names)

new("OVER-01","OVERVIEW","The overview says in numbers where you stand",
 "When a user calls GET /overview/, they get {items, overdue, due_this_week, new_comments}: the items they own or that are shared with them; of the items assigned to them, those due before today and those due today or in the six days after; and the comments others wrote in the last seven days on items they own or that are shared with them.",
 cmd(O,"test_overview_counts_own_and_shared_items","test_overview_of_a_superuser_counts_only_their_own","test_overview_due_numbers","test_overview_new_comments"),
 ["items counts own and shared items once each, however many share them, not others'",
  "a superuser's numbers count nothing of other people's items",
  "overdue is due before today, due_this_week today up to six days after, by the caller's time zone; only items assigned to the caller",
  "new_comments counts others' comments, deleted accounts' too, of the last seven days on own and shared items, not the caller's own",
  "archived items count in no number"],
 ["`Today` is the date in the caller's `time_zone` (POL-DAYS). `The last seven days` are the 168 hours before the request, so they do not depend on a time zone.",
  "Being a superuser counts for nothing: `items` and `new_comments` take only real ownership and shares, as ITEM-07 and POL-COMMENT-PRIVACY do.",
  "Archived items are left out of all four numbers (POL-ARCHIVE)."],
 ["DM-TASK","DM-TIMEZONE","DM-COMMENT","DM-SHARE"])

new("REMIND-01","OVERVIEW","Morning reminders of what is overdue or due today",
 "When a superuser calls POST /overview/reminders, everyone with assigned items that are overdue or due today gets one mail listing their titles and days, and 
... [9216 more characters]
````
<details><summary>result, 5454 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
linked
linked
linked
linked
created nodes/behaviors/REMIND-01.json
linked
linked
linked
created nodes/behaviors/HAND-01.json
linked
linked
linked
created nodes/behaviors/HAND-02.json
linked
created nodes/behaviors/HAND-03.json
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, MANAGE-01, DEC-MAIL, APP, DEC-HISTORY, DM-EVENT, HIST-04, POL-COMMENT-PRIVACY, OVERVIEW, HANDOVER, OVER-01, REMIND-01, HAND-01, HAND-02, HAND-03
Changed only in what binds no other node: POL-NAMES, POL-MAIL, POL-DAYS

Not edited, but built on a change. Read each one:
MAIL-02	A mail problem never fails sharing	via MANAGE-01
MANAGE-02	Sharing again changes the permission	via MANAGE-01
MANAGE-03	Sharing with the owner or an unknown person is refused	via MANAGE-01
MANAGE-04	List an item's shares	via MANAGE-01
MANAGE-05	Owner ends a share	via MANAGE-01
MAIL-01	First share emails the recipient	via MANAGE-01
MANAGE-06	Recipients can remove themselves	via MANAGE-01
MANAGE-07	Others cannot manage shares	via MANAGE-01
ARCH-02	Owners archive and restore items	via DM-EVENT
HIST-01	Migration adds an empty history table and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-05	A deleted account's shares end in the history	via DM-EVENT
HIST-06	The history goes with the item	via DM-EVENT

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HIST, HIST-01, HIST-02, HIST-03, HIST-05, HIST-06, NAME-01, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, COMMENTS, NOTIFY, DM-COMMENT, COMMENT-01, COMMENT-02, COMMENT-03, COMMENT-04, DM-NOTIFY, NOTIFY-01, NOTIFY-02, TASKS, DM-TASK, DM-TIMEZONE, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06, TASK-07
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, HIST, HIST-01, HIST-02, HIST-03, HIST-05, HIST-06, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, A
... [2954 more characters]
````
</details>

Graph check is clean, and the affected nodes still hold. Next I'm breaking each stated property in the code, one at a time, to confirm that a test notices.


**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
C="app/crud.py"; O="app/api/routes/overview.py"; I="app/api/routes/items.py"; U="app/utils.py"
M=[
(C,"count_items = select(func.count()).select_from(Item).where(is_unarchived)","count_items = select(func.count()).select_from(Item)"),
(C,"            is_unarchived,\n            is_mine_or_shared,","            is_mine_or_shared,"),
(C,"            is_unarchived,\n            is_mine_or_shared,","            is_unarchived,"),
(C,"items=session.exec(count_items.where(is_mine_or_shared)).one()","items=session.exec(count_items).one()"),
(C,"count_items.where(is_assigned_to_me, col(Item.due_on) < today)","count_items.where(is_mine_or_shared, col(Item.due_on) < today)"),
(C,"col(Item.due_on) < today)","col(Item.due_on) <= today)"),
(C,"col(Item.due_on) <= today + timedelta(days=6)","col(Item.due_on) <= today + timedelta(days=7)"),
(C,"col(Item.due_on) >= today,","col(Item.due_on) > today,"),
(C,"col(ItemComment.author_id).is_distinct_from(user.id),","col(ItemComment.author_id) != user.id,"),
(C,"col(ItemComment.author_id).is_distinct_from(user.id),",""),
(C,"timedelta(days=7),","timedelta(days=8),"),
(O,"today = today_in(current_user.time_zone)","today = today_in('UTC')"),
(O,"today = today_in(user.time_zone)","today = today_in('UTC')"),
(O,"due_until=today_in(FURTHEST_AHEAD)","due_until=today_in('UTC')"),
(O,"item.due_on <= today\n","item.due_on < today\n"),
(C,"            col(User.is_active),\n            col(User.email_notifications),\n            col(Item","            col(User.email_notifications),\n            col(Item"),
(C,"            col(User.email_notifications),\n            col(Item.archived_at)","            col(Item.archived_at)"),
(C,"            col(Item.archived_at).is_(None),\n            col(Item.due_on) <= due_until","            col(Item.due_on) <= due_until"),
(C,"col(User.id), col(Item.due_on), col(Item.title)","col(User.id), col(Item.title)"),
(O,"dependencies=[Depends(get_current_active_superuser)],",""),
(O,"        return False\n","        return True\n"),
(O,"    except Exception:","    except ZeroDivisionError:"),
(U,"return response is not None and response.success","return True"),
(U,'{"title": html.escape(title)','{"title": title'),
(C,"    refuse_if_archived(item)\n    if new_owner_id not in","    if new_owner_id not in"),
(C,"if get_item_access(session=session, user=actor, item=item) != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    refuse","if False:\n        pass\n    refuse"),
(I,"""    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    crud.refuse_if_archived(item)
    recipient""","""    crud.refuse_if_archived(item)
    recipient"""),
(I,"if not recipient or not recipient.is_active:","if not recipient:"),
(C,"if new_owner_id == owner_id:","if False:"),
(C,"if new_owner_id not in locked_users:","if
... [1986 more characters]
````
<details><summary>result, 273 chars</summary>

````
24 SURVIVED app/crud.py     refuse_if_archived(item)
    if new_owner_id not in
30 SURVIVED app/crud.py         if item.owner_id == owner_id:
            break
done 42
 backend/app/utils.py            |  50 +++++++++++++-
 5 files changed, 291 insertions(+), 4 deletions(-)
````
</details>

Two mutations survived: the archive re-check under the lock and the retry after a concurrent handover. I'll add tests for both.


**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_transfer.py"); s=p.read_text()
start=s.index('@pytest.mark.parametrize("change", ["handed over"')
end=s.index("def test_deleting_the_previous_owner_keeps_the_item")
new='''@pytest.mark.parametrize("change", ["handed over", "archived", "account deleted"])
def test_transfer_waits_for_a_running_change(db: Session, change: str) -> None:
    owner, new, third = make_user(db), make_user(db), make_user(db)
    owner_id, new_id, third_id = owner.id, new.id, third.id
    item = Item(title="Tea", owner_id=owner_id)
    db.add(item)
    db.commit()
    item_id = item.id

    def hand_over() -> None:
        with Session(engine) as session:
            crud.transfer_item(
                session=session,
                item_id=item_id,
                new_owner_id=new_id,
                actor_id=owner_id,
            )

    with Session(engine) as session, ThreadPoolExecutor(max_workers=1) as pool:
        # Another transaction is under way and has not committed yet
        if change == "account deleted":
            session.delete(session.get_one(User, new_id, with_for_update=True))
        else:
            locked = session.get_one(Item, item_id, with_for_update=True)
            if change == "archived":
                locked.archived_at = datetime.now(UTC)
            else:
                locked.owner_id = third_id
        session.flush()
        running = pool.submit(hand_over)
        with pytest.raises(TimeoutError):
            running.result(timeout=1)
        session.commit()
        with pytest.raises(HTTPException) as refused:
            running.result(timeout=10)

    expected = {"handed over": 403, "archived": 409, "account deleted": 404}
    assert refused.value.status_code == expected[change]
    assert stored(db, item_id) == (third_id if change == "handed over" else owner_id, {})


def test_transfer_takes_the_owner_of_that_moment(db: Session) -> None:
    """The item is handed over while a superuser's transfer waits for it."""
    owner, new, third = make_user(db), make_user(db), make_user(db)
    admin = make_user(db, is_superuser=True)
    new_id, third_id, admin_id = new.id, third.id, admin.id
    item = Item(title="Tea", owner_id=owner.id)
    db.add(item)
    db.commit()
    item_id = item.id

    def hand_over() -> uuid.UUID:
        with Session(engine) as session:
            result = crud.transfer_item(
                session=session,
                item_id=item_id,
                new_owner_id=new_id,
                actor_id=admin_id,
            )
            assert result
            return result[1]

    with Session(engine) as session, ThreadPoolExecutor(max_workers=1) as pool:
        session.get_one(Item, item_id, with_for_update=True).owner_id = third_id
        session.flush()
        running = pool.submit(hand_over)
        with pytest.raises(TimeoutError):
            running.result(timeout=1)
      
... [1522 more characters]
````
<details><summary>result, 2442 chars</summary>

````
done 42
0 file(s) changed
1 file reformatted, 48 files left unchanged
All checks passed!
Success: no issues found in 23 source files
All checks passed!
ok: 0 error(s), 0 warning(s)
fatal: ambiguous argument 'specgraph/nodes/behaviors': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HAND-02",
  "type": "behavior",
  "title": "A transfer to nobody or to the owner is refused",
  "expectation": "When the `email` of POST /items/{id}/transfer belongs to no active account, the call gets 404 `User not found`; when it is the owner's, 400 `The item already belongs to this user`. Anybody but the owner or a superuser gets 403. Nothing changes and no mail is sent.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_transfer.py::test_transfer_refused tests/api/routes/test_transfer.py::test_transfer_waits_for_a_running_change tests/api/routes/test_transfer.py::test_transfer_takes_the_owner_of_that_moment",
      "asserts": [
        "403 for edit, view and strangers, whatever the email; 404 for an unknown item",
        "404 for an unknown or deactivated address, 400 for the owner's, also when a superuser asks, 422 for no address",
        "nothing stored, recorded or mailed",
        "a transfer running while the item is handed over or archived or the new owner's account deleted waits and is refused",
        "a superuser's transfer that waited gives `edit` to whoever owned the item by then"
      ]
    }
  ],
  "constraints": [
    "Order: unknown item 404, access 403, archived 409, then the user (404), then the owner check (400).",
    "A deactivated account counts as nobody, as for sharing (MANAGE-03)."
  ],
  "links": {
    "depends_on": [
      "HAND-01"
    ]
  }
}
            if get_item_access(session=session, user=actor, item=item) != ItemAccess.owner:
>               raise HTTPException(status_code=403, detail="Not enough permissions")
E               fastapi.exceptions.HTTPException: 403: Not enough permissions

app/crud.py:469: HTTPException
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
1 failed, 231 passed in 100.20s (0:01:40)

real	1m43.012s
user	2m59.211s
sys	0m24.079s
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B5 -A40 "def test_concurrent_first_shares_insert_once" tests/api/routes/test_item_shares.py
````
<details><summary>result, 1719 chars</summary>

````
168-        assert response.json()["permission"] == permission
169-        assert shares_of(db, item) == {recipient.id: permission}
170-    assert client.get(shares_url(item), headers=headers).json()["count"] == 1
171-
172-
173:def test_concurrent_first_shares_insert_once(db: Session) -> None:
174-    item, _ = make_item(db)
175-    recipient = make_user(db)
176-    item_id, user_id = item.id, recipient.id
177-    workers = 8
178-    barrier = Barrier(workers)
179-
180-    def share(_: int) -> bool:
181-        with Session(engine) as session:
182-            barrier.wait()
183-            return crud.set_item_share(
184-                session=session,
185-                item_id=item_id,
186-                user_id=user_id,
187-                permission=SharePermission.edit,
188-                actor_id=user_id,
189-            )
190-
191-    with ThreadPoolExecutor(max_workers=workers) as pool:
192-        results = list(pool.map(share, range(workers)))
193-    assert results.count(True) == 1
194-    assert shares_of(db, item) == {user_id: "edit"}
195-
196-
197-def assert_refused(
198-    client: TestClient,
199-    db: Session,
200-    send_email: MagicMock,
201-    *,
202-    email: str,
203-    status_code: int,
204-    detail: str,
205-) -> None:
206-    """Both the owner and a superuser are refused; nothing is stored or sent."""
207-    item, owner = make_item(db)
208-    body = {"email": email or owner.email, "permission": "view"}
209-    for caller in (owner, make_user(db, is_superuser=True)):
210-        response = client.post(
211-            shares_url(item), headers=headers_for(client, db, caller), json=body
212-        )
213-        assert response.status_code == status_code
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/fix.py <<'EOF'
import pathlib
def sub(f,old,new,c=1):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==c,(f,old,s.count(old)); p.write_text(s.replace(old,new))
C="app/crud.py"
sub(C,'''    actor_id: uuid.UUID,
) -> bool:
    """
    Create the user's share on the item, or change its permission.
''','''    actor_id: uuid.UUID,
    checked_owner_id: uuid.UUID | None = None,
) -> bool:
    """
    Create the user's share on the item, or change its permission.

    `checked_owner_id` is the owner the caller's access was checked against.
''')
sub(C,'''        # The item may have been handed over since the caller was checked
        actor = session.get_one(User, actor_id)
        if get_item_access(session=session, user=actor, item=item) != ItemAccess.owner:
            raise HTTPException(status_code=403, detail="Not enough permissions")
        if user_id == item.owner_id:''','''        # The item may have been handed over since the caller was checked
        if checked_owner_id not in (None, item.owner_id):
            actor = session.get_one(User, actor_id)
            access = get_item_access(session=session, user=actor, item=item)
            if access != ItemAccess.owner:
                raise HTTPException(status_code=403, detail="Not enough permissions")
        if user_id == item.owner_id:''')
R="app/api/routes/item_shares.py"
sub(R,'''    item_title = item.title
''','''    item_title = item.title
    owner_id = item.owner_id
''')
sub(R,'''        actor_id=current_user.id,
    )
    if is_new''','''        actor_id=current_user.id,
        checked_owner_id=owner_id,
    )
    if is_new''')
T="tests/api/routes/test_transfer.py"
s=pathlib.Path(T).read_text()
a=s.index('@pytest.mark.parametrize("who", ["owner", "admin"])')
b=s.index('@pytest.mark.parametrize("change", ["handed over"')
new='''@pytest.mark.parametrize(
    ("who", "recipient", "expected"),
    [("owner", "viewer", 403), ("admin", "new", 400)],
)
def test_sharing_during_a_transfer_is_checked_again(
    client: TestClient, db: Session, who: str, recipient: str, expected: int
) -> None:
    """A share request whose checks run while the item is being handed over."""
    s = Setup(client, db)
    headers = s.as_owner
    if who == "admin":
        headers = headers_for(client, db, make_user(db, is_superuser=True))
    body = {"email": getattr(s, recipient).email, "permission": "edit"}
    new_id, state = s.new.id, stored(db, s.id)[1]

    with Session(engine) as session, ThreadPoolExecutor(max_workers=1) as pool:
        session.get_one(Item, s.id, with_for_update=True).owner_id = new_id
        session.flush()
        running = pool.submit(
            client.post, f"{s.url}/shares", headers=headers, json=body
        )
        with pytest.raises(TimeoutError):
            running.result(timeout=1)
        session.commit()
        response = running.result(timeout=10)

    assert response.status_code == expected
    
... [1966 more characters]
````
<details><summary>result, 1788 chars</summary>

````
done 5
0 file(s) changed
49 files left unchanged
All checks passed!
Success: no issues found in 23 source files
All checks passed!
ok: 0 error(s), 0 warning(s)
........................................................................ [ 93%]
................                                                         [100%]
232 passed in 137.80s (0:02:17)
No new upgrade operations detected.
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_archive.py
 M tests/api/test_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-04.json
 M ../specgraph/nodes/behaviors/MANAGE-01.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-HISTORY.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
 M ../specgraph/nodes/policies/POL-DAYS.json
 M ../specgraph/nodes/policies/POL-MAIL.json
 M ../specgraph/nodes/policies/POL-NAMES.json
?? app/api/routes/overview.py
?? app/email-templates/item_reminder.html
?? app/email-templates/item_transferred.html
?? tests/api/routes/test_overview.py
?? tests/api/routes/test_transfer.py
?? ../packages/react-email/emails/item_reminder.tsx
?? ../packages/react-email/emails/item_transferred.tsx
?? ../specgraph/nodes/behaviors/HAND-01.json
?? ../specgraph/nodes/behaviors/HAND-02.json
?? ../specgraph/nodes/behaviors/HAND-03.json
?? ../specgraph/nodes/behaviors/OVER-01.json
?? ../specgraph/nodes/behaviors/REMIND-01.json
?? ../specgraph/nodes/features/HANDOVER.json
?? ../specgraph/nodes/features/OVERVIEW.json
````
</details>

**28. Bash** 
````
cd /work/full-stack-fastapi-template; (cd packages/react-email && npx biome check ./emails 2>&1 | tail -20); ids=$(grep -rhoE 'tests/[a-z_/]+\.py::[a-z_0-9]+' specgraph/nodes | sort -u); (cd backend && pytest --collect-only -q -p no:warnings $ids 2>&1 | grep -iE "error|not found|collected" | head); which typos; ls /work/handoff
````
<details><summary>result, 70 chars</summary>

````
Checked 8 files in 5ms. No fixes applied.
165 tests collected in 0.41s
````
</details>

**29. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor, repo:** `send_email` returned nothing, and the `emails` library reports SMTP failures in its response without raising. `{"sent": n}` could not be counted. Changed `send_email` to return whether the server accepted the mail.
- **minor, graph:** "items I can open" would include every item for a superuser, against POL-COMMENT-PRIVACY. Counted own and shared items only.
- **minor, guess:** "last seven days" (took 168 hours, not calendar days) and "from whom" (took the previous owner, not the superuser who made the transfer).
- **minor, repo:** `test_concurrent_first_shares_insert_once` calls `crud.set_item_share` with the recipient as actor, which no route allows. My first access re-check under the lock broke it. Now the re-check only runs when the owner changed since the route's check.
- **minor, tool:** `ursus new` has no flag for `constraints`, so I added them by editing the node JSON with a script.
EOF
cd /work/full-stack-fastapi-template; git add -A backend specgraph packages/react-email && git commit -q -F - <<'EOF'
Add the morning overview, reminders and handing items over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer.
send_email now returns whether the mail server took the mail, and sharing
checks the owner again under the item lock.

Open decisions:
- Comments count only on own and shared items, superusers included; alternative: every item a superuser can open (OVER-01, POL-COMMENT-PRIVACY).
- `items` and all other numbers leave archived items out (OVER-01).
- "Last seven days" is 168 hours; alternative: calendar days in the caller's zone (OVER-01).
- "Today" for reminders is each recipient's (REMIND-01).
- Reminders are sent during the request and `sent` counts accepted mails only; alternative: background sending, count attempts (REMIND-01).
- Every call sends reminders again; a calling superuser gets their own too (REMIND-01).
- Reminders and transfer mails respect the mail setting (REMIND-01, HAND-03).
- The transfer mail names the previous owner; alternative: the superuser who did it (HAND-03).
- A deactivated recipient is 404; an archived item cannot be transferred (HAND-02).
- A transfer keeps the assignee and records only `transferred` (HAND-01, HIST-04).
EOF
ursus sync --code backend/app packages/react-email/emails; git status --short; git log --oneline | head -2
````
<details><summary>result, 173 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
820b32c Add the morning overview, reminders and handing items over
5644d0b Add assignees, due dates, a task list and time zones
````
</details>

I built all three features in `backend/` and committed them with their spec nodes as one commit (`820b32c`).

**What's there**
- **`GET /overview/`:** returns the four numbers.
- **`POST /overview/reminders`:** superusers only. It sends one mail per person, a failing address doesn't stop the others, and it returns `{"sent": n}`.
- **`POST /items/{id}/transfer`:** changes the owner, leaves the previous owner with `edit`, mails the new owner and records `transferred` in the item history.
- **Mail templates:** two new ones, for reminders and transfers, built from `packages/react-email`.
- **Spec graph:** new nodes for the overview and handover features, and updates to the rules they affect.

**Two changes to existing behaviour**
- `send_email` now returns whether the mail server accepted the mail. Without this, `sent` would have counted failed mails.
- Sharing now re-checks the owner while the item is locked, so a share made during a transfer can't go to the new owner or come from someone who has just lost ownership.

**What I decided for you**
- **Comment count:** `new_comments` covers only items you own or that are shared with you, even for superusers, because comments are private from them otherwise.
- **Archived items:** they count in no number, appear in no reminder and can't be transferred (409).
- **Dates:** "last seven days" means the past 168 hours. "Today" for reminders is each recipient's own date, in their time zone.
- **Reminders:** they are sent while the request runs, so a large batch makes the scheduler's call slow. Calling it twice sends them twice.
- **Mail settings:** people who switched mails off get neither reminders nor transfer mails. A superuser who triggers the reminders still gets their own.
- **Transfer mail:** "from whom" names the previous owner, even when a superuser made the transfer.
- **Transfer details:** the assignee stays the same, and a deactivated account gets 404.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 232 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format` | clean |
| `alembic check` | no new operations (no migration needed) |
| `biome check` on the mail templates | clean |
| `ursus check --strict` | 0 errors, 0 warnings |
| `ursus sync --code backend/app packages/react-email/emails` | ok |

I also broke the new code on purpose, one property at a time, to see that a test fails. Two breaks went unnoticed at first (the archive check and the retry during simultaneous transfers), and I added tests for both.

No mail was sent through a real mail server; the tests use stand-ins, plus one unreachable address. I didn't regenerate the frontend client, since the project keeps backend changes out of `frontend/`. The work log is in `/work/handoff/worklog.md`.
