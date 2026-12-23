# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph specgraph/nodes .claude/skills backend backend/app backend/app/* backend/tests backend/tests/* /work/handoff; cat CLAUDE.md AGENTS.md backend/README.md 2>/dev/null | head -150
````
<details><summary>result, 6864 chars</summary>

````
f5188a4 Add item history and stop showing other people's email addresses
c923287 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py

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

backend/app:
.
..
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

backend/app/alembic:
.
..
README
env.py
script.py.mako
versions

backend/app/api:
.
..
__init__.py
deps.py
main.py
routes

backend/app/core:
.
..
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
.
..
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
.
..
index.html

backend/tests:
.
..
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
.
..
__init__.py
routes

backend/tests/crud:
.
..
__init__.py
test_user.py

backend/tests/scripts:
.
..
__init__.py

backend/tests/utils:
.
..
__init__.py
item.py
user.py
utils.py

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
# FastAPI Project - Backend

## Requirements

* [Docker](https://www.docker.com/).
* [uv](https://docs.astral.sh/uv/) for Python package and environment management.

## Local Development

Run the backend locally and connect it to PostgreSQL in Docker Compose.

From the project root, start PostgreSQL and Mailpit:

```console
$ docker compose up -d db mailpit
```

Then, from `./backend/`, install the dependencies, prepare the database, and start the development server:

```console
$ uv sync
$ uv run bash scripts/prestart.sh
$ uv run fastapi dev
```

The API is available at `http://localhost:8000`, with automatic interactive docs at `http://localhost:8000/docs`.

## Ge
... [4364 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls -R /opt/ursus/docs; ursus --help
````
<details><summary>result, 11812 chars</summary>

````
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or wha
... [9312 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````

**4. Bash** 
````
cd /opt/ursus/docs; cat workflow.md constraints.md node-types.md edge-types.md
````
<details><summary>result, 2103 chars</summary>

````
<persisted-output>
Output too large (44.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/bdeeeaea-bbc5-41d8-9761-27fa79023f4a/tool-results/brlkf7ck4.txt

Preview (start and end):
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
[… 42.7KB omitted …]
      "asserts": [
        "no other user's address in user responses, the recovery preview or the share mail",
        "full name, local part and Former member for deactivated and for deleted accounts"
      ]
    }
  ],
  "constraints": [
    "The display name is computed only by crud.get_display_name; API users are built with crud.to_user_public, never returned as ORM objects.",
    "A full name is shown as its owner wrote it."
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
=== nodes/policies/POL-NEWAPI.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NEWAPI",
  "type": "policy",
  "title": "Limits and status codes of added endpoints",
  "statement": "The endpoints for items (list, create, read, update, delete), item shares, users, login, utils and private keep their limits and status codes, because the frontend depends on them. Every other endpoint follows two rules: a list returns at most 100 entries at a time and refuses a `limit` above 100 with 422; creating something new answers 201.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging",
      "asserts": [
        "limit=101 on the history gives 422, limit=100 is accepted"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>
<details><summary>result, 27807 chars</summary>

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

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once. If the code may lack some of what these depend on, `--basis` prints that in full too.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer edit
... [25307 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py app/api/main.py; ls app/api/routes app/alembic/versions tests/api/routes; cat scripts/*.sh pyproject.toml
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/bdeeeaea-bbc5-41d8-9761-27fa79023f4a/tool-results/b6i9w068c.txt

Preview (start and end):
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


[… 29.2KB omitted …]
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
    "ARG001", # unused arguments in functions
    "T201",   # print statements are not allowed
]
ignore = [
    "E501",  # line too long, handled by black
    "B008",  # do not perform function calls in argument defaults
    "W191",  # indentation contains tabs
    "B904",  # Allow raising exceptions without from e, for HTTPException
]

[tool.ruff.lint.pyupgrade]
# Preserve types, even if a file imports `from __future__ import annotations`.
keep-runtime-typing = true

[tool.coverage.run]
source = ["app"]
dynamic_context = "test_function"

[tool.coverage.report]
show_missing = true
sort = "-Cover"

[tool.coverage.html]
show_contexts = true

[tool.ty.terminal]
error-on-warning = true

[tool.fastapi]
entrypoint = "app.main:app"
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/bdeeeaea-bbc5-41d8-9761-27fa79023f4a/tool-results/brlkf7ck4.txt"
}
````
<details><summary>result, 50216 chars</summary>

````
1	{
2	  "specgraphVersion": "1.0.0",
3	  "nodes": [
4	    {
5	      "id": "SHARE",
6	      "path": "nodes/features/SHARE.json",
7	      "expectedType": "feature"
8	    },
9	    {
10	      "id": "SHARE-DATA",
11	      "path": "nodes/features/SHARE-DATA.json",
12	      "expectedType": "feature"
13	    },
14	    {
15	      "id": "SHARE-ITEMS",
16	      "path": "nodes/features/SHARE-ITEMS.json",
17	      "expectedType": "feature"
18	    },
19	    {
20	      "id": "SHARE-MANAGE",
21	      "path": "nodes/features/SHARE-MANAGE.json",
22	      "expectedType": "feature"
23	    },
24	    {
25	      "id": "SHARE-MAIL",
26	      "path": "nodes/features/SHARE-MAIL.json",
27	      "expectedType": "feature"
28	    },
29	    {
30	      "id": "POL-BACKEND",
31	      "path": "nodes/policies/POL-BACKEND.json",
32	      "expectedType": "policy"
33	    },
34	    {
35	      "id": "DOM-ACCESS",
36	      "path": "nodes/domain/DOM-ACCESS.json",
37	      "expectedType": "domain"
38	    },
39	    {
40	      "id": "DEC-ACCESS",
41	      "path": "nodes/decisions/DEC-ACCESS.json",
42	      "expectedType": "decision"
43	    },
44	    {
45	      "id": "DM-SHARE",
46	      "path": "nodes/data-models/DM-SHARE.json",
47	      "expectedType": "data_model"
48	    },
49	    {
50	      "id": "DATA-01",
51	      "path": "nodes/behaviors/DATA-01.json",
52	      "expectedType": "behavior"
53	    },
54	    {
55	      "id": "DATA-02",
56	      "path": "nodes/behaviors/DATA-02.json",
57	      "expectedType": "behavior"
58	    },
59	    {
60	      "id": "ITEM-01",
61	      "path": "nodes/behaviors/ITEM-01.json",
62	      "expectedType": "behavior"
63	    },
64	    {
65	      "id": "ITEM-02",
66	      "path": "nodes/behaviors/ITEM-02.json",
67	      "expectedType": "behavior"
68	    },
69	    {
70	      "id": "ITEM-03",
71	      "path": "nodes/behaviors/ITEM-03.json",
72	      "expectedType": "behavior"
73	    },
74	    {
75	      "id": "ITEM-04",
76	      "path": "nodes/behaviors/ITEM-04.json",
77	      "expectedType": "behavior"
78	    },
79	    {
80	      "id": "ITEM-05",
81	      "path": "nodes/behaviors/ITEM-05.json",
82	      "expectedType": "behavior"
83	    },
84	    {
85	      "id": "ITEM-06",
86	      "path": "nodes/behaviors/ITEM-06.json",
87	      "expectedType": "behavior"
88	    },
89	    {
90	      "id": "ITEM-07",
91	      "path": "nodes/behaviors/ITEM-07.json",
92	      "expectedType": "behavior"
93	    },
94	    {
95	      "id": "MANAGE-01",
96	      "path": "nodes/behaviors/MANAGE-01
... [47716 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py
````
<details><summary>result, 5827 chars</summary>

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


# Properties to return via API, id is always required.
# email is only set when a user is returned to themselves.
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    display_name: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False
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


# Properti
... [3327 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/routes/items.py; ls app/api/routes app/alembic/versions tests/api/routes
````
<details><summary>result, 13973 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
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
    # Clients that send a user back as they got it have no address to send
    if user_data.get("email") is None:
        user_data.pop("email", None)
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


def get_display_name(user: User | None) -> str:
    """
    How a person is named to others. Pass None for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def to_user_public(user: User, *, viewer_id: uuid.UUID) -> UserPublic:
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if user.id == viewer_id else None,
            "display_name": get_display_name(user),
        },
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete a user with their items, recording the shares that end with it.
    """
    # The lock keeps new shares for this user out until the commit
    session.refresh(user, with_for_update=True)
    unshared = session.exec(
 
... [11473 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/deps.py app/api/routes/users.py app/api/routes/private.py tests/utils/item.py; grep -rn "Item" app --include=*.py -l
````
<details><summary>result, 10670 chars</summary>

````
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]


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
    session: SessionDep
... [8170 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/item_history.py app/api/main.py app/alembic/versions/a3f1*.py; sed -n 1,90p tests/api/routes/test_item_history.py; cat tests/utils/user.py tests/conftest.py
````
<details><summary>result, 13807 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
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
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess | None]:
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
    item, access = get_item_and_access(session, current_user, id)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the objects
    share_public = ItemSharePublic(
        item_id=item.id,
        user_id=recipient.id,
        email=re
... [11307 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus check --strict; grep -n "def test_history_of_item_changes" -A30 backend/tests/api/routes/test_item_history.py; cd backend; pytest -q 2>&1 | tail -3
````
<details><summary>result, 1566 chars</summary>

````
ok: 0 error(s), 0 warning(s)
100:def test_history_of_item_changes(client: TestClient, db: Session) -> None:
101-    owner = make_user(db, "Olive Owner")
102-    editor = make_user(db, "Eddie Editor")
103-    admin = make_user(db, "Ada Admin", is_superuser=True)
104-    headers = headers_for(client, db, owner)
105-    before = get_datetime_utc()
106-    item_id = post_item(client, headers)
107-    share(client, headers, item_id, editor, "edit")
108-    editor_headers = headers_for(client, db, editor)
109-    url = f"{ITEMS}/{item_id}"
110-    for who, body in (
111-        (editor_headers, {"title": "Coffee"}),
112-        (headers_for(client, db, admin), {"description": None}),
113-    ):
114-        assert client.put(url, headers=who, json=body).status_code == 200
115-
116-    assert history(client, headers, item_id) == [
117-        ("changed", "Ada Admin"),
118-        ("changed", "Eddie Editor"),
119-        ("shared", "Olive Owner"),
120-        ("created", "Olive Owner"),
121-    ]
122-    data = client.get(f"{url}/history", headers=headers).json()["data"]
123-    assert set(data[0]) == {"action", "by", "at"}
124-    times = [datetime.fromisoformat(event["at"]) for event in data]
125-    assert times == sorted(times, reverse=True)
126-    assert before <= times[-1] and times[0] <= get_datetime_utc()
127-
128-
129-def test_history_ignores_saves_without_change(client: TestClient, db: Session) -> None:
130-    owner = make_user(db)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
124 passed, 178 warnings in 28.02s
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, """    owner: User | None = Relationship(back_populates="items")
""", """    owner: User | None = Relationship(back_populates="items")
    # Set while the item is archived
    archived_at: datetime | None = None
""")
sub(m, """    created_at: datetime | None = None
    access: ItemAccess
""", """    created_at: datetime | None = None
    archived_at: datetime | None
    access: ItemAccess
""")
sub(m, """    unshared = "unshared"
""", """    unshared = "unshared"
    archived = "archived"
    restored = "restored"
""")

c = "app/crud.py"
sub(c, "from typing import Any\n\n", "from typing import Any\n\nfrom fastapi import HTTPException\n")
sub(c, """def create_item(""", '''class ItemArchivedError(HTTPException):
    def __init__(self) -> None:
        super().__init__(status_code=409, detail="Item is archived")


def check_not_archived(item: Item) -> None:
    """
    An archived item is frozen: call this before changing anything about one.
    """
    if item.archived_at is not None:
        raise ItemArchivedError()


# FOR NO KEY UPDATE: changes to one item take turns, while rows that only refer
# to it (history events) can still be written, which avoids deadlocks
_ITEM_LOCK = {"key_share": True}


def _lock_unarchived_item(*, session: Session, item_id: uuid.UUID) -> None:
    """
    Keep the item from being archived until the commit, refusing if it already is.
    """
    item = session.get(
        Item, item_id, with_for_update=_ITEM_LOCK, populate_existing=True
    )
    # A deleted item is left to fail the way it would without the lock
    if item:
        check_not_archived(item)


def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore an item. Does nothing if it already is as wanted.
    """
    session.refresh(db_item, with_for_update=_ITEM_LOCK)
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=db_item.id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def create_item(''')
sub(c, """    session.refresh(db_item, with_for_update=True)
    update_dict""", """    session.refresh(db_item, with_for_update=_ITEM_LOCK)
    check_not_archived(db_item)
    update_dict""")
sub(c, """    while True:
        action = None
""", """    _lock_unarchived_item(session=session, item_id=item_id)
    while True:
        action = None
""")
sub(c, '''    Remove the user's share o
... [3721 more characters]
````
<details><summary>result, 3335 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade a3f1c9d27b54 -> b7d2e4f19a83, Add archived_at to item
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
291:def test_list_items_default_superuser_sees_all(
292-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
293-) -> None:
294-    item = create_random_item(db)
295-    db.expire
... [835 more characters]
````
</details>

Next, the existing superuser test gets the new meaning of "all items", and then I write the archive tests, including deterministic race tests.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_items_sharing.py"); s=p.read_text()
old="""    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)
"""
assert s.count(old)==1
p.write_text(s.replace(old,"""    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total)
"""))
if "col," not in s and "import col" not in s:
    print([l for l in s.splitlines() if "sqlmodel" in l])
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from datetime import datetime
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def no_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(db: Session, is_superuser: bool = False) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session, owner: User) -> Item:
    item_in = ItemCreate(title="Tea", description="Green")
    return crud.create_item(session=db, item_in=item_in, owner_id=owner.id)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    crud.set_item_share(
        session=db,
        item_id=item.id,
        user_id=user.id,
        permission=permission,
        actor_id=item.owner_id,
    )


def archive(db: Session, item: Item) -> None:
    crud.set_item_archived(
        session=db, db_item=item, archived=True, actor_id=item.owner_id
    )


class Cast:
    """
    An item with its owner, an edit and a view recipient, a superuser, a stranger.
    """

    def __init__(self, client: TestClient, db: Session) -> None:
        users = {
            name: make_user(db, is_superuser=name == "admin")
            for name in ("owner", "editor", "viewer", "admin", "stranger")
       
... [12925 more characters]
````
<details><summary>result, 909 chars</summary>

````
['from sqlmodel import Session, func, select']
1 file reformatted, 40 files left unchanged
F821 Undefined name `col`
   --> tests/api/routes/test_items_sharing.py:297:54
    |
295 |     db.expire_all()
296 |     total = db.exec(
297 |         select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    |                                                      ^^^
298 |     ).one()
    |

Found 1 error.
Command did not complete within its 120s timeout and was moved to the background (ID: b4we2b8l4). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/bdeeeaea-bbc5-41d8-9761-27fa79023f4a/tasks/b4we2b8l4.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**14. Bash** 
````
sleep 5; cat /tmp/claude-0/-work-full-stack-fastapi-template/bdeeeaea-bbc5-41d8-9761-27fa79023f4a/tasks/b4we2b8l4.output; psql "$(echo $DATABASE_URL | sed 's/+psycopg//')" -c "select pid,state,wait_event_type,pg_blocking_pids(pid),left(query,200) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 2953 chars</summary>

````
['from sqlmodel import Session, func, select']
1 file reformatted, 40 files left unchanged
F821 Undefined name `col`
   --> tests/api/routes/test_items_sharing.py:297:54
    |
295 |     db.expire_all()
296 |     total = db.exec(
297 |         select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    |                                                      ^^^
298 |     ).one()
    |

Found 1 error.
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 15 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 18 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 4 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
1 failed, 137 passed, 203 warnings in 116.15s (0:01:56)
Success: no issues found in 21 source files
All checks passed!
21 files already formatted

[exited with code 0]
  pid  | state  | wait_event_type | pg_blocking_pids |                                             
... [453 more characters]
````
</details>

Everything passed except the missing `col` import. The run also took 116s against a 28s baseline, so I'll find out why before going on.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/^from sqlmodel import Session, func, select$/from sqlmodel import Session, col, func, select/' tests/api/routes/test_items_sharing.py; ruff check app tests; timeout 500 pytest -q -p no:warnings --durations=8 2>&1 | tail -20
````
<details><summary>result, 1040 chars</summary>

````
All checks passed!
........................................................................ [ 52%]
..................................................................       [100%]
============================= slowest 8 durations ==============================
3.42s call     tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[share]
3.38s call     tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[unshare]
3.29s call     tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[update]
2.97s call     tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[archive]
2.56s call     tests/api/routes/test_item_archive.py::test_archive_and_restore[admin]
2.51s call     tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]
2.51s call     tests/api/routes/test_item_archive.py::test_archive_and_restore_refused
2.22s call     tests/api/routes/test_item_shares.py::test_manage_shares_forbidden
138 passed in 97.21s (0:01:37)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/graph.py <<'EOF'
import json, subprocess, pathlib
def run(*a): subprocess.run(["ursus", *a], check=True)
def path(i):
    return next(pathlib.Path("specgraph/nodes").glob(f"*/{i}.json"))
def edit(i, fn):
    p = path(i); d = json.loads(p.read_text()); fn(d); p.write_text(json.dumps(d, indent=2) + "\n")
def rep(s, old, new):
    assert s.count(old) == 1, (old, s)
    return s.replace(old, new)

T = "cd backend && pytest tests/api/routes/test_item_archive.py"
run("new","feature","ARCHIVE","--title","Putting items away","--description","Owners archive items they do not want to see in their lists, and restore them.","--parent","APP")
run("new","data_model","DM-ARCHIVE","--parent","ARCHIVE","--title","Item.archived_at column",
    "--statement","`Item.archived_at` in app/models.py: timezone aware datetime or null, null while the item is not archived, set to the time of archiving. `ItemPublic.archived_at` returns it in every answer that holds an item. ItemCreate and ItemUpdate do not have it.",
    "--verification","cd backend && alembic upgrade head && alembic downgrade a3f1c9d27b54 && alembic upgrade head && alembic check",
    "--assert","the revision is reversible and matches the model")
edit("DM-ARCHIVE", lambda d: d.update(constraints=["Added by one Alembic revision after a3f1c9d27b54 that only adds the column: items that exist when it runs are not archived."]))
run("new","behavior","ARCH-01","--parent","ARCHIVE","--title","Archive and restore an item",
    "--expectation","When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200. Archiving an archived item or restoring one that is not archived changes nothing and is answered the same way.",
    "--verification", f"{T}::test_archive_and_restore {T.split('pytest ')[1]}::test_archive_and_restore_refused {T.split('pytest ')[1]}::test_content_editors_cannot_set_archived_at {T.split('pytest ')[1]}::test_changes_wait_for_a_running_archive",
    "--assert","owner and superuser get 200 with the item; archived_at is the time of archiving and null after restoring",
    "--assert","a repeated call keeps archived_at and adds no event",
    "--assert","edit and view recipients and strangers get 403 and nothing changes, also through PUT; an unknown item gives 404",
    "--assert","each real change adds `archived` or `restored` naming the caller; concurrent archiving counts once")
def arch01(d):
    d["constraints"] = ["Archiving and restoring go through crud.set_item_archived, which locks the item and records the event in the same transaction (POL-HISTORY).",
                        "The items are unchanged otherwise: shares stay, and restoring gives recipients their listing back."]
run_links = [("ARCH-01","depends_on","DM-ARCHIVE")]
edit("ARCH-01", arch01)
run("new","behavior","ARCH-02","--parent","ARCHIVE","--title","Listing the archive",
    "--expectation","When GET /item
... [6043 more characters]
````
<details><summary>result, 16254 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/policies/POL-ARCHIVE.json
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-05, ITEM-06, ITEM-07, APP, POL-NEWAPI, POL-HISTORY, DM-HISTORY, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, POL-ARCHIVE

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-HISTORY
HIST-02	Creating and changing an item is recorded	via DM-HISTORY
HIST-03	Changes to shares are recorded	via DM-HISTORY
HIST-04	Deleting an account records the shares that end	via DM-HISTORY
HIST-05	The history goes with the item	via DM-HISTORY

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, NAMES, NAME-01, NAME-02
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05
POL-NEWAPI	Limits and status codes of added endpoints	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02
POL-HISTORY	Item history is complete	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02
POL-ARCHIVE	Archived items are out of the way and frozen	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, NAME-01, NAME-0
... [13754 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,pathlib
def sub(f,old,new):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==1,(f,old); p.write_text(s.replace(old,new))
sub("specgraph/nodes/policies/POL-ARCHIVE.json","also when it would have changed nothing.","also when it would have changed nothing. That 409 comes after the 404 and 403 of DOM-ACCESS and before any share or user lookup.")
sub("specgraph/nodes/behaviors/ARCH-01.json",'"concurrent archiving counts once"','"concurrent archiving counts once",\n        "shares stay, and a recipient lists the item again after restoring"')
t="backend/tests/api/routes/test_item_archive.py"
sub(t,"""    assert actions(db, cast.item.id) == []

    start""","""    assert actions(db, cast.item.id) == []
    shares = snapshot(db, cast.item.id)[1]

    start""")
sub(t,"""    assert response.json() == before

    assert actions(db, cast.item.id) == [""","""    assert response.json() == before
    assert snapshot(db, cast.item.id)[1] == shares
    response = client.get(
        f"{ITEMS}/", headers=cast.headers["viewer"], params={"scope": "shared"}
    )
    assert [item["id"] for item in response.json()["data"]] == [str(cast.item.id)]

    assert actions(db, cast.item.id) == [""")
EOF
ursus fmt; ursus check --strict
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
M = [
 ("app/crud.py","        check_not_archived(item)\n\n\ndef set_item_archived","        pass\n\n\ndef set_item_archived","lock-check shares"),
 ("app/crud.py","    check_not_archived(db_item)\n","","update check"),
 ("app/crud.py","    _lock_unarchived_item(session=session, item_id=item_id)\n    while","    while","set share"),
 ("app/crud.py","    _lock_unarchived_item(session=session, item_id=item_id)\n    statement","    statement","delete share"),
 ("app/crud.py",'_ITEM_LOCK = {"key_share": True}','_ITEM_LOCK = None',"no lock"),
 ("app/crud.py","    session.refresh(db_item, with_for_update=_ITEM_LOCK)\n    if","    session.refresh(db_item)\n    if","archive lock"),
 ("app/crud.py","if (db_item.archived_at is not None) != archived:","if True:","idempotence"),
 ("app/crud.py","action=ItemAction.archived if archived else ItemAction.restored","action=ItemAction.changed","event"),
 ("app/api/routes/item_shares.py","    crud.check_not_archived(item)\n","","early check"),
 ("app/api/routes/items.py","    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived","    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived","who may archive"),
 ("app/api/routes/items.py","archived_at.is_not(None) if archived else archived_at.is_(None)","archived_at.is_not(None) if archived else col(Item.id).is_not(None)","hide"),
 ("app/api/routes/items.py","        filters += [is_own]\n","        filters = [is_own]\n","own filter"),
 ("app/api/routes/items.py","    co
... [675 more characters]
````
<details><summary>result, 2826 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "<stdin>", line 3, in sub
AssertionError: ('specgraph/nodes/behaviors/ARCH-01.json', '"concurrent archiving counts once"')
0 file(s) changed
ok: 0 error(s), 0 warning(s)
lock-check shares -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...', '1 failed, 6 passed in 18.69s']
update check -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...', '1 failed, 6 passed in 15.33s']
set share -> ['FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[share]', '1 failed, 11 passed in 26.95s']
delete share -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...', '1 failed, 6 passed in 17.13s']
no lock -> ['FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[update]', '1 failed, 10 passed in 23.76s']
archive lock -> ['FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[archive]', '1 failed, 13 passed in 27.42s']
idempotence -> ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]']
event -> ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]']
early check -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...', '1 failed, 6 passed in 13.87s']
who may archive -> ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore_refused', '1 failed, 2 passed in 4.75s']
hide -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_in_lists - ...', '1 failed, 4 passed in 5.96s']
own filter -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_in_lists - ...', '1 failed, 4 passed in 6.74s']
count -> ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_in_lists - ...', '1 failed, 4 passed in 4.99s']
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph/nodes/data-models/DM-HISTORY.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
 M ../specgraph/nodes/policies/POL-NEWAPI.json
?? app/
... [326 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,pathlib
def sub(f,old,new):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==1,(f,old); p.write_text(s.replace(old,new))
p=pathlib.Path("specgraph/nodes/behaviors/ARCH-01.json"); d=json.loads(p.read_text())
d["verification"][0]["asserts"].append("shares stay, and a recipient lists the item again after restoring")
p.write_text(json.dumps(d,indent=2)+"\n")
t="backend/tests/api/routes/test_item_archive.py"
sub(t,"""    assert actions(db, cast.item.id) == []

    start""","""    assert actions(db, cast.item.id) == []
    shares = snapshot(db, cast.item.id)[1]

    start""")
sub(t,"""    assert response.json() == before

    assert actions(db, cast.item.id) == [""","""    assert response.json() == before
    assert snapshot(db, cast.item.id)[1] == shares
    response = client.get(
        f"{ITEMS}/", headers=cast.headers["viewer"], params={"scope": "shared"}
    )
    assert [item["id"] for item in response.json()["data"]] == [str(cast.item.id)]

    assert actions(db, cast.item.id) == [""")
EOF
ursus fmt; ursus check --strict
# new tests against the base source (schema already migrated)
git stash push -q -- backend/app/crud.py backend/app/models.py backend/app/api && (cd backend && timeout 400 pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | tail -20); git stash pop -q
cd backend && git diff --stat && timeout 580 sh -c 'pytest -q -p no:warnings 2>&1 | tail -5 && mypy app && ty check app && ruff check app tests && ruff format app tests --check && alembic upgrade head && alembic downgrade fe56fa70289e && alembic upgrade head && alembic check 2>&1 | tail -2'; cd ..; ursus check --strict && ursus fmt --check; grep -n hook -A3 .pre-commit-config.yaml | head -30
````
<details><summary>result, 6709 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[admin]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore_refused
FAILED tests/api/routes/test_item_archive.py::test_content_editors_cannot_set_archived_at
FAILED tests/api/routes/test_item_archive.py::test_archived_items_in_lists - ...
FAILED tests/api/routes/test_item_archive.py::test_archived_item_stays_readable
FAILED tests/api/routes/test_item_archive.py::test_archived_item_is_frozen - ...
FAILED tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted[owner]
FAILED tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted[admin]
FAILED tests/api/routes/test_item_archive.py::test_account_deletion_with_archived_items
FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[update]
FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[share]
FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[unshare]
FAILED tests/api/routes/test_item_archive.py::test_changes_wait_for_a_running_archive[archive]
14 failed in 19.62s
 backend/app/api/routes/item_shares.py          |  2 +
 backend/app/api/routes/items.py                | 47 ++++++++++++++++++---
 backend/app/crud.py                            | 57 +++++++++++++++++++++++++-
 backend/app/models.py                          |  5 +++
 backend/tests/api/routes/test_items_sharing.py |  6 ++-
 specgraph/graph.json                           | 25 +++++++++++
 specgraph/nodes/behaviors/ITEM-05.json         |  6 +--
 specgraph/nodes/behaviors/ITEM-06.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-07.json         |  2 +-
 specgraph/nodes/data-models/DM-HISTORY.json    |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json      |  5 ++-
 specgraph/nodes/domain
... [4209 more characters]
````
</details>

Everything is green. I'll write the work log and commit.


**19. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log: Archive

- minor, graph: POL-NEWAPI said the existing item and share endpoints keep their status codes, but the request adds 409 to them. Guessed that the request wins and named the exception in the policy.
- minor, request/graph: "no list" could also cover the lists that belong to one item (shares, history). Guessed it means lists of items, so those stay readable on an archived item (POL-ARCHIVE).
- minor, request/graph: DATA-02 (account deletion removes shares) meets "nothing can be changed" on archived items. Guessed that account deletion still works and ends those shares.
- minor, repository: the full test suite once ran 116 s (28 s before the change) and passed the shell's 120 s default together with the other checks. New tests create several users each, and password hashing dominates.
- minor, ursus: `affected --since HEAD` lists nearly every node once a rule constrains APP, so it did not help narrow down what to reread.
EOF
cat > /tmp/msg <<'EOF'
Add archiving of items

Owners and superusers can archive and restore items. Archived items are
left out of every item list and count unless `archived=true` is asked
for, stay readable by address, and are frozen: changes to the item or its
shares give 409 until it is restored. The graph now also states that
everything about an item except title and description is up to the owner
and superusers, for the whole API.

Open decisions:
- Archiving and restoring are recorded in the history (`archived`, `restored`); alternative: no events (POL-HISTORY, ARCH-01).
- Shares list and history of an archived item stay readable; alternative: hide them as lists (POL-ARCHIVE).
- Recipients cannot remove their own share of an archived item; alternative: let them leave (POL-ARCHIVE).
- Account deletion still ends the person's shares on archived items; alternative: keep or block (POL-ARCHIVE).
- 409 also for requests that would change nothing; after 404/403, before share or user lookup (POL-ARCHIVE).
- The archive is ordered newest created first; alternative: latest archived first (ARCH-02).
EOF
git add -A backend specgraph && git commit -qF /tmp/msg && git status --short; git log --stat --oneline -1 | tail -5; ursus sync --code backend; ursus check --strict
````
<details><summary>result, 371 chars</summary>

````
 specgraph/nodes/features/ARCHIVE.json              |  14 +
 specgraph/nodes/policies/POL-ARCHIVE.json          |  29 ++
 specgraph/nodes/policies/POL-HISTORY.json          |   6 +-
 specgraph/nodes/policies/POL-NEWAPI.json           |   2 +-
 22 files changed, 710 insertions(+), 26 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

Archiving is built and committed as one commit, with code and spec graph updated together.

**What you get**
- `POST /items/{id}/archive` and `/restore` for the owner and superusers. Both return the item, and repeating either changes nothing.
- Items have a new `archived_at` field, added by one reversible migration.
- `GET /items/` leaves archived items out of the data and the count. `archived=true` returns only the archived ones, with any `scope`.
- An archived item can still be opened by its address. Changing it or its shares gives 409 `Item is archived`, including when an archive happens while the change is in flight. Deleting and restoring still work.
- Your owner-only rule is now written into the graph for the whole API: people with `edit` change title and description, nothing else. It also applies to anything added to items later.

**Decisions I made for you (easy to overrule)**
- Archiving and restoring appear in the item's history, because the existing rule requires every change to an item to be recorded.
- The history and shares list of an archived item stay readable. I read "in no list" as meaning lists of items.
- People an archived item is shared with **can't remove their own share** until it is restored.
- Deleting an account still works and ends that person's shares, archived items included.
- A request that would change nothing on an archived item still gets 409. People without permission get 403 rather than 409.
- The archive is sorted by when items were created, newest first, not by when they were archived.
- The older rule that existing endpoints keep their status codes now names the new 409 as an exception.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 138 passed |
| `mypy app`, `ty check app`, `ruff check`, `ruff format --check` | clean |
| Migrations: down to the pre-sharing revision, back up, `alembic check` | no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code backend` | ok |
| New tests run against the old code | all 14 failed |
| 13 deliberate breakages of the new code | each caught by a test |

The frontend is untouched, so its generated API client doesn't include the new endpoints or field yet. The work log is in `/work/handoff/worklog.md`.
