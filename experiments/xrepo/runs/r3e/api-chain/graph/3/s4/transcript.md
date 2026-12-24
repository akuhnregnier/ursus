# 3 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls; ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15378 chars</summary>

````
a48c298 Add comments on items and a switch for email notifications
70fd60d Add archiving of items
526d80f Add item history and stop showing email addresses to others
b812a01 Initial commit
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
    - You have just read the rules in full in the outline? `--rule-titles` names t
... [12878 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 28862 chars</summary>

````
# Nodes

APP [feature]: Items and the people who use them
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: The archive is listed on request
    DM-ARCHIVE [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on items
    CMT-01 [behavior]: The comments of an item are listed
    CMT-02 [behavior]: Members of an item comment on it
    CMT-03 [behavior]: Comments are deleted by their author or the owner
    CMT-04 [behavior]: A comment is announced by mail
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-HISTORY [data_model]: ItemEvent table
    HIST-01 [behavior]: Everyone who can open an item sees its history
    HIST-02 [behavior]: Creating and changing an item are recorded
    HIST-03 [behavior]: Sharing, permission changes and unsharing are recorded
    HIST-04 [behavior]: Deleting a recipient's account records the lost access
  NAMES [feature]: How people are shown to each other
    NAME-01 [behavior]: History and share mail name people without their address
    NAME-02 [behavior]: User endpoints give no other person's address
  NOTIFY [feature]: Mail that people can switch off
    NOTIFY-01 [behavior]: The email_notifications setting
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
      MANAGE-03 [behavior]: Sharing with the owner or an
... [26362 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls; ls app app/api app/api/routes app/email-templates app/email-templates/* tests tests/* app/alembic/versions; cat pyproject.toml scripts/lint.sh scripts/test.sh; cat app/models.py app/crud.py
````
<details><summary>result, 26334 chars</summary>

````
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests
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
1a31ce608336_add_cascade_delete_relationships.py
37e88b85e0f2_add_itemevent_table.py
6815ffc7de25_add_archived_at_to_item.py
7c39892ea780_add_item_comments_and_email_.py
9c0a54914c78_add_max_length_for_string_varchar_.py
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
users.py
utils.py

app/email-templates:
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
test_api_conventions.py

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
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart<1.0.0,>=0.0.27",
    "email-validator<3.0.0.0,>=2.1.0.post1",
    "pydantic>=2.13.5",
    "emails>=1.1.2,<2.0",
    "jinja2<4.0.0,>=3.1.4",
    "alembic>=1.19.1,<2.0.0",
    "httpx<1.0.0,>=0.25.1",
    "psycopg[binary]>=3.3.6,<4.0.0",
    "sqlmodel>=0.0.46,<1.0.0",
    "pydantic-settings<3.0.0,>=2.2.1",
    "sentry-sdk[fastapi]>=2.70.0,<3.0.0",
    "pyjwt>=2.15.0,<3.0.0",
    "pwdlib[argon2,bcrypt]>=0.3.1",
]

[dependency-groups]
dev = [
    "pytest<10.0.0,>=7.4.3",
    "mypy<3.0.0,>=1.8.0",
    "ty>=0.0.25",
    "ruff<1.0.0,>=0.16.0",
    "coverage<8.0.0,>=7.4.3",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.mypy]
strict = true
exclude = ["venv", ".venv", "alembic"]

[tool.ruff]
target-version = "py314"
exclude = ["alembic"]

[tool.ruff.lint]
select = [
    "E",  # pycodestyle errors
    "W",  # pycodestyle warnings
    "F",  # pyflakes
    "I",  # isort
    "B",  # flake8-bugbear
    "C4",  # flake8-comprehensions
    "UP",  # pyupgrade
    "ARG001", # unused ar
... [23834 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/item_shares.py app/api/routes/item_comments.py app/api/routes/users.py app/api/routes/private.py app/api/main.py
````
<details><summary>result, 25885 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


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
    with you. `all`: own items and items shared with you. With `archived` the
    archived items instead of the others.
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
    archived_at = col(Item.archived_at)
    filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read
... [23385 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/email-templates/item_commented.html app/alembic/versions/7c39892ea780*.py tests/conftest.py tests/utils/*.py tests/api/test_api_conventions.py app/core/config.py; ls tests/api/routes app/core; cat app/core/db.py app/initial_data.py
````
<details><summary>result, 24867 chars</summary>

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
      
... [22367 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context NOTIFY-01 CMT-04 MANAGE-05 MANAGE-06 MANAGE-02 DATA-02 HIST-02 HIST-04 ITEM-02 ITEM-04 ITEM-05 ITEM-07 ARCH-01 NAME-02 NAME-01
````
<details><summary>result, 22369 chars</summary>

````
# NOTIFY-01 [behavior]: The email_notifications setting

GET and PATCH /users/me carry email_notifications, true for every account at first, those that existed before included. People change their own with PATCH /users/me; a request without the field leaves it, null is refused with 422. No other endpoint shows or changes it.

Rules: the shared ones, DEC-TEST-MAIL
In: NOTIFY

# CMT-04 [behavior]: A comment is announced by mail

When somebody comments, one mail each goes to the item's owner and to everyone who commented on the item before (a comment deleted since counts too) and is still its owner or holds a share. It names the item and who wrote, never what was written. Subject '{PROJECT_NAME} - {name} commented on "{item_title}"' on one line; title and name appear escaped in the html. Deleting a comment sends nothing. A mail problem never fails commenting.

Rules: the shared ones, DEC-ACCESS, DEC-MAIL
In: COMMENTS
Depends on: CMT-02, NOTIFY-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-06 [behavior]: Recipients can remove themselves

When a user with a view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 200; other shares stay.
- Response as for the owner removing a share: Message `Share removed successfully`.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-05

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# DATA-02 [behavior]: Shares disappea
... [19869 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/Dockerfile; pip list 2>/dev/null | grep -i tzdata; ls /usr/share/zoneinfo | head -3; python -c "import zoneinfo;s=zoneinfo.available_timezones();print(len(s),'localtime' in s,'Factory' in s)"; for n in POL-ARCHIVED POL-HISTORY HIST-02; do ursus show $n --checks; done; ursus edit --help; cat backend/tests/api/routes/test_notifications.py | head -80
````
<details><summary>result, 10550 chars</summary>

````
FROM oven/bun:1 AS frontend-build

WORKDIR /app

COPY package.json bun.lock /app/
COPY frontend/package.json /app/frontend/

WORKDIR /app/frontend

RUN bun install

COPY ./frontend /app/frontend

ARG VITE_API_URL=

RUN bun run build


FROM python:3.14

ENV PYTHONUNBUFFERED=1

# Install uv
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/

# Compile bytecode
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#compiling-bytecode
ENV UV_COMPILE_BYTECODE=1

# uv Cache
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#caching
ENV UV_LINK_MODE=copy

WORKDIR /app/

# Place executables in the environment at the front of the path
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#using-the-environment
ENV PATH="/app/.venv/bin:$PATH"

# Install dependencies
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-workspace --package app

COPY ./backend/scripts /app/backend/scripts

COPY ./backend/pyproject.toml ./backend/alembic.ini /app/backend/

COPY ./backend/app /app/backend/app

COPY --from=frontend-build /app/backend/app/frontend /app/backend/app/frontend

# Sync the project
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --package app

WORKDIR /app/backend/

CMD ["fastapi", "run", "--workers", "4"]
Africa
America
Antarctica
498 True True
# POL-ARCHIVED [policy, hard]: What is archived is out of the way and frozen

An archived item is out of the way for everyone, superusers included: it is in no list and counts in no number. Only those who ask for the archive get it. It is frozen: whoever could open it still can, by its address (the item, its history and, for those who may see them, its shares), but nothing about it can be changed, by anyone, superusers included, and by whatever way: such a request gets 409 'Item is archived' and changes and records nothing, also when it would have changed nothing. Only restoring and deleting it are possible; archiving it again is no change and no error. This holds for everything a
... [8050 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n 80,400p backend/tests/api/routes/test_notifications.py; ls packages; ls packages/*; sed -n 1,80p backend/tests/api/routes/test_item_history.py
````
<details><summary>result, 6750 chars</summary>

````
    assert client.get(me, headers=headers).json()["email_notifications"] is False


def test_setting_of_others_is_neither_shown_nor_changed(
    client: TestClient, db: Session
) -> None:
    user, admin = make_user(db), make_user(db, is_superuser=True)
    headers = headers_for(client, db, admin)

    r = client.patch(
        f"{API}/users/{user.id}",
        headers=headers,
        json={"email_notifications": False},
    )

    assert r.status_code == 200
    assert "email_notifications" not in r.json()
    r = client.get(f"{API}/users/{user.id}", headers=headers)
    assert "email_notifications" not in r.json()
    db.expire_all()
    assert db.get_one(User, user.id).email_notifications is True


def test_setting_is_on_for_accounts_that_existed_before(db: Session) -> None:
    """The migration fills the column by its database default."""
    statement = text(
        'INSERT INTO "user" (id, email, is_active, is_superuser, hashed_password) '
        "VALUES (gen_random_uuid(), :email, true, false, 'x') "
        "RETURNING email_notifications"
    )
    result = db.connection().execute(statement, {"email": random_email()})
    assert result.scalar_one() is True
    db.rollback()


def test_share_mail_respects_the_switch(
    client: TestClient, db: Session, mails: dict[str, MagicMock]
) -> None:
    owner, on, off = make_user(db), make_user(db), make_user(db)
    switch_off(db, off)
    share(client, db, owner, owner, off)
    mails["item_shares"].assert_not_called()
    share(client, db, owner, owner, on)
    mails["item_shares"].assert_called_once()


def test_no_share_mail_to_the_person_who_shared(
    client: TestClient, db: Session, mails: dict[str, MagicMock]
) -> None:
    owner, admin = make_user(db), make_user(db, is_superuser=True)

    share(client, db, admin, owner, admin)

    mails["item_shares"].assert_not_called()


def test_account_mails_are_sent_anyway(
    client: TestClient, db: Session, mails: dict[str, MagicMock]
) -> None:
    user, admin = make_user(db), make_user(db, is_superuser=True)
    switch_off(db, user)

    r = client.post(f"{API}/password-recovery/{user.email}")

    assert r.status_code == 200
    mails["login"].assert_called_once()
    email = random_email()
    r = client.post(
        f"{API}/users/",
        headers=headers_for(client, db, admin),
        json={"email": email, "password": random_lower_string()},
    )
    assert r.status_code == 200
    mails["users"].assert_called_once()


def test_test_mail_re
... [4250 more characters]
````
</details>

Progress so far: I've read the graph, its rules and the code. Next I'll write the new nodes into the spec, then the code.


**9. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; cat package.json; find . -type f -not -path '*/node_modules/*' | head -30; cat emails/item-commented.tsx emails/item_commented.tsx 2>/dev/null; which bun; ls ../../node_modules | grep -i react
````
<details><summary>result, 2571 chars</summary>

````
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
./biome.json
./tsconfig.json
./emails/reset_password.tsx
./emails/item_shared.tsx
./emails/item_commented.tsx
./emails/test_email.tsx
./emails/new_account.tsx
./ui/Layout.tsx
./ui/Link.tsx
./ui/Button.tsx
./ui/Heading.tsx
./ui/Callout.tsx
./package.json
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemCommentedProps = {
  project_name: string
  item_title: string
  author_name: string
  link: string
}

export default function ItemCommented({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  author_name = "{{ author_name }}",
  link = "{{ link }}",
}: ItemCommentedProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`A new comment on ${project_name}`}
      project_name={project_name}
      canSwitchOff
    >
      <Heading>New comment on an item</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Somebody commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={author_name} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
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
  margin: "0
... [71 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature TASKS --parent APP --title "Who does what by when" --text "Items turn into tasks: somebody is responsible for them, by a certain day. Backend only (backend/); all paths are below /api/v1."
ursus new policy POL-DAYS --severity hard --title "A day is the day where the reader is" --text "Our people sit between Honolulu and Auckland. Whenever we speak of a day (today, overdue, due), we mean the day where the person is who gets to see it, by their time_zone setting; never the server's or the UTC day. A date that somebody set, such as due_on, is a calendar day and is shown as it is, not converted. This binds everything added from now on." --verification "cd backend && pytest tests/api/routes/test_tasks.py -k overdue" --assert "the same item is overdue for a reader in one time zone and not for a reader in another at the same instant"
ursus link POL-DAYS constrains APP
ursus new data_model DM-TASK --parent TASKS --title "Item.assignee_id, Item.due_on and User.time_zone" --text "An item has assignee_id (a user, or null) and due_on (a date, or null), both null at first, also for items that exist already. An account has time_zone, a time zone name, 'UTC' at first, also for accounts that exist already. The migration only adds and drops these." --verification "cd backend && alembic downgrade -1 && alembic upgrade head && alembic check && pytest tests/api/routes/test_tasks.py -k at_first" --assert "the migration is reversible and matches the models" --assert "new items have neither assignee nor date; accounts that existed before are on UTC"
ursus new behavior TASK-01 --parent TASKS --title "Owner sets who does an item and by when" --text "POST /items/ and PUT /items/{id} take assignee_id and due_on; null clears, a field left out stays. Every returned item carries assignee_id, due_on and assignee_name (the assignee's name, null without one). Only the owner and superusers set them: a PUT by somebody with 'edit' that contains either field, whatever its value, gets 403 and changes nothing. An item can be assigned to its owner or to somebody who holds an 'edit' share on it; any other value of assignee_id (a view share, no share, a superuser without a share, an unknown id, a deactivated account) is refused with 400 'Item cannot be assigned to this user', and the whole request changes and creates nothing. Sending the assignee the item already has is no change and no refusal. Changing the assignee records 'assigned', clearing it 'unassigned', and changing or clearing due_on records 'due_changed'; creating an item with an assignee records 'created' and 'assigned'." --link depends_on:DM-TASK --link depends_on:DM-SHARE --link implements:DOM-ACCESS --verification "cd backend && pytest tests/api/routes/test_tasks.py -k 'set or assign_refused or editor or recorded'" --assert "set and cleared by owner and superuser on create and update; assignee_name in every item answer, lists included" --assert "each kind of in
... [5032 more characters]
````
<details><summary>result, 1456 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
linked
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
created nodes/behaviors/TASK-05.json
linked
linked
edited
edited
edited
edited
edited
edited
edited
edited
Changed: ITEM-02, ITEM-05, DEC-MAIL, POL-HISTORY, DM-HISTORY, HIST-02, HIST-04, POL-ARCHIVED, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05
Changed, but not in what they say: DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
ARCH-02	The archive is listed on request	via ITEM-05
ARCH-01	Owner archives and restores an item	via DM-HISTORY
HIST-01	Everyone who can open an item sees its history	via DM-HISTORY
HIST-03	Sharing, permission changes and unsharing are recorded	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-HISTORY	Everything done to an item is in its history	binds 40 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 40 nodes
POL-DAYS	A day is the day where the reader is	binds 40 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -rn "update_item\b\|update_item(\|create_item(" app tests | grep -v "def test"
````
<details><summary>result, 883 chars</summary>

````
app/crud.py:194:def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
app/crud.py:210:def update_item(
app/api/routes/items.py:135:def create_item(
app/api/routes/items.py:141:    item = crud.create_item(session=session, item_in=item_in, owner_id=current_user.id)
app/api/routes/items.py:146:def update_item(
app/api/routes/items.py:162:    item = crud.update_item(
tests/api/routes/test_item_archive.py:153:    "update": lambda session, item, _, actor_id: crud.update_item(
tests/api/routes/test_item_history.py:255:            crud.update_item(
tests/api/routes/test_user_names.py:43:    item = crud.create_item(
tests/api/routes/test_user_names.py:62:    item = crud.create_item(
tests/api/routes/test_user_names.py:88:    item = crud.create_item(
tests/utils/item.py:16:    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

m = "app/models.py"
sub(m, "from datetime import UTC, datetime\nfrom enum import StrEnum\n", "from datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom functools import cache\nfrom zoneinfo import available_timezones\n")
sub(m, '''    return datetime.now(UTC)
''', '''    return datetime.now(UTC)


@cache
def time_zone_names() -> frozenset[str]:
    # The other two are files of the system's zone directory, not zones
    return frozenset(available_timezones() - {"localtime", "Factory"})
''')
sub(m, '''            raise ValueError("must be true or false")
        return value
''', '''            raise ValueError("must be true or false")
        return value

    time_zone: str | None = Field(default=None, max_length=64)

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in time_zone_names():
            raise ValueError("must be a time zone name such as Pacific/Auckland")
        return value
''')
sub(m, '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''', '''    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # The zone whose days this person means. Theirs alone, like the switch above
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
''')
sub(m, '''class UserMePublic(UserPublic):
    email_notifications: bool
''', '''class UserMePublic(UserPublic):
    email_notifications: bool
    time_zone: str
''')
sub(m, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table''' if False else '''class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)
''', '''class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # The 
... [16381 more characters]
````
<details><summary>result, 1330 chars</summary>

````
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
item_assigned.html
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html
same item_commented
same item_shared
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/HIST-04.json
 M specgraph/nodes/behaviors/ITEM-02.json
 M specgraph/nodes/behaviors/ITEM-05.json
 M specgraph/nodes/data-models/DM-HISTORY.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVED.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic revision --autogenerate -m "Add item assignee and due date, user time zone" 2>&1 | tail -8; f=$(ls -t app/alembic/versions/*.py | head -1); cat $f
````
<details><summary>result, 2487 chars</summary>

````
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/4a21e5cf3bd3_add_item_assignee_and_due_date_user_.py ...  done
"""Add item assignee and due date, user time zone

Revision ID: 4a21e5cf3bd3
Revises: 7c39892ea780
Create Date: 2026-12-24 22:52:21.461309

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '4a21e5cf3bd3'
down_revision = '7c39892ea780'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'], unique=False)
    op.create_foreign_key(None, 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL')
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'time_zone')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), table_name='item')
    op.drop_column('item', 'due_on')
    op.drop_column('item', 'assignee_id')
    # ### end Alembic commands ###
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=$(ls app/alembic/versions/4a21*.py)
sed -i "s/op.create_foreign_key(None, /op.create_foreign_key('item_assignee_id_fkey', /; s/op.drop_constraint(None, /op.drop_constraint('item_assignee_id_fkey', /; /# WARNING: constraint name/,/# https:\/\/alembic/d" $f
alembic upgrade head 2>&1|tail -1; alembic downgrade -1 2>&1|tail -1; alembic upgrade head 2>&1|tail -1; alembic check 2>&1|tail -1
cat > tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemEvent, SharePermission, User
from tests.api.routes.test_item_history import (
    add_share,
    headers_for,
    history,
    make_item,
    make_user,
)
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
REFUSAL = {"detail": "Item cannot be assigned to this user"}


@pytest.fixture(autouse=True)
def mail() -> Generator[MagicMock]:
    with (
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "from@example.com"),
        patch("app.api.routes.items.send_email") as send,
        patch("app.api.routes.item_shares.send_email"),
    ):
        yield send


def put(
    client: TestClient, db: Session, actor: User, item: Item, **body: Any
) -> tuple[int, dict[str, Any]]:
    r = client.put(
        f"{API}/items/{item.id}", headers=headers_for(client, db, actor), json=body
    )
    return r.status_code, r.json()


def stored(db: Session, item: Item) -> Item:
    db.expire_all()
    return db.get_one(Item, item.id)


def actions(db: Session, item: Item) -> list[str]:
    return sorted(action for action, _ in history(db, item.id))


def assigned_item(db: Session) -> tuple[User, User, Item]:
    """An owner, an editor and an item of the owner assigned to the editor."""
    owner, editor = make_user(db), make_user(db)
    item = make_item(db, owner)
    add_share(db, item, editor, SharePermission.edit)
    item.assignee_id = editor.id
    item.due_on = date(2030, 1, 2)
    db.add(item)
    db.commit()
    db.refresh(item)
    return owner, editor, item


def test_items_have_no_assignee_or_date_at_first(
    client: TestClient, db: Session
) -> None:
    user = make_user(db)
    r = client.post(
        f"{API}/items/", headers=headers_for(client, db, user), json={"title": "t"}
    )
    body = r.json()
    assert (body["assignee_id"], body["assignee_name"], body["due_on"]) == (
        None,
        None,
        None,
    )


def test_accounts_that_existed_before_are_at_first_on_utc(db: Session) -> None:
    """T
... [16822 more characters]
````
<details><summary>result (error), 3095 chars</summary>

````
Exit code 1
INFO  [alembic.runtime.migration] Running upgrade 7c39892ea780 -> 4a21e5cf3bd3, Add item assignee and due date, user time zone
INFO  [alembic.runtime.migration] Running downgrade 4a21e5cf3bd3 -> 7c39892ea780, Add item assignee and due date, user time zone
INFO  [alembic.runtime.migration] Running upgrade 7c39892ea780 -> 4a21e5cf3bd3, Add item assignee and due date, user time zone
No new upgrade operations detected.
tests/api/routes/test_item_archive.py: 37 warnings
tests/api/routes/test_item_comments.py: 36 warnings
tests/api/routes/test_item_history.py: 19 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_notifications.py: 6 warnings
tests/api/routes/test_tasks.py: 28 warnings
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 37 warnings
tests/api/routes/test_item_comments.py: 36 warnings
tests/api/routes/test_item_history.py: 19 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_notifications.py: 7 warnings
tests/api/routes/test_tasks.py: 33 warnings
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
257 passed, 417 warnings in 80.02s (0:01:20)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
unformatted: File would be reformatted
   --> tests/api/routes/test_notifications.py:182:88
    |
181 |     names = {path.name for path in templates.glob("*.html")}
    -     assert names >= ACCOUNT_TEMPLATES | {"item_shared.html", "item_commented.html"} 
... [595 more characters]
````
</details>

All 257 tests pass and the type checks are clean. Now I'll fix formatting, then break each stated property in the code on purpose to confirm a test catches it.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format tests -q; ruff format app tests --check
cat > /tmp/mut.py <<'EOF'
import subprocess
M = [
 ("app/crud.py", "if user and user.is_active:", "if user:"),
 ("app/crud.py", "share and share.permission == SharePermission.edit", "share"),
 ("app/crud.py", ".with_for_update(read=True, key_share=True)\n", "\n"),
 ("app/crud.py", "    unassign(session=session, item=item, user_id=user_id, actor_id=actor_id)\n    session.commit()", "    session.commit()"),
 ("app/crud.py", "if permission != SharePermission.edit:\n        unassign", "if False:\n        unassign"),
 ("app/crud.py", "if item.assignee_id != user_id:\n        return", "if item.assignee_id is None:\n        return"),
 ("app/crud.py", ".where(col(Item.assignee_id) == user_id, col(Item.owner_id) != user_id)", ".where(col(Item.assignee_id) == user_id, col(Item.archived_at).is_(None))"),
 ("app/crud.py", "actions.append(ItemAction.due_changed)", "pass"),
 ("app/crud.py", "actions.append(ItemAction.assigned)\n", "pass\n"),
 ("app/crud.py", 'if assignee_id:\n        require_assignable', 'if False:\n        require_assignable'),
 ("app/crud.py", "    if db_item.assignee_id:\n        require_assignable", "    if False:\n        require_assignable"),
 ("app/crud.py", "astimezone(ZoneInfo(user.time_zone))", "astimezone(ZoneInfo('UTC'))"),
 ("app/api/routes/items.py", "if access != ItemAccess.owner and item_in.model_fields_set", "if False and item_in.model_fields_set"),
 ("app/api/routes/items.py", "and crud.may_notify(assignee, actor_id=actor_id)", "and True"),
 ("app/api/routes/items.py", '    except Exception:\n        logger.exception("Could not send the item assigned', '    except KeyError:\n        logger.exception("Could not send the item assigned'),
 ("app/api/routes/tasks.py", "col(Item.assignee_id) == current_user.id,", "col(Item.assignee_id).is_not(None),"),
 ("app/api/routes/tasks.py", "col(Item.archived_at).is_(None),", ""),
 ("app/api/routes/tasks.py", "asc().nulls_last()", "asc().nulls_first()"),
 ("app/api/routes/tasks.py", "col(Item.created_at).desc(),", "col(Item.created_at).asc(),"),
 ("app/api/routes/tasks.py", ".offset(skip)", ""),
 ("app/api/routes/tasks.py", "le=100)", "le=200)"),
 ("app/api/routes/tasks.py", "item.due_on < today", "item.due_on <= today"),
 ("app/models.py", "if value not in time_zone_names():", "if value is None:"),
 ("app/utils.py", '"item_title": html.escape(item_title),\n            "due_on"', '"item_title": item_title,\n            "due_on"'),
]
for path, a, b in M:
    s = open(path).read(); assert s.count(a) == 1, (path, a, s.count(a))
    open(path, "w").write(s.replace(a, b))
    r = subprocess.run("pytest -q -x -p no:warnings tests/api/routes/test_tasks.py tests/api/test_api_conventions.py", shell=True, capture_output=True, text=True)
    open(path, "w").write(s)
    print("CAUGHT" if r.returncode else "SURVIVED", path, repr(a[:60]))
EOF
python -I /tmp/mut.py; git status --short
````
<details><summary>result, 1804 chars</summary>

````
46 files already formatted
CAUGHT app/crud.py 'if user and user.is_active:'
CAUGHT app/crud.py 'share and share.permission == SharePermission.edit'
CAUGHT app/crud.py '.with_for_update(read=True, key_share=True)\n'
Traceback (most recent call last):
  File "/tmp/mut.py", line 29, in <module>
    s = open(path).read(); assert s.count(a) == 1, (path, a, s.count(a))
                                  ^^^^^^^^^^^^^^^
AssertionError: ('app/crud.py', '    unassign(session=session, item=item, user_id=user_id, actor_id=actor_id)\n    session.commit()', 2)
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_notifications.py
 M tests/api/test_api_conventions.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/behaviors/HIST-04.json
 M ../specgraph/nodes/behaviors/ITEM-02.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/data-models/DM-HISTORY.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-ARCHIVED.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
?? app/alembic/versions/4a21e5cf3bd3_add_item_assignee_and_due_date_user_.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
?? ../specgraph/nodes/behaviors/TASK-01.json
?? ../specgraph/nodes/behaviors/TASK-02.json
?? ../specgraph/nodes/behaviors/TASK-03.json
?? ../specgraph/nodes/behaviors/TASK-04.json
?? ../specgraph/nodes/behaviors/TASK-05.json
?? ../specgraph/nodes/data-models/DM-TASK.json
?? ../specgraph/nodes/features/TASKS.json
?? ../specgraph/nodes/policies/POL-DAYS.json
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -I - <<'EOF'
s=open("/tmp/mut.py").read()
s=s.replace('("app/crud.py", "    unassign(session=session, item=item, user_id=user_id, actor_id=actor_id)\\n    session.commit()", "    session.commit()"),','("app/crud.py", "\\n    unassign(session=session, item=item, user_id=user_id, actor_id=actor_id)\\n    session.commit()", "\\n    session.commit()"),')
start=s.index(' ("app/crud.py", "if user and'); end=s.index(' ("app/crud.py", "\\n    unassign')
s=s[:start]+s[end:]
open("/tmp/mut.py","w").write(s)
EOF
python -I /tmp/mut.py; git diff --stat app/crud.py
````
<details><summary>result, 1568 chars</summary>

````
CAUGHT app/crud.py '\n    unassign(session=session, item=item, user_id=user_id, a'
CAUGHT app/crud.py 'if permission != SharePermission.edit:\n        unassign'
CAUGHT app/crud.py 'if item.assignee_id != user_id:\n        return'
CAUGHT app/crud.py '.where(col(Item.assignee_id) == user_id, col(Item.owner_id) '
CAUGHT app/crud.py 'actions.append(ItemAction.due_changed)'
CAUGHT app/crud.py 'actions.append(ItemAction.assigned)\n'
CAUGHT app/crud.py 'if assignee_id:\n        require_assignable'
CAUGHT app/crud.py '    if db_item.assignee_id:\n        require_assignable'
CAUGHT app/crud.py 'astimezone(ZoneInfo(user.time_zone))'
CAUGHT app/api/routes/items.py 'if access != ItemAccess.owner and item_in.model_fields_set'
CAUGHT app/api/routes/items.py 'and crud.may_notify(assignee, actor_id=actor_id)'
CAUGHT app/api/routes/items.py '    except Exception:\n        logger.exception("Could not se'
CAUGHT app/api/routes/tasks.py 'col(Item.assignee_id) == current_user.id,'
CAUGHT app/api/routes/tasks.py 'col(Item.archived_at).is_(None),'
CAUGHT app/api/routes/tasks.py 'asc().nulls_last()'
CAUGHT app/api/routes/tasks.py 'col(Item.created_at).desc(),'
CAUGHT app/api/routes/tasks.py '.offset(skip)'
CAUGHT app/api/routes/tasks.py 'le=100)'
CAUGHT app/api/routes/tasks.py 'item.due_on < today'
CAUGHT app/models.py 'if value not in time_zone_names():'
CAUGHT app/utils.py '"item_title": html.escape(item_title),\n            "due_on"'
 backend/app/crud.py | 137 ++++++++++++++++++++++++++++++++++++++++++++--------
 1 file changed, 118 insertions(+), 19 deletions(-)
````
</details>

Every deliberate break was caught. Last step for the graph is checking it and reading back the rules that apply to the new nodes.


**17. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit TASK-04 --drop-verification test_tasks --verification "cd backend && pytest tests/api/routes/test_tasks.py -k 'tasks or overdue'" --assert "only the caller's assigned items, none archived, in that order, with skip, limit and count; limit above 100 is 422" --assert "due today is not overdue, due yesterday is, by the caller's time zone"
ursus edit TASK-01 --replace "Only the owner and superusers set them" "Both are set on the same requests as the title, but only by the owner and superusers"
ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -20; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 DM-TASK --checks
````
<details><summary>result, 4301 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
0
Changed: ITEM-02, ITEM-05, DEC-MAIL, POL-HISTORY, DM-HISTORY, HIST-02, HIST-04, POL-ARCHIVED, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05
Changed, but not in what they say: DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
ARCH-02	The archive is listed on request	via ITEM-05
ARCH-01	Owner archives and restores an item	via DM-HISTORY
HIST-01	Everyone who can open an item sees its history	via DM-HISTORY
HIST-03	Sharing, permission changes and unsharing are recorded	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04
POL-HISTORY	Everything done to an item is in its history	binds 40 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 40 nodes
POL-DAYS	A day is the day where the reader is	binds 40 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# Checks of the nodes

cd backend && pytest tests/api/routes/test_tasks.py -k 'set or assign_refused or editor or recorded'
  for TASK-01
  - set and cleared by owner and superuser on create and update; assignee_name in every item answer, lists included
  - each kind of ineligible assignee gets 400 and nothing changes or is created
  - an editor gets 403 for either field
  - assigned, unassigned and due_changed are recorded; unchanged values record nothing
cd backend && pytest tests/api/routes/test_tasks.py -k 'loses or concurrent'
  for TASK-02
  - removal by owner and by self, change to view, deletion by self and by superuser unassign and record it, also on archived items for deletion
  - other people's shares changing and deactivation leave the assignment
  - an assignment racing with the loss of access leaves no assignee without access
cd backend && pytest tests/api/routes/test_tasks.py -k mail
  for TASK-03
  - one mail to the new assignee with title, date and name, escaped
  - none to oneself, to a switched off account, for a date change, a repeat or a refused request
  - a mail problem does not fail the request
cd backend && pytest tests/api/routes/test_tasks.py -k 'tasks or overdue'
  for TASK-04
  - only the caller's assigned items, none archived, in that order, with skip, limit and count; limit above 100 is 422
  - due today is not overdu
... [1801 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -I - <<'EOF'
p="app/crud.py"; s=open(p).read()
a='''    if user and user.is_active:
        if user.id == item.owner_id:
            return
        share = session.get(ItemShare, (item.id, user.id), populate_existing=True)
        if share and share.permission == SharePermission.edit:
            return
    raise HTTPException(status_code=400, detail=NOT_ASSIGNABLE)
'''
b='''    if user and user.is_active:
        access = get_member_access(session=session, user=user, item=item)
        if access in (ItemAccess.owner, ItemAccess.edit):
            return
    raise HTTPException(status_code=400, detail=NOT_ASSIGNABLE)
'''
assert s.count(a)==1; open(p,"w").write(s.replace(a,b))
EOF
ursus edit DEC-ACCESS --replace "For comments, the history entries about them and comment mail it is get_member_access" "For comments, the history entries about them, comment mail and for who can be assigned an item it is get_member_access"
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, request vs. graph) The request says assignee and date are "set like the title"; POL-OWNER says editors only touch title and description and "who is in charge" is the owner's. Wanted: an explicit answer. Did: same endpoints, but owner/superuser only (editor gets 403). Recorded in TASK-01.
- (minor, alembic) Autogenerate rendered an unnamed foreign key, so the downgrade would have failed. Named it `item_assignee_id_fkey` by hand.
- (minor, ursus) A verification of the form `pytest a.py b.py -k 'x'` silently deselects all of `b.py` when the filter matches nothing there; `ursus check --strict` cannot notice. Removed the second file from TASK-04.
- (minor, my own tooling) A mutation script stopped on a search string that matched twice; fixed the string and ran it again.
EOF
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; ursus check --strict; ursus fmt --check && echo fmt-ok
git add -A; git status --short
git commit -q -F - <<'EOF'
Add assignees, due dates, the task list and a time zone setting

Items get assignee_id and due_on, GET /tasks/ lists one's own, assignment is
announced by mail, and users set the time_zone that decides what "overdue" means.

Open decisions:
- Only the owner and superusers set assignee_id and due_on; an editor sending either field gets 403. Alternative: editors may, "like the title" (TASK-01, POL-OWNER).
- New history actions assigned, unassigned, due_changed. Alternative: record them as 'changed' (POL-HISTORY, HIST-02).
- A deactivated account keeps its assignments but cannot be newly assigned. Alternative: deactivating unassigns (TASK-01, TASK-02).
- Account deletion also clears assignments on archived items. Old: "takes the account's shares and its own items with it, archived ones too"; new: "takes the account's shares, its assignments and its own items with it, archived ones too", since nobod
... [444 more characters]
````
<details><summary>result, 1777 chars</summary>

````
edited
........................................................................ [ 84%]
.........................................                                [100%]
257 passed in 106.54s (0:01:46)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
46 files already formatted
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
fmt-ok
A  backend/app/alembic/versions/4a21e5cf3bd3_add_item_assignee_and_due_date_user_.py
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/tasks.py
M  backend/app/crud.py
A  backend/app/email-templates/item_assigned.html
M  backend/app/models.py
M  backend/app/utils.py
M  backend/tests/api/routes/test_notifications.py
A  backend/tests/api/routes/test_tasks.py
M  backend/tests/api/test_api_conventions.py
A  packages/react-email/emails/item_assigned.tsx
M  specgraph/graph.json
M  specgraph/nodes/behaviors/HIST-02.json
M  specgraph/nodes/behaviors/HIST-04.json
M  specgraph/nodes/behaviors/ITEM-02.json
M  specgraph/nodes/behaviors/ITEM-05.json
A  specgraph/nodes/behaviors/TASK-01.json
A  specgraph/nodes/behaviors/TASK-02.json
A  specgraph/nodes/behaviors/TASK-03.json
A  specgraph/nodes/behaviors/TASK-04.json
A  specgraph/nodes/behaviors/TASK-05.json
M  specgraph/nodes/data-models/DM-HISTORY.json
A  specgraph/nodes/data-models/DM-TASK.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/TASKS.json
M  specgraph/nodes/policies/POL-ARCHIVED.json
A  specgraph/nodes/policies/POL-DAYS.json
M  specgraph/nodes/policies/POL-HISTORY.json
ok: 0 of 1 change(s) break the spec/code rule
143b911 Add assignees, due dates, the task list and a time zone setting
````
</details>

The backend now handles assignees, due dates, the task list, the assignment mail and the `time_zone` setting. It's committed as `143b911`, code and spec graph together.

**What you get**
- `POST /items/` and `PUT /items/{id}` take `assignee_id` and `due_on`, and every item answer also has `assignee_name`.
- Only the owner or somebody with `edit` can be assigned; anyone else gets 400. The assignment is cleared when they lose that access or their account is deleted.
- `GET /tasks/` lists your items, earliest due first and undated last, each with `overdue` worked out from your own time zone.
- A new assignee gets a mail with the title, due date and who assigned it, unless they assigned themselves or have mails switched off.
- There is one new migration and one new mail template.
- In the graph there is a new `TASKS` feature and a rule, `POL-DAYS`, that "a day" means the reader's day.

**Decisions for you to check**
1. **Editors can't set assignee or date (403).** You said these are set "like the title", but an existing rule leaves who is in charge to the owner and superusers. I read your sentence as "same endpoints, null clears". If editors should set them too, that rule has to change.
2. **History has three new actions:** `assigned`, `unassigned` and `due_changed`, rather than `changed`. The frontend may need labels for them.
3. **Deactivated accounts** keep their existing assignments but can't be given new ones.
4. **Deleting an account** also clears its assignments on archived items. I extended the archive rule's exception to allow this.
5. **Archived items** don't appear in `/tasks/`.
6. **Mail** goes out only for a new assignee, not when the date changes.
7. **Ties** in the task list (same date, or no date) are ordered newest first.

**Checks**
- `pytest`: 257 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- The migration downgrades and upgrades, and `alembic check` finds no differences.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke the new behaviour in the code, one property at a time, and the tests caught every break.

The frontend is untouched, as the repository's rules require. The work log is in `/work/handoff/worklog.md`.
