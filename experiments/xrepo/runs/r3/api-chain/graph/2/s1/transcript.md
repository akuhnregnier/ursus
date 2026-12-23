# 2 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status; ls; ls specgraph specgraph/nodes .claude/skills /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 752 chars</summary>

````
Exit code 1
c923287 Initial commit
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
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 9589 chars</summary>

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
... [7089 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/acbe9ffa-085e-476f-a6bd-89346f4618ba/tool-results/bb821xy1r.txt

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
cd /work/full-stack-fastapi-template/backend; ls -R app tests scripts; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py app/api/main.py
````
<details><summary>result, 24304 chars</summary>

````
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

app/alembic:
README
env.py
script.py.mako
versions

app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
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
item_shares.py
items.py
login.py
private.py
users.py
utils.py

app/core:
__init__.py
config.py
db.py
security.py

app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html

app/frontend:
index.html

scripts:
format.sh
lint.sh
prestart.sh
test.sh
tests-start.sh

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

tests/api/routes:
__init__.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_private.py
test_users.py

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


class UpdatePas
... [21804 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/acbe9ffa-085e-476f-a6bd-89346f4618ba/tool-results/bb821xy1r.txt",
 "allow_large": true
}
````
<details><summary>result, 33524 chars</summary>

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
... [31024 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/private.py app/api/routes/login.py app/utils.py app/email-templates/item_shared.html app/api/routes/utils.py
````
<details><summary>result, 21587 chars</summary>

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
... [19087 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_items_sharing.py | head -400; wc -l tests/api/routes/*; cat app/alembic/versions/c7da*.py app/core/db.py app/initial_data.py scripts/*.sh; cat ../pyproject.toml pyproject.toml; cat ../hooks/* | head -30; ls -a ..; cat ../.pre-commit-config.yaml
````
<details><summary>result, 22119 chars</summary>

````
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


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = Us
... [19619 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 100,520p tests/api/routes/test_item_shares.py; cat ../.git/hooks/pre-commit 2>/dev/null | head; cat /opt/ursus/docs/{node-types,edge-types,workflow,minimalism}.md | head -250; which alembic; alembic current; pytest -q 2>&1 | tail -5; grep -rn "email" app/api/routes/*.py | grep -v "^app/api/routes/login" | head -5; ursus check --strict
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (32.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/acbe9ffa-085e-476f-a6bd-89346f4618ba/tool-results/bncaelfo3.txt

Preview (start and end):
    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"


def test_create_share_as_superuser(
[… 30.5KB omitted …]
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
c7da77eb8a43 (head)
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
103 passed, 140 warnings in 48.74s
app/api/routes/item_shares.py:21:from app.utils import generate_item_shared_email, send_email
app/api/routes/item_shares.py:38:def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
app/api/routes/item_shares.py:43:        email_data = generate_item_shared_email(
app/api/routes/item_shares.py:44:            email_to=email_to, item_title=item_title, shared_by=shared_by
app/api/routes/item_shares.py:46:        send_email(
ok: 0 error(s), 0 warning(s)
</persisted-output>
````
</details>

**9. Bash** 
````
cd /opt/ursus/docs; cat node-types.md edge-types.md layers.md; cat constraints.md
````
<details><summary>result, 21008 chars</summary>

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
| `behavior` | - | R | - | R (string) | o | - |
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
- forbidden: `description`, `statement`, `cat
... [18508 more characters]
````
</details>

**10. Bash** 
````
cd /opt/ursus/docs; cat workflow.md; grep -n -A8 '^## ' cli.md | head -150; ursus new --help
````
<details><summary>result, 12323 chars</summary>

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
... [9823 more characters]
````
</details>

I've read the spec graph, the backend and the tool docs; the baseline is green (103 tests, graph check clean). Next I'm finding every place the API or a mail shows someone's email address.


**11. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "email\b.*==\|\[\"email\"\]" backend/tests/api/routes/test_users.py backend/tests/api/routes/test_login.py | head -30; grep -rn "\.email\b\|UsersService\|readUserById" frontend/src --include=*.tsx --include=*.ts | grep -v "src/client" | head -20; cat packages/react-email/emails/item_shared.tsx | head -30
````
<details><summary>result, 4270 chars</summary>

````
backend/tests/api/routes/test_users.py:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
backend/tests/api/routes/test_users.py:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
backend/tests/api/routes/test_users.py:57:        assert user.email == created_user["email"]
backend/tests/api/routes/test_users.py:76:    assert existing_user.email == api_user["email"]
backend/tests/api/routes/test_users.py:114:    assert existing_user.email == api_user["email"]
backend/tests/api/routes/test_users.py:214:    assert updated_user["email"] == email
backend/tests/api/routes/test_users.py:217:    user_query = select(User).where(User.email == email)
backend/tests/api/routes/test_users.py:220:    assert user_db.email == email
backend/tests/api/routes/test_users.py:241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
backend/tests/api/routes/test_users.py:244:    assert user_db.email == settings.FIRST_SUPERUSER
backend/tests/api/routes/test_users.py:330:    assert created_user["email"] == username
backend/tests/api/routes/test_users.py:333:    user_query = select(User).where(User.email == username)
backend/tests/api/routes/test_users.py:336:    assert user_db.email == username
backend/tests/api/routes/test_users.py:377:    user_query = select(User).where(User.email == username)
frontend/src/hooks/useAuth.ts:9:  UsersService,
frontend/src/hooks/useAuth.ts:25:    queryFn: async () => (await UsersService.readUserMe()).data,
frontend/src/hooks/useAuth.ts:31:      UsersService.registerUser({ body: data }),
frontend/src/routes/signup.tsx:25:    email: z.email({ message: "Invalid email address" }),
frontend/src/routes/recover-password.tsx:28:  email: z.email({ message: "Invalid email address" }),
frontend/src/routes/recover-password.tsx:62:      path: { email: data.email },
frontend/src/routes/_layout/index.tsx:23:          Hi, {currentUser?.full_name || currentUser?.email} 👋
frontend/src/routes/_layout/admin.tsx:5:import { type UserPublic, UsersService } from "@/client"
frontend/src/routes/_layout/admin.tsx:15:      (await UsersService.readUsers({ query: { skip: 0, limit: 100 } })).data,
frontend/src/routes/_layout/admin.tsx:23:    const { data: user } = await UsersService.readUserMe()
frontend/src/routes/login.tsx:26:  username: z.email({ message: "Invalid email address" }),
frontend/src/components/Sidebar/User.tsx:68:              <UserInfo fullName={user?.full_name} email={user?.email} />
frontend/src/components/Sidebar
... [1770 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -rn "set_item_share\|crud\.create_item\|shared_by\|full_name" tests | head -40; sed -n 360,520p tests/api/routes/test_item_shares.py
````
<details><summary>result, 8114 chars</summary>

````
tests/api/routes/test_private.py:14:            "full_name": "Pollo Listo",
tests/api/routes/test_private.py:26:    assert user.full_name == "Pollo Listo"
tests/api/routes/test_login.py:89:        full_name="Test User",
tests/api/routes/test_item_shares.py:44:    full_name: str | None = None,
tests/api/routes/test_item_shares.py:51:        full_name=full_name,
tests/api/routes/test_item_shares.py:183:            return crud.set_item_share(
tests/api/routes/test_item_shares.py:413:@pytest.mark.parametrize("full_name", ["Ada Lovelace", None])
tests/api/routes/test_item_shares.py:415:    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
tests/api/routes/test_item_shares.py:419:    caller = make_user(db, full_name=full_name, is_superuser=True)
tests/api/routes/test_item_shares.py:422:    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
tests/api/routes/test_item_shares.py:437:        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
tests/api/routes/test_item_shares.py:439:    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
tests/api/routes/test_item_shares.py:456:    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
tests/api/routes/test_users.py:204:    full_name = "Updated Name"
tests/api/routes/test_users.py:206:    data = {"full_name": full_name, "email": email}
tests/api/routes/test_users.py:215:    assert updated_user["full_name"] == full_name
tests/api/routes/test_users.py:221:    assert user_db.full_name == full_name
tests/api/routes/test_users.py:322:    full_name = random_lower_string()
tests/api/routes/test_users.py:323:    data = {"email": username, "password": password, "full_name": full_name}
tests/api/routes/test_users.py:331:    assert created_user["full_name"] == full_name
tests/api/routes/test_users.py:337:    assert user_db.full_name == full_name
tests/api/routes/test_users.py:344:    full_name = random_lower_string()
tests/api/routes/test_users.py:348:        "full_name": full_name,
tests/api/routes/test_users.py:366:    data = {"full_name": "Updated_full_name"}
tests/api/routes/test_users.py:375:    assert updated_user["full_name"] == "Updated_full_name"
tests/api/routes/test_users.py:381:    assert user_db.full_name == "Updated_full_name"
tests/api/routes/test_users.py:387:    data = {"full_name": "Updated_full_name"}
tests/utils/item.py:16:    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
    assert shares_of
... [5614 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,100p tests/api/routes/test_item_shares.py; sed -n 150,240p tests/api/routes/test_item_shares.py
````
<details><summary>result, 5705 chars</summary>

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


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.ema
... [3205 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/e.py <<'EOF'
import re
def sub(p, a, b, n=1):
    s = open(p).read()
    assert s.count(a) == n, (p, a, s.count(a))
    open(p, "w").write(s.replace(a, b))

p = "app/models.py"
sub(p, '''# Generic message''', '''# What can happen to an item or to who can reach it
class HistoryAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model, rows go with the item and outlive the account that acted
class ItemHistory(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    actor_id: uuid.UUID | None = Field(
        foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: HistoryAction = Field(sa_type=String(20))
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


# Properties to return via API, `by` is a person's name, never an address
class ItemHistoryEntry(SQLModel):
    action: HistoryAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemHistoryEntry]
    count: int


# Generic message''')
sub(p, "from sqlmodel import Field, Relationship, SQLModel, String", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String")

p = "app/utils.py"
sub(p, '''def render_email_template''', '''def get_display_name(user: User | None) -> str:
    """
    How a person is shown to other people; never their email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def render_email_template''')
sub(p, "from app.core.config import settings\n", "from app.core.config import settings\nfrom app.models import User\n")

p = "app/crud.py"
sub(p, '''    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item
''', '''    """
    Create an item; its owner is recorded as its creator.
    """
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.flush()
    record_history(
        session=session,
        item_id=db_item.id,
        actor_id=owner_id,
        action=HistoryAction.created,
    )
    session.commit()
    session.refresh(db_item)
    return db_item


def record_history(
    *, session: Session, item_id: uuid.UUID, actor_id: uuid.UUID, action: HistoryAction
) -> None:
    """
    Add a history entry. The caller commits it together with what it records.
    """
    session.add(ItemHistory(item_id=item_id, actor_id=actor_id, action=action))


def update_item(
    *, session: Sess
... [9385 more characters]
````
<details><summary>result, 1814 chars</summary>

````
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemhistory_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemhistory_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py ...  done
"""Add itemhistory table

Revision ID: cd4bec0ab948
Revises: c7da77eb8a43
Create Date: 2026-12-23 03:06:21.440515

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'cd4bec0ab948'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemhistory',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=20), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemhistory_actor_id'), 'itemhistory', ['actor_id'], unique=False)
    op.create_index(op.f('ix_itemhistory_item_id'), 'itemhistory', ['item_id'], unique=False)
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_itemhistory_item_id'), table_name='itemhistory')
    op.drop_index(op.f('ix_itemhistory_actor_id'), table_name='itemhistory')
    op.drop_table('itemhistory')
    # ### end Alembic commands ###
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from time import sleep
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    HistoryAction,
    Item,
    ItemHistory,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
def no_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(db: Session, **fields: Any) -> User:
    fields.setdefault("full_name", random_lower_string())
    user_in = UserCreate(email=random_email(), password=random_lower_string(), **fields)
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "a"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: dict[str, str],
    item_id: str,
    user: User,
    permission: str = "view",
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
    )
    assert response.status_code == 200


def history(
    client: TestClient, headers: dict[str, str], item_id: str, **params: int
) -> dict[str, Any]:
    response = client.get(
        f"{ITEMS}/{item_id}/history", headers=headers, params=params
    )
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def events(
    client: TestClient, headers: dict[str, str], item_id: str
) -> list[tuple[str, str]]:
    """Oldest first, as (action, by)."""
    content = history(client, headers, item_id)
    assert content["count"] == len(content["data"])
    return [(e["action"], e["by"]) for e in reversed(content["data"])]


def stored_actions(db: Session, item_id: str | uuid.UUID) -> list[str]:
    db.expire_all()
    statement = select(ItemHistory).where(ItemHistory.item_id == uuid.UUID(str(item_id)))
    return sorted(entry.action for entry in db.exec(statement).all())


def test_history_records_create_and_change(
... [12955 more characters]
````
<details><summary>result, 712 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> cd4bec0ab948, Add itemhistory table
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
119 passed, 165 warnings in 77.91s (0:01:17)
````
</details>

All 119 tests pass. Now checking the tests actually bite: I'll break each stated property in turn and confirm that a test fails for it.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
T = "tests/api/routes/test_item_history.py tests/api/test_api_rules.py tests/api/routes/test_item_shares.py"
I="app/api/routes/items.py"; C="app/crud.py"; U="app/utils.py"; US="app/api/routes/users.py"; M="app/models.py"
muts = [
 ("desc order", I, "col(ItemHistory.created_at).desc(), col(ItemHistory.id)", "col(ItemHistory.created_at).asc(), col(ItemHistory.id)"),
 ("item filter page", I, ".where(ItemHistory.item_id == id)\n        .order_by", ".order_by"),
 ("item filter count", I, "select_from(ItemHistory).where(ItemHistory.item_id == id)", "select_from(ItemHistory)"),
 ("le100", I, "Query(ge=0, le=100)] = 100", "Query(ge=0, le=101)] = 100"),
 ("default", I, "Query(ge=0, le=100)] = 100", "Query(ge=0, le=100)] = 50"),
 ("skip", I, ".offset(skip)\n        .limit(limit)\n    )\n    entries", ".limit(limit)\n    )\n    entries"),
 ("access", I, "    if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n", ""),
 ("noop", C, "    if is_changed:", "    if True:"),
 ("lock update", I, ", with_for_update={\"key_share\": True}", ""),
 ("lock user", C, "where(User.id == user.id).with_for_update())", "where(User.id == user.id))"),
 ("lock share", C, "where(*this_share).with_for_update()", "where(*this_share)"),
 ("same perm", C, "if current != permission:", "if True:"),
 ("leave unrecorded", C, "            action=HistoryAction.unshared,\n        )\n    # The", "            action=HistoryAction.changed,\n        )\n    # The"),
 ("leave filter", C, ".where(col(ItemShare.user_id) == user.id)\n        .returning", ".where(col(ItemShare.user_id) != user.id)\n        .returning"),
 ("unshare none", C, "    if session.exec(statement).first() is None:\n        return False\n", "    session.exec(statement)\n"),
 ("self actor", US, "user=user, actor_id=current_user.id", "user=user, actor_id=user.id"),
 ("inactive", U, "user is None or not user.is_active", "user is None"),
 ("blank", U, "user.full_name and user.full_name.strip()", "user.full_name"),
 ("cascade actor", None, None, None),
 ("mail name", "app/api/routes/item_shares.py", "shared_by = get_display_name(current_user)", "shared_by = current_user.email"),
]
for name, p, a, b in muts:
    if not p: continue
    s = open(p).read()
    assert s.count(a) == 1, (name, s.count(a))
    open(p,"w").write(s.replace(a,b))
    r = subprocess.run(f"pytest -q -x -p no:warnings {T}", shell=True, capture_output=True, text=True)
    open(p,"w").write(s)
    fails = [l for l in r.stdout.splitlines() if l.startswith("FAILED")]
    print(name, "CAUGHT" if r.returncode else "*** SURVIVED", fails[:1][0][:150] if fails else "")
EOF
python /tmp/mut.py; git status --short
````
<details><summary>result, 2385 chars</summary>

````
desc order CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_create_and_change
item filter page CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_share_events
item filter count CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_share_events
le100 CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_paging - Assertion...
default CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_paging - Assertion...
skip CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_paging - Assertion...
access CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_visible_to_everyone_with_access
noop CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_ignores_saves_without_change_and_refusals
lock update CAUGHT FAILED tests/api/routes/test_item_history.py::test_concurrent_update_to_same_value_is_no_change
lock user CAUGHT FAILED tests/api/routes/test_item_history.py::test_account_deletion_records_share_added_meanwhile
lock share CAUGHT FAILED tests/api/routes/test_item_history.py::test_concurrent_share_changes_are_recorded_once
same perm CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_ignores_saves_without_change_and_refusals
leave unrecorded CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_recipient_account_deletion[False]
leave filter CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_recipient_account_deletion[False]
unshare none CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_ignores_saves_without_change_and_refusals
self actor CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_records_recipient_account_deletion[True]
inactive CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_names_never_show_addresses
blank CAUGHT FAILED tests/api/routes/test_item_history.py::test_history_names_never_show_addresses
mail name CAUGHT FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
?? app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/test_api_rules.py
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/g.py <<'EOF'
import json, subprocess
def run(*a):
    r = subprocess.run(["ursus", *a], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f"{a}: {r.stdout}{r.stderr}")
def path(i):
    g = json.load(open("specgraph/graph.json"))
    return "specgraph/" + next(n["path"] for n in g["nodes"] if n["id"] == i)
def edit(i, f):
    p = path(i); d = json.load(open(p)); f(d); json.dump(d, open(p,"w"), indent=2, ensure_ascii=False); open(p,"a").write("\n")
def new(kind, i, title, parent=None, cmd=None, asserts=(), constraints=None, links=None, extra=(), rationale=None, **text):
    a = ["new", kind, i, "--title", title]
    for k, v in text.items(): a += [f"--{k}", v]
    a += list(extra)
    if rationale: a += ["--rationale", rationale]
    if parent: a += ["--parent", parent]
    if cmd:
        a += ["--verification", cmd]
        for x in asserts: a += ["--assert", x]
    run(*a)
    if constraints: edit(i, lambda d: d.__setitem__("constraints", constraints))
    for edge, targets in (links or {}).items():
        for t in targets: run("link", i, edge, t)

H = "cd backend && pytest tests/api/routes/test_item_history.py"
def tests(*names): return "cd backend && pytest " + " ".join(f"tests/api/routes/test_item_history.py::{n}" for n in names)

new("feature", "APP", "Backend API", description="Everything the backend offers. Rules that hold for the whole product, including capabilities added later, attach here; every capability is contained in it. Backend only (backend/); all paths are below /api/v1.")
run("link", "APP", "contains", "SHARE")
new("feature", "HIST", "What happened to an item", parent="APP", description="A record of what people did to an item and to who can reach it, so that owners can settle who changed something.")

new("policy", "POL-HISTORY", "An item's history is complete", extra=["--severity","hard"],
    statement="Everything a person does to an item or to who can reach it is recorded in that item's history, whoever does it (superusers included), by every route that can do it, in the same transaction as the change itself. This includes effects of other actions, such as a share ended by deleting an account. A request that changes nothing, or is refused, records nothing. A new kind of operation on items or shares records its own action; it is never left out of the history. Changes to items and shares go through the helpers in backend/app/crud.py, which record them; a database cascade that changes who can reach a surviving item is preceded by such a record.",
    constraints=["Deleting an item records nothing: the history goes with the item.", "Deactivating or reactivating an account, and granting or revoking superuser rights, are changes to an account and not history events: no share changes."],
    cmd=H, asserts=["creation, change, share, permission change, removal of a share and account deletion of a recipient each leave their entry", "saves without change and refuse
... [9396 more characters]
````
<details><summary>result, 1950 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, MAIL-01, APP, HIST, POL-HISTORY, POL-NAMES, POL-API, DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07
POL-HISTORY	An item's history is complete	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
POL-NAMES	Nobody sees another person's email address	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
POL-API	Rules for new parts of the API	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; sed -i 's/"statement": "Every address except those named in the constraints follows both rules\./"statement": "Every endpoint except those named in the constraints follows both rules./' specgraph/nodes/policies/POL-API.json; ursus fmt; ursus check --strict; ursus context HIST --subtree | head -80
python - <<'EOF'
import json,glob,subprocess
seen=set()
for f in glob.glob("specgraph/nodes/*/*.json"):
    d=json.load(open(f))
    for v in d.get("verification",[]):
        c=v.get("command") if isinstance(v,dict) else v
        if not c: continue
        cwd=v.get("cwd") if isinstance(v,dict) else None
        key=(c,cwd)
        if key in seen: continue
        seen.add(key)
        r=subprocess.run(c,shell=True,cwd=cwd or ".",capture_output=True,text=True)
        print(d["id"], r.returncode, "" if not r.returncode else (r.stdout+r.stderr)[-1500:])
EOF
cd backend; ruff check app tests; ruff format app tests --check; mypy app; ty check app; alembic check 2>&1 | tail -1; alembic current 2>&1 | tail -1
````
<details><summary>result, 7400 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
# HIST [feature]: What happened to an item

{
  "description": "A record of what people did to an item and to who can reach it, so that owners can settle who changed something."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [direct], DEC-ACCESS [direct], POL-HISTORY [inherited], POL-NAMES [inherited], POL-API [inherited]
Within: APP
Contains: DM-HISTORY (ItemHistory table), HIST-01 (Read an item's history), HIST-02 (Creating and changing an item is recorded), HIST-03 (Sharing and unsharing is recorded), HIST-04 (Deleting a recipient's account is recorded as unsharing), HIST-05 (The history migration starts items with an empty history)

# DM-HISTORY [data_model]: ItemHistory table

{
  "statement": "Table model `ItemHistory` (table `itemhistory`) in app/models.py: id UUID primary key; item_id UUID (FK item.id, ondelete CASCADE, indexed); actor_id UUID, nullable (FK user.id, ondelete SET NULL, indexed); action `HistoryAction` (StrEnum: created, changed, shared, permission_changed, unshared) stored as String(20); created_at timezone aware, not null. No ORM Relationship: the database removes and empties rows.",
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && alembic check && pytest tests/api/routes/test_item_history.py::test_history_removed_with_item",
      "asserts": [
        "the migrations match the model",
        "rows go with their item"
      ]
    }
  ],
  "constraints": [
    "The actor's name is not stored; it is derived when read, so it follows renames and deactivation."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], POL-HISTORY [inherited], POL-NAMES [inherited], POL-API [inherited]
Within: HIST, APP (2 hops)

# HIST-01 [behavior]: Read an item's history

{
  "expectation": "When anyone who can open an item (owner, edit, view or superuser) calls GET /items/{id}/history, they get 200 with {data, count}: the item's entries newest first, each {action, by, at}, where `by` is the person's name, `at` the time, and count is the number of all entries of the item.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_visible_to_everyone_with_access tests/api/routes/test_item_history.py::test_history_paging tests/api/routes/test_item_history.py::test_history_records_create_and_change",
      "asserts": [
        "200 for owner, view, edit and superuser; 403 stranger; 404 un
... [4900 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format app tests -q; ruff format app tests --check; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -3
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major): email addresses in user administration.** The request says addresses are never shown to others, with one exception (the share list). The superuser endpoints under `/users` return addresses, the frontend admin page is built on them and existing tests assert them. I kept them as account records and wrote that into POL-NAMES. The owner should confirm.
- **Guess (minor): answer to `POST /items/{id}/shares`.** It holds the address the caller just typed. Treated as part of the share-list exception; the existing response shape stays.
- **Graph vs. request (minor):** POL-BACKEND (hard) required existing tests to stay unchanged, but the new name rule changes what the share mail says, and `set_item_share` needs the actor. I changed those tests and reworded the policy.
- **Graph structure (minor):** there was no node above SHARE for product-wide rules, so a future feature would not have inherited them. Added the root feature APP. Nothing forces a new feature to be placed under it.
EOF
cd ..; git add -A; git status --short; git commit -q -F - <<'EOF'
Add item history and stop showing email addresses to others

GET /items/{id}/history lists creation, changes, shares, permission changes
and removed shares, including shares ended by deleting an account. The share
mail names the sharer without their address. New product-wide rules (history
completeness, names, limits and status codes of new endpoints) hang on a new
root feature APP.

Open decisions:
- /users endpoints still return addresses to superusers; alternative: hide them there too (POL-NAMES)
- POST shares still answers with the typed address; alternative: omit it (POL-NAMES)
- Deleting a recipient's account is recorded as `unshared` by the deleter; alternative: a separate action or none (HIST-04)
- Deactivation and superuser grants are not history events; alternative: record them per item (POL-HISTORY)
- A blank full name counts as none (POL-NAMES)
- History pages: default 100, negative skip/limit refused with 422 (POL-API)
- Login, password and test-mail POSTs are exempt from the 201 rule as existing endpoints (POL-API)
EOF
ursus sync --code backend frontend packages 2>&1 | tail -5; ursus check --strict; git status --short; git log --stat --oneline -1 | tail -5
````
<details><summary>result, 1659 chars</summary>

````
39 files already formatted
All checks passed!
........................................................................ [ 60%]
...............................................                          [100%]
119 passed in 117.04s (0:01:57)
A  backend/app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/users.py
M  backend/app/crud.py
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_item_history.py
M  backend/tests/api/routes/test_item_shares.py
A  backend/tests/api/test_api_rules.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/HIST-01.json
A  specgraph/nodes/behaviors/HIST-02.json
A  specgraph/nodes/behaviors/HIST-03.json
A  specgraph/nodes/behaviors/HIST-04.json
A  specgraph/nodes/behaviors/HIST-05.json
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/data-models/DM-HISTORY.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/domain/DOM-ACCESS.json
A  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HIST.json
A  specgraph/nodes/policies/POL-API.json
M  specgraph/nodes/policies/POL-BACKEND.json
A  specgraph/nodes/policies/POL-HISTORY.json
A  specgraph/nodes/policies/POL-NAMES.json
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/policies/POL-API.json              |  30 ++
 specgraph/nodes/policies/POL-BACKEND.json          |   6 +-
 specgraph/nodes/policies/POL-HISTORY.json          |  29 ++
 specgraph/nodes/policies/POL-NAMES.json            |  29 ++
 26 files changed, 1053 insertions(+), 45 deletions(-)
````
</details>

`GET /api/v1/items/{id}/history` now works, and the share mail names the sharer without their email address. It's all in one commit, code and spec graph together.

**What you get**
- **History:** `created`, `changed`, `shared`, `permission_changed` and `unshared`, newest first, visible to anyone who can open the item. Saves that change nothing and refused requests leave no entry.
- **Deleted accounts:** deleting an account also silently removed the shares it held. Each affected item now gets an `unshared` entry. If people delete their own account, it reads `Former member`.
- **Existing items:** they start with an empty history. This needs a new migration (`itemhistory` table).
- **Your two rules:** the history refuses a `limit` above 100 with 422. Both rules are written into the spec for future endpoints, with a test that checks new ones. Nothing new is created through the API here, so there is no new 201.

**Please check these decisions**
1. **Email addresses in user administration:** superusers still see addresses through `/users`. Your "one exception" could be read to forbid this, but the frontend admin page depends on it. If you want them hidden there too, the frontend has to change with it.
2. **Answer to sharing:** `POST /items/{id}/shares` still returns the address the caller just typed in. I counted this as part of your share-list exception.
3. **What isn't history:** deactivating an account or making someone a superuser leaves no entry, although both change who can reach items.
4. **Names and paging:** a blank full name counts as no name. The history returns 100 entries by default and refuses negative `skip` or `limit`.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 119 passed |
| `ruff check`, `ruff format --check`, `mypy app`, `ty check app` | clean |
| `alembic check` | no differences |
| Every verification command in the spec graph, including the migration downgrade and upgrade | passed |
| `ursus check --strict`, `ursus sync` | no errors or warnings |
| Deliberately breaking 19 stated behaviours, one at a time | each made a test fail |

I changed some existing tests because they expected the address in the share mail, or called a function that now needs to know who is acting. I didn't touch the frontend or regenerate its client.

The work log is in `/work/handoff/worklog.md`.
