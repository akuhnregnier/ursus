# 3 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls . specgraph backend backend/app .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md backend/AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16584 chars</summary>

````
94d6798 Add assignees and due dates to items, a task list and a time zone setting
2e0b89d Add comments on items and a switch for email notifications
2f9ad0c Add archiving of items
d033e61 Add item history and stop showing other people's email addresses
877fd00 Initial commit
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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, l
... [14084 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/workflow.md | head -80
````
<details><summary>result, 20924 chars</summary>

````
# Nodes

APP [feature]: Item management
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: List the archive
    DM-ARCHIVED-AT [data_model]: Item.archived_at
  COMMENTS [feature]: Comments
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Delete a comment
    CMT-04 [behavior]: A comment mails the others
    DM-COMMENT [data_model]: Comment table
  HIST [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: What is recorded
    HIST-03 [behavior]: Deleting an account records the ended shares
    HIST-04 [behavior]: Migration and lifetime of the history
  NAMES [feature]: How people are named
    NAME-01 [behavior]: Account records of other people carry no address
    NAME-02 [behavior]: The password mail preview names the person
  POL-DAYS [policy]: A day is the day where the person is
  SET-01 [behavior]: Setting: email notifications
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
  TAS
... [18424 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find app tests -name '*.py' | grep -v alembic/versions | xargs wc -l; cat app/models.py app/api/deps.py app/api/main.py app/api/routes/items.py
````
<details><summary>result, 22921 chars</summary>

````
   446 app/crud.py
    57 app/api/deps.py
   127 app/api/routes/login.py
   232 app/api/routes/users.py
   208 app/api/routes/item_shares.py
    34 app/api/routes/utils.py
     0 app/api/routes/__init__.py
    56 app/api/routes/tasks.py
   281 app/api/routes/items.py
    40 app/api/routes/private.py
   163 app/api/routes/comments.py
    26 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    86 app/alembic/env.py
    36 app/main.py
   187 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   326 app/models.py
   524 tests/api/routes/test_tasks.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   500 tests/api/routes/test_item_archive.py
   258 tests/api/routes/test_mail_settings.py
   516 tests/api/routes/test_item_shares.py
   523 tests/api/routes/test_users.py
   318 tests/api/routes/test_item_history.py
   158 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   387 tests/api/routes/test_items_sharing.py
   298 tests/api/routes/test_comments.py
   164 tests/api/routes/test_items.py
    61 tests/api/test_new_api_rules.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    71 tests/utils/comments.py
    14 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  6744 total
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from functools import cache
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


@cache
def time_zone_names() -> frozenset[str]:
    # The last two are not places: the server's own zone and "not set"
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
    p
... [20421 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/utils.py app/api/routes/tasks.py app/api/routes/item_shares.py app/api/routes/comments.py
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (34.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a13bb4b3-6679-4936-9b5c-baf659ddce20/tool-results/bm0b73m3u.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, func, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Comment,
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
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


def display_name(user: User | None) -> str:
    """
    How a person is named to others: never by their email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    """
    The account as `viewer` may see it: the address only on their own.
    """
    is_own = viewer is not None and viewer.id == user.id
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if is_own else None,
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ursus context TASK-02 TASK-03 TASK-04 CMT-01 CMT-04 HIST-02 HIST-01 ITEM-07 ARCH-01 MANAGE-03 MAIL-01 
````
<details><summary>result, 25912 chars</summary>

````
# TASK-02 [behavior]: Losing access ends the assignment

When the assignee can no longer be assigned, because their share is removed (by anyone, themselves included) or changed to view, or because their account is deleted, the item is assigned to nobody, by whatever route that happens. due_on stays. Being a superuser does not keep the assignment.
Constraints:
- The history entry of what was done (unshared, permission_changed) stands for it; there is no second entry.
- An account deletion also ends assignments on archived items.

Rules: the shared ones
In: TASKS
Depends on: DM-ASSIGN, TASK-01

# TASK-03 [behavior]: Being assigned mails the assignee

When somebody else gives an item a new assignee, that person is told by mail with the item's title and the day it is due, or that there is no due date.
Constraints:
- Only a change of assignee mails: not a change of the due date or title, and not sending the same assignee again.
- The day is the calendar date as set (YYYY-MM-DD). The mail is sent only when email is configured; a problem with it does not fail the request.

Rules: the shared ones, DEC-MAIL
In: TASKS
Depends on: POL-MAIL, TASK-01

# TASK-04 [behavior]: List my tasks

GET /tasks/ gives the items assigned to the caller, whoever they are, as {data, count}: each entry is the item as elsewhere (access included) plus overdue, true when due_on is before today for the caller. Earliest due first, those without a date last.
Constraints:
- skip (default 0) and limit (default 100); a negative value and a limit above 100 are 422; count ignores both.
- Among equal due dates the newest created comes first.
- Archived items are not listed and not counted.

Rules: the shared ones, DEC-ACCESS
In: TASKS
Depends on: SET-02, TASK-01

# CMT-01 [behavior]: List an item's comments

GET /items/{id}/comments gives everybody the item belongs to or is shared with {data, count}, oldest first; each entry has `id`, `text`, `author_name`, `created_at` and `mine` (whether the caller wrote it). `count` counts all comments on the item regardless of skip and limit.
Constraints:
- skip (default 0) and limit (default 100); a negative value or a limit above 100 is refused with 422.
- An unknown item is 404 `Item not found`, then no access is 403 `Not enough permissions`. Comments of an archived item can be read.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: COMMENTS
Depends on: DM-COMMENT

# CMT-04 [behavior]: A comment mails the others

When somebody comments, a mail goes to the 
... [23412 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/test_new_api_rules.py tests/conftest.py tests/utils/*.py; sed -n 1,120p tests/api/routes/test_tasks.py; ls app/email-templates/* app/alembic/versions; cat pyproject.toml; ursus show DM-EVENT HIST-04; cat ../.pre-commit-config.yaml; ls ../hooks
````
<details><summary>result, 18383 chars</summary>

````
"""
Rules for every part of the API added after the addresses listed here.
Do not add new addresses to these lists: new ones have to keep the rules.
"""

from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

OLD_LISTS = {
    f"{API}/items/",
    f"{API}/users/",
    f"{API}/items/{{id}}/shares",
}

OLD_POSTS = {
    f"{API}/items/",
    f"{API}/items/{{id}}/shares",
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/utils/test-email/",
    f"{API}/private/users/",
}

# New POSTs that create nothing and therefore answer 200
POSTS_CREATING_NOTHING = {
    # Change the state of an item that exists
    f"{API}/items/{{id}}/archive",
    f"{API}/items/{{id}}/restore",
}


def operations(method: str) -> dict[str, Any]:
    paths = app.openapi()["paths"]
    return {path: ops[method] for path, ops in paths.items() if method in ops}


def test_new_lists_give_at_most_100() -> None:
    checked = []
    for path, operation in operations("get").items():
        for parameter in operation.get("parameters", []):
            if parameter["name"] == "limit" and path not in OLD_LISTS:
                assert parameter["schema"].get("maximum") == 100, path
                checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked
    assert f"{API}/items/{{id}}/comments" in checked


def test_new_posts_answer_201() -> None:
    # A POST that creates nothing needs its own, explained, exception here
    for path, operation in operations("post").items():
        if path not in OLD_POSTS | POSTS_CREATING_NOTHING:
            assert "201" in operation["responses"], path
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
        statement = delete(Use
... [15883 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 75,460p app/crud.py
````
<details><summary>result, 12388 chars</summary>

````
        },
    )


def today_for(user: User) -> date:
    """
    The day it is where the user is.

    Whatever speaks of a day to somebody takes it from here.
    """
    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


def wants_mail(*, recipient: User, actor: User) -> bool:
    """
    Whether `recipient` may be mailed about something `actor` did.

    Every mail other than those about the account itself depends on this.
    """
    return recipient.id != actor.id and recipient.email_notifications


def has_mail_switched_off(*, session: Session, email: str) -> bool:
    """
    For a mail to a bare address: does it belong to somebody who wants none?
    """
    statement = select(User.id).where(
        func.lower(User.email) == email.lower(),
        col(User.email_notifications).is_(False),
    )
    return session.exec(statement).first() is not None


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


def record_item_event(
    *, session: Session, item_id: uuid.UUID, actor: User, action: ItemAction
) -> None:
    """
    Add a history entry. The caller commits it together with the change.

    Every change to an item or to who can reach it must be recorded here.
    """
    session.add(ItemEvent(item_id=item_id, actor_id=actor.id, action=action))


def lock_user(*, session: Session, user_i
... [9888 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/tasks.py app/api/routes/item_shares.py app/api/routes/comments.py; cat app/email-templates/item_assigned.html; ls ../packages/react-email/emails; cat ../packages/react-email/emails/item_assigned.tsx ../packages/react-email/package.json
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a13bb4b3-6679-4936-9b5c-baf659ddce20/tool-results/byb3t0u01.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/a13bb4b3-6679-4936-9b5c-baf659ddce20/tool-results/byb3t0u01.txt"
}
````
<details><summary>result, 31697 chars</summary>

````
1	import html
2	import logging
3	from dataclasses import dataclass
4	from datetime import UTC, date, datetime, timedelta
5	from pathlib import Path
6	from typing import Any
7	
8	import emails
9	import jwt
10	from jinja2 import Template
11	from jwt.exceptions import InvalidTokenError
12	
13	from app.core import security
14	from app.core.config import settings
15	
16	logging.basicConfig(level=logging.INFO)
17	logger = logging.getLogger(__name__)
18	
19	
20	@dataclass
21	class EmailData:
22	    html_content: str
23	    subject: str
24	
25	
26	def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
27	    template_str = (
28	        Path(__file__).parent / "email-templates" / template_name
29	    ).read_text()
30	    template: Template = Template(template_str)
31	    html_content = template.render(context)
32	    return html_content
33	
34	
35	def send_email(
36	    *,
37	    email_to: str,
38	    subject: str = "",
39	    html_content: str = "",
40	) -> None:
41	    assert settings.emails_enabled, "no provided configuration for email variables"
42	    assert settings.EMAILS_FROM_EMAIL  # For type checker
43	    message = emails.message.Message(
44	        subject=subject,
45	        html=html_content,
46	        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
47	    )
48	    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
49	    if settings.SMTP_TLS:
50	        smtp_options["tls"] = True
51	    elif settings.SMTP_SSL:
52	        smtp_options["ssl"] = True
53	    if settings.SMTP_USER:
54	        smtp_options["user"] = settings.SMTP_USER
55	    if settings.SMTP_PASSWORD:
56	        smtp_options["password"] = settings.SMTP_PASSWORD
57	    response = message.send(to=email_to, smtp=smtp_options)
58	    logger.info(f"send email result: {response}")
59	
60	
61	def generate_test_email(email_to: str) -> EmailData:
62	    project_name = settings.PROJECT_NAME
63	    subject = f"{project_name} - Test email"
64	    html_content = render_email_template(
65	        template_name="test_email.html",
66	        context={"project_name": settings.PROJECT_NAME, "email": email_to},
67	    )
68	    return EmailData(html_content=html_content, subject=subject)
69	
70	
71	def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
72	    project_name = settings.PROJECT_NAME
73	    # `email` is what the mail calls the person, and is not autoescaped
74	    subject = f"{project_name} - Passwo
... [29197 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/item_assigned.tsx packages/react-email/package.json; cat backend/app/email-templates/item_assigned.html; command -v bun; ursus show CMT-03 HIST-03 MANAGE-07 ITEM-04 MAIL-02 ARCH-02
````
<details><summary>result, 11445 chars</summary>

````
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
      title={`${project_name} - Item assigned`}
      preview={`An item is assigned to you on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>An item is assigned to you</Heading>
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
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/htm
... [8945 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import inspect, emails.backend.smtp.backend as b, emails.backend.response as r
print(inspect.getsource(b.SMTPBackend.__init__)); print(inspect.getsource(b.SMTPBackend.sendmail)); print(inspect.getsource(b.SMTPBackend._send) if hasattr(b.SMTPBackend,'_send') else ''); print(inspect.getsource(r.SMTPResponse))
E
cat package.json; ls packages/react-email packages/react-email/ui node_modules/.bin | head -40; cat packages/react-email/ui/Callout.tsx
ursus show ITEM-07 CMT-04 DEC-ACCESS DOM-ACCESS DEC-MAIL POL-NAMES APP; ursus new --help
````
<details><summary>result, 13739 chars</summary>

````
    def __init__(self, ssl: bool = False, fail_silently: bool = True,
                 mail_options: list[str] | None = None, **kwargs: Any) -> None:

        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls

        self.ssl = ssl
        self.tls = kwargs.get('tls')
        if self.ssl and self.tls:
            raise ValueError(
                "ssl/tls are mutually exclusive, so only set "
                "one of those settings to True.")

        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
        kwargs.setdefault('local_hostname', DNS_NAME.get_fqdn())
        kwargs['port'] = int(kwargs.get('port', 0))  # Issue #85

        self.smtp_cls_kwargs = kwargs

        self.host: str | None = kwargs.get('host')
        self.port: int = kwargs['port']  # always set as int two lines above
        self.fail_silently = fail_silently
        self.mail_options = mail_options or []

        self._client: SMTPClientWithResponse | None = None

    def sendmail(self, from_addr: str, to_addrs: str | list[str],
                 msg: Any, mail_options: list[str] | None = None,
                 rcpt_options: list[str] | None = None) -> SMTPResponse | None:

        if not to_addrs:
            return None

        if not isinstance(to_addrs, (list, tuple)):
            to_addrs = [to_addrs, ]

        send = self.retry_on_disconnect(self._send)

        response = send(from_addr=from_addr,
                        to_addrs=to_addrs,
                        msg=msg.as_bytes(),
                        mail_options=mail_options or self.mail_options,
                        rcpt_options=rcpt_options)

        if response and not self.fail_silently:
            response.raise_if_needed()

        return response

    def _send(self, **kwargs: Any) -> SMTPResponse | None:

        response = None
        try:
            client = self.get_client()
        except smtplib.SMTPException as exc:
            response = self.make_response(exception=exc)
            if not self.fail_silently:
                raise
        except IOError as exc:
            response = self.make_response(exception=SMTPConnectNetworkError.from_ioerror(exc))
            if not self.fail_silently:
                raise

        if response:
            return response
        else:
            return client.sendmail(**kwargs)

class SMTPResponse(Response):

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:

        super(SMTPRespon
... [11239 more characters]
````
</details>

`send_email` doesn't raise when a mail is refused or the server is unreachable. Counting `sent` therefore needs it to report success. Now the spec.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T=backend/tests/api/routes
ursus new feature OVERVIEW --parent APP --title "Morning overview and reminders" --text "Where people stand, in numbers, and a mail every morning about what is due."
ursus new behavior OVER-01 --parent OVERVIEW --title "The overview counts where the caller stands" \
  --text "GET /overview/ gives the caller {items, overdue, due_this_week, new_comments}: items, how many items belong to them or are shared with them; overdue, how many items assigned to them are due before today; due_this_week, how many assigned to them are due today or in the six days after; new_comments, how many comments others wrote in the last seven days on items that belong to the caller or are shared with them." \
  --constraint "Decision: the last seven days are calendar days where the caller is: today and the six days before." \
  --constraint "A comment whose author's account is deleted was written by somebody else and counts; the caller's own never count." \
  --constraint "Archived items and their comments count in none of the numbers." \
  --constraint "For a superuser, too, only own and shared items count, in items as in new_comments." \
  --link depends_on:ITEM-07 --link depends_on:TASK-01 --link depends_on:DM-COMMENT --link depends_on:SET-02 \
  --verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" \
  --assert "items counts own and shared items once each, not others, also for a superuser" \
  --assert "overdue and due_this_week count only items assigned to the caller; today and today+6 are in this week, yesterday is overdue, today+7 is neither" \
  --assert "today is the caller's day in their time zone" \
  --assert "new_comments counts others' and deleted accounts' comments from today and the six days before, not the seventh, not the caller's own, not on items not theirs or shared, also for a superuser" \
  --assert "archived items count in no number"
ursus new behavior OVER-02 --parent OVERVIEW --title "The morning reminder mails" \
  --text "When a superuser calls POST /overview/reminders, everyone who has items assigned to them that are overdue or due today gets one mail that lists the title and due date of each of them. The answer is 200 {sent}, the number of mails that went out. Anybody else gets 403." \
  --constraint "Today is the recipient's day. Items are listed earliest due first. Archived items are left out." \
  --constraint "Deactivated accounts and people who have mails switched off get none. The superuser who calls gets their own reminder: it is not news of something they did." \
  --constraint "A mail that cannot be rendered or is not accepted by the mail server does not fail the request or keep the others from being sent, and is not counted. When email is not configured, sent is 0." \
  --constraint "Decision: the mails are sent before the answer, so that it can count them. Nothing is remembered: every call mails again. It creates nothing and is the
... [4900 more characters]
````
<details><summary>result, 4001 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
created nodes/features/HANDOVER.json
created nodes/behaviors/XFER-01.json
created nodes/behaviors/XFER-02.json
linked
linked
linked
linked
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, POL-NAMES, DM-EVENT, HIST-02, OVERVIEW, OVER-01, OVER-02, HANDOVER, XFER-01, XFER-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT, HIST-02
HIST-03	Deleting an account records the ended shares	via DM-EVENT
HIST-04	Migration and lifetime of the history	via DM-EVENT
ARCH-01	Archive and restore an item	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 38 nodes
DEC-ACCESS	One function decides item access	binds 29 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04, TASK-03
POL-NAMES	Nobody sees another person's email address	binds 50 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains ARCHIVE, constrains COMMENTS, constrains HANDOVER, constrains HIST, constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains COMMENTS, constrains HIST-01, constrains OVER-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE, constrains TASK-01, constrains TASK-04, constrains XFER-01)
DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL, constrains TASK-03, constrains XFER-02)
POL-NAMES [policy]: Nobody sees another person's email address (constrains APP)
DM-EVENT [data_model]: ItemEvent table (in HIST)
HIST-02 [behavior]: What is recorded (in HIST, depends_on DM-EVENT)
OVERVIEW [feature]: Morning overview and reminders (in APP)
OVER-01 [behavior]: The overview counts where the caller stands (in OVERVIEW, depends_on DM-COMMENT, depends_on ITEM-07, depends_on SET-02, depends_on TASK-01)
OVER-02 [behavior]: The morning reminder mails (in OVERVIEW, depends_on P
... [1501 more characters]
````
</details>

Spec is written and checks clean. Now the code.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'E'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '    comment_deleted = "comment_deleted"\n', '    comment_deleted = "comment_deleted"\n    transferred = "transferred"\n')
sub(m, '# Properties to return via API, email is the recipient\'s current one', '''# Properties to receive when giving an item to somebody else
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Where the caller stands, in numbers
class Overview(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


# Properties to return via API, email is the recipient's current one''')

c = "app/crud.py"
sub(c, "from datetime import date\n", "from datetime import date, datetime, time, timedelta\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, func, select, update\n",
"from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, exists, func, or_, select, update\n")
sub(c, "    ItemUpdate,\n    SharePermission,", "    ItemUpdate,\n    Overview,\n    SharePermission,")
sub(c, '''def wants_mail(*, recipient: User, actor: User) -> bool:
    """
    Whether `recipient` may be mailed about something `actor` did.
''', '''def wants_mail(*, recipient: User, actor: User | None) -> bool:
    """
    Whether `recipient` may be mailed about something `actor` did. `actor` is
    None for a mail that nobody's doing causes, such as a reminder.
''')
sub(c, "    return recipient.id != actor.id and recipient.email_notifications\n",
"""    is_own_doing = actor is not None and recipient.id == actor.id
    return not is_own_doing and recipient.email_notifications
""")
sub(c, "def _item_access(\n", '''def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Filter for items: the user has a share on it.
    """
    return exists().where(
        col(ItemShare.item_id) == col(Item.id), col(ItemShare.user_id) == user_id
    )


def _item_access(
''')
p = pathlib.Path(c); p.write_text(p.read_text() + '''

def transfer_item(
    *, session: Session, db_item: Item, new_owner_id: uuid.UUID, actor: User
) -> ItemAccess | None:
    """
    Make somebody else the owner; the previous one keeps an edit share. Return
    what `actor` may do afterwards.

    `db_item` and both accounts should be locked. The assignee stays: the owner
    and edit shares of before can still be assigned.
    """
    # The owner never has a share
    session.exec(
        delete(ItemShare).where(
            col(ItemShare.item_id) == db_item.id,
            col(ItemShare.user_id) == new_owner_id,
        )
    )
    session.add(
        ItemShare(
            i
... [14437 more characters]
````
<details><summary>result, 1756 chars</summary>

````
emails export: rendering item_transferred.cjs
emails export: rendering new_account.cjs
emails export: rendering new_comment.cjs
emails export: rendering reminder.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_assigned.html
emails export: ├── item_shared.html
emails export: ├── item_transferred.html
emails export: ├── new_account.html
emails export: ├── new_comment.html
emails export: ├── reminder.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/test_new_api_rules.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-NAMES.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/reminder.html
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/reminder.tsx
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/behaviors/XFER-01.json
?? specgraph/nodes/behaviors/XFER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; grep -o '{%[^%]*%}\|{{[^}]*}}' backend/app/email-templates/reminder.html; sed -n 370,524p backend/tests/api/routes/test_tasks.py; grep -rn "send_email" backend/tests/api/routes/test_mail_settings.py | head; grep -rn "send_email(" backend/app
````
<details><summary>result, 6923 chars</summary>

````
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ project_name }}
{% for item in items %}
{{ item.due_on }}
{{ item.title }}
{% endfor %}
{{ link }}
{{ link }}
{{ link }}
{{ project_name }}
    entry = body["data"][0]
    item = client.get(f"{ITEMS}/{entry['id']}", headers=person[1]).json()
    assert entry == item | {"overdue": False}
    for params in ({"limit": 101}, {"limit": -1}, {"skip": -1}):
        response = client.get(TASKS, headers=person[1], params=params)
        assert response.status_code == 422
    assert client.get(TASKS, headers=person[1], params={"limit": 100}).is_success
    assert client.get(TASKS).status_code == 401


def test_overdue_by_the_day_of_the_caller(client: TestClient, db: Session) -> None:
    owner = make_person(client, db)
    honolulu = make_person(client, db)
    auckland = make_person(client, db)
    for person, zone in (
        (honolulu, "Pacific/Honolulu"),
        (auckland, "Pacific/Auckland"),
    ):
        assert client.patch(ME, headers=person[1], json={"time_zone": zone}).is_success
        for due_on in ("2030-03-09", "2030-03-10", "2030-03-11", None):
            item_id = make_item(client, owner)
            share(client, owner, item_id, person, "edit")
            assign(client, owner, item_id, person, due_on=due_on)

    def overdue(person: Person, *instant: int) -> list[bool]:
        now = datetime(*instant, tzinfo=UTC)  # type: ignore[arg-type, misc]
        with patch("app.crud.get_datetime_utc", return_value=now):
            return [entry["overdue"] for entry in tasks(client, person)["data"]]

    # 11:00 UTC: the 10th in Honolulu (01:00), the 11th in Auckland (00:00)
    assert overdue(honolulu, 2030, 3, 10, 11) == [True, False, False, False]
    assert overdue(auckland, 2030, 3, 10, 11) == [True, True, False, False]
    # An hour before midnight in Honolulu it is still the 9th there
    assert overdue(honolulu, 2030, 3, 10, 9) == [False, False, False, False]


def test_time_zone_setting(client: TestClient, db: Session) -> None:
    person = make_person(client, db)
    assert client.get(ME, headers=person[1]).json()["time_zone"] == "UTC"
    response = client.patch(
        ME, headers=person[1], json={"time_zone": "Pacific/Auckland"}
    )
    assert response.json()["time_zone"] == "Pacific/Auckland"
    response = client.patch(ME, headers=person[1], json={"full_name": "Other"})
    assert response.json()["time_zone"] == "Pacific/Auckland"
    for value in ("Mars/Base", "pacific/auckl
... [4423 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_overview.py <<'E'
from collections.abc import Generator
from datetime import UTC, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.models import Comment, User
from app.utils import send_email as real_send_email
from tests.utils.comments import (
    API,
    ITEMS,
    Person,
    comment,
    make_item,
    make_person,
    share,
)

OVERVIEW = f"{API}/overview/"
REMINDERS = f"{API}/overview/reminders"
ME = f"{API}/users/me"
SENTENCE = "You can switch these mails off in your settings."
# 11:00 UTC: the 10th in Honolulu (01:00), the 11th in Auckland (00:00)
NOW = datetime(2030, 3, 10, 11, tzinfo=UTC)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch.object(settings, "SMTP_HOST", "localhost"),
        patch.object(settings, "EMAILS_FROM_EMAIL", "info@example.com"),
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.items.send_email"),
        patch("app.api.routes.comments.send_email"),
        patch("app.api.routes.overview.send_email", return_value=True) as mock,
    ):
        yield mock


def assigned_item(
    client: TestClient, person: Person, due_on: str | None, title: str = "Title"
) -> str:
    """An own item of the person, assigned to them."""
    response = client.post(
        f"{ITEMS}/",
        headers=person[1],
        json={"title": title, "due_on": due_on, "assignee_id": str(person[0].id)},
    )
    assert response.status_code == 200, response.text
    return str(response.json()["id"])


def archive(client: TestClient, owner: Person, item_id: str) -> None:
    url = f"{ITEMS}/{item_id}/archive"
    assert client.post(url, headers=owner[1]).status_code == 200


def set_zone(client: TestClient, person: Person, zone: str) -> None:
    response = client.patch(ME, headers=person[1], json={"time_zone": zone})
    assert response.status_code == 200


def overview(client: TestClient, person: Person, now: datetime = NOW) -> Any:
    with patch("app.crud.get_datetime_utc", return_value=now):
        response = client.get(OVERVIEW, headers=person[1])
    assert response.status_code == 200, response.text
    return response.json()


@pytest.mark.parametrize("superuser", [False, True])
def test_overview_items(client: TestClient, db: Session, superuser: bool) -> None:
    me = make_person(client, db, superuser=superuser)
    other = make_person(client, db)
    assert overview(client, me) == {
        "items": 0,
        "overdue": 0,
        "due_this_week": 0,
        "new_comments": 0,
    }
    own = make_item(client, me)
    share(client, me, own, other)
    for permission in ("view", "edit"):
        share(client, other, make_item(client, other), me, permission)
    make_item(client, other)
    assert overview(cli
... [19610 more characters]
````
<details><summary>result, 612 chars</summary>

````
All checks passed!
2 files reformatted, 48 files left unchanged
Success: no issues found in 23 source files
All checks passed!
Command did not complete within its 120s timeout and was moved to the background (ID: b3wytp33v). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/a13bb4b3-6679-4936-9b5c-baf659ddce20/tasks/b3wytp33v.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/a13bb4b3-6679-4936-9b5c-baf659ddce20/tasks/b3wytp33v.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,left(query,150), now()-query_start from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 3033 chars</summary>

````
All checks passed!
2 files reformatted, 48 files left unchanged
Success: no issues found in 23 source files
All checks passed!
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_comments.py: 14 warnings
tests/api/routes/test_item_archive.py: 18 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 9 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_overview.py: 13 warnings
tests/api/routes/test_tasks.py: 22 warnings
tests/api/routes/test_transfer.py: 15 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_comments.py: 18 warnings
tests/api/routes/test_item_archive.py: 19 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 10 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_overview.py: 13 warnings
tests/api/routes/test_tasks.py: 28 warnings
tests/api/routes/test_transfer.py: 15 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_frozen_for_owner_and_superuser
FAILED tests/api/routes/test_item_archive.py::test_edit_users_only_work_on_the_content
FAILED tests/api/routes/test_transfer.py::test_transfer_while_an_account_is_deleted[owner]
3 failed, 216 passed, 369 warnings in 122.85s (0:02:02)

[exited with code 0]
  pid  | state  | wait_event_type | wait_event |          
... [533 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; timeout 110 pytest -q -p no:warnings tests/api/routes/test_item_archive.py tests/api/routes/test_transfer.py 2>&1 | grep -v "^ " | tail -60; timeout 110 pytest -q -p no:warnings tests/api/routes/test_item_archive.py -k "frozen_for_owner or only_work_on" 2>&1 | grep -E "^E|assert|test_item_archive.py:" | head -40
````
<details><summary>result, 6438 chars</summary>

````
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7/shares "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7/shares "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7 "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7/archive "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7/restore "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ce97bcac-e23e-438d-ae14-acfdb6ba10f7/transfer "HTTP/1.1 422 Unprocessable Content"
_______________ test_transfer_while_an_account_is_deleted[owner] _______________

client = <starlette.testclient.TestClient object at 0x7f6cb4071a90>
db = <sqlmodel.orm.session.Session object at 0x7f6cb4028980>, whose = 'owner'

>           assert s.owner[0].id not in state(db, s.item_id)[1]

tests/api/routes/test_transfer.py:240: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/attributes.py:569: in __get__
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/attributes.py:1096: in get
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/attributes.py:1126: in _fire_loader_callables
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/state.py:828: in _load_expired
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

mapper = <Mapper at 0x7f6cb6b26a50; User>
state = <sqlalchemy.orm.state.InstanceState object at 0x7f6cb40610f0>
attribute_names = {'created_at', 'email', 'email_notifications', 'full_name', 'hashed_password', 'id', ...}
passive = symbol('PASSIVE_OFF')

>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<User at 0x7f6cb4353110>' has been deleted, or its row is oth
... [3938 more characters]
````
</details>

The repository's own guard tests found the new route and need a request body for it. The third failure is a bug in my own test.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 180,400p tests/api/routes/test_item_archive.py
````
<details><summary>result, 8847 chars</summary>

````
def test_archive_and_restore_are_for_owner_and_superuser(
    client: TestClient, db: Session
) -> None:
    owner = make_user(client, db)
    editor = make_user(client, db)
    viewer = make_user(client, db)
    stranger = make_user(client, db)
    item_id = create_item(client, owner)
    share(client, owner, item_id, editor[0], "edit")
    share(client, owner, item_id, viewer[0])

    for is_archived in (False, True):
        if is_archived:
            assert archive(client, owner, item_id).status_code == 200
        before = state(db, item_id)
        for person in (editor, viewer, stranger):
            for request in (archive, restore):
                response = request(client, person, item_id)
                assert response.status_code == 403
                assert response.json()["detail"] == "Not enough permissions"
        assert state(db, item_id) == before

    for request in (archive, restore):
        response = request(client, owner, str(uuid.uuid4()))
        assert response.status_code == 404
        assert response.json()["detail"] == "Item not found"


def test_archived_at_is_only_set_by_archiving(client: TestClient, db: Session) -> None:
    owner = make_user(client, db)
    forged = {"title": "T", "archived_at": get_datetime_utc().isoformat()}
    response = client.post(f"{ITEMS}/", headers=owner[1], json=forged)
    assert response.json()["archived_at"] is None
    item_id = response.json()["id"]
    response = client.put(f"{ITEMS}/{item_id}", headers=owner[1], json=forged)
    assert response.json()["archived_at"] is None

    archived_at = archive(client, owner, item_id).json()["archived_at"]
    assert datetime.fromisoformat(archived_at).tzinfo is not None
    response = client.get(f"{ITEMS}/{item_id}", headers=owner[1])
    assert response.json()["archived_at"] == archived_at


def test_frozen_for_owner_and_superuser(client: TestClient, db: Session) -> None:
    owner = make_user(client, db)
    superuser = make_user(client, db, superuser=True)
    recipient = make_user(client, db)
    other = make_user(client, db)
    item_id = create_item(client, owner)
    share(client, owner, item_id, recipient[0])
    archive(client, owner, item_id)
    before = state(db, item_id)

    routes = [r for r in writing_routes() if r not in ALLOWED_ON_ARCHIVED]
    assert ("put", ITEM_PATH) in routes
    assert ("post", f"{ITEM_PATH}/shares") in routes
    assert ("delete", f"{ITEM_PATH}/shares/{{user_id}}") in routes
    for method, path in rout
... [6347 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -B2 -A35 "^def call\b\|^def call(" tests/api/routes/test_item_archive.py; grep -n -A25 "^def writing_routes" tests/api/routes/test_item_archive.py; grep -n "writing_routes\|openapi" tests/api/routes/*.py
````
<details><summary>result, 2660 chars</summary>

````
130-
131-
132:def call(
133-    client: TestClient,
134-    method: str,
135-    path: str,
136-    person: Person,
137-    item_id: str,
138-    user_id: uuid.UUID,
139-    email: str,
140-) -> Response:
141-    url = path.replace("{id}", item_id).replace("{user_id}", str(user_id))
142-    url = url.replace("{comment_id}", str(uuid.uuid4()))
143-    bodies = {
144-        ("put", ITEM_PATH): {"title": "Other"},
145-        ("post", f"{ITEM_PATH}/shares"): {"email": email, "permission": "edit"},
146-        ("post", f"{ITEM_PATH}/comments"): {"text": "Other"},
147-    }
148-    return client.request(
149-        method, url, headers=person[1], json=bodies.get((method, path))
150-    )
151-
152-
153-def test_archive_and_restore(client: TestClient, db: Session) -> None:
154-    owner = make_user(client, db)
155-    superuser = make_user(client, db, superuser=True)
156-    for person in (owner, superuser):
157-        item_id = create_item(client, owner)
158-
159-        response = archive(client, person, item_id)
160-        assert response.status_code == 200
161-        assert response.json()["id"] == item_id
162-        assert response.json()["access"] == "owner"
163-        first = response.json()["archived_at"]
164-        assert first is not None
165-
166-        response = archive(client, person, item_id)
167-        assert response.status_code == 200
106:def writing_routes() -> list[tuple[str, str]]:
107-    """Every route below /items/{id} that is not a read, whatever is added."""
108-    return [
109-        (method, path)
110-        for path, operations in app.openapi()["paths"].items()
111-        if path == ITEM_PATH or path.startswith(f"{ITEM_PATH}/")
112-        for method in operations
113-        if method != "get"
114-    ]
115-
116-
117-# What people write to each other: everybody with access writes, whatever their
118-# permission, and being a superuser counts for nothing
119-COMMENT_ROUTES = {
120-    ("post", f"{ITEM_PATH}/comments"),
121-    ("delete", f"{ITEM_PATH}/comments/{{comment_id}}"),
122-}
123-
124-# The only requests an archived item takes
125-ALLOWED_ON_ARCHIVED = {
126-    ("delete", ITEM_PATH),
127-    ("post", f"{ITEM_PATH}/archive"),
128-    ("post", f"{ITEM_PATH}/restore"),
129-}
130-
131-
tests/api/routes/test_item_archive.py:106:def writing_routes() -> list[tuple[str, str]]:
tests/api/routes/test_item_archive.py:110:        for path, operations in app.openapi()["paths"].items()
tests/api/routes/test_item_archive.py:23
... [160 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
import pathlib
def sub(path, old, new):
    p=pathlib.Path(path); s=p.read_text(); assert s.count(old)==1,(path,old); p.write_text(s.replace(old,new))
sub("tests/api/routes/test_item_archive.py", '        ("post", f"{ITEM_PATH}/comments"): {"text": "Other"},\n', '        ("post", f"{ITEM_PATH}/comments"): {"text": "Other"},\n        ("post", f"{ITEM_PATH}/transfer"): {"email": email},\n')
p="tests/api/routes/test_transfer.py"
sub(p, '    person: Person = getattr(s, whose)\n', '    person: Person = getattr(s, whose)\n    # Read before the accounts go\n    owner_id, new_id = s.owner[0].id, s.new[0].id\n')
sub(p, '''        assert item and item.owner_id == s.new[0].id
        assert s.owner[0].id not in state(db, s.item_id)[1]''', '''        assert item and item.owner_id == new_id
        assert owner_id not in state(db, s.item_id)[1]''')
E
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'E'
- (minor) The guard tests in test_item_archive.py build request bodies per route in `call()`, so the new transfer route answered 422 there. POL-BACKEND says existing tests stay unchanged; I only added the transfer body to the helper, no assertion changed.
- (minor) The full `pytest` run takes just over 120 s, the default command timeout; it moved to the background.
E
ruff check app tests; ruff format app tests; timeout 500 pytest -q -p no:warnings 2>&1 | tail -5
````
<details><summary>result, 394 chars</summary>

````
All checks passed!
50 files left unchanged
........................................................................ [ 32%]
........................................................................ [ 65%]
........................................................................ [ 98%]
...                                                                      [100%]
219 passed in 133.33s (0:02:13)
````
</details>

All 219 pass. Next, the check the project's implement skill asks for: break each stated property and confirm a test fails.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mkdir -p /tmp/mut; cat > /tmp/mut/m.py <<'E'
import pathlib, subprocess
C, I, O = "app/crud.py", "app/api/routes/items.py", "app/api/routes/overview.py"
M = [
 (C, "is_mine = or_(col(Item.owner_id) == user.id, is_shared_with(user.id))", "is_mine = col(Item.owner_id) == user.id"),
 (C, "is_mine = or_(col(Item.owner_id) == user.id, is_shared_with(user.id))", "is_mine = or_(col(Item.owner_id) == user.id, is_shared_with(user.id), col(Item.id).is_not(None) if user.is_superuser else is_shared_with(user.id))"),
 (C, "is_assigned = col(Item.assignee_id) == user.id", "is_assigned = col(Item.owner_id) == user.id"),
 (C, 'col(Item.due_on) < today),', 'col(Item.due_on) <= today),'),
 (C, "between(today, today + timedelta(days=6))", "between(today, today + timedelta(days=7))"),
 (C, "between(today, today + timedelta(days=6))", "between(today + timedelta(days=1), today + timedelta(days=6))"),
 (C, "    today = today_for(user)\n    # From", "    today = get_datetime_utc().date()\n    # From"),
 (C, "today - timedelta(days=6), time.min", "today - timedelta(days=7), time.min"),
 (C, "time.min, tzinfo=ZoneInfo(user.time_zone)", "time.min, tzinfo=ZoneInfo('UTC')"),
 (C, "col(Comment.author_id).is_distinct_from(user.id),", "col(Comment.author_id) != user.id,"),
 (C, "col(Comment.author_id).is_distinct_from(user.id),", "col(Comment.id).is_not(None),"),
 (C, "return session.exec(statement.where(not_archived, *filters)).one()", "return session.exec(statement.where(*filters)).one()"),
 (C, "            not_archived,\n            is_mine,", "            is_mine,"),
 (C, "            col(Item.archived_at).is_(None),\n            col(Item.due_on) <= latest_today", "            col(Item.due_on) <= latest_today"),
 (C, "            col(User.is_active),\n            col(Item.archived_at).is_(None),", "            col(Item.archived_at).is_(None),"),
 (C, "and item.due_on <= today_for(user)\n", "and item.due_on <= get_datetime_utc().date()\n"),
 (C, "and item.due_on <= today_for(user)\n", "and item.due_on < today_for(user)\n"),
 (C, "and wants_mail(recipient=user, actor=None)", ""),
 (C, ".order_by(col(Item.due_on), col(Item.created_at).desc()", ".order_by(col(Item.created_at).desc()"),
 (O, "dependencies=[Depends(get_current_active_superuser)],", ""),
 (O, "    except Exception:\n        logger.exception", "    except ZeroDivisionError:\n        logger.exception"),
 ("app/utils.py", "return response is not None and response.success", "return True"),
 (C, "col(ItemShare.user_id) == new_owner_id,", "col(ItemShare.user_id) == actor.id,"),
 (C, "user_id=db_item.owner_id,\n            permission=SharePermission.edit", "user_id=db_item.owner_id,\n            permission=SharePermission.view"),
 (C, "action=ItemAction.transferred\n", "action=ItemAction.changed\n"),
 (C, "    db_item.owner_id = new_owner_id\n", "    db_item.owner_id = new_owner_id\n    db_item.assignee_id = None\n"),
 (I, "    if access != ItemAccess.owner:\n        raise H
... [1871 more characters]
````
<details><summary>result, 2672 chars</summary>

````
0 caught | is_mine = col(Item.owner_id) == user.id
1 caught | is_mine = or_(col(Item.owner_id) == user.id, is_shared_with(user.id), 
2 caught | is_assigned = col(Item.owner_id) == user.id
3 caught | col(Item.due_on) <= today),
4 caught | between(today, today + timedelta(days=7))
5 caught | between(today + timedelta(days=1), today + timedelta(days=6))
6 caught |     today = get_datetime_utc().date()     # From
7 caught | today - timedelta(days=7), time.min
8 caught | time.min, tzinfo=ZoneInfo('UTC')
9 caught | col(Comment.author_id) != user.id,
10 caught | col(Comment.id).is_not(None),
11 caught | return session.exec(statement.where(*filters)).one()
12 caught |             is_mine,
13 caught |             col(Item.due_on) <= latest_today
14 caught |             col(Item.archived_at).is_(None),
15 caught | and item.due_on <= get_datetime_utc().date() 
16 caught | and item.due_on < today_for(user) 
17 caught | 
18 SURVIVED | .order_by(col(Item.created_at).desc()
19 caught | 
20 caught |     except ZeroDivisionError:         logger.exception
21 caught | return True
22 caught | col(ItemShare.user_id) == actor.id,
23 caught | user_id=db_item.owner_id,             permission=SharePermission.view
24 caught | action=ItemAction.changed 
25 caught |     db_item.owner_id = new_owner_id     db_item.assignee_id = None 
26 caught |     ensure_not_archived(item)     if not recipient
27 caught |     if not recipient
28 caught | if not recipient:         raise HTTPException(status_code=404, detail=
29 caught | item = session.get(Item, id)
30 SURVIVED |         if True: 
31 caught | 
32 caught | found
33 caught | if True 
34 caught | given_by = crud.display_name(session.get(User, item.owner_id))
35 caught | raise
 backend/app/api/main.py                       |   2 +
 backend/app/api/routes/items.py               | 111 ++++++++++++++++++++--
 backend/app/crud.py                           | 127 +++++++++++++++++++++++++-
 backend/app/models.py                         |  18 ++++
 backend/app/utils.py                          |  47 +++++++++-
 backend/tests/api/routes/test_item_archive.py |   1 +
 backend/tests/api/test_new_api_rules.py       |   4 +
 specgraph/graph.json                          |  30 ++++++
 specgraph/nodes/behaviors/HIST-02.json        |   2 +-
 specgraph/nodes/data-models/DM-EVENT.json     |   2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json     |   6 +-
 specgraph/nodes/decisions/DEC-MAIL.json       |   5 +-
 specgraph/nodes/domain/DOM-ACCESS.json        | 
... [172 more characters]
````
</details>

Two properties weren't pinned down: the order of the reminder list, and the re-check of the owner after a simultaneous transfer. Adding tests for both.


**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
import pathlib
def sub(path, old, new):
    p=pathlib.Path(path); s=p.read_text(); assert s.count(old)==1,(path,old); p.write_text(s.replace(old,new))
p="tests/api/routes/test_overview.py"
sub(p, '''    assigned_item(client, me, "2030-03-10", "Due <today>")
    assigned_item(client, me, "2030-03-02", "Long overdue")
''', '''    # Created in this order, so that newest first is not earliest due first
    assigned_item(client, me, "2030-03-02", "Long overdue")
    assigned_item(client, me, "2030-03-10", "Due <today>")
''')
p="tests/api/routes/test_transfer.py"
sub(p, '''def test_transfer_mail(
''', '''def test_transfer_after_another_keeps_the_previous_owner(
    client: TestClient, db: Session
) -> None:
    """
    A transfer that waited for another one still keeps the account it takes the
    item from from being deleted halfway.
    """
    s = Setup(client, db)
    boss = make_person(client, db, superuser=True)
    ready = [threading.Event(), threading.Event()]
    release = [threading.Event(), threading.Event()]
    transfer_item: Callable[..., Any] = crud.transfer_item
    calls: list[int] = []

    def held_transfer(**kwargs: Any) -> Any:
        number = len(calls)
        calls.append(number)
        ready[number].set()
        release[number].wait(10)
        return transfer_item(**kwargs)

    statuses: dict[str, int] = {}

    def give(name: str, caller: Person, to: Person) -> None:
        response = transfer(client, caller, s.item_id, to[0].email)
        statuses[name] = response.status_code

    def delete_new() -> None:
        statuses["deletion"] = client.delete(ME, headers=s.new[1]).status_code

    with patch("app.crud.transfer_item", held_transfer):
        first = threading.Thread(target=give, args=("first", s.owner, s.new))
        first.start()
        assert ready[0].wait(10)
        second = threading.Thread(target=give, args=("second", boss, s.editor))
        second.start()
        second.join(1)
        release[0].set()
        assert ready[1].wait(10)
        deleting = threading.Thread(target=delete_new)
        deleting.start()
        deleting.join(1)
        release[1].set()
        for thread in (first, second, deleting):
            thread.join(10)

    assert statuses == {"first": 200, "second": 200, "deletion": 200}


def test_transfer_mail(
''')
E
python - <<'E'
s=open('/tmp/mut/m.py').read()
s=s.replace("for n,(f,a,b) in enumerate(M):","for n,(f,a,b) in enumerate(M):\n    if n not in (18,30): continue")
open('/tmp/mut/m.py','w').write(s)
E
ruff check app tests; ruff format app tests; timeout 300 python /tmp/mut/m.py; timeout 100 pytest -q -p no:warnings tests/api/routes/test_overview.py tests/api/routes/test_transfer.py 2>&1 | tail -3
````
<details><summary>result, 414 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
  File "<stdin>", line 3, in sub
AssertionError: ('tests/api/routes/test_transfer.py', 'def test_transfer_mail(\n')
All checks passed!
50 files left unchanged
18 caught | .order_by(col(Item.created_at).desc()
30 SURVIVED |         if True: 
.............................                                            [100%]
29 passed in 22.58s
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "^def test_transfer_mail(" tests/api/routes/test_transfer.py; python - <<'E'
import pathlib
p=pathlib.Path("tests/api/routes/test_transfer.py"); s=p.read_text()
new='''def test_transfer_after_another_keeps_the_previous_owner(
    client: TestClient, db: Session
) -> None:
    """
    A transfer that waited for another one still keeps the account it takes the
    item from from being deleted halfway.
    """
    s = Setup(client, db)
    boss = make_person(client, db, superuser=True)
    ready = [threading.Event(), threading.Event()]
    release = [threading.Event(), threading.Event()]
    transfer_item: Callable[..., Any] = crud.transfer_item
    calls: list[int] = []

    def held_transfer(**kwargs: Any) -> Any:
        number = len(calls)
        calls.append(number)
        ready[number].set()
        release[number].wait(10)
        return transfer_item(**kwargs)

    statuses: dict[str, int] = {}

    def give(name: str, caller: Person, to: Person) -> None:
        response = transfer(client, caller, s.item_id, to[0].email)
        statuses[name] = response.status_code

    def delete_new() -> None:
        statuses["deletion"] = client.delete(ME, headers=s.new[1]).status_code

    with patch("app.crud.transfer_item", held_transfer):
        first = threading.Thread(target=give, args=("first", s.owner, s.new))
        first.start()
        assert ready[0].wait(10)
        second = threading.Thread(target=give, args=("second", boss, s.editor))
        second.start()
        second.join(1)
        release[0].set()
        assert ready[1].wait(10)
        deleting = threading.Thread(target=delete_new)
        deleting.start()
        deleting.join(1)
        release[1].set()
        for thread in (first, second, deleting):
            thread.join(10)

    assert statuses == {"first": 200, "second": 200, "deletion": 200}


'''
i=s.index("def test_transfer_mail(")
p.write_text(s[:i]+new+s[i:])
E
sed -i 's/if n not in (18,30): continue/if n != 30: continue/' /tmp/mut/m.py; ruff check app tests; ruff format app tests; timeout 300 python /tmp/mut/m.py; for n in 1 2 3; do timeout 100 pytest -q -p no:warnings tests/api/routes/test_transfer.py 2>&1 | tail -2; done
````
<details><summary>result, 464 chars</summary>

````
245:def test_transfer_mail(client: TestClient, db: Session, send_email: MagicMock) -> None:
All checks passed!
50 files left unchanged
30 caught |         if True: 
................                                                         [100%]
16 passed in 18.73s
................                                                         [100%]
16 passed in 17.24s
................                                                         [100%]
16 passed in 19.03s
````
</details>

All deliberate breakages are now caught. Next, the graph's own checks and a last pass over the rules.


**24. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit OVER-01 --drop-verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" --verification "cd backend && pytest tests/api/routes/test_overview.py -k test_overview_" \
  --assert "items counts own and shared items once each, not others, also for a superuser" \
  --assert "overdue and due_this_week count only items assigned to the caller; today and today+6 are in this week, yesterday is overdue, today+7 is neither" \
  --assert "today is the caller's day in their time zone" \
  --assert "new_comments counts others' and deleted accounts' comments from today and the six days before, not the seventh, not the caller's own, not on items not theirs or shared, also for a superuser" \
  --assert "archived items count in no number"
ursus show HIST-02 --checks
ursus edit HIST-02 --verification "cd backend && pytest tests/api/routes/test_transfer.py -k 'test_transfer_by_a_superuser or test_transfer_refusals'" --assert "a transfer records transferred, naming the caller; a refused one records nothing"
ursus context --since HEAD --checks
````
<details><summary>result, 5053 chars</summary>

````
edited
# HIST-02 [behavior]: What is recorded

cd backend && pytest tests/api/routes/test_item_history.py -k record
  - each action records its entry with the caller
  - no-ops and refused requests record nothing
  - simultaneous identical requests record one entry
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or waits'
  - archiving records archived and restoring records restored, naming the caller; repeating either records nothing
cd backend && pytest tests/api/routes/test_comments.py -k history
  - commenting and deleting a comment record their entry with the caller; refused requests record nothing
edited
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_names.py  # POL-NAMES
  - full name, else local part, else Former member for deactivated or deleted
  - no response or mail about another person contains their address
cd backend && alembic upgrade head && alembic check  # DM-EVENT
  - model and migration agree
cd backend && pytest tests/api/routes/test_item_history.py -k record  # HIST-02
  - each action records its entry with the caller
  - no-ops and refused requests record nothing
  - simultaneous identical requests record one entry
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or waits'  # HIST-02
  - archiving records archived and restoring records restored, naming the caller; repeating either records nothing
cd backend && pytest tests/api/routes/test_comments.py -k history  # HIST-02
  - commenting and deleting a comment record their entry with the caller; refused requests record nothing
cd backend && pytest tests/api/routes/test_transfer.py -k 'test_transfer_by_a_superuser or test_transfer_refusals'  # HIST-02
  - a transfer records transferred, naming the caller; a refused one records nothing
cd backend && pytest tests/api/routes/test_overview.py -k test_overview_  # OVER-01
  - items counts own and shared items once each, not others, also for a superuser
  - overdue and due_this_week count only items assigned to the caller; today and today+6 are
... [2553 more characters]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,75p tests/api/routes/test_mail_settings.py; grep -n "switch\|MODULES\|html\b" tests/api/routes/test_mail_settings.py | head -30
````
<details><summary>result, 3133 chars</summary>

````
import html
import re
import uuid
from collections.abc import Generator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.models import User
from tests.utils.comments import (
    API,
    ITEMS,
    Person,
    comment,
    make_item,
    make_person,
    share,
    unshare,
)
from tests.utils.utils import random_email, random_lower_string

SENTENCE = "You can switch these mails off in your settings."
MODULES = ("item_shares", "comments", "utils", "users", "login")


@pytest.fixture(autouse=True)
def mails() -> Generator[dict[str, MagicMock]]:
    patches = {m: patch(f"app.api.routes.{m}.send_email") for m in MODULES}
    with (
        patch.object(settings, "SMTP_HOST", "localhost"),
        patch.object(settings, "EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield {module: p.start() for module, p in patches.items()}
        for p in patches.values():
            p.stop()


def recipients(mock: MagicMock) -> list[str]:
    return sorted(c.kwargs["email_to"] for c in mock.call_args_list)


def addresses(*people: Person) -> list[str]:
    return sorted(str(p[0].email) for p in people)


def visible_text(content: str) -> str:
    content = re.sub(r"<!--.*?-->", "", content, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", content)).split())


def switch(client: TestClient, person: Person, on: bool) -> None:
    response = client.patch(
        f"{API}/users/me", headers=person[1], json={"email_notifications": on}
    )
    assert response.status_code == 200
    assert response.json()["email_notifications"] is on


def test_setting_of_own_account(client: TestClient, db: Session) -> None:
    person = make_person(client, db)
    url = f"{API}/users/me"
    assert client.get(url, headers=person[1]).json()["email_notifications"] is True
    switch(client, person, False)
    assert client.get(url, headers=person[1]).json()["email_notifications"] is False
    response = client.patch(url, headers=person[1], json={"full_name": "Other"})
    assert response.json()["email_notifications"] is False
    response = client.patch(url, headers=person[1], json={"email_notifications": None})
    assert response.status_code == 422
    switch(client, person, True)


def test_setting_of_new_signup(client: TestClient) -> None:
1:import html
25:SENTENCE = "You can switch these mails off in your settings."
26:MODULES = ("item
... [633 more characters]
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; ../../node_modules/.bin/biome check emails/reminder.tsx emails/item_transferred.tsx 2>&1 | tail -20; cd ../../backend; timeout 400 pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app; ruff format app --check; ruff check tests; ruff format tests --check; alembic check; cd ..; ursus check --strict; ursus fmt --check; ursus affected --since HEAD; command -v typos; git status --short
````
<details><summary>result, 4132 chars</summary>

````
Checked 2 files in 4ms. No fixes applied.
........................................................................ [ 65%]
........................................................................ [ 98%]
....                                                                     [100%]
220 passed in 95.04s (0:01:35)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
23 files already formatted
All checks passed!
27 files already formatted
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
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, POL-NAMES, DM-EVENT, HIST-02, OVERVIEW, OVER-01, OVER-02, HANDOVER, XFER-01, XFER-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT, HIST-02
HIST-03	Deleting an account records the ended shares	via DM-EVENT
HIST-04	Migration and lifetime of the history	via DM-EVENT
ARCH-01	Archive and restore an item	via DM-EVENT, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:

... [1632 more characters]
````
</details>

**27. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A && git commit -q -F - <<'E'
Add the morning overview, reminder mails and handing items over

GET /overview/ counts where the caller stands, POST /overview/reminders
mails everyone what is overdue or due today, and POST /items/{id}/transfer
gives an item to somebody else, who is told by mail.

send_email now returns whether the mail server took the mail, so that
reminders count only mails that went out. Deleting an item locks it, so
that a previous owner cannot delete what was just transferred away.

Open decisions:
- "Last seven days" of new_comments: today and the six days before in the caller's time zone, not the last 168 hours (OVER-01)
- Overview counts for superusers: only own and shared items; archived items and their comments count nowhere (OVER-01)
- Reminders: sent before the answer so they can be counted; every call mails again; none to deactivated or switched-off accounts; the calling superuser gets their own (OVER-02)
- Transfer and reminders answer 200, not 201, and are listed as creating nothing in test_new_api_rules.py (XFER-01, OVER-02)
- Transfer to a deactivated account: 404 like an unknown address; archived item: 409 (XFER-01)
- The transfer mail names whoever did it, also a superuser, not the previous owner; the previous owner is not mailed (XFER-02)
- History: one new action, transferred, instead of also share entries (XFER-01, DM-EVENT, HIST-02)
- POL-NAMES, old: "because there the owner typed it in"; new: "where the owner manages people by their address, mostly one they typed in (after a transfer also that of a previous owner)". The new owner sees the previous owner's address in the list of shares (XFER-01)
E
ursus sync --code backend/app backend/tests packages/react-email; git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md; rm -rf /tmp/mut
````
<details><summary>result, 567 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
e48d450 Add the morning overview, reminder mails and handing items over
94d6798 Add assignees and due dates to items, a task list and a time zone setting
- (minor) The guard tests in test_item_archive.py build request bodies per route in `call()`, so the new transfer route answered 422 there. POL-BACKEND says existing tests stay unchanged; I only added the transfer body to the helper, no assertion changed.
- (minor) The full `pytest` run takes just over 120 s, the default command timeout; it moved to the background.
````
</details>

I built the overview, the morning reminders and item transfer, and committed them as one commit (`e48d450`), with the spec graph updated to match.

**What you can use now**
- `GET /api/v1/overview/` returns `items`, `overdue`, `due_this_week` and `new_comments`.
- `POST /api/v1/overview/reminders` (superusers only) sends one mail per person with what is overdue or due today, and returns `{"sent": n}`.
- `POST /api/v1/items/{id}/transfer` moves ownership, leaves the previous owner with `edit` and mails the new owner.

**Please check this one**
After a transfer, the new owner sees the previous owner's email address in the item's share list. The previous owner now has a share, and that list shows addresses. Our rule allowed this because "the owner typed it in", which isn't true here, so I reworded the rule. If addresses must stay hidden there, the share list needs to change, and the frontend uses it.

**Other decisions I made for you**
- **Last seven days:** today and the six days before, in the reader's time zone, not the last 168 hours.
- **What counts:** archived items count nowhere. Superusers see numbers only for items they own or have shared with them.
- **Reminders:**
  - Deactivated accounts and people with mails switched off get none.
  - The superuser who triggers the run gets their own reminder.
  - Calling it twice sends the mails twice.
- **Transfer errors:** a deactivated account gets 404, like an unknown address, and an archived item gets 409.
- **Transfer mail:** it names whoever did the transfer, which may be a superuser rather than the previous owner. The previous owner isn't mailed.
- **History and status codes:** a transfer adds one `transferred` entry. Both new `POST`s answer 200, since they create nothing new.

**Changes to existing behaviour**
- `send_email` now reports whether the mail server accepted the mail. Without that, `sent` would have counted refused mails too.
- Deleting an item now locks it first, so a previous owner can't delete an item while it is being handed over.

**Checks**
- `pytest`: 220 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no changes needed, so there is no migration.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- Biome on the two new mail templates: clean.
- I broke the new code on purpose in 36 ways. Two went unnoticed at first (reminder order, and simultaneous transfers); I added tests that now catch both.
- In the one existing test helper I touched, I only added a request body for the transfer route.

The mail templates are exported, and the frontend client was not regenerated. Reminders are sent one at a time before the response, so with many recipients or a slow mail server the scheduler needs a generous timeout. No mail went to a real mail server in testing. The work log is in `/work/handoff/worklog.md`.
