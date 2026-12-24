# 3 / s5


**1. Bash** 
````
cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls; ls specgraph specgraph/* | head -80; ls .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 803 chars</summary>

````
Exit code 1
e3b65f6 Add assignees and due dates to items, a task list and time zones
9831155 Add comments on items and a switch for mail notifications
080e28e Add archiving of items
ae63c70 Add item history and stop showing other people's addresses
c2d03d0 Initial commit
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ursus --help
````
<details><summary>result, 16973 chars</summary>

````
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
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [14473 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 12225 chars</summary>

````
# Nodes

APP [feature]: Items application
  ARCHIVE [feature]: Putting items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: The archive is listed on request
  COMMENTS [feature]: Comments on items
    COM-01 [behavior]: Read an item's comments
    COM-02 [behavior]: Comment on an item
    COM-03 [behavior]: Delete a comment
    COM-04 [behavior]: Comments appear in the history, for those who may see comments
    COM-05 [behavior]: A comment is announced by mail
    DM-COMMENT [data_model]: Comment table
  HISTORY [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to an item's shares are recorded
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User endpoints do not give away addresses
  NOTIFY [feature]: Which mails people get
    NOTIFY-01 [behavior]: People switch their mails on and off
    NOTIFY-02 [behavior]: The test mail respects the setting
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
      MANAGE-07 [behavior]: Oth
... [9725 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '^$'; cat ../CONTRIBUTING.md | head -80; cat ../hooks 2>/dev/null; ls ../hooks ../scripts scripts; cat ../.pre-commit-config.yaml pyproject.toml
````
<details><summary>result, 10064 chars</summary>

````
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/0ade25599850_add_archived_at_to_item.py
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/575ac9058169_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/d9f451b3d4fd_add_assignee_due_date_and_time_zone.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_comments.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/tasks.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/item_assigned.html
app/email-templates/item_commented.html
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
app/initial_data.py
app/main.py
app/models.py
app/utils.py
pyproject.toml
scripts/format.sh
scripts/lint.sh
scripts/prestart.sh
scripts/test.sh
scripts/tests-start.sh
tests/__init__.py
tests/api/__init__.py
tests/api/routes/__init__.py
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_comments.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_mail_settings.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_tasks.py
tests/api/routes/test_users.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
# Contributing

Thank you for your interest in contributing to the Full Stack FastAPI Template! 🙇

## Discussions First

For **big changes** (new features, architectural changes, significant refactoring), please start by opening a [Git
... [7564 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 24086 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true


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
    time_zone: str | None = None

    # Leaving the zone out keeps it; "localtime" and "Factory" name no place
    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str | None) -> str:
        if value not in available_timezones() - {"localtime", "Factory"}:
            raise ValueError("unknown time zone")
        return value

    # Leaving the setting out keeps it, null is not a value of it
    @field_validator("email_notifications")
    @classmethod
    def reject_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(defaul
... [21586 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/tasks.py app/api/routes/item_comments.py app/api/main.py app/api/deps.py
````
<details><summary>result, 25482 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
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
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])

NOT_ASSIGNABLE = "Cannot assign the item to this user"


def to_public_list(
    session: SessionDep, current_user: User, items: Sequence[Item]
) -> list[ItemPublic]:
    """
    The items as the caller sees them. One they have no access to (any more) is
    left out.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    names = crud.get_assignee_names(session=session, items=items)
    return [
        ItemPublic.model_validate(
            item,
            update={
                "access": accesses[item.id],
                "assignee_name": names.get(item.assignee_id)
                if item.assignee_id
                else None,
            },
        )
        for item in items
        if item.id in accesses
    ]


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    names = crud.get_assignee_names(session=session, items=[item])
    name = names.get(item.assignee_id) if item.assignee_id else None
    return ItemPublic.model_validate(
        item, update={"access": access, "assignee_name": name}
    )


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


def lock_item
... [22982 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/email-templates/item_assigned.html app/api/routes/users.py tests/conftest.py tests/utils/*.py; head -90 tests/api/routes/test_tasks.py
````
<details><summary>result, 27257 chars</summary>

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

... [24757 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-07 TASK-03 TASK-04 TASK-05 MANAGE-01 COM-01 HIST-01 HIST-03 MAIL-01 --checks
````
<details><summary>result, 4434 chars</summary>

````
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_scope_all
  for ITEM-07
  - own and shared items created interleaved, one also shared onward to a third user (no duplicate rows): pages of limit=2 concatenate to the exact newest-first list, count right on every page
  - a superuser gets own+shared only, not every item
cd backend && pytest tests/api/routes/test_tasks.py -k mail
  for TASK-03
  - one mail to the new assignee with title and day, or no due date
  - none for unchanged, removed, own, switched off or unconfigured mail
  - a mail problem does not fail the request
  - escaped, no address, ends with the switch-off sentence
cd backend && pytest tests/api/routes/test_tasks.py -k list
  for TASK-04
  - only my assigned items, not others', also for superusers
  - order, ties and undated last
  - paging, count, limit 101 refused
  - archived items neither listed nor counted
cd backend && pytest tests/api/routes/test_tasks.py -k overdue
  for TASK-05, POL-DAYS
  - yesterday true, today false, no date false
  - same instant, different answer in Pacific/Auckland, UTC and Pacific/Honolulu
cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body
  for MANAGE-01
  - the recipient can then GET the item with that access
  - bad permission or bad email gives 422
cd backend && pytest tests/api/routes/test_item_comments.py -k read
  for COM-01
  - fields, oldest first, mine per caller
  - count ignores skip and limit; 422 for bad values
  - 404, 403, readable when archived, other items' comments absent
cd backend && pytest tests/api/routes/test_item_history.py -k 'read or paging or names'
  for HIST-01
  - owner, view and edit recipients and superusers get 200; a stranger 403; unknown item 404
  - newest first, only this item's events, count ignores skip and limit
  - by is full name, local part or Former member
  - limit 101 is 422, 100 is accepted, negative refused
cd backend && pytest tests/api/routes/test_item_history.py -k 'share or account'
  for HIST-03
  - shared, permission_changed, unshared by owner, superuser and self-removing recipient
  - same permission and refused requests add nothing
  - both account deletions record unshared on the items concerned
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/tes
... [1934 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 ITEM-07 ITEM-06 MANAGE-01 MANAGE-03 MAIL-02 COM-05 NOTIFY-01 --rule-titles; ursus show DM-EVENT HIST-03 COM-01
````
<details><summary>result, 17210 chars</summary>

````
# TASK-01 [behavior]: Set who is in charge and by when

When the owner or a superuser sends assignee_id or due_on with POST /items/ or PUT /items/{id}, the item is saved with them; null clears them, leaving them out keeps them, and both are null on a new item without them. Every returned item has assignee_id, due_on and assignee_name, the latter null without an assignee and otherwise the person's name as POL-PRIVACY says.
- An item can be assigned only to its owner or to somebody who has it shared with edit; being a superuser counts for nothing for who can be assigned. Anyone else, an unknown id and a deactivated account get 400 'Cannot assign the item to this user', and nothing of the request is saved.
- An edit share does not allow changing assignee_id or due_on (POL-OWNER): such a request gets 403 and nothing of it is saved. Sending the values the item already has is no change and is accepted.
- Only a new assignee is checked: keeping the current one is accepted even when that account is deactivated. Deactivating an account does not unassign it, just as its shares stay.
- The checks come in the order 404, 403, 409 (archived), 400.

Rules: the shared ones
In: TASKS
Depends on: DM-SHARE, DM-TASK

# TASK-02 [behavior]: Who loses access stops being in charge

When the assignee can no longer be assigned (their share is removed by anyone or lowered to view) or their account is deleted, the item has no assignee any more, in the same transaction, and the history gets unassigned by whoever did it.
- Account deletion (DELETE /users/me and /users/{user_id}) unassigns on archived items too.
- The owner keeps the assignment of their own item when another person's access ends; other items and other assignees are untouched.
- An assignment made while the assignee's account is being deleted either happens before the deletion, which then removes it, or is refused; it does not end in a server error.

Rules: the shared ones
In: TASKS
Depends on: DATA-02, MANAGE-02, MANAGE-05, TASK-01

# TASK-03 [behavior]: A new assignee is told by mail

When a change makes a person the assignee of an item, one mail goes to them with the item's title and the day it is due (or that it has no due date), as they are after that change. Nothing is sent when the assignee stays the same (a new due date included) or is removed, when people assign themselves, or to someone who has mails switched off.
- Subject '{PROJECT_NAME} - "{item_title}" was assigned to you', whitespace runs collapsed; the da
... [14710 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n '/overdue/,+45p' backend/tests/api/routes/test_tasks.py | head -90; grep -n "def test\|get_datetime_utc\|alembic\|downgrade" backend/tests/api/routes/test_tasks.py | head -60; cat backend/app/alembic/versions/d9f451b3d4fd*.py; ls packages/react-email packages/react-email/emails; cat packages/react-email/package.json packages/react-email/emails/item_assigned.tsx; python - <<'E'
import inspect, emails.message as m, emails.backend.smtp.backend as b
print(inspect.getsource(m.MessageSendMixin.send) if hasattr(m,'MessageSendMixin') else '')
print(inspect.getsource(b.SMTPBackend.sendmail))
E
````
<details><summary>result, 11008 chars</summary>

````
    assert tasks["data"][0] == {**as_item.json(), "overdue": False}
    assert tasks["data"][0]["access"] == "edit"
    page = world.tasks("edit", skip=1, limit=2)
    assert [t["id"] for t in page["data"]] == expected[1:3]
    assert page["count"] == 5
    assert [t["id"] for t in world.tasks("owner")["data"]] == [somebody_elses]
    # A superuser sees their own tasks, not everybody's
    boss = db.get_one(User, world.users["stranger"].id)
    boss.is_superuser = True
    db.add(boss)
    db.commit()
    assert world.tasks("stranger") == {"data": [], "count": 0}
    for params in ({"limit": 101}, {"limit": -1}, {"skip": -1}):
        response = world.client.get(
            f"{API}/tasks/", headers=world.headers["edit"], params=params
        )
        assert response.status_code == 422


def test_list_default_limit_is_100(world: World, db: Session) -> None:
    owner_id = world.users["stranger"].id
    db.add_all(
        Item(title="x", owner_id=owner_id, assignee_id=owner_id) for _ in range(101)
    )
    db.commit()
    tasks = world.tasks("stranger")
    assert (len(tasks["data"]), tasks["count"]) == (100, 101)


# At 11:00 UTC on 10 March it is 00:00 on the 11th in Auckland (UTC+13) and 01:00
# on the 10th in Honolulu; at 09:00 UTC it is still the 9th in Honolulu.
@pytest.mark.parametrize(
    ("zone", "now", "today"),
    [
        ("UTC", datetime(2030, 3, 10, 11, tzinfo=UTC), 10),
        ("Pacific/Auckland", datetime(2030, 3, 10, 11, tzinfo=UTC), 11),
        ("Pacific/Honolulu", datetime(2030, 3, 10, 9, tzinfo=UTC), 9),
    ],
)
def test_overdue_by_the_callers_day(
    world: World, zone: str, now: datetime, today: int
) -> None:
    # The owner who sets the dates is far from the person who reads them
    world.set_me("owner", time_zone="Pacific/Kiritimati")
    assert world.set_me("edit", time_zone=zone).status_code == 200
    days = [today - 1, today, today + 1, None]
    assert [t["overdue"] for t in tasks] == [True, False, False, False]


def test_time_zone(world: World) -> None:
    assert world.me("edit")["time_zone"] == "UTC"
    response = world.set_me("edit", time_zone="Pacific/Auckland")
    assert response.json()["time_zone"] == "Pacific/Auckland"
    world.set_me("edit", full_name="Kim")
    for bad in ("Mars/Base", "pacific/auckland", "localtime", "Factory", "", None):
        assert world.set_me("edit", time_zone=bad).status_code == 422
    assert world.me("edit")["time_zone"] == "Pacific/Auckland"

    url = f"{API}/users/{world.
... [8508 more characters]
````
</details>

Status: I've read the graph and code. The mail library swallows SMTP failures, so the reminder count has to check each send result. Next I'm writing the spec nodes.


**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat /opt/ursus/docs/node-types.md | head -60; ursus new --help | tail -30; ursus show ITEM-07 --json; cat packages/react-email/ui/Layout.tsx packages/react-email/ui/Callout.tsx; python -c "import inspect;from emails.backend.response import SMTPResponse as R;print(inspect.getsource(R))"
````
<details><summary>result, 10572 chars</summary>

````
# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (array, 1+, no strings) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `s
... [8072 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature OVERVIEW --parent APP --title "The morning overview" --description "Where people stand, in numbers, and the daily reminder of what is due. Backend only (backend/); all paths are below /api/v1."
ursus new feature HANDOVER --parent APP --title "Handing items over" --description "An item gets another owner. Backend only (backend/); all paths are below /api/v1."

ursus new behavior OVER-01 --parent OVERVIEW --title "The overview says in numbers where the caller stands" \
 --expectation "GET /overview/ returns {items, overdue, due_this_week, new_comments} for the caller. items: the items that belong to them or are shared with them. overdue: items assigned to them whose due_on is before today. due_this_week: items assigned to them whose due_on is today or one of the six days after. new_comments: comments that others wrote on items of the caller's (own or shared with them) today or on one of the six days before." \
 --constraint "Superusers are counted like everybody else: own, shared and assigned only. For comments, items they can open means own or shared (POL-COMMENT-PRIVACY)." \
 --constraint "Archived items count in none of the four numbers, their comments included." \
 --constraint "The last seven days are calendar days in the caller's time_zone, from the start of the sixth day before today, not the last 168 hours." \
 --constraint "A comment of a deleted account was written by somebody else and counts." \
 --link depends_on:DM-SHARE --link depends_on:DM-COMMENT --link depends_on:TASK-05 \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" \
 --assert "items counts own and shared once each, not others', also for superusers" \
 --assert "overdue counts only assigned items due before today" \
 --assert "due_this_week counts assigned items due today up to the sixth day after, not the seventh" \
 --assert "new_comments counts others' and deleted accounts' comments, not one's own, not on items without ownership or share, superusers included" \
 --assert "seven calendar days in the caller's zone" \
 --assert "archived items count nowhere"

ursus new behavior OVER-02 --parent OVERVIEW --title "A morning run reminds people of what is due" \
 --expectation "When a superuser calls POST /overview/reminders, every person who has items assigned that are overdue or due today gets one mail listing the title and due day of each, and the answer is 200 with {sent}, the number of mails handed to the mail server. Anybody else gets 403 and nothing is sent." \
 --constraint "Today is the recipient's day in their time_zone. Items are listed earliest due first." \
 --constraint "Archived items are not listed. Deactivated accounts and people with mails switched off get none." \
 --constraint "The superuser who runs it is reminded of their own items like anybody: the mail is about what is due, not about an act of theirs (POL-MAIL)." \
 --constraint "A mail that cannot be rendere
... [4691 more characters]
````
<details><summary>result, 1327 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
created nodes/behaviors/HAND-01.json
created nodes/behaviors/HAND-02.json
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-MAIL, DM-EVENT, OVERVIEW, HANDOVER, OVER-01, OVER-02, HAND-01, HAND-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
TASK-03	A new assignee is told by mail	via DEC-MAIL
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-EVENT
TASK-07	Assignments and due dates are in the history	via DM-EVENT
ARCH-02	The archive is listed on request	via DM-EVENT
COM-04	Comments appear in the history, for those who may see comments	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 31 nodes
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COM-05

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; for n in DOM-ACCESS DEC-ACCESS POL-BACKEND DEC-MAIL; do echo "== $n"; ursus show $n | sed -n '/links out/,/linked from/p'; done
````
<details><summary>result, 686 chars</summary>

````
== DOM-ACCESS
--- links out:
constrains	ARCHIVE	Putting items away
constrains	HISTORY	Item history
constrains	SHARE	Share items with other users
--- linked from:
== DEC-ACCESS
--- links out:
constrains	ARCHIVE	Putting items away
constrains	HISTORY	Item history
constrains	SHARE-ITEMS	Item endpoints for shared users
constrains	SHARE-MANAGE	Share management endpoints
--- linked from:
== POL-BACKEND
--- links out:
constrains	HISTORY	Item history
constrains	NAMES	How people are named
constrains	SHARE	Share items with other users
--- linked from:
== DEC-MAIL
--- links out:
constrains	COM-05	A comment is announced by mail
constrains	SHARE-MAIL	Share notification email
--- linked from:
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
for f in HANDOVER OVERVIEW; do ursus link POL-BACKEND constrains $f; done
ursus link DOM-ACCESS constrains HANDOVER
ursus link DEC-ACCESS constrains HANDOVER
ursus link DEC-MAIL constrains HAND-02
ursus check --strict
ursus context OVER-01 OVER-02 HAND-01 HAND-02 --rule-titles | head -90; ursus show POL-BACKEND | head -5
````
<details><summary>result, 8916 chars</summary>

````
linked
linked
linked
linked
linked
ok: 0 error(s), 0 warning(s)
# OVER-01 [behavior]: The overview says in numbers where the caller stands

GET /overview/ returns {items, overdue, due_this_week, new_comments} for the caller. items: the items that belong to them or are shared with them. overdue: items assigned to them whose due_on is before today. due_this_week: items assigned to them whose due_on is today or one of the six days after. new_comments: comments that others wrote on items of the caller's (own or shared with them) today or on one of the six days before.
- Superusers are counted like everybody else: own, shared and assigned only. For comments, items they can open means own or shared (POL-COMMENT-PRIVACY).
- Archived items count in none of the four numbers, their comments included.
- The last seven days are calendar days in the caller's time_zone, from the start of the sixth day before today, not the last 168 hours.
- A comment of a deleted account was written by somebody else and counts.

Rules: the shared ones
In: OVERVIEW
Depends on: DM-COMMENT, DM-SHARE, TASK-05

# OVER-02 [behavior]: A morning run reminds people of what is due

When a superuser calls POST /overview/reminders, every person who has items assigned that are overdue or due today gets one mail listing the title and due day of each, and the answer is 200 with {sent}, the number of mails handed to the mail server. Anybody else gets 403 and nothing is sent.
- Today is the recipient's day in their time_zone. Items are listed earliest due first.
- Archived items are not listed. Deactivated accounts and people with mails switched off get none.
- The superuser who runs it is reminded of their own items like anybody: the mail is about what is due, not about an act of theirs (POL-MAIL).
- A mail that cannot be rendered or sent, or that the server refuses, is logged, not counted, and does not keep the others from being sent; the answer is still 200. Without configured email sent is 0.
- Every call sends again; nothing remembers who was reminded.
- Subject '{PROJECT_NAME} - Your items that are due', whitespace runs collapsed; days as YYYY-MM-DD; titles escaped in the body, which links to FRONTEND_HOST. The template source is packages/react-email/emails/due_reminder.tsx.

Rules: the shared ones
In: OVERVIEW
Depends on: DEC-MAIL, NOTIFY-01, TASK-04, TASK-06

# HAND-01 [behavior]: The owner hands an item over to somebody else

When the owner or a superuser sends POST /items/{id}/transfer with em
... [6416 more characters]
````
</details>

Spec nodes are in and check clean. Now the code.


**15. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) >= 1, (p, old)
    open(p, "w").write(s.replace(old, new, count))

M = "backend/app/models.py"
sub(M, '    return user.email.partition("@")[0]\n', '''    return user.email.partition("@")[0]


# Which day it is for this person at that moment
def local_day(user: User, now: datetime) -> date:
    return now.astimezone(ZoneInfo(user.time_zone)).date()
''')
sub(M, "from zoneinfo import available_timezones", "from zoneinfo import ZoneInfo, available_timezones")
sub(M, '    due_changed = "due_changed"\n', '    due_changed = "due_changed"\n    transferred = "transferred"\n')
sub(M, '# Properties to return via API, id is always required\nclass ItemPublic', '''# Properties to receive when handing an item over
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Properties to return via API, id is always required
class ItemPublic''')
sub(M, '# Generic message\n', '''# Where somebody stands, in numbers
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersPublic(SQLModel):
    sent: int


# Generic message
''')

C = "backend/app/crud.py"
sub(C, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select, update\n",
"from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, exists, or_, select, update\n")
sub(C, "def get_assignable_user(", '''def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    A filter on items: those the user has a share on.
    """
    return exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == user_id,
    )


def get_assignable_user(''')
sub(C, "def wants_mail(*, recipient: User, actor_id: uuid.UUID) -> bool:", "def wants_mail(*, recipient: User, actor_id: uuid.UUID | None) -> bool:")
sub(C, "    their own acts, and nobody who switched these mails off hears anything.\n", "    their own acts, and nobody who switched these mails off hears anything.\n    A mail that is about nobody's act has no actor.\n")
sub(C, "def delete_user(*, session", '''def transfer_item(
    *, session: Session, db_item: Item, new_owner_id: uuid.UUID, actor_id: uuid.UUID
) -> Item:
    """
    Make somebody else the owner; the previous one keeps an edit share. The item
    should be locked, so that neither its owner nor its shares change meanwhile.
    """
    previous_owner_id = db_item.owner_id
    statement = (
        delete(ItemShare)
        .where(
            col(ItemShare.item_id) == db_item.id,
            col(ItemShare.user_id) == new_owner_id,
        )
        .returning(col(ItemShare.item_id))
    )
    actions: list[ItemEventAction] = []
    # An owner has no share on their own item
    if session.exec(statement).first()
... [15599 more characters]
````
<details><summary>result, 1298 chars</summary>

````
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── due_reminder.html
├── item_assigned.html
├── item_commented.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/due_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/due_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
p="backend/app/api/routes/overview.py"
s=open(p).read()
s=s.replace("""    due: dict[uuid.UUID, list[tuple[str, date]]] = {}
    addresses: dict[uuid.UUID, str] = {}
""","""    # An address belongs to one account
    due: dict[str, list[tuple[str, date]]] = {}
""").replace("""            due.setdefault(user.id, []).append((item.title, item.due_on))
            addresses[user.id] = user.email
    return {addresses[user_id]: items for user_id, items in due.items()}""","""            due.setdefault(user.email, []).append((item.title, item.due_on))
    return due""").replace("import logging\nimport uuid\n","import logging\n")
open(p,"w").write(s)
EOF
grep -o '.\{300\}{% for.\{700\}' backend/app/email-templates/due_reminder.html; cd backend; alembic revision -m "Allow transferred events in the item history" ; f=$(ls -t app/alembic/versions/*.py | head -1); python - "$f" <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
s=s[:s.index("def upgrade")]+'''def upgrade():
    # The column takes the new action as it is
    pass


def downgrade():
    # The earlier code does not know this action and could not read the history
    op.execute("DELETE FROM itemevent WHERE action = 'transferred'")
'''
s=s.replace("from alembic import op\nimport sqlalchemy as sa\nimport sqlmodel.sql.sqltypes\n","from alembic import op\n")
open(p,"w").write(s)
EOF
cat $f; alembic upgrade head; alembic check
````
<details><summary>result, 4007 chars</summary>

````
-left:0">These items on <!-- -->{{ project_name }}<!-- --> are overdue or due today:</p><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="background-color:#f2f8f7;border-left:3px solid #00897b;margin:24px 0 28px;padding:6px 18px"><tbody><tr><td>{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">{{ item.due_on }}</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weight:700;line-height:22px;word-break:break-all">{{ item.title }}</span></p>{% endfor %}</td></tr></tbody></table><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/09802205ef18_allow_transferred_events_in_the_item_.py ...  done
"""Allow transferred events in the item history

Revision ID: 09802205ef18
Revises: d9f451b3d4fd
Create Date: 2026-12-24 18:35:03.041238

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '09802205ef18'
down_revision = 'd9f451b3d4fd'
branch_labels = None
depends_on = None


def upgrade():
    # The column takes the new action as it is
    pass


def downgrade():
    # The earlier code does not know this action and could not read the history
    op.execute("DELETE FROM itemevent WHERE action = 'transferred'")
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [al
... [1507 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_overview.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.models import Comment, Item, ItemShare, SharePermission, User
from app.utils import send_email as real_send_email
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
SENTENCE = "You can switch these mails off in your settings."
# Long ago, so that what other tests left behind is never due in these
NOW = datetime(2001, 3, 10, 11, tzinfo=UTC)
TODAY = date(2001, 3, 10)


@pytest.fixture(autouse=True)
def clock() -> Generator[MagicMock]:
    with patch("app.api.routes.overview.get_datetime_utc", return_value=NOW) as mock:
        yield mock


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.overview.send_email", return_value=True) as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def day(offset: int) -> date:
    return TODAY + timedelta(days=offset)


def add_user(db: Session, **fields: Any) -> User:
    user = create_random_user(db)
    user.sqlmodel_update(fields)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def add_item(db: Session, owner: User, **fields: Any) -> uuid.UUID:
    item = Item(owner_id=owner.id, **{"title": "Tea", **fields})
    db.add(item)
    db.commit()
    return item.id


def share(db: Session, item_id: uuid.UUID, user: User) -> None:
    permission = SharePermission.view
    db.add(ItemShare(item_id=item_id, user_id=user.id, permission=permission))
    db.commit()


def comment(
    db: Session, item_id: uuid.UUID, author: User | None, at: datetime = NOW
) -> None:
    author_id = author.id if author else None
    db.add(Comment(item_id=item_id, author_id=author_id, text="x", created_at=at))
    db.commit()


def overview(client: TestClient, db: Session, user: User) -> Any:
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    response = client.get(f"{API}/overview/", headers=headers)
    assert response.status_code == 200
    return response.json()


def remind(client: TestClient, headers: dict[str, str]) -> Any:
    response = client.post(f"{API}/overview/reminders", headers=headers)
    assert response.status_code == 200
    return response.json()


def mails(send_email: MagicMock) -> dict[str, dict[str, str]]:
    return {c.kwargs["email_to"]: c.kwargs for c in send_email.call_args_list}


@pytest.mark.parametrize("is_superuser", [False, True])
def test_overview_items(client: TestClient, db: Session, is_superuser: boo
... [19726 more characters]
````
<details><summary>result, 2011 chars</summary>

````
All checks passed!
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_transfer.py: 18 warnings
tests/api/routes/test_overview.py: 11 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_transfer.py: 18 warnings
tests/api/routes/test_overview.py: 16 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
36 passed, 67 warnings in 35.31s
````
</details>

All 36 new tests pass. Next I'll break each stated property in the source and confirm a test fails.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess, sys
O="app/api/routes/overview.py"; I="app/api/routes/items.py"; C="app/crud.py"; U="app/utils.py"
T=["tests/api/routes/test_overview.py","tests/api/routes/test_transfer.py"]
M=[
(O,"is_current, is_mine),\n        overdue","is_mine),\n        overdue"),
(O,"col(Item.owner_id) == current_user.id, crud.is_shared_with(current_user.id)","col(Item.owner_id) == current_user.id"),
(O,"col(Item.owner_id) == current_user.id, crud.is_shared_with(current_user.id)","col(Item.owner_id) == current_user.id, crud.is_shared_with(current_user.id), current_user.is_superuser"),
(O,"is_current, is_my_task, due_on < today","is_current, due_on < today"),
(O,"is_current, is_my_task, due_on < today","is_my_task, due_on < today"),
(O,"due_on < today)","due_on <= today)"),
(O,"            is_current,\n            is_my_task,\n            due_on >= today","            is_my_task,\n            due_on >= today"),
(O,"            is_current,\n            is_my_task,\n            due_on >= today","            is_current,\n            due_on >= today"),
(O,"due_on >= today,","due_on > today,"),
(O,"today + timedelta(days=6)","today + timedelta(days=7)"),
(O,"today - timedelta(days=6)","today - timedelta(days=7)"),
(O,"time.min, ZoneInfo(current_user.time_zone)","time.min, ZoneInfo('UTC')"),
(O,"today = local_day(current_user, get_datetime_utc())","today = get_datetime_utc().date()"),
(O,"            col(Comment.author_id).is_(None),\n",""),
(O,"            col(Comment.author_id) != current_user.id,","            col(Comment.author_id).is_not(None),"),
(O,"select(Item.id).where(is_current, is_mine)","select(Item.id).where(is_mine)"),
(O,"select(Item.id).where(is_current, is_mine)","select(Item.id).where(is_current)"),
(O,"            col(Item.archived_at).is_(None),\n            col(Item.due_on).is_not","            col(Item.due_on).is_not"),
(O,"            col(User.is_active),\n",""),
(O,"if not crud.wants_mail(recipient=user, actor_id=None):","if False:"),
(O,"item.due_on <= local_day(user, now)","item.due_on < local_day(user, now)"),
(O,"item.due_on <= local_day(user, now)","item.due_on <= now.date()"),
(O,"            col(Item.due_on),\n","            col(Item.due_on).desc(),\n"),
(O,"        return False\n","        raise\n"),
(O,"    dependencies=[Depends(get_current_active_superuser)],\n","    dependencies=[],\n"),
(O,"if not settings.emails_enabled:","if False:"),
(U,"return bool(response and response.success)","return True"),
(U,'"title": html.escape(title)','"title": title'),
(I,"    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    ensure_not_archived(item)\n    new_owner","    ensure_not_archived(item)\n    new_owner"),
(I,"    ensure_not_archived(item)\n    new_owner","    new_owner"),
(I,"if not new_owner or not new_owner.is_active:","if not new_owner:"),
(I,"if new_owner.id == item.owner_id:","if False:"),
(I
... [1526 more characters]
````
<details><summary>result, 795 chars</summary>

````
done 44
 backend/app/api/main.py                   |  2 +
 backend/app/api/routes/items.py           | 99 ++++++++++++++++++++++++++++---
 backend/app/api/routes/tasks.py           |  5 +-
 backend/app/crud.py                       | 55 ++++++++++++++++-
 backend/app/models.py                     | 25 +++++++-
 backend/app/utils.py                      | 52 +++++++++++++++-
 specgraph/graph.json                      | 30 ++++++++++
 specgraph/nodes/data-models/DM-EVENT.json |  5 +-
 specgraph/nodes/decisions/DEC-ACCESS.json |  3 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |  5 +-
 specgraph/nodes/domain/DOM-ACCESS.json    |  5 +-
 specgraph/nodes/features/APP.json         |  4 +-
 specgraph/nodes/policies/POL-BACKEND.json |  4 +-
 13 files changed, 270 insertions(+), 24 deletions(-)
````
</details>

All 44 deliberate breakages were caught. The one claim without a test is that the migration downgrade removes `transferred` events, so I'm adding that test.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 498,540p tests/api/routes/test_tasks.py
````
<details><summary>result, 980 chars</summary>

````
def test_migration_is_reversible(world: World, db: Session) -> None:
    world.put(assignee_id=world.id("edit"), due_on="2030-01-01")
    world.set_me("edit", time_zone="Pacific/Auckland")
    db.commit()
    backend = Path(__file__).parents[3]
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "app" / "alembic"))
    try:
        command.downgrade(config, "b3f1c2a9d4e7")
        with engine.connect() as connection:
            left = connection.execute(
                text(
                    "SELECT count(*) FROM itemevent WHERE action IN "
                    "('assigned', 'unassigned', 'due_changed')"
                )
            ).scalar_one()
        assert left == 0
    finally:
        command.upgrade(config, "head")
    item = world.item()
    assert (item["assignee_id"], item["due_on"]) == (None, None)
    assert world.me("edit")["time_zone"] == "UTC"
    assert world.events()[0][0] == "created"
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p="tests/api/routes/test_transfer.py"
s=open(p).read()
s=s.replace("import uuid\nfrom collections.abc import Callable, Generator\n","import uuid\nfrom collections.abc import Callable, Generator\nfrom pathlib import Path\n")
s=s.replace("import pytest\n","import pytest\nfrom alembic import command\nfrom alembic.config import Config\n",1)
s+='''

def test_migration_downgrade_removes_transfers(world: World, db: Session) -> None:
    assert world.transfer("stranger").status_code == 200
    db.commit()
    backend = Path(__file__).parents[3]
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "app" / "alembic"))
    try:
        command.downgrade(config, "d9f451b3d4fd")
        with engine.connect() as connection:
            left = connection.execute(
                text("SELECT count(*) FROM itemevent WHERE action = 'transferred'")
            ).scalar_one()
        assert left == 0
    finally:
        command.upgrade(config, "head")
    # The rest of the history stays
    assert [action for action, _ in world.events()] == ["shared"]
'''
open(p,"w").write(s)
EOF
ruff format tests; ruff check tests app
ursus edit DM-EVENT --verification "cd backend && pytest tests/api/routes/test_transfer.py -k downgrade" --assert "downgrading removes the transferred events and keeps the rest"
pytest -q -p no:warnings tests/api/routes/test_transfer.py -k downgrade | tail -2
f=$(ls app/alembic/versions/09802*); cp $f /tmp/m.py; sed -i "s/    op.execute(\"DELETE.*/    pass/" $f; pytest -q -p no:warnings tests/api/routes/test_transfer.py -k downgrade | tail -2; cp /tmp/m.py $f
pytest -q -p no:warnings 2>&1 | tail -4; mypy app 2>&1 | tail -3; ty check app 2>&1 | tail -5; ruff check app; ruff format app --check; cd ..; ursus check --strict; ursus fmt --check; ursus lint; (cd packages/react-email && npx biome check emails 2>&1 | tail -8); which typos; alembic -c backend/alembic.ini heads 2>/dev/null; git status --short
````
<details><summary>result, 2159 chars</summary>

