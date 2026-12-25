# 1 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . backend specgraph .claude/skills /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1212 chars</summary>

````
Exit code 1
c1896ae Add assignees, due dates, my tasks and time zones
f27e00c Add comments on items and a switch for notification mail
453427a Let people archive items instead of deleting them
23686ee Add item history and stop showing other people's email addresses
ad85475 Initial commit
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

/opt/ursus/docs:
.
..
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
<details><summary>result, 12057 chars</summary>

````
# Nodes

APP [feature]: Items app: what people do with their items
  ARCHIVE [feature]: Archive items
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Listing the archive
    ARCH-03 [behavior]: An archived item refuses changes
    ARCH-04 [behavior]: Migration adds archived_at
  COMMENTS [feature]: Discuss an item
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Comment on an item
    CMT-03 [behavior]: Remove a comment
    CMT-04 [behavior]: A comment sends mail
    CMT-05 [behavior]: Comments outlive accounts, not items; migration
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing is recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
    HIST-05 [behavior]: The history goes with the item; migration
    HIST-06 [behavior]: Comments in the history
  MAIL-SETTINGS [feature]: Which mail people get
    PREF-01 [behavior]: The email_notifications setting
    PREF-02 [behavior]: Test mail respects the setting
  NAMES [feature]: How people are shown to each other
    NAMES-01 [behavior]: A person's display name
    NAMES-02 [behavior]: User endpoints hide other people's addresses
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
      MAN
... [9557 more characters]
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
cd /work/full-stack-fastapi-template/backend; find app tests -name '*.py' | grep -v __pycache__ | xargs wc -l
````
<details><summary>result, 2282 chars</summary>

````
   468 app/crud.py
    65 app/api/deps.py
   123 app/api/routes/login.py
   235 app/api/routes/users.py
   183 app/api/routes/item_shares.py
    38 app/api/routes/utils.py
     0 app/api/routes/__init__.py
    51 app/api/routes/tasks.py
   184 app/api/routes/item_comments.py
   296 app/api/routes/items.py
    39 app/api/routes/private.py
    26 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    37 app/alembic/versions/c5a8e3f16d42_add_itemcomment_table.py
    37 app/alembic/versions/a4f1c9d27b60_add_itemevent_table.py
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    24 app/alembic/versions/b7e2d4a91c35_add_item_archived_at.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    27 app/alembic/versions/d9b4f7a20c63_add_user_email_notifications.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    37 app/alembic/versions/e1f5a9c3b742_add_item_assignee_and_due_date.py
    34 app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    86 app/alembic/env.py
    36 app/main.py
   186 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   329 app/models.py
   556 tests/api/routes/test_tasks.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   379 tests/api/routes/test_item_archive.py
   514 tests/api/routes/test_item_shares.py
   523 tests/api/routes/test_users.py
   457 tests/api/routes/test_item_comments.py
   187 tests/api/routes/test_notifications.py
   348 tests/api/routes/test_item_history.py
   119 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   392 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    61 tests/utils/comments.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  7185 total
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 MANAGE-01 MANAGE-02 MANAGE-03 HIST-03 HIST-01 DM-EVENT ITEM-07 CMT-01 NAMES-01 MAIL-02 PREF-01
````
<details><summary>result, 22722 chars</summary>

````
# TASK-01 [behavior]: An item has an assignee and a due date

Items have assignee_id and due_on (a date), both null until set. POST /items/ and PUT /items/{id} take them as they take the title: leaving one out keeps it, null clears it. Every returned item carries assignee_id, due_on and assignee_name, the assignee's display name (null without an assignee).
- Only the owner and superusers set or clear them (POL-OWNER): an edit user whose PUT would change either gets 403 'Not enough permissions' and nothing changes; sending the stored values back is no change and is accepted.
- Any date is accepted, past ones included; anything that is not a date is 422.
- Changing either is recorded in the history as changed.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: TASKS

# TASK-02 [behavior]: Only the owner or an edit share can be assigned

An item can be assigned to its owner or to somebody who has it shared with edit. Assigning anybody else is answered 400 'Cannot assign the item to this user' and nothing changes and no item is created: view users, strangers, superusers without an edit share, unknown ids and deactivated accounts alike, so the answer says nothing about who has an account.
- Only a newly given assignee is checked: sending the stored one back is accepted, also if that account has been deactivated since. Deactivating an account keeps its assignments.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: TASKS
Depends on: TASK-01

# TASK-03 [behavior]: Losing edit access ends the assignment

When the assignee loses the right to be assigned, because their share is removed (by the owner, a superuser or themselves) or becomes view, or their account is deleted, the item is assigned to nobody. due_on stays. Besides the event for the share, the history records changed, by whoever did it.
- Other items and other people's shares do not touch the assignment.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: TASKS
Depends on: DM-EVENT, TASK-02

