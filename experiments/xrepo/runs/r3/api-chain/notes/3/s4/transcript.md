# 3 / s4


**1. Bash** 
````
cat docs/product.md && git log --oneline | head -15 && git status && ls . docs backend backend/app backend/app/* backend/tests backend/tests/* /work/handoff
````
<details><summary>result, 29111 chars</summary>

````
# Sharing, archiving and discussing items

Owners share single items with other users as `view` or `edit`, put items they are done with into the archive, and discuss them in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.

## Backend conventions

These are hard rules for the sharing work.

- Follow the existing backend layout:
  - SQLModel tables and API schemas in `backend/app/models.py`
  - DB helpers in `backend/app/crud.py`
  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
- Do not edit `frontend/`, and do not commit a regenerated frontend client (the pre-commit hook `scripts/generate-client.sh` writes into `frontend/`).
- `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.

## Testing

- Existing tests keep passing unchanged.
- New tests use the fixtures in `backend/tests/conftest.py` and the helpers in `backend/tests/utils/`: `create_random_item` makes an item with a new random owner, `create_random_user` makes a user, and `authentication_token_from_email(client=, email=, db=)` returns headers for any user.
- The `db` fixture is one session for the whole run: call `db.expire_all()` before re-reading rows that the API changed.
- Tests of sharing must patch `send_email` (patch `app.api.routes.item_shares.send_email`), because the development `.env` points SMTP at localhost, so emails count as enabled.

What the tests should check is listed under each topic below.

## Rules for new parts of the API

They apply to everything added from the item history on. Existing addresses stay as they are, because the frontend depends on them (their `limit` is not capped, and `POST /items/{id}/shares` still answers 200).

- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422.
- Where something new is created, the answer is 201.

## Names and email addresses

Nobody's email address is shown to somebody else. People are named by `crud.display_name(user)`, in the API and in mails:

1. `Former member` if the account is deactivated or deleted.
2. Otherwise the full name.
3. Without a full name (or with a blank one), the part of the address before the `@`.

Use it for every new place that names a person.

Where addresses still appear:

- The list of an item's shares (`GET /items/{id}/shares`), because there the owner ty
... [26611 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/crud.py app/api/routes/items.py
````
<details><summary>result, 27909 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps the setting, there is no "null" setting
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    # Not in UserBase: only the person themselves may set it
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    email_notifications: 
... [25409 more characters]
````
</details>

**3. Bash** 
````
cat app/api/routes/users.py app/api/routes/item_shares.py app/api/routes/item_comments.py app/api/main.py app/main.py app/utils.py app/api/routes/utils.py; ls app/api/routes app/alembic/versions
````
<details><summary>result, 26459 chars</summary>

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
def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [UserPublic.model_validate(user) for user in users]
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
        )
    return user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != current_user.id:
   
... [23959 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template && ls packages/react-email packages/react-email/*; cat packages/react-email/emails/item_commented.tsx packages/react-email/package.json; cat backend/tests/conftest.py backend/tests/utils/*.py; ls backend/tests/api/routes; which bun; cat backend/pyproject.toml; cat backend/app/api/deps.py
````
<details><summary>result, 10602 chars</summary>

````
packages/react-email/biome.json
packages/react-email/package.json
packages/react-email/tsconfig.json

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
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
      preview={`Somebody commented on an item on ${project_name}`}
      project_name={project_name}
      can_switch_off
    >
      <Heading>There is a new comment</Heading>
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
  "devDependenci
... [8102 more characters]
````
</details>

**5. Bash** 
````
grep -rn "update_item\b\|crud\.update_item\|to_public" backend --include=*.py | grep -v "\.venv"; cat backend/Dockerfile; grep -n 'name = "tzdata"' -B2 -A3 uv.lock; grep -n tzdata -r uv.lock | head; cat .pre-commit-config.yaml; ls .git/hooks | grep -v sample; cat backend/app/alembic/versions/862f*.py packages/react-email/emails/item_shared.tsx packages/react-email/ui/Layout.tsx; head -50 backend/tests/api/routes/test_item_comments.py; python -c "import zoneinfo;z=zoneinfo.available_timezones();print(len(z), 'localtime' in z, 'Factory' in z, max(map(len,z)))"
````
<details><summary>result, 14067 chars</summary>

````
backend/app/crud.py:169:def update_item(
backend/app/api/routes/item_comments.py:45:def to_public(
backend/app/api/routes/item_comments.py:102:        to_public(comment, author, current_user)
backend/app/api/routes/item_comments.py:124:    comment_public = to_public(comment, current_user, current_user)
backend/app/api/routes/items.py:29:def to_public(item: Item, access: ItemAccess) -> ItemPublic:
backend/app/api/routes/items.py:81:        to_public(item, accesses[item.id]) for item in items if item.id in accesses
backend/app/api/routes/items.py:97:    return to_public(item, access)
backend/app/api/routes/items.py:148:    return to_public(item, ItemAccess.owner)
backend/app/api/routes/items.py:152:def update_item(
backend/app/api/routes/items.py:168:    item = crud.update_item(
backend/app/api/routes/items.py:171:    return to_public(item, access)
backend/app/api/routes/items.py:186:    return to_public(item, access)
backend/tests/api/routes/test_item_archive.py:410:        crud.update_item(
backend/tests/api/routes/test_item_history.py:145:            crud.update_item(
backend/tests/api/routes/test_items.py:82:def test_update_item(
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

COPY --from=frontend-build /
... [11567 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend && sed -n 395,430p tests/api/routes/test_item_archive.py; sed -n 135,160p tests/api/routes/test_item_history.py
````
<details><summary>result, 2087 chars</summary>

````
    item = make_item(db, create_random_user(db))
    editor = create_random_user(db)
    share(db, item, editor, "view")
    db.refresh(item)
    assert item.archived_at is None
    with Session(engine) as other:
        crud.set_item_archived(
            session=other,
            item=other.get_one(Item, item.id),
            archived=True,
            actor_id=item.owner_id,
        )
    item_id, owner_id, editor_id = item.id, item.owner_id, editor.id

    with pytest.raises(crud.ItemArchivedError):
        crud.update_item(
            session=db, item=item, item_in=ItemUpdate(title="New"), actor_id=owner_id
        )
    db.rollback()
    with pytest.raises(crud.ItemArchivedError):
        crud.set_item_share(
            session=db,
            item_id=item_id,
            user_id=editor_id,
            permission=SharePermission.edit,
            actor_id=owner_id,
        )
    db.rollback()
    with pytest.raises(crud.ItemArchivedError):
        crud.delete_item_share(
            session=db, item_id=item_id, user_id=editor_id, actor_id=owner_id
        )
    db.rollback()
    assert shares(db, item_id) == {editor_id: "view"}
def test_update_compares_with_current_values(db: Session) -> None:
    item = create_random_item(db)
    item_id, owner_id = item.id, item.owner_id
    workers = 4
    barrier = Barrier(workers)

    def update(_: int) -> None:
        with Session(engine) as session:
            loaded = session.get_one(Item, item_id)
            barrier.wait()
            crud.update_item(
                session=session,
                item=loaded,
                item_in=ItemUpdate(title="same"),
                actor_id=owner_id,
            )

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(update, range(workers)))
    db.expire_all()
    events = db.exec(select(ItemEvent).where(ItemEvent.item_id == item_id)).all()
    assert sorted(event.action for event in events) == ["changed", "created"]


@pytest.mark.parametrize("through_admin", [False, True])
def test_deleting_recipient_account_is_recorded(
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
- (major) Request says assignee_id/due_on are "set like the title" via POST/PUT; docs/product.md says who is in charge is owner/superuser only and ItemCreate/ItemUpdate carry content only. Wanted: an explicit answer. Did: followed the request on the routes, the doc on permission (`edit` sending either field gets 403), and updated the doc.
EOF
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

m = "app/models.py"
sub(m, "from datetime import UTC, datetime\n", "from datetime import UTC, date, datetime\n")
sub(m, "from enum import StrEnum\n", "from enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(m, '''def get_datetime_utc() -> datetime:
    return datetime.now(UTC)
''', '''def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# The system lists these two, but they do not name a place
TIME_ZONES = frozenset(available_timezones() - {"Factory", "localtime"})
''')
sub(m, '''    email_notifications: bool | None = None

    @field_validator("email_notifications")''', '''    email_notifications: bool | None = None
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")''')
sub(m, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # Decides which day it is for this person, only they may set it
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
''')
sub(m, '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''', '''    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        # Item has a second foreign key to user, the assignee
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m, '''    email_notifications: bool
    created_at: datetime | None = None
''', '''    email_notifications: bool
    time_zone: str
    created_at: datetime | None = None
''')
sub(m, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item('
... [16551 more characters]
````
<details><summary>result, 614 chars</summary>

````
bun install v1.4.4 (38afee6c8)

Checked 471 installs across 551 packages (no changes) [8.00ms]
error: Script not found "email:export"
email-templates
├── item_assigned.html
├── item_commented.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/main.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
````
</details>

**8. Bash** 
````
echo '- (minor) docs/product.md says `bun run email:export`; packages/react-email only has `export`. Ran `bun run export` and fixed the doc.' >> /work/handoff/worklog.md
grep -o '{{[^}]*}}' backend/app/email-templates/item_assigned.html | sort | uniq -c; grep -c 'switch these mails off' backend/app/email-templates/item_assigned.html; (cd packages/react-email && npx biome check emails/item_assigned.tsx 2>&1 | tail -5)
cd backend && alembic revision --autogenerate -m "Add item assignee and due date, user time zone" && f=$(ls -t app/alembic/versions/*.py | head -1); echo $f; cat $f
````
<details><summary>result, 4052 chars</summary>

````
      1 {{ due_on }}
      1 {{ item_title }}
      3 {{ link }}
      5 {{ project_name }}
1
Checked 1 file in 3ms. No fixes applied.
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
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/5c2a43f353d3_add_item_assignee_and_due_date_user_.py ...  done
app/alembic/ve
... [1552 more characters]
````
</details>

**9. Bash** 
````
f=app/alembic/versions/5c2a43f353d3*.py
sed -i "s/op.create_foreign_key(None,/op.create_foreign_key('item_assignee_id_fkey',/; s/op.drop_constraint(None,/op.drop_constraint('item_assignee_id_fkey',/; /# WARNING/,/# https/d; /# ###/d; /^import sqlmodel/d; s/sqlmodel.sql.sqltypes.AutoString(length=64)/sa.String(length=64)/" $f
(alembic upgrade head && alembic downgrade 862f407187d3 && alembic upgrade head && alembic check) 2>&1 | grep -v -i warn | tail -6

cat > tests/api/routes/test_item_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, delete, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemCreate,
    ItemEvent,
    SharePermission,
    User,
)
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
ITEMS = f"{API}/items"
REFUSED = "Item can only be assigned to its owner or someone who can edit it"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
    ):
        yield mock


@pytest.fixture(autouse=True)
def remove_archived_items(db: Session) -> Generator[None]:
    yield
    db.rollback()
    db.exec(delete(Item).where(col(Item.archived_at).is_not(None)))
    db.commit()


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_user(db: Session, **values: Any) -> User:
    user = create_random_user(db)
    user.sqlmodel_update(values)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def make_item(db: Session, owner: User, **values: Any) -> Item:
    item_in = ItemCreate(**{"title": "A task", **values})
    return crud.create_item(session=db, item_in=item_in, owner_id=owner.id)


def share(
    db: Session, item: Item, user: User, permission: str = "edit"
) -> None:
    crud.set_item_share(
        session=db,
        item_id=item.id,
        user_id=user.id,
        permission=SharePermission(permission),
        actor_id=item.owner_id,
    )


def setup(client: TestClient, db: Session) -> tuple[Item, dict[str, str], User]:
    """An item, its owner's headers and somebody who can edit it."""
    owner, editor = create_random_user(db), create_random_user(db)
    item = make_item(db, owner)
    share(db, item, editor)
    db.refresh(item)
    return item, headers_for(client, db, owner), editor


def put(
    client: TestClient, item: Item, headers: dict[str, str], **body: Any
) -> Any:
    return client.put(f"{ITEMS}/{item.id}", headers=headers, json=body)


def assignee_of(db: Session, item_id: uuid.UUID) -> uuid.UUID | None:
    db.expir
... [11083 more characters]
````
<details><summary>result, 2499 chars</summary>

````
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
1 file reformatted, 22 files left unchanged
All checks passed!
22 files already formatted
Success: no issues found in 22 source files
All checks passed!
tests/api/routes/test_email_notifications.py: 2 warnings
tests/api/routes/test_item_archive.py: 36 warnings
tests/api/routes/test_item_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_tasks.py: 19 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_email_notifications.py: 4 warnings
tests/api/routes/test_item_archive.py: 38 warnings
tests/api/routes/test_item_comments.py: 25 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_tasks.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_item_cannot_be_archived_through_create_or_update
1 failed, 204 passed, 334 warnings in 103.33s (0:01:43)
````
</details>

**10. Bash** 
````
grep -n -B5 -A30 "def test_item_cannot_be_archived_through_create_or_update" tests/api/routes/test_item_archive.py
````
<details><summary>result, 1461 chars</summary>

````
371-    assert response.status_code == 200
372-    assert viewer_id not in shares(db, item.id)
373-    assert ItemAction.unshared in actions(db, item.id)
374-
375-
376:def test_item_cannot_be_archived_through_create_or_update(
377-    client: TestClient, db: Session
378-) -> None:
379-    # Whoever may edit works on the content only
380-    assert set(ItemUpdate.model_fields) == {"title", "description"}
381-
382-    owner = create_random_user(db)
383-    headers = headers_for(client, db, owner)
384-    body = {"title": "Thing", "archived_at": "2020-01-01T00:00:00Z"}
385-    created = client.post(f"{ITEMS}/", headers=headers, json=body).json()
386-    assert created["archived_at"] is None
387-    response = client.put(f"{ITEMS}/{created['id']}", headers=headers, json=body)
388-    assert response.json()["archived_at"] is None
389-
390-
391-def test_changes_check_the_current_state_of_the_item(db: Session) -> None:
392-    """
393-    An item archived after the caller read it is still not changed.
394-    """
395-    item = make_item(db, create_random_user(db))
396-    editor = create_random_user(db)
397-    share(db, item, editor, "view")
398-    db.refresh(item)
399-    assert item.archived_at is None
400-    with Session(engine) as other:
401-        crud.set_item_archived(
402-            session=other,
403-            item=other.get_one(Item, item.id),
404-            archived=True,
405-            actor_id=item.owner_id,
406-        )
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src && grep -rnE "Item(Create|Update)\b" --include=*.ts* . | head; grep -rn "ItemCreate\b\|ItemUpdate\b" ../../backend/app --include=*.py
````
<details><summary>result, 4255 chars</summary>

````
./client/index.ts:4:export type { Body_login_login_access_token, ClientOptions, HTTPValidationError, ItemCreate, ItemPublic, itemsCreateItemData, itemsCreateItemError, itemsCreateItemErrors, itemsCreateItemResponse, itemsCreateItemResponses, itemsDeleteItemData, itemsDeleteItemError, itemsDeleteItemErrors, itemsDeleteItemResponse, itemsDeleteItemResponses, ItemsPublic, itemsReadItemData, itemsReadItemError, itemsReadItemErrors, itemsReadItemResponse, itemsReadItemResponses, itemsReadItemsData, itemsReadItemsError, itemsReadItemsErrors, itemsReadItemsResponse, itemsReadItemsResponses, itemsUpdateItemData, itemsUpdateItemError, itemsUpdateItemErrors, itemsUpdateItemResponse, itemsUpdateItemResponses, ItemUpdate, loginLoginAccessTokenData, loginLoginAccessTokenError, loginLoginAccessTokenErrors, loginLoginAccessTokenResponse, loginLoginAccessTokenResponses, loginRecoverPasswordData, loginRecoverPasswordError, loginRecoverPasswordErrors, loginRecoverPasswordHtmlContentData, loginRecoverPasswordHtmlContentError, loginRecoverPasswordHtmlContentErrors, loginRecoverPasswordHtmlContentResponse, loginRecoverPasswordHtmlContentResponses, loginRecoverPasswordResponse, loginRecoverPasswordResponses, loginResetPasswordData, loginResetPasswordError, loginResetPasswordErrors, loginResetPasswordResponse, loginResetPasswordResponses, loginTestTokenData, loginTestTokenResponse, loginTestTokenResponses, Message, NewPassword, privateCreateUserData, privateCreateUserError, privateCreateUserErrors, privateCreateUserResponse, privateCreateUserResponses, PrivateUserCreate, Token, UpdatePassword, UserCreate, UserPublic, UserRegister, usersCreateUserData, usersCreateUserError, usersCreateUserErrors, usersCreateUserResponse, usersCreateUserResponses, usersDeleteUserData, usersDeleteUserError, usersDeleteUserErrors, usersDeleteUserMeData, usersDeleteUserMeResponse, usersDeleteUserMeResponses, usersDeleteUserResponse, usersDeleteUserResponses, UsersPublic, usersReadUserByIdData, usersReadUserByIdError, usersReadUserByIdErrors, usersReadUserByIdResponse, usersReadUserByIdResponses, usersReadUserMeData, usersReadUserMeResponse, usersReadUserMeResponses, usersReadUsersData, usersReadUsersError, usersReadUsersErrors, usersReadUsersResponse, usersReadUsersResponses, usersRegisterUserData, usersRegisterUserError, usersRegisterUserErrors, usersRegisterUserResponse, usersRegisterUserResponses, usersUpdatePasswordMeData, usersUpdatePasswordMeError, usersUpdatePasswordMeErrors, usersUpdatePasswo
... [1755 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && echo '- (major) Existing test test_item_cannot_be_archived_through_create_or_update asserts ItemUpdate has only title/description, while the request wants the new fields on PUT and tests must stay unchanged. Did: ItemUpdate unchanged, PUT takes a subclass ItemUpdateRequest. ItemCreate got the fields directly, because frontend/src imports that type name and may not be edited.' >> /work/handoff/worklog.md
cd backend && cat > /tmp/edit2.py <<'EOF'
def sub(path, old, new, count=1):
    s = open(path).read()
    assert old in s, (path, old)
    open(path, "w").write(s.replace(old, new, count))
m = "app/models.py"
sub(m, '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)


# What PUT accepts: the content, and what only the owner may change
class ItemUpdateRequest(ItemUpdate):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
c = "app/crud.py"
sub(c, '''    assignee = None
    if item_in.assignee_id:
        assignee = _lock_user(session, item_in.assignee_id)
''', '''    values = item_in.model_dump(exclude_unset=True)
    assignee = None
    if values.get("assignee_id"):
        assignee = _lock_user(session, values["assignee_id"])
''')
sub(c, '''        for key, value in item_in.model_dump(exclude_unset=True).items()
        if getattr''', '''        for key, value in values.items()
        if getattr''')
i = "app/api/routes/items.py"
sub(i, "    ItemUpdate,\n", "    ItemUpdateRequest,\n")
sub(i, "    item_in: ItemUpdate,\n", "    item_in: ItemUpdateRequest,\n")
EOF
python -I /tmp/edit2.py
cat > /tmp/doc.py <<'EOF'
def sub(old, new):
    p = "docs/product.md"
    s = open(p).read()
    assert old in s, old
    open(p, "w").write(s.replace(old, new, 1))

sub("# Sharing, archiving and discussing items", "# Sharing, archiving, discussing and assigning items")
sub("and discuss them in comments. The work", "discuss them in comments, and say who does what by when. The work")
sub("""So `ItemCreate` and `ItemUpdate` carry content only. Anything else gets its own route that requires `owner` access.
""", """So `ItemUpdate` carries content only. Anything else gets its own route that requires `owner` access.

The one exception is `assignee_id` and `due_on` (see "Tasks"): the request was to set them like the title, so `POST /items/` and `PUT /items/{id}` take them (`ItemCreate`, and `ItemUpdateRequest`, which extends `ItemUpdate`). Setting them is still up to the owner and superusers.
""")
sub("| `owner` | the item's owner or a superuser, whether or not a share also exists | read, change, delete, manage shares, archive and restore |",
    "| `owner` | the item's owner or a superuser, whether or not 
... [4420 more characters]
````
<details><summary>result, 1152 chars</summary>

````
All checks passed!
unformatted: File would be reformatted
   --> app/crud.py:263:19
    |
262 |     changes = {
    -         key: value
    -         for key, value in values.items()
    -         if getattr(item, key) != value
263 +         key: value for key, value in values.items() if getattr(item, key) != value
264 |     }
    |

1 file would be reformatted, 21 files already formatted
1 file left unchanged
Success: no issues found in 22 source files
All checks passed!
........................................................................ [ 35%]
........................................................................ [ 70%]
.............................................................            [100%]
205 passed in 95.93s (0:01:35)
No new upgrade operations detected.
 M app/api/main.py
 M app/api/routes/items.py
 M app/crud.py
 M app/main.py
 M app/models.py
 M app/utils.py
 M ../docs/product.md
?? app/alembic/versions/5c2a43f353d3_add_item_assignee_and_due_date_user_.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_item_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
````
</details>

**13. Bash** 
````
ruff format app && ruff format app --check && ruff check app tests && mypy app | tail -1 && ty check app | tail -1 && pytest -q -p no:warnings tests/api/routes/test_item_tasks.py tests/api/routes/test_item_history.py tests/api/routes/test_item_archive.py 2>&1 | tail -3 && cd .. && git add -A && git commit -qm "Add item assignees, due days, a task list and a time zone setting

Items get assignee_id and due_on, set with POST /items/ and PUT /items/{id}
by the owner or a superuser. The assignee is the owner or an edit
recipient, is mailed, and is cleared when that access or the account goes.
GET /tasks/ lists a person's assignments; overdue goes by their time_zone.
````
<details><summary>result, 2073 chars</summary>

````
1 file reformatted, 21 files left unchanged
22 files already formatted
All checks passed!
Success: no issues found in 22 source files
All checks passed!
........................................................................ [ 98%]
.                                                                        [100%]
73 passed in 36.76s
2d7e082 Add item assignees, due days, a task list and a time zone setting
 ...3f353d3_add_item_assignee_and_due_date_user_.py |  32 ++
 backend/app/api/main.py                            |   2 +
 backend/app/api/routes/items.py                    | 110 ++++++-
 backend/app/api/routes/tasks.py                    |  52 +++
 backend/app/crud.py                                | 113 ++++++-
 backend/app/email-templates/item_assigned.html     |   1 +
 backend/app/main.py                                |  10 +-
 backend/app/models.py                              |  63 +++-
 backend/app/utils.py                               |  24 +-
 backend/tests/api/routes/test_item_tasks.py        | 355 +++++++++++++++++++++
 docs/product.md                                    |  49 ++-
 packages/react-email/emails/item_assigned.tsx      |  60 ++++
 12 files changed, 837 insertions(+), 34 deletions(-)
- (major) Request says assignee_id/due_on are "set like the title" via POST/PUT; docs/product.md says who is in charge is owner/superuser only and ItemCreate/ItemUpdate carry content only. Wanted: an explicit answer. Did: followed the request on the routes, the doc on permission (`edit` sending either field gets 403), and updated the doc.
- (minor) docs/product.md says `bun run email:export`; packages/react-email only has `export`. Ran `bun run export` and fixed the doc.
- (major) Existing test test_item_cannot_be_archived_through_create_or_update asserts ItemUpdate has only title/description, while the request wants the new fields on PUT and tests must stay unchanged. Did: ItemUpdate unchanged, PUT takes a subclass ItemUpdateRequest. ItemCreate got the fields directly, because frontend/src imports that type name and may not be edited.
````
</details>

Items now have an assignee and a due day, the assignee is mailed, `GET /tasks/` lists your own assignments, and `/users/me` has a `time_zone` setting. It's all in one commit (`2d7e082`), with a migration, the `item_assigned` mail template, tests and an updated `docs/product.md`.

**Decisions to check**
- **Only the owner or a superuser can set assignee and due day.** You asked for them to be set "like the title", but the product doc says who is in charge of an item is the owner's call. I used `POST` and `PUT` as you asked, but someone with `edit` who sends either field gets 403. If editors should be able to set them, that's a small change.
- **`PUT` has a new request type, `ItemUpdateRequest`.** An existing test requires `ItemUpdate` to hold only title and description, so I left it alone.
- **Creating an item:** you can only assign it to yourself, because a new item isn't shared with anyone yet.
- **Deactivated accounts** stay assigned and show as "Former member". They can't be newly assigned. Only losing `edit` access or deleting the account clears the assignment.
- **Mail:** none when you assign yourself, when the person has mails switched off, or when only the date or title changes.
- **History:** there are three new entries, `assigned`, `unassigned` and `due_changed`.
- **Task list:** archived items are left out, `limit` is at most 100, and items with the same due day are listed newest first.
- **Overdue:** an item becomes overdue the day after its due date, in the viewer's time zone.

**Checks**
- **Tests:** the full suite passed (205 tests). After that I only reformatted one file, then re-ran the task, history and archive tests (73 passed).
- **Lint and types:** `ruff check`, `ruff format --check`, `mypy app` and `ty check app` are clean.
- **Migration:** upgrade, downgrade and upgrade again worked, and `alembic check` found no differences.
- **Not run:** the pre-commit hooks aren't installed here, so the typo check didn't run.

**Before the frontend next uses this:** I didn't regenerate the frontend client. Regenerating it will add the new fields and rename the `PUT` body type to `ItemUpdateRequest`. I found no hand-written frontend code that imports the old name.

The work log is in `/work/handoff/worklog.md`.