````
25 files left unchanged
All checks passed!
edited
.                                                                        [100%]
1 passed, 18 deselected in 1.92s
FAILED tests/api/routes/test_transfer.py::test_migration_downgrade_removes_transfers
1 failed, 18 deselected in 2.08s
tests/api/routes/test_item_archive.py:198: AssertionError
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_frozen_covers_the_writing_routes
1 failed, 246 passed in 148.25s (0:02:28)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
23 files already formatted
ok: 0 error(s), 0 warning(s)
[redundant_edge] OVER-01: OVER-01 depends_on DM-SHARE is implied via TASK-05
[redundant_edge] HAND-01: HAND-01 depends_on DM-SHARE is implied via TASK-02
2 finding(s)
root: APP
components: 1 (largest 73 node(s))
Checked 8 files in 5ms. No fixes applied.
FAILED: Path doesn't exist: app/alembic.  Please use the 'init' command to create a new scripts folder.
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/09802205ef18_allow_transferred_events_in_the_item_.py
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/due_reminder.html
?? backend/app/email-templates/item_transferred.html
?? backend/tests/api/routes/test_overview.py
?? backend/tests/api/routes/test_transfer.py
?? packages/react-email/emails/due_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 140,215p tests/api/routes/test_item_archive.py; ursus show POL-FROZEN | head -12
````
<details><summary>result, 3356 chars</summary>