# TASK-04 [behavior]: Being assigned an item sends mail

When a request makes a person the assignee of an item who was not before, they get one mail with the item's title and the day it is due (as YYYY-MM-DD, or that there is no due date). Subject '{PROJECT_NAME} - "{title}" was assigned to you' as one line; the title is escaped in the HTML; it links to the frontend.
- Changing only the due date, the title or anything else, sending the same assignee again, clearing the assignee and refused requests send nothing.
- A 
... [20222 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 24660 chars</summary>

````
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
    # The two left out mean whatever the server is set to, or nothing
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

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps the setting (defaults are not validated)
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value

    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value is None or value not in time_zone_names():
            raise ValueError("unknown time zone")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, ta
... [22160 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/main.py app/utils.py app/api/deps.py; ls app/email-templates/*
````
<details><summary>result, 25175 chars</summary>

````
import logging
import uuid
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, require_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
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
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])

# Edit permission does not cover these: they are the owner's to decide
OWNER_FIELDS = ("assignee_id", "due_on")

CANNOT_ASSIGN = "Cannot assign the item to this user"


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    assignee = session.get(User, item.assignee_id) if item.assignee_id else None
    return crud.to_item_public(item, access, assignee)


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Send the assignment notification. Runs in the background and never raises.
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


def notify_assignee(
    session: SessionDep,
    item: Item,
    current_user: User,
    background_tasks: BackgroundTasks,
) -> None:
    """
    Tell the new assignee, after the assignment is committed.
    """
    if not settings.emails_enabled or not item.assignee_id:
        return
    # The assignment is stored: nothing about the mail may fail the request
    try:
        assignee = session.get(User, item.assignee_id)
        if assignee and crud.wants_mail(assignee, actor_id=current_user.id):
            background_tasks.add_task(
                send_item_assigned_email,
                email_to=assignee.email,
                item_title=item.title,
                due_on=item.due_on,
            )
    except Exception:
        logger.exception("C
... [22675 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/tasks.py app/api/routes/item_comments.py app/email-templates/item_assigned.html | head -250; ls -R ../packages | grep -i mjml | head; grep -rl "assigned" ../packages ../hooks ../scripts 2>/dev/null | grep -v node_modules; cat tests/conftest.py tests/utils/user.py tests/utils/item.py tests/utils/comments.py; sed -n 1,90p tests/api/routes/test_tasks.py; cat ../specgraph/nodes/TASK-05.json; ursus show APP TASKS; cat ../.pre-commit-config.yaml
````
<details><summary>result, 26197 chars</summary>

````
from typing import Annotated, Any

from fastapi import APIRouter, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import Item, TaskPublic, TasksPublic

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    The items assigned to you, the earliest due first, undated ones last.
    """
    filters = (
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    )
    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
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
    today = crud.today_for(current_user)
    tasks = [
        TaskPublic(
            **item.model_dump(),
            overdue=item.due_on is not None and item.due_on < today,
        )
        for item in crud.to_items_public(
            session=session, user=current_user, items=items
        )
    ]
    return TasksPublic(data=tasks, count=count)
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, require_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_commented_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_membership(
    session: SessionDep,
    current_user: User,
    id: uuid.UUID,
    *,
    for_change: bool = False,
) -> tuple[Item, ItemAccess]:
    """
    The item, if it is the caller's or shared with them. Superusers are no
    exception, so this runs before anything that looks at comments.
    """
    item = (
        crud.get_
... [23697 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; ls . emails components 2>/dev/null; cat package.json emails/item_assigned.tsx emails/item_shared.tsx; cat README.md 2>/dev/null; which bun node; cd ../..; ursus context MAIL-01 HIST-04 CMT-04 DATA-02 | sed -n 1,30p; ursus context ARCH-02 --checks
````
<details><summary>result, 9001 chars</summary>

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
      canSwitchOff
    >
      <Heading>An item was assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due on" value={due_on} />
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
import { LinkButton } from
... [6501 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show MANAGE-04 ARCH-03 PREF-02; ursus show MANAGE-04 --checks; grep -n "shares\"\|ItemSharePublic\|\"email\"\|== {" backend/tests/api/routes/test_item_shares.py backend/tests/api/routes/test_names.py | head -40; python - <<'E'
import inspect, emails.message as m, emails.backend.smtp.backend as b
print(inspect.getsource(m.MessageSendMixin.send) if hasattr(m,'MessageSendMixin') else '')
print(inspect.getsource(b.SMTPBackend)[:5000])
E
````
<details><summary>result, 11538 chars</summary>

````
# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.
- This list is the one place that shows other people's addresses: each recipient's current one.
--- links out:
depends_on	MANAGE-01	Owner shares an item by email
--- linked from:
contains	SHARE-MANAGE	Share management endpoints
depends_on	MANAGE-07	Others cannot manage shares

# ARCH-03 [behavior]: An archived item refuses changes

PUT /items/{id}, POST /items/{id}/shares , DELETE /items/{id}/shares/{user_id} (a recipient removing their own share included), POST /items/{id}/comments and DELETE /items/{id}/comments/{comment_id} on an archived item answer 409 'Item is archived', change nothing, record nothing and send no mail. Unknown item (404) and insufficient access (403) come first; the 409 comes before any lookup of users or shares. A change that arrives while the item is being archived is applied before the archiving or refused. GET of the item, its history, its shares and its comments, restore and DELETE /items/{id} work as before.
--- links out:
depends_on	ARCH-01	Archive and restore an item
depends_on	MANAGE-01	Owner shares an item by email
depends_on	MANAGE-05	Owner ends a share
--- linked from:
contains	ARCHIVE	Archive items

# PREF-02 [behavior]: Test mail respects the setting

POST /utils/test-email/ to the address of an account that has switched mail off sends nothing and answers 201 'Test email not sent: the recipient has switched mail off'. To any other address, the caller's own included, the mail is sent: it is what the caller asked for, not news about something they did.
--- links out:
depends_on	PREF-01	The email_notifications setting
--- linked from:
contains	MAIL-SETTINGS	Which mail people get
# MANAGE-04 [behavior]: List an item's shares

cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging
  - only this item's shares
  - count is the total while skip/limit page the data
backend/tests/api/routes/test_item_shares.py:84:    return f"{ITEMS}/{item.id}/shares"
backend/tests/api/routes/test_item_shares.py:88:    return {"email": user.email, "permission": permission}
backend/te
... [9038 more characters]
````
</details>

Decisions are settled. Writing the spec nodes first, then code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature OVERVIEW --parent APP --title "The morning overview" --text "People see in numbers where they stand, and are reminded by mail of what is due. Backend only (backend/); all paths are below /api/v1."
ursus new feature HANDOVER --parent APP --title "Handing items over" --text "An item gets a new owner. Backend only (backend/); all paths are below /api/v1."

ursus new behavior OVW-01 --parent OVERVIEW --title "The overview counts where I stand" \
 --text "GET /overview/ answers {items, overdue, due_this_week, new_comments} for the caller, superusers like everybody else: none of the numbers counts more because of superuser rights.
- items: the caller's own items and those shared with them, each once.
- overdue: items assigned to the caller whose due_on is before today.
- due_this_week: items assigned to the caller that are due today or in the six days after.
- new_comments: comments written by others (authors whose account is deleted included) on the caller's own items and those shared with them, today or on one of the six days before, days being the caller's.
Archived items count in none of them. Removed comments do not count." \
 --link depends_on:TASK-07 --link depends_on:TASK-01 --link depends_on:DM-COMMENT --link depends_on:DM-SHARE \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k counts" \
 --assert "own and shared items once each, not other people's, also for superusers" \
 --assert "overdue and due_this_week count only items assigned to the caller, today through the sixth day after" \
 --assert "comments of others from the last seven days of the caller's calendar, on own and shared items only, superusers included" \
 --assert "archived items count nowhere"

ursus new behavior OVW-02 --parent OVERVIEW --title "Morning reminders by mail" \
 --text "A scheduler calls POST /overview/reminders as a superuser; anybody else gets 403. Every active user who has items assigned to them that are overdue or due today (their day) gets one mail that lists each of these titles with its day (YYYY-MM-DD), earliest first. Archived items are left out; people who switched mail off get none. The superuser who calls gets theirs like anybody else: a due date is not news about something they did. The answer is {sent: n}, the number of mails the mail server accepted; it is 0 when mail is not configured. A mail that fails, by an error or by refusal of the server, is not counted and does not keep the others from theirs. Mails are sent while the request runs, so that they can be counted. Each call sends again: nothing remembers earlier calls. Subject '{PROJECT_NAME} - Items due'; titles are escaped in the HTML; it links to the frontend." \
 --link depends_on:TASK-07 --link depends_on:TASK-01 \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k reminders" \
 --assert "403 for non-superusers, nothing sent" \
 --assert "one mail per person with exactly their over
... [4845 more characters]
````
<details><summary>result, 5152 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVW-01.json
created nodes/behaviors/OVW-02.json
created nodes/behaviors/XFER-01.json
created nodes/behaviors/XFER-02.json
created nodes/behaviors/XFER-03.json
linked
linked
linked
linked
linked
linked
linked
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
# Nodes

DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains COMMENTS, constrains HANDOVER, constrains HISTORY, constrains OVERVIEW, constrains SHARE-ITEMS, constrains SHARE-MANAGE, constrains TASKS)
DM-SHARE [data_model]: ItemShare table (in SHARE-DATA)
MANAGE-04 [behavior]: List an item's shares (in SHARE-MANAGE, depends_on MANAGE-01)
DEC-MAIL [decision]: Notification mail is sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL, constrains TASK-04, constrains XFER-02)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
OVERVIEW [feature]: The morning overview (in APP)
HANDOVER [feature]: Handing items over (in APP)
OVW-01 [behavior]: The overview counts where I stand (in OVERVIEW, depends_on DM-COMMENT, depends_on DM-SHARE, depends_on TASK-01, depends_on TASK-07)
OVW-02 [behavior]: Morning reminders by mail (in OVERVIEW, depends_on TASK-01, depends_on TASK-07)
XFER-01 [behavior]: Hand an item over to somebody else (in HANDOVER, depends_on DM-EVENT, depends_on DM-SHARE, depends_on TASK-02)
XFER-02 [behavior]: The new owner is told by mail (in HANDOVER, depends_on NAMES-01, depends_on XFER-01)
XFER-03 [behavior]: Migration records which share addresses the owner knows (in HANDOVER, depends_on DM-SHARE)

# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions for the sharing work (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all of them)
- POL-NAMES [policy]: Nobody sees another person's email address (binds all of them)
- POL-NEW-API [policy]: Rules for new parts of the API (binds all of them)
- POL-HISTORY [policy]: The history of an item is complete (binds all of them)
- POL-OWNER [policy]: Edit permission covers only title and description (binds all of them)
- POL-ARCHIVE [policy]: Archived items are out of the way and frozen (binds all of them)
- POL-COMMENT-PRIVACY [policy]: Superusers learn nothing about other people's comments (binds all of them)
- POL-MAIL [policy]: Mail that people can switch off, and never about their own action (binds all of them)
-
... [2652 more characters]
````
</details>

Now the code.


**13. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new, count=1):
    p=Path(f); s=p.read_text(); assert s.count(old)>=1,(f,old); p.write_text(s.replace(old,new,count))
M='backend/app/models.py'
sub(M,'''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing''','''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # False while the current owner has not typed the recipient's address in
    address_known: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )


# Properties to receive when sharing''')
sub(M,'''# Properties to return via API, email is the recipient's current one
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr
    permission: SharePermission
''','''# Properties to return via API, email is the recipient's current one. Where the
# owner may not see it, email is null and name says who it is
class ItemSharePublic(SQLModel):
    item_id: uuid.UUID
    user_id: uuid.UUID
    email: EmailStr | None
    permission: SharePermission
    name: str | None = None
''')
sub(M,'    comment_removed = "comment_removed"\n','    comment_removed = "comment_removed"\n    transferred = "transferred"\n')
sub(M,'''class TaskPublic(ItemPublic):''','''class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


class TaskPublic(ItemPublic):''')

C='backend/app/crud.py'
sub(C,'from sqlalchemy.dialects','from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects')
sub(C,'from sqlmodel import Session, col, delete, or_, select, update','from sqlmodel import Session, col, delete, exists, or_, select, update')
sub(C,'def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:','def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:')
sub(C,'    Whether to tell the user by mail about something `actor_id` did.\n','''    Whether to tell the user by mail about something `actor_id` did; None where
    nobody did it, such as a date having come.
''')
sub(C,'''def get_item_accesses(''','''def is_owned_by(user_id: uuid.UUID) -> ColumnElement[bool]:
    return col(Item.owner_id) == user_id


def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    return exists().where(
        col(ItemShare.item_id) == col(Item.id), col(ItemShare.user_id) == user_id
    )


def is_own_or_shared(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    The SQL form of get_item_membership, for lists and numbers over many items.
    """
    return or_(is_owned_by(user_id), is_shared_with(user_id))


def transfer_item(
    *, session: Session, item: Item, new_owner_id: uuid.UUID, actor_id: uuid.UUID
) -> None:
    """
    Give an item loaded with `get_item_for_change` to another user, and record
 
... [14606 more characters]
````
<details><summary>result, 1508 chars</summary>

````
├── item_commented.html
├── item_shared.html
├── item_transferred.html
├── items_due.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
Checked 8 files in 6ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/items_due.html
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/items_due.tsx
?? specgraph/nodes/behaviors/OVW-01.json
?? specgraph/nodes/behaviors/OVW-02.json
?? specgraph/nodes/behaviors/XFER-01.json
?? specgraph/nodes/behaviors/XFER-02.json
?? specgraph/nodes/behaviors/XFER-03.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{% for item in items %}
{{ item.title }}
{{ item.due_on }}
{% endfor %}
{{ link }}
{{ link }}
{{ link }}
{{ project_name }}
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > app/alembic/versions/f3b8d2a6c915_add_itemshare_address_known.py <<'EOF'
"""Add itemshare.address_known

Revision ID: f3b8d2a6c915
Revises: e1f5a9c3b742
Create Date: 2026-12-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "f3b8d2a6c915"
down_revision = "e1f5a9c3b742"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "itemshare",
        sa.Column(
            "address_known", sa.Boolean(), nullable=False, server_default=sa.true()
        ),
    )


def downgrade() -> None:
    op.drop_column("itemshare", "address_known")
EOF
alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -3
grep -n "def test.*migration" -B3 -A45 tests/api/routes/test_tasks.py | tail -60; grep -n "get_datetime_utc" tests/api/routes/test_tasks.py | head
````
<details><summary>result, 1940 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade e1f5a9c3b742 -> f3b8d2a6c915, Add itemshare.address_known
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
525-    assert client.get(ME, headers=me.headers).json()["time_zone"] == "UTC"
526-
527-
528:def test_migration_adds_assignee_due_date_and_time_zone(db: Session) -> None:
529-    backend = Path(__file__).parents[3]
530-
531-    def alembic(*args: str) -> None:
532-        subprocess.run(["alembic", *args], cwd=backend, check=True)
533-
534-    def columns(table: str) -> set[str]:
535-        return {column["name"] for column in inspect(engine).get_columns(table)}
536-
537-    item = create_random_item(db)
538-    item_id, user_id = item.id, item.owner_id
539-    item.due_on = date(2030, 1, 1)
540-    db.add(item)
541-    # The migration needs the tables, which an open transaction would block
542-    db.commit()
543-    before = columns("item"), columns("user")
544-    try:
545-        alembic("downgrade", "d9b4f7a20c63")
546-        assert columns("item") == before[0] - {"assignee_id", "due_on"}
547-        assert columns("user") == before[1] - {"time_zone"}
548-    finally:
549-        alembic("upgrade", "head")
550-    assert (columns("item"), columns("user")) == before
551-    with engine.connect() as connection:
552-        query = text("select assignee_id, due_on from item where id = :id")
553-        assert connection.execute(query, {"id": item_id}).all() == [(None, None)]
554-        query = text('select time_zone from "user" where id = :id')
555-        assert connection.execute(query, {"id": user_id}).all() == [("UTC",)]
556-    alembic("check")
494:    with patch("app.crud.get_datetime_utc", return_value=now):
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_overview.py <<'EOF'
"""The morning overview and the reminders."""

from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app.core.config import settings
from app.models import Item, ItemComment, User
from tests.utils.comments import (
    API,
    ITEMS,
    OPT_OUT_SENTENCE,
    Headers,
    comment,
    headers_for,
    make_user,
    new_item,
    share,
)

OVERVIEW = f"{API}/overview/"
REMINDERS = f"{API}/overview/reminders"

# Already 26 December in Auckland (UTC+13), still the 25th in UTC
NOW = datetime(2030, 12, 25, 12, 0, tzinfo=UTC)
TODAY_UTC = date(2030, 12, 25)


@pytest.fixture(autouse=True)
def mails() -> Any:
    mock = MagicMock(return_value=True)
    with (
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
        patch("app.api.routes.overview.send_email", mock),
        patch("app.api.routes.items.send_email"),
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.item_comments.send_email"),
        patch("app.crud.get_datetime_utc", return_value=NOW),
        patch("app.api.routes.overview.get_datetime_utc", return_value=NOW),
    ):
        yield mock


def person(
    client: TestClient,
    db: Session,
    *,
    time_zone: str = "UTC",
    is_superuser: bool = False,
) -> tuple[User, Headers]:
    user = make_user(db, is_superuser=is_superuser)
    user.time_zone = time_zone
    db.add(user)
    db.commit()
    db.refresh(user)
    return user, headers_for(client, db, user)


def due_item(
    client: TestClient,
    headers: Headers,
    assignee: User,
    due_on: date | None,
    title: str = "Tea",
) -> str:
    item_id = new_item(client, headers, title)
    response = client.put(
        f"{ITEMS}/{item_id}",
        headers=headers,
        json={
            "assignee_id": str(assignee.id),
            "due_on": due_on.isoformat() if due_on else None,
        },
    )
    assert response.status_code == 200, response.text
    return item_id


def archive(client: TestClient, headers: Headers, item_id: str) -> None:
    assert client.post(f"{ITEMS}/{item_id}/archive", headers=headers).is_success


def overview(client: TestClient, headers: Headers) -> dict[str, int]:
    response = client.get(OVERVIEW, headers=headers)
    assert response.status_code == 200
    return dict(response.json())


@pytest.mark.parametrize("is_superuser", [False, True])
def test_counts_items_and_due_days(
    client: TestClient, db: Session, is_superuser: bool
) -> None:
    me, headers = person(
        client, db, time_zone="Pacific/Auckland", is_superuser=is_superuser
    )
    other, other_headers = person(client, db)
    today = date(2030, 12, 26)
    for days in (-3
... [18381 more characters]
````
<details><summary>result, 504 chars</summary>

````
All checks passed!
Command did not complete within its 120s timeout and was moved to the background (ID: bsdicsdhz). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/25a268ae-bda8-4e94-9511-490d978a9745/tasks/bsdicsdhz.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**16. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/25a268ae-bda8-4e94-9511-490d978a9745/tasks/bsdicsdhz.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start as age,left(query,120) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 3105 chars</summary>

````
All checks passed!
tests/api/routes/test_item_transfer.py: 11 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 7 warnings
tests/api/routes/test_overview.py: 10 warnings
tests/api/routes/test_tasks.py: 36 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 20 warnings
tests/api/routes/test_item_comments.py: 21 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 11 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 8 warnings
tests/api/routes/test_overview.py: 11 warnings
tests/api/routes/test_tasks.py: 42 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
223 passed, 381 warnings in 164.09s (0:02:44)
app/api/routes/item_shares.py:111: error: Argument "email_to" to "add_task" of "BackgroundTasks" has incompatible type "str | None"; expected "str"  [arg-type]
Found 1 error in 1 file (checked 23 source files)
error[invalid-argument-type]: Argument to bound method `BackgroundTasks.add_task` is incorrect
   --> app/api/routes/item_shares.py:111:13
    |
111 |             email_to=share_public.email,
    |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^ Expected `str`, found `str | None`
info: element `None` of union `str | None` is not assignable to `str`
info: Function defined here
  --> app/api/routes/item_shares.py:47:5
   |
47 | def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
   |     ^^^^^^^^^^^^^^^^^^^^^^    ------------
... [605 more characters]
````
</details>

All 223 tests pass; one type error from making the share email nullable. Fixing it, then updating the checks in the graph.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path('app/api/routes/item_shares.py');s=p.read_text()
s=s.replace('    item_title = item.title\n','    item_title = item.title\n    email_to = recipient.email\n').replace('email_to=share_public.email,','email_to=email_to,')
p.write_text(s)
EOF
mypy app; ty check app; ruff check app tests; ruff format app tests --check
ursus edit MANAGE-04 --verification "cd backend && pytest tests/api/routes/test_item_transfer.py -k hides_addresses" --assert "after a hand-over no share shows an address, the previous owner's included, and each names the person" --assert "the owner sharing with an address again shows it, a superuser doing so does not"
ursus check --strict; ursus context OVW-01 OVW-02 XFER-01 XFER-02 XFER-03 MANAGE-04 --checks
````
<details><summary>result, 4569 chars</summary>

````
Success: no issues found in 23 source files
All checks passed!
All checks passed!
49 files already formatted
edited
ok: 0 error(s), 0 warning(s)
# Checks of the nodes

cd backend && pytest tests/api/routes/test_overview.py -k counts  # OVW-01
  - own and shared items once each, not other people's, also for superusers
  - overdue and due_this_week count only items assigned to the caller, today through the sixth day after
  - comments of others from the last seven days of the caller's calendar, on own and shared items only, superusers included
  - archived items count nowhere
cd backend && pytest tests/api/routes/test_overview.py -k reminders  # OVW-02
  - 403 for non-superusers, nothing sent
  - one mail per person with exactly their overdue and due-today titles and days, earliest first, by their time zone
  - no mail for archived items, deactivated accounts or people who switched mail off; the calling superuser gets theirs
  - a failing or refused mail is not counted and the others are sent
  - titles are escaped and the mail ends with the switch-off sentence
cd backend && pytest tests/api/routes/test_item_transfer.py -k transfer  # XFER-01
  - new owner, previous owner keeps edit, new owner has no share, other shares, assignee and due date unchanged
  - only owner and superusers; 404 item and 403 before anything else; 409 when archived
  - 404 for unknown and deactivated addresses, 400 for the owner's, nothing changed or recorded
  - one transferred event by the caller
  - deleting waits for a running hand-over and is then refused to the previous owner
cd backend && pytest tests/api/routes/test_item_transfer.py -k mail  # XFER-02
  - one mail to the new owner with title and the caller's display name, escaped, one-line subject
  - none to oneself or with mail switched off
  - a failing mail does not fail the request
cd backend && pytest tests/api/routes/test_item_transfer.py -k migration  # XFER-03
  - upgrade gives existing shares true, downgrade removes the column
cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging  # MANAGE-04
  - only this item's shares
  - count is the total while skip/limit page the data
cd backend && pytest tests/api/routes/test_item_transfer.py -k hides_addresses  # MANAGE-04
  - after a hand-over no share shows an address, the previous owner's included, and each names the person
  - the owner sharing with an address again shows it, a superuser do
... [2069 more characters]
````
</details>

Now mutation checks: break each stated property in turn and confirm a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
O='app/api/routes/overview.py'; I='app/api/routes/items.py'; C='app/crud.py'; S='app/api/routes/item_shares.py'; U='app/utils.py'
ov='tests/api/routes/test_overview.py'; tr='tests/api/routes/test_item_transfer.py'
M=[
 (O,'mine_or_shared = crud.is_own_or_shared(current_user.id)','mine_or_shared = col(Item.id).is_not(None)',ov,'counts'),
 (O,'not_archived = col(Item.archived_at).is_(None)','not_archived = col(Item.id).is_not(None)',ov,'counts'),
 (O,'assigned = col(Item.assignee_id) == current_user.id','assigned = col(Item.id).is_not(None)',ov,'counts'),
 (O,'col(Item.due_on) < today)','col(Item.due_on) <= today)',ov,'counts'),
 (O,'between(today, today + timedelta(days=6))','between(today, today + timedelta(days=7))',ov,'counts'),
 (O,'between(today, today + timedelta(days=6))','between(today + timedelta(days=1), today + timedelta(days=6))',ov,'counts'),
 (O,'today - timedelta(days=6), time()','today - timedelta(days=7), time()',ov,'counts'),
 (O,'ZoneInfo(current_user.time_zone)\n','ZoneInfo("UTC")\n',ov,'counts'),
 (O,'col(ItemComment.author_id).is_distinct_from(current_user.id),','',ov,'counts'),
 (O,'col(ItemComment.author_id).is_distinct_from(current_user.id),','col(ItemComment.author_id) != current_user.id,',ov,'counts'),
 (O,'            not_archived,\n            mine_or_shared,','            mine_or_shared,',ov,'counts'),
 (O,'    dependencies=[Depends(get_current_active_superuser)],\n','',ov,'reminders'),
 (O,'col(User.is_active),','',ov,'reminders'),
 (O,'col(Item.archived_at).is_(None),','',ov,'reminders'),
 (O,'if not crud.wants_mail(user, actor_id=None):','if False:',ov,'reminders'),
 (O,'due_on <= crud.today_for(user)','due_on <= get_datetime_utc().date()',ov,'reminders'),
 (O,'due_on <= crud.today_for(user)','due_on == crud.today_for(user)',ov,'reminders'),
 (O,'.order_by(col(Item.due_on),','.order_by(col(Item.due_on).desc(),',ov,'reminders'),
 (O,'        return False\n','        raise\n',ov,'reminders'),
 (O,'return send_email(','return True or send_email(',ov,'reminders'),
 (U,'return bool(response and response.success)','return True',ov,'reminders'),
 (U,'"title": html.escape(title)','"title": title',ov,'reminders'),
 (I,'if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    require_not_archived(item)\n    # Locked','if not access:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    require_not_archived(item)\n    # Locked',tr,'transfer'),
 (I,'    require_not_archived(item)\n    # Locked','    # Locked',tr,'transfer'),
 (I,'if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail="User not found")\n    if recipient.id == item.owner_id:\n        raise HTTPException(\n            status_code=400, detail="Cannot transfer','if not recipient:\n        raise HTTPException(status_code=404
... [3006 more characters]
````
<details><summary>result, 1558 chars</summary>

````
0 caught; 1 caught; 2 caught; 3 caught; 4 caught; 5 caught; 6 caught; 7 caught; 8 caught; 9 caught; 10 caught; 11 caught; 12 caught; 13 caught; 14 caught; 15 caught; 16 caught; 17 caught; 18 caught; 19 caught; 20 caught; 21 caught; 22 caught; 23 caught; 24 caught; 25 caught; 26 caught; 27 caught; 28 caught; 29 caught; 30 caught; 31 caught; 32 caught; 33 caught; 34 caught; 35 caught; 36 caught; 37 caught; 38 caught; 39 caught;  M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
?? app/alembic/versions/f3b8d2a6c915_add_itemshare_address_known.py
?? app/api/routes/overview.py
?? app/email-templates/item_transferred.html
?? app/email-templates/items_due.html
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
f3b8d2a6c915 (head)
````
</details>

All 40 mutations were caught. Now the final full run, the work log and the commit.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app; ruff format app --check; alembic check 2>&1 | tail -1; cd ..; ursus check --strict; ursus fmt --check; echo fmt=$?; ls .git/hooks | grep -v sample; git status --short
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor: `send_email` never raises when the mail server refuses or is unreachable (the `emails` library fails silently), so "number of mails sent" could not be counted from it. Read the library source; `send_email` now returns whether the server accepted.
- minor: the request did not mention that a hand-over makes the share list show the new owner addresses they never typed, which conflicts with POL-NAMES. Neither `ursus context` nor `affected` points from ownership to MANAGE-04; I found it by reading the rule. Hid those addresses (column `itemshare.address_known`).
- minor: the full test suite takes about 2m45s, past the 120s default tool timeout; the first run moved to the background.
EOF
````
<details><summary>result, 1613 chars</summary>

````
........................................................................ [ 96%]
.......                                                                  [100%]
223 passed in 175.76s (0:02:55)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
23 files already formatted
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
fmt=0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MANAGE-04.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/f3b8d2a6c915_add_itemshare_address_known.py
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/items_due.html
?? backend/tests/api/routes/test_item_transfer.py
?? backend/tests/api/routes/test_overview.py
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/items_due.tsx
?? specgraph/nodes/behaviors/OVW-01.json
?? specgraph/nodes/behaviors/OVW-02.json
?? specgraph/nodes/behaviors/XFER-01.json
?? specgraph/nodes/behaviors/XFER-02.json
?? specgraph/nodes/behaviors/XFER-03.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A && git commit -q -F - <<'EOF'
Add the morning overview, reminders and handing items over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer.
After a hand-over the share list hides the addresses the new owner never
typed in (new column itemshare.address_known), and names those people.
send_email now says whether the mail server accepted the mail.

Open decisions:
- Share list after a hand-over: email null plus name; alternative: show all addresses to the new owner (MANAGE-04, DM-SHARE)
- "Last seven days" are calendar days of the reader, today included; alternative: the last 168 hours (OVW-01)
- Superusers' numbers cover only own and shared items; archived items never count (OVW-01)
- Reminders: the calling superuser gets theirs; deactivated accounts and archived items are skipped (OVW-02)
- Reminders are sent within the request, sent = accepted by the mail server, every call sends again (OVW-02)
- "From whom" is the caller, also a superuser; alternative: the previous owner (XFER-02)
- A hand-over records one event, transferred, not separate share events (XFER-01)
- An archived item cannot be handed over; a deactivated account counts as nobody (XFER-01)
EOF
ursus sync --code backend/app backend/tests packages/react-email; git status --short | head
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

All three are built and committed as one commit: the overview, the morning reminders and handing items over.

**What you get**
- `GET /api/v1/overview/` returns the four numbers.
- `POST /api/v1/overview/reminders` (superusers only) sends one mail per person and returns `{"sent": n}`. One failing address doesn't stop the others.
- `POST /api/v1/items/{id}/transfer` gives the item to the new owner and leaves the previous one with `edit`. The new owner gets a mail, and the history records `transferred`.
- The spec graph is updated to match, there are two new mail templates, and one database migration (run it when you deploy).

**One thing you should know about**
After a hand-over, the existing share list would have shown the new owner email addresses they never typed, including the previous owner's. Your rule that nobody sees another person's address forbids that.

Those entries now have `email: null` plus the person's `name`. The address shows again once the new owner shares with it. The frontend needs to cope with a missing email there; I didn't touch it or regenerate its client.

**What I decided for you**
- **"Last seven days":** today and the six days before, in the reader's time zone, not the last 168 hours.
- **Numbers for superusers:** only their own and shared items count. Archived items count nowhere.
- **Who gets reminders:** deactivated accounts, archived items and people who switched mail off are left out. The superuser who runs the job gets their own reminder.
- **`sent`:** it counts mails the mail server accepted. Calling twice sends twice. Mails go out during the request, so it will take longer as the number of recipients grows.
- **Hand-over mail:** "from whom" is whoever did it, which may be a superuser rather than the previous owner.
- **Refused hand-overs:** archived items get 409, and a deactivated account gives 404 like an unknown address.

**Two changes to existing code**
- `send_email` now reports whether the server accepted the mail. Before, a refused mail looked like a success.
- Deleting an item now locks it first, so a previous owner can't delete it while it is being handed over.

**Checks**
- `pytest`: 223 passed.
- `mypy app`, `ty check app`, `ruff check app` and `ruff format app --check`: clean.
- `alembic check`: no differences.
- `ursus check --strict`: 0 errors, 0 warnings; `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke the new behaviour in 40 ways, and the tests caught every one.

The work log is in `/work/handoff/worklog.md`.
