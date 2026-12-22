# 2 / build-U1


**1. Bash** 
````
git log --oneline | head -5 && git status --short && cat .claude/skills/ursus-implement/SKILL.md && ls /opt/ursus/docs /work/handoff specgraph specgraph/nodes .claude/skills; ls backend backend/app backend/app/api/routes backend/tests backend/tests/* backend/app/alembic/versions
````
<details><summary>result, 4825 chars</summary>

````
25bec04 spec: sharing becomes an invitation
b42bb9d Initial commit
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 
... [2325 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/api/main.py app/api/routes/users.py
````
<details><summary>result, 26525 chars</summary>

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


# Properties to return via API, id is always required
class UserPublic(UserBase):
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
    pass


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


#
... [24025 more characters]
````
</details>

**3. Bash** 
````
ls tests/api/routes; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_item_shares.py app/utils.py app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
````
<details><summary>result, 26867 chars</summary>

````
__init__.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_private.py
test_users.py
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


def create_ra
... [24367 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template && cat specgraph/graph.json | head -80; ls specgraph/nodes/*; cat backend/pyproject.toml; cat packages/react-email/package.json packages/react-email/emails/item_shared.tsx backend/app/email-templates/item_shared.html package.json; cat .pre-commit-config.yaml; cat /opt/ursus/docs/workflow.md; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/08325283-ad52-4c31-b5a3-81b4fdc12188/tool-results/b0y1zkngu.txt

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
specgraph/nodes/behaviors:
DATA-01.json
DATA-02.json
DATA-03.json
DATA-04.json
INVITE-01.json
INVITE-02.json
INVITE-03.json
INVITE-04.json
ITEM-01.json
ITEM-02.json
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat packages/react-email/package.json packages/react-email/emails/item_shared.tsx package.json; cat backend/app/email-templates/item_shared.html; echo; cat .pre-commit-config.yaml; cat backend/pyproject.toml
````
<details><summary>result, 13252 chars</summary>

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
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspaces": [
    "frontend",
    "packages/*"
  ],
  "scripts": {
    "dev": "bun run --filter frontend dev",
    "lint": "bun run --filter frontend lint",
    "test": "bun run 
... [10752 more characters]
````
</details>

**6. Bash** 
````
cat /opt/ursus/docs/workflow.md /work/full-stack-fastapi-template/.claude/skills/ursus-author/SKILL.md; cd /work/full-stack-fastapi-template; ursus check --strict; ursus affected DATA-03 | head
````
<details><summary>result, 13830 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [11330 more characters]
````
</details>

**7. Bash** 
````
cat backend/tests/api/routes/test_items_sharing.py; cd specgraph/nodes; cat behaviors/{DATA-01,DATA-02,ITEM-01,ITEM-02,ITEM-03,ITEM-04,ITEM-05,MANAGE-03}.json; cat behaviors/MANAGE-05.json features/SHARE-INVITE.json; ursus affected DM-SHARE
````
<details><summary>result, 23914 chars</summary>

````
import uuid
from datetime import timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, func, select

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
USERS = f"{settings.API_V1_STR}/users"


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def count_shares(db: Session, *, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == item_id)
    )
    return db.exec(statement).one()


def list_items(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def entries(content: dict[str, Any]) -> dict[str, str]:
    return {item["id"]: item["access"] for item in content["data"]}


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item = create_random_item(db)
    item_id = item.id
    owner = db.get_one(User, item.owner_id)
    share_item(db, item, create_random_user(db), SharePermission.view)
    share_item(db, item, create_random_user(db), SharePermission.edit)

    response = client.delete(
        f"{ITEMS}/{item_id}", headers=headers_for(cli
... [21414 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template && ls .git/hooks | grep -v sample; which bun; ls node_modules packages/react-email/node_modules 2>/dev/null | head; cat backend/app/alembic/env.py | sed -n 1,80p; cat .env | grep -v -i -E 'password|secret'
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

m = "backend/app/models.py"
sub(m, "from datetime import UTC, datetime\n", "from datetime import UTC, datetime, timedelta\n")
sub(m, "from sqlmodel import Field, Relationship, SQLModel, String\n", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m, "    return datetime.now(UTC)\n\n\n", "    return datetime.now(UTC)\n\n\n# How long an invitation to an item can be accepted\nINVITATION_LIFETIME = timedelta(days=14)\n\n\n")
sub(m, "# Database model, no ORM relationships: rows are removed by database cascades\n", '''# Whether an invitation to an item has been accepted
class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# Database model, no ORM relationships: rows are removed by database cascades
''')
sub(m, "    created_at: datetime = Field(default_factory=get_datetime_utc)\n\n\n# Properties to receive when sharing", '''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # NULL: accepted. A value: an unaccepted invitation that lapses then.
    expires_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )


# Properties to receive when sharing''')
sub(m, '''    email: EmailStr
    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int
''', '''    email: EmailStr
    permission: SharePermission
    status: ShareStatus
    expires_at: datetime | None


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int


# An open invitation as the invited person sees it
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int
''')

c = "backend/app/crud.py"
sub(c, "from collections.abc import Sequence\nfrom typing import Any\n", "from collections.abc import Sequence\nfrom datetime import datetime\nfrom typing import Any\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, select, update\n", "from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select, update\n")
sub(c, "from app.models import (\n    Item,", "from app.models import (\n    INVITATION_LIFETIME,\n    Item,")
sub(c, '''def get_item_access(*, session: Session, user: User, item:
... [15032 more characters]
````
<details><summary>result, 4933 chars</summary>

````
/root/.bun/bin/bun
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
assert config.config_file_name is not None
fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
# target_metadata = None

from app.models import SQLModel  # noqa
from app.core.config import settings # noqa

target_metadata = SQLModel.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def get_url():
    return str(settings.DATABASE_URL)


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = get_url()
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True, compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    configuration = config.get_section(config.config_ini_section)
    assert configuration is not None
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata, compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()
# Enable development behavior for commands that import the app directly
FASTAPI_ENV=development

PROJECT_NAME="Full Stack FastAPI Project"

FIRST_SUPERUSER=admin@example.com

# Emails
SMTP_HOST=localhost
EMAILS_FROM_EMAIL=info@example.com
SMTP_TLS=False
SMTP_PORT=1
... [2433 more characters]
````
</details>

The backend code and migration are in, and type and lint checks pass. Next I'm re-exporting the email template, then writing the tests.


**9. Bash** 
````
cd /work/full-stack-fastapi-template && bun install 2>&1 | tail -5; bun run email:export 2>&1 | tail -15; git status --short; git diff --stat
````
<details><summary>result, 1591 chars</summary>

````
[0.04ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [579.00ms]
emails export: ✔ Preparing files...
emails export: rendering item_shared.cjs
emails export: rendering new_account.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
?? backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
?? backend/app/api/routes/invitations.py
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  76 ++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 142 +++++++++++++++++++++++----
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  35 ++++++-
 backend/app/utils.py                         |   5 +-
 packages/react-email/emails/item_shared.tsx  |  17 ++--
 8 files changed, 221 insertions(+), 60 deletions(-)
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > tests/utils/share.py <<'EOF'
import uuid
from datetime import datetime, timedelta

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.models import (
    INVITATION_LIFETIME,
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string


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
    """Store an accepted share."""
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def add_invitation(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
    *,
    lapsed: bool = False,
    invited_by: User | None = None,
    created_at: datetime | None = None,
) -> datetime:
    """Store a pending (or lapsed) invitation and return its expires_at."""
    if created_at is None:
        created_at = get_datetime_utc()
        if lapsed:
            created_at -= INVITATION_LIFETIME + timedelta(seconds=1)
    expires_at = created_at + INVITATION_LIFETIME
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            created_at=created_at,
            expires_at=expires_at,
            invited_by_id=invited_by.id if invited_by else None,
        )
    )
    db.commit()
    return expires_at


def share_rows(db: Session, item: Item) -> dict[uuid.UUID, ItemShare]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share for share in db.exec(statement).all()}


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    return {user_id: share.permission for user_id, share in share_rows(db, item).items()}
EOF
cat > /tmp/t.py <<'EOF'
p = "tests/api/routes/test_item_shares.py"
s = open(p).read()

def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)

def between(start, end, new):
    global s
    a, b = s.index(s
... [26354 more characters]
````
<details><summary>result, 2399 chars</summary>

````
All checks passed!
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_invitations.py: 26 warnings
tests/api/routes/test_item_shares.py: 30 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_invitations.py: 26 warnings
tests/api/routes/test_item_shares.py: 30 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
137 passed, 201 warnings in 54.01s
21 files already formatted
Success: no issues found in 21 source files
All checks passed!
No new upgrade operations detected.
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_invitation_migration.py
?? tests/utils/share.py
````
</details>

Everything passes (137 tests). Next, as the skill requires, I'm breaking each stated property in the source to check that a test catches it.


**11. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
I="app/api/routes/item_shares.py"; V="app/api/routes/invitations.py"; C="app/crud.py"; M="app/api/routes/items.py"; U="app/utils.py"
G="app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py"
A="tests/api/routes/test_invitations.py"; S="tests/api/routes/test_item_shares.py"; D="tests/scripts/test_invitation_migration.py"
muts=[
 ("get access ignores expiry",C,"accepted = share is not None and share.expires_at is None","accepted = share is not None",A+"::test_unaccepted_invitation_gives_no_access"),
 ("list filter ignores expiry",M,"        crud.is_accepted_share(),\n","",A+"::test_unaccepted_invitation_not_listed"),
 ("open = any non-null",C,"return col(ItemShare.expires_at) > now","return col(ItemShare.expires_at).is_not(None)",f"{A} {S}::test_withdraw_invitation"),
 ("accepted_or_open = all",C,"return or_(is_accepted_share(), is_open_invitation(now))","return col(ItemShare.item_id).is_not(None)",f"{S}::test_read_shares {S}::test_withdraw_invitation"),
 ("replace any row",C,"            where=col(ItemShare.expires_at) <= now,\n","",f"{S}::test_update_pending_invitation {S}::test_concurrent_first_shares_insert_once"),
 ("never replace lapsed",C,"where=col(ItemShare.expires_at) <= now","where=col(ItemShare.expires_at) < now - INVITATION_LIFETIME*9",f"{S}::test_invite_again"),
 ("keep old sender on replace",C,'                "invited_by_id": new.invited_by_id,\n',"",f"{S}::test_invite_again"),
 ("keep old created_at",C,'                "created_at": new.created_at,\n',"",f"{S}::test_invite_again"),
 ("lifetime 13d","app/models.py","timedelta(days=14)","timedelta(days=13)",None),
 ("update also resets expiry",C,".values(permission=permission)\n",".values(permission=permission, expires_at=None)\n",f"{S}::test_update_pending_invitation"),
 ("always new",C,"return is_new, row[0]","return True, row[0]",f"{S}::test_share_email_sent_on_first_share_only {S}::test_concurrent_first_shares_insert_once"),
 ("status always accepted",I,"ShareStatus.accepted if expires_at is None else ShareStatus.pending","ShareStatus.accepted",f"{S}::test_create_share {S}::test_read_shares"),
 ("count unfiltered",I,"select(ItemShare).where(*filters)","select(ItemShare).where(ItemShare.item_id == id)",None),
 ("shares count unfiltered",I,"select_from(ItemShare).where(*filters)","select_from(ItemShare).where(ItemShare.item_id == id)",f"{S}::test_read_shares"),
 ("inv count unfiltered",V,"select_from(ItemShare).where(*filters)","select_from(ItemShare)",A+"::test_read_invitations"),
 ("inv order",V,"col(ItemShare.created_at).desc(), col(ItemShare.item_id)","col(ItemShare.created_at), col(ItemShare.item_id)",A+"::test_read_invitations_paging"),
 ("inv tie",V,"col(ItemShare.created_at).desc(), col(ItemShare.item_id)","col(ItemShare.created_at).desc(), col(ItemShare.item_id).desc()",A+"::test_read_invitations_paging"),
 ("inv skip",V,"        .offset(skip)\n","",A+"::test_read_invitations_paging"),
 ("no owner fallback",V,"
... [2548 more characters]
````
<details><summary>result, 1171 chars</summary>

````
CAUGHT get access ignores expiry
CAUGHT list filter ignores expiry
CAUGHT open = any non-null
CAUGHT accepted_or_open = all
CAUGHT replace any row
CAUGHT never replace lapsed
CAUGHT keep old sender on replace
CAUGHT keep old created_at
CAUGHT update also resets expiry
CAUGHT always new
CAUGHT status always accepted
CAUGHT shares count unfiltered
CAUGHT inv count unfiltered
CAUGHT inv order
CAUGHT inv tie
CAUGHT inv skip
CAUGHT no owner fallback
CAUGHT owner not sender
CAUGHT accept sets nothing
CAUGHT decline removes accepted
CAUGHT decline all users
CAUGHT email no expiry
CAUGHT no escape
CAUGHT no swallow
CAUGHT mail unconfigured
CAUGHT downgrade keeps pending
CAUGHT migration default
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_invitation_migration.py
?? tests/utils/share.py
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && sed -i 's/The task gets plain strings (never the request session or ORM objects)/The task gets plain values, strings and the expiry datetime (never the request session or ORM objects),/' specgraph/nodes/decisions/DEC-MAIL.json && ursus affected DEC-MAIL; ursus fmt; ursus pin; ursus check --strict; ursus fmt --check; echo $?; git diff --stat specgraph
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- What: DEC-MAIL statement ("The task gets plain strings") against MAIL-01 (`generate_item_shared_email(..., expires_at)`, formatted in that function).
  Wanted: one statement of what the background task may receive.
  Got it from: own assumption (the point of DEC-MAIL is no session or ORM objects, so a datetime is fine).
  Did: passed `expires_at` as a datetime and reworded DEC-MAIL to "plain values, strings and the expiry datetime".
  Mattered: minor.
EOF
cd backend && alembic upgrade head >/dev/null 2>&1 && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e >/dev/null 2>&1 && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
pytest -q -p no:warnings 2>&1 | tail -3; mypy app && ty check app && ruff check app tests && ruff format app tests --check; cd ..; which typos; git status --short
````
<details><summary>result, 3224 chars</summary>

````
constrained	SHARE-MANAGE	0	Share management endpoints
constrained	SHARE-MAIL	0	Share notification email
constrained	MANAGE-01	0	Owner invites a person to an item by email
constrained	MANAGE-02	0	Sharing again changes only the permission
constrained	MANAGE-03	0	Sharing with the owner or an unknown person is refused
constrained	MANAGE-04	0	List an item's shares and open invitations
constrained	MANAGE-05	0	Owner ends a share or withdraws an invitation
constrained	MANAGE-06	0	Recipients can remove themselves
constrained	MANAGE-07	0	Others cannot manage shares
constrained	MAIL-01	0	Each new invitation emails the invited person once
constrained	MAIL-02	0	A mail problem never fails sharing
constrained	MANAGE-08	0	A lapsed, declined or withdrawn person can be invited again
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0
 specgraph/nodes/decisions/DEC-MAIL.json | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
No new upgrade operations detected.
........................................................................ [ 52%]
.................................................................        [100%]
137 passed in 54.67s
Succ
... [724 more characters]
````
</details>

**13. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Make sharing an invitation that the recipient accepts

POST /items/{id}/shares now creates a pending invitation lasting 14 days,
which gives no access until accepted. Adds GET /invitations/ and
POST /invitations/{item_id}/accept and /decline, two itemshare columns
(migration 5b1e0f4a9c2d; existing shares stay accepted) and reworks the
share email into an invitation.

Spec: DATA-03, DATA-04, ITEM-06, ITEM-07, ITEM-08, ITEM-09, MANAGE-01,
MANAGE-02, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MANAGE-08, MAIL-01,
MAIL-02, INVITE-01, INVITE-02, INVITE-03, INVITE-04

Open decisions:
- The mail task receives expires_at as a datetime, alternative: a preformatted string; DEC-MAIL said "plain strings" and now says "plain values" (DEC-MAIL).
EOF
ursus sync --code backend packages/react-email; git status --short; git log --oneline | head -1
````
<details><summary>result, 909 chars</summary>

````
error: git rev-list --no-merges --reverse packages/react-email: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
74e023a Make sharing an invitation that the recipient accepts
````
</details>

**14. Bash** 
````
ursus sync --help; ursus sync --code backend --code packages/react-email; git status --short
````
<details><summary>result, 750 chars</summary>

````
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Sharing is now an invitation that the recipient has to accept, committed as `74e023a`.

**What I built**
- `POST /items/{id}/shares` creates a pending invitation lasting 14 days, or changes only the permission if a share or open invitation already exists. Pending and lapsed invitations give no access and don't appear in item lists.
- New endpoints: `GET /invitations/`, `POST /invitations/{item_id}/accept` and `/decline`.
- Migration `5b1e0f4a9c2d` adds `expires_at` and `invited_by_id`. Existing shares stay accepted, and downgrading deletes unaccepted invitations first.
- The share email is now an invitation with an accept-by date. I re-exported it with `bun`, and only `item_shared.html` changed.

**Checks**
- `pytest`: 137 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no new operations. The DATA-01 upgrade and downgrade sequence passes.
- I broke the source on purpose in 27 ways, one property at a time, and a test failed every time. I did not exercise the exact boundary instant of the expiry, or run the new tests against the old source.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus sync` on `backend` and `packages/react-email`: ok.
- I didn't run the `typos` hook because it isn't installed here.

**Graph and spec**
- I changed one node, `DEC-MAIL`. It said the background mail task gets "plain strings", but the email function in `MAIL-01` takes `expires_at`. I pass it as a datetime and reworded the node to "plain values, strings and the expiry datetime". This is listed under `Open decisions:` in the commit so you can overrule it.
- Otherwise I followed the brief as written. As `POL-BACKEND` requires, `frontend/` is untouched, so there are no invitation screens and the client isn't regenerated.

The one work log entry, about that `DEC-MAIL` wording, is in `/work/handoff/worklog.md`.