````
        world.archive()
    before = world.state()

    response = world.client.post(f"{world.url}/{action}", headers=world.headers[role])

    assert response.status_code == 403
    assert response.json() == {"detail": "Not enough permissions"}
    assert world.state() == before


@pytest.mark.parametrize("action", ["archive", "restore"])
def test_archive_and_restore_unknown_item(world: World, action: str) -> None:
    response = world.client.post(
        f"{ITEMS}/{uuid.uuid4()}/{action}", headers=world.headers["owner"]
    )
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}


def test_update_sets_content_and_nothing_else(world: World) -> None:
    before = world.state()[0]
    response = world.client.put(
        world.url,
        headers=world.headers["edit"],
        json={
            "title": "Coffee",
            "description": "Strong",
            "archived_at": get_datetime_utc().isoformat(),
            "owner_id": str(world.users["edit"].id),
        },
    )
    assert response.status_code == 200
    assert response.json() == {
        **before,
        "title": "Coffee",
        "description": "Strong",
        "access": "edit",
    }


def writes_below_an_item() -> list[tuple[str, str]]:
    """Every writing route under an item's address, those added later included."""
    prefix = f"{ITEMS}/{{id}}"
    allowed = {
        ("delete", prefix),
        ("post", f"{prefix}/archive"),
        ("post", f"{prefix}/restore"),
    }
    return sorted(
        (method, path)
        for path, operations in app.openapi()["paths"].items()
        if path == prefix or path.startswith(f"{prefix}/")
        for method in operations
        if method != "get" and (method, path) not in allowed
    )


def test_frozen_covers_the_writing_routes() -> None:
    assert writes_below_an_item() == [
        ("delete", f"{ITEMS}/{{id}}/comments/{{comment_id}}"),
        ("delete", f"{ITEMS}/{{id}}/shares/{{user_id}}"),
        ("post", f"{ITEMS}/{{id}}/comments"),
        ("post", f"{ITEMS}/{{id}}/shares"),
        ("put", f"{ITEMS}/{{id}}"),
    ], "A new writing route: make it refuse archived items and add it below"


@pytest.mark.parametrize("who", ["owner", "superuser"])
def test_frozen_item_refuses_every_change(
    world: World,
    db: Session,
    superuser_token_headers: Headers,
    send_email: MagicMock,
    who: str,
) -> None:
    world.headers["superuser"] = superuser_token_headers
# POL-FROZEN [policy
... [856 more characters]
````
</details>

The one failure is the repo's guard for new writing routes ("make it refuse archived items and add it below"). Transfer already refuses them, so I'm adding it to that test.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 215,262p tests/api/routes/test_item_archive.py
````
<details><summary>result, 1936 chars</summary>

````
    world.headers["superuser"] = superuser_token_headers
    newcomer = create_random_user(db).email
    viewer = world.users["view"]
    world.archive()
    before = world.state()
    send_email.reset_mock()
    requests: list[tuple[str, str, dict[str, str] | None]] = [
        ("put", "", {"title": "Coffee"}),
        ("put", "", {}),
        ("post", "/shares", {"email": newcomer, "permission": "view"}),
        ("post", "/shares", {"email": viewer.email, "permission": "edit"}),
        ("post", "/shares", {"email": viewer.email, "permission": "view"}),
        # Refused before anybody or any share is looked up
        ("post", "/shares", {"email": "nobody@example.com", "permission": "view"}),
        ("delete", f"/shares/{viewer.id}", None),
        ("delete", f"/shares/{uuid.uuid4()}", None),
    ]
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
        assert response.status_code == 409, (method, path, body)
        assert response.json() == {"detail": "Item is archived"}

    assert world.state() == before
    send_email.assert_not_called()


@pytest.mark.parametrize("role", ["edit", "view"])
def test_frozen_item_keeps_recipients(world: World, db: Session, role: str) -> None:
    world.archive()
    user_id = world.users[role].id
    response = world.client.delete(
        f"{world.url}/shares/{user_id}", headers=world.headers[role]
    )
    assert response.status_code == 409
    assert db.get(ItemShare, (uuid.UUID(world.item_id), user_id)) is not None


def test_frozen_item_update_by_recipients(world: World) -> None:
    world.archive()
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p="tests/api/routes/test_item_archive.py"
s=open(p).read()
s=s.replace('''        ("post", f"{ITEMS}/{{id}}/shares"),
        ("put"''','''        ("post", f"{ITEMS}/{{id}}/shares"),
        ("post", f"{ITEMS}/{{id}}/transfer"),
        ("put"''')
s=s.replace('''        ("delete", f"/shares/{uuid.uuid4()}", None),
    ]
    # A superuser''','''        ("delete", f"/shares/{uuid.uuid4()}", None),
        ("post", "/transfer", {"email": newcomer}),
        ("post", "/transfer", {"email": "nobody@example.com"}),
    ]
    # A superuser''')
open(p,"w").write(s)
EOF
ruff format tests; ruff check tests app; pytest -q -p no:warnings 2>&1 | tail -3
# real mail library against a server that refuses one address
cat > /tmp/smtp_check.py <<'EOF'
import socket, threading
srv=socket.socket(); srv.bind(("127.0.0.1",0)); srv.listen()
def handle(c):
    f=c.makefile("rb"); w=lambda s:c.sendall(s.encode()+b"\r\n"); w("220 x")
    for line in f:
        u=line.upper()
        if u.startswith(b"DATA"):
            w("354 go")
            while f.readline()!=b".\r\n": pass
            w("250 ok")
        elif u.startswith(b"RCPT") and b"BAD@" in u: w("550 no")
        elif u.startswith(b"QUIT"): w("221 bye"); break
        else: w("250 ok")
    c.close()
def serve():
    while True: threading.Thread(target=handle,args=(srv.accept()[0],),daemon=True).start()
threading.Thread(target=serve,daemon=True).start()
from unittest.mock import patch
from app.utils import send_email
with patch.multiple("app.core.config.settings", SMTP_HOST="127.0.0.1", SMTP_PORT=srv.getsockname()[1], SMTP_TLS=False, SMTP_SSL=False, SMTP_USER=None, SMTP_PASSWORD=None, EMAILS_FROM_EMAIL="i@example.com"):
    print([send_email(email_to=a, subject="s", html_content="h") for a in ("a@example.com","bad@example.com","c@example.com")])
EOF
PYTHONPATH=. python /tmp/smtp_check.py 2>&1 | grep -v Warn | grep -v warn
````
<details><summary>result, 548 chars</summary>

````
25 files left unchanged
All checks passed!
........................................................................ [ 87%]
...............................                                          [100%]
247 passed in 166.54s (0:02:46)
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=250 status_text=b'ok'>
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=550 status_text=b'no'>
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=250 status_text=b'ok'>
[True, False, True]
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus link DEC-MAIL constrains OVER-02
ursus unlink OVER-02 depends_on DEC-MAIL; ursus unlink HAND-02 depends_on DEC-MAIL
ursus unlink OVER-01 depends_on DM-SHARE; ursus unlink HAND-01 depends_on DM-SHARE
ursus check --strict; ursus fmt --check; ursus lint; ursus affected --since HEAD
ursus context OVER-01 OVER-02 HAND-01 HAND-02 --checks | grep -E '^(cd|\{)' 
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Mail failures are invisible (repository), major.** The reminders must count sent mails and survive a bad address. `send_email` returned nothing, and the `emails` library reports a refused recipient in its response instead of raising, so a try/except alone would have counted refused mails as sent. Changed `send_email` to return whether the server took the mail; checked against a throwaway local SMTP server that refuses one address.
- **Guess: "items I can open" for superusers, minor.** A superuser can open every item, but POL-COMMENT-PRIVACY forbids counting others' comments. Counted own and shared only.
- **Guess: "last seven days", minor.** Read as seven calendar days in the caller's time zone (POL-DAYS), not the last 168 hours.
- **Guess: "from whom" when a superuser hands over, minor.** The mail names both the previous owner and who did it.
- **Guess: POL-MAIL and reminders, minor.** "Nobody gets a mail about something they did themselves": the superuser running the reminders still gets their own.
- **Graph context for new features, minor.** POL-BACKEND, DOM-ACCESS and DEC-ACCESS are linked to individual features, not the root, so new features are not bound by them until linked. Linked them by hand.
- **Existing route guard, minor.** `test_frozen_covers_the_writing_routes` failed on the new transfer route, as intended. Added the route to it and to the frozen-item test.
EOF
git add -A; git commit -q -F - <<'EOF'
Add the morning overview, due reminders and handing items over

GET /overview/ counts the caller's items, overdue and upcoming tasks and
new comments. POST /overview/reminders mails what is overdue or due today.
POST /items/{id}/transfer changes an item's owner and tells them by mail.

send_email now returns whether the server took the mail. Deleting an item
locks it, so that a handover cannot slip between the check and the delete.

Open decisions:
- Overview and comments: superusers count own and shared items only, not every item they can open (OVER-01).
- "Last seven days" is seven calendar days in the caller's time zone, not 168 hours (OVER-01).
- Archived items count in no number and are in no reminder (OVER-01, OVER-02).
- The superuser running the reminders gets their own too, not excluded as the actor (OVER-02).
- Reminders are sent within the request so they can be counted, not in the background (OVER-02, DEC-MAIL).
- Repeated reminder calls send again, with no record of who was reminded (OVER-02).
- Deactivated accounts get no reminder and cannot rec
... [516 more characters]
````
<details><summary>result, 5399 chars</summary>

````
linked
unlinked
unlinked
unlinked
unlinked
ok: 0 error(s), 0 warning(s)
0 finding(s)
root: APP
components: 1 (largest 73 node(s))
Changed: DOM-ACCESS, DEC-MAIL, DM-EVENT, OVERVIEW, HANDOVER, OVER-01, OVER-02, HAND-01, HAND-02
Changed, but not in what they say: POL-BACKEND, DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
TASK-03	A new assignee is told by mail	via DEC-MAIL
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-EVENT
TASK-07	Assignments and due dates are in the history	via DM-EVENT
ARCH-02	The archive is listed on request	via DM-EVENT
COM-04	Comments appear in the history, for those who may see comments	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 31 nodes
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COM-05

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd backend && pytest tests/api/routes/test_overview.py -k overview
cd backend && pytest tests/api/routes/test_overview.py -k reminder
cd backend && pytest tests/api/routes/test_transfer.py -k 'not mail'
cd backend && pytest tests/api/routes/test_transfer.py -k mail
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
cd backend && pytest tests/api/routes/test_item_history.py -k paging
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py
cd backend && pytest tests/api/routes/test_item_history.py
cd backend && pytest tests/api/routes/test_item_archive.py -k frozen
cd backend && pytest tests/api/routes/test_item_archive.py -k list
cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner or content'
cd backend && pytest tests/api/routes/test_tasks.py -k editors
cd backend && pytest tests/api/routes/test_item_comments.py -k 'superuser or those_with_access'
cd backend && pytest tests/api/routes/test_mail_settings.py tests/api/routes/test_item_comments.py -k mail
cd backend && pytest tests/api/routes/test_tasks.py -k overdue
{"command":"pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share","cwd":"ba
... [2899 more characters]
````
</details>

I've built the overview, the morning reminders and item handover, and committed it all as one commit (code, spec graph and tests).

**What you have**
- `GET /api/v1/overview/` returns `items`, `overdue`, `due_this_week` and `new_comments`.
- `POST /api/v1/overview/reminders` (superusers only) sends one mail per person with overdue or due-today items and returns `{"sent": n}`. A refused or failing address isn't counted and doesn't stop the others.
- `POST /api/v1/items/{id}/transfer` changes the owner, leaves the previous owner with `edit`, mails the new owner and records it in the item's history.

**Changes beyond the request**
- **Mail sending:** `send_email` now reports whether the mail server accepted the mail. Before, a refused address went unnoticed, so `sent` would have been wrong.
- **Deleting an item:** the delete now locks the item. Without this, a previous owner's delete arriving during a handover could remove the new owner's item.
- **Migration:** a new one changes nothing on upgrade. On downgrade it removes the handover history entries, which older code can't read.

**Decisions for you**
- **Superusers:** the overview counts only items they own or have shared with them, including for comments. The existing comment privacy rule requires that for comments.
- **Days:** "last seven days" means today and the six days before, in the user's time zone. Archived items are left out of all numbers and reminders.
- **Reminders:**
  - The superuser who runs them also gets their own.
  - Mails are sent during the request so they can be counted, which will get slow with many recipients.
  - Calling it twice sends twice.
- **Handover:**
  - Deactivated accounts can't receive items (404), and archived items can't be handed over (409).
  - Superusers can hand an item to themselves.
  - The mail names both the previous owner and whoever did the handover.

**Checks**
- `pytest`: all 247 tests passed. I added the transfer route to the existing test that guards archived items.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `ursus check --strict`, `fmt --check`, `lint` and `sync`: clean. `alembic check` found no model changes without a migration.
- I deliberately broke 44 behaviours in the source, and the new tests caught every one. The migration downgrade test was checked the same way.
- I did not run the frontend client generation, since this is backend only. The two new email templates were exported from their React Email sources.

The work log is in `/work/handoff/worklog.md`.
