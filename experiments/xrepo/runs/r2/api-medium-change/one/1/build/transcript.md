# 1 / build


**1. Bash** 
````
git status && git log --oneline | head -8 && ls -a . specgraph specgraph/nodes .claude/skills /work/handoff && cat CLAUDE.md AGENTS.md 2>/dev/null; ursus --help
````
<details><summary>result, 2652 chars</summary>

````
On branch main
nothing to commit, working tree clean
776b42e Initial commit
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
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgra
... [152 more characters]
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 8322 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5822 more characters]
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5164fcf9-0024-4922-921d-6576b08b5cbe/tool-results/b2i61fms3.txt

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
cd /opt/ursus/docs && cat workflow.md node-types.md edge-types.md minimalism.md constraints.md cli.md
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5164fcf9-0024-4922-921d-6576b08b5cbe/tool-results/b04wvqcyh.txt

Preview (first 2KB):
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
...
</persisted-output>
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**5. Bash** 
````
git ls-files backend scripts hooks .github .pre-commit-config.yaml frontend/src packages | grep -v '\.svg\|\.png' ; cat .pre-commit-config.yaml
````
<details><summary>result, 9459 chars</summary>

````
.github/artifact-viewer.yml
.github/dependabot.yml
.github/latest-changes.yml
.github/pr-push.yml
.github/pr-submit.yml
.github/workflows/actions.lock
.github/workflows/bump-pre-commit-hooks.yml
.github/workflows/coverage-status.yml
.github/workflows/create-draft-release.yml
.github/workflows/deploy-docker-compose.yml
.github/workflows/deploy.yml
.github/workflows/detect-conflicts.yml
.github/workflows/guard-dependencies.yml
.github/workflows/issue-manager.yml
.github/workflows/playwright.yml
.github/workflows/pre-commit.yml
.github/workflows/prepare-release.yml
.github/workflows/test-backend.yml
.github/workflows/test-docker-compose.yml
.github/workflows/zizmor.yml
.pre-commit-config.yaml
backend/.dockerignore
backend/.gitignore
backend/Dockerfile
backend/README.md
backend/alembic.ini
backend/app/__init__.py
backend/app/alembic/README
backend/app/alembic/env.py
backend/app/alembic/script.py.mako
backend/app/alembic/versions/.keep
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
backend/app/alembic/versions/e2412789c190_initialize_models.py
backend/app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
backend/app/api/__init__.py
backend/app/api/deps.py
backend/app/api/main.py
backend/app/api/routes/__init__.py
backend/app/api/routes/item_shares.py
backend/app/api/routes/items.py
backend/app/api/routes/login.py
backend/app/api/routes/private.py
backend/app/api/routes/users.py
backend/app/api/routes/utils.py
backend/app/core/__init__.py
backend/app/core/config.py
backend/app/core/db.py
backend/app/core/security.py
backend/app/crud.py
backend/app/email-templates/item_shared.html
backend/app/email-templates/new_account.html
backend/app/email-templates/reset_password.html
backend/app/email-templates/test_email.html
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/pyproject.toml
backend/scripts/format.sh
backend/scripts/lint.sh
backend/scripts/prestart.sh
backend/scripts/test.sh
backend/scripts/tests-start.sh
backend/tests/__init__.py
backend/tests/api/__init__.py
backend/tests/api/routes/__init__.py
backend/tests/api/routes/test_item_shares.py
backend/tests/api/routes/test_items.py
backend/tests/api/routes/test_items_sharing.py
backend/tests/a
... [6959 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && ls */ && for f in features/* policies/* domain/* decisions/* data-models/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 9068 chars</summary>

````
behaviors/:
DATA-01.json
DATA-02.json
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

data-models/:
DM-SHARE.json

decisions/:
DEC-ACCESS.json
DEC-MAIL.json

domain/:
DOM-ACCESS.json

features/:
SHARE-DATA.json
SHARE-ITEMS.json
SHARE-MAIL.json
SHARE-MANAGE.json
SHARE.json

policies/:
POL-BACKEND.json
=== features/SHARE-DATA.json
{
  "id": "SHARE-DATA",
  "type": "feature",
  "title": "Share storage",
  "description": "The share table, its migration and its lifetime.",
  "links": {
    "contains": [
      "DM-SHARE",
      "DATA-01",
      "DATA-02"
    ]
  }
}
=== features/SHARE-ITEMS.json
{
  "id": "SHARE-ITEMS",
  "type": "feature",
  "title": "Item endpoints for shared users",
  "description": "What the existing /items endpoints do once items can be shared.",
  "links": {
    "contains": [
      "ITEM-01",
      "ITEM-02",
      "ITEM-03",
      "ITEM-04",
      "ITEM-05",
      "ITEM-06",
      "ITEM-07"
    ]
  }
}
=== features/SHARE-MAIL.json
{
  "id": "SHARE-MAIL",
  "type": "feature",
  "title": "Share notification email",
  "description": "The email a person gets when an item is first shared with them.",
  "links": {
    "contains": [
      "MAIL-01",
      "MAIL-02"
    ]
  }
}
=== features/SHARE-MANAGE.json
{
  "id": "SHARE-MANAGE",
  "type": "feature",
  "title": "Share management endpoints",
  "description": "Endpoints under /items/{id}/shares.",
  "links": {
    "contains": [
      "MANAGE-01",
      "MANAGE-02",
      "MANAGE-03",
      "MANAGE-04",
      "MANAGE-05",
      "MANAGE-06",
      "MANAGE-07"
    ]
  }
}
=== features/SHARE.json
{
  "id": "SHARE",
  "type": "feature",
  "title": "Share items with other users",
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.",
  "links": {
    "contains": [
      "SHARE-DATA",
      "SHARE-ITEMS",
      "SHARE-MANAGE",
      "SHARE-MAIL"
    ]
  }
}
=== policies/POL-BACKEND.json
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/
... [6568 more characters]
````
</details>

**7. Bash** 
````
for f in behaviors/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 18160 chars</summary>

````
=== behaviors/DATA-01.json
{
  "id": "DATA-01",
  "type": "behavior",
  "title": "Migration adds the share table and is reversible",
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
    "The migration only creates and drops itemshare; existing tables and rows are not altered."
  ],
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== behaviors/DATA-02.json
{
  "id": "DATA-02",
  "type": "behavior",
  "title": "Shares disappear with the item or either account",
  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.",
  "constraints": [
    "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
    "Deactivating an account (is_active=false) removes nothing."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account",
      "asserts": [
        "each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows",
        "recipient test also finds the item still there"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
=== behaviors/ITEM-01.json
{
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/ro
... [15660 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat models.py crud.py api/main.py api/routes/item_shares.py api/routes/items.py api/deps.py utils.py
````
<details><summary>result, 26027 chars</summary>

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
... [23527 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py; cat app/alembic/versions/c7da*.py app/api/routes/users.py; cat pyproject.toml scripts/*.sh ../scripts/generate-client.sh
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (44KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/5164fcf9-0024-4922-921d-6576b08b5cbe/tool-results/b8glswj2n.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template && cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json packages/react-email/ui/Callout.tsx backend/app/email-templates/item_shared.html; grep -rn "react-email\|email-templates\|email template" backend/README.md development.md CONTRIBUTING.md README.md; ls node_modules packages/react-email/node_modules frontend/node_modules | head; which bun npm node; grep -n -i 'share' frontend/src -r | grep -v '^frontend/src/client' | head; grep -c -i share frontend/src/client/*.ts
````
<details><summary>result, 10400 chars</summary>

````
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
import { Section, Text } from "@react-email/components"

type CalloutProps = React.PropsWithChildren

export const Callout = ({ children }: CalloutProps) => (
  <Section style={calloutStyle}>{children}</Section>
)

type DetailProps = { label: s
... [7900 more characters]
````
</details>

**11. Bash** 
````
sed -n 1,200p tests/api/routes/test_item_shares.py
````
<details><summary>result, 6059 chars</summary>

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
... [3559 more characters]
````
</details>

**12. Bash** 
````
sed -n 200,600p tests/api/routes/test_item_shares.py
````
<details><summary>result, 10849 chars</summary>

````
    *,
    email: str,
    status_code: int,
    detail: str,
) -> None:
    """Both the owner and a superuser are refused; nothing is stored or sent."""
    item, owner = make_item(db)
    body = {"email": email or owner.email, "permission": "view"}
    for caller in (owner, make_user(db, is_superuser=True)):
        response = client.post(
            shares_url(item), headers=headers_for(client, db, caller), json=body
        )
        assert response.status_code == status_code
        assert response.json() == {"detail": detail}
    assert shares_of(db, item) == {}
    send_email.assert_not_called()


def test_create_share_with_owner_refused(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email="",  # the item's owner
        status_code=400,
        detail="Cannot share an item with its owner",
    )


def test_create_share_unknown_email(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email=random_email(),
        status_code=404,
        detail="User not found",
    )


def test_create_share_inactive_user(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email=make_user(db, is_active=False).email,
        status_code=404,
        detail="User not found",
    )


def test_read_shares(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    other_item, _ = make_item(db)
    viewer = make_user(db)
    inactive = make_user(db, is_active=False)
    add_share(db, item, viewer)
    add_share(db, item, inactive, SharePermission.edit)
    add_share(db, other_item, make_user(db))

    expected = [
        {
            "item_id": str(item.id),
            "user_id": str(user.id),
            "email": user.email,
            "permission": permission,
        }
        for user, permission in ((inactive, "edit"), (viewer, "view"))
    ]
    for headers in (headers_for(client, db, owner), superuser_token_headers):
        response = client.get(shares_url(item), headers=headers)
        assert response.status_code == 200
        assert response.json() == {"data": expected, "count": 2}


def test_read_shares_paging(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    now = get_datetim
... [8349 more characters]
````
</details>

**13. Bash** 
````
cat tests/api/routes/test_items_sharing.py | head -90; cat tests/conftest.py tests/utils/*.py; cat app/alembic/versions/c7da*.py; ls app/alembic/versions
````
<details><summary>result, 8031 chars</summary>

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
... [5531 more characters]
````
</details>

**14. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md; sed -n 1,200p workflow.md; cat cli.md
````
<details><summary>result, 27278 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [24778 more characters]
````
</details>

**15. Bash** 
````
cd /opt/ursus/docs && cat node-types.md edge-types.md constraints.md; cd /work/full-stack-fastapi-template; ursus check --strict; ursus lint; ursus new --help; cd backend; pytest -q 2>&1 | tail -5; mypy app; ty check app; ruff check app; ruff format app --check; typos --version; which pre-commit prek
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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
- forbidden: `description`, `stat
... [7539 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, '''# Database model, no ORM relationships''', '''# A share is pending until the invited person accepts it
class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# Database model, no ORM relationships''')
sub(m, '''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when''', '''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # Until when the invitation can be accepted, None once it is accepted
    expires_at: datetime | None = None
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )


# Properties to receive when''')
sub(m, '''    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int
''', '''    permission: SharePermission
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
sub(c, '''from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, select, update
''', '''from collections.abc import Sequence
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update
''')
sub(c, '''def _item_access(''', '''INVITATION_LIFETIME = timedelta(days=14)


def is_lapsed(expires_at: datetime | None) -> bool:
    """A lapsed invitation counts as never sent; accepted shares never lapse."""
    return expires_at is not None and expires_at <= get_datetime_utc()


def _item_access(''')
sub(c, '''    return _item_access(user, item, share.permission if share else None)
''', '''    # A pending invitation gives no access
    accepted = share is not None and share.expires_at is None
    return _item_access(user, item, share.permission if share and accepted else None)
''')
sub(c, '''    Access per item id, loading the user's shares in one query.
''', '''    Access per item id, loading the user's accepted shares in one query.
''')
sub(c, '''        col(ItemShare.item_id).in_([item.id for item in items]),
    )''', '''        col(ItemShare.item_id).in_([item.id for item in items]),
        col(ItemShare.expires_at).is_(None),
    )''')
s = pathlib.Path(c).read_text()
s = s[:s.index("def set_item_sha
... [12013 more characters]
````
<details><summary>result, 522 chars</summary>

````
2:  "name": "fastapi-full-stack-template",
3:  "private": true,
4:  "workspaces": [
5:    "frontend",
6:    "packages/*"
8:  "scripts": {
9:    "dev": "bun run --filter frontend dev",
10:    "lint": "bun run --filter frontend lint",
11:    "test": "bun run --filter frontend test",
12:    "test:ui": "bun run --filter frontend test:ui",
13:    "email:dev": "bun run --filter emails dev",
14:    "email:export": "bun run --filter emails export"
[1.11ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [5.51s]
````
</details>

**17. Bash** 
````
bun run email:export 2>&1 | tail -8; git status --short; git diff --stat; cd backend && alembic revision --autogenerate -m "Add invitation columns to itemshare" 2>&1 | tail -5; cat $(ls -t app/alembic/versions/*.py | head -1)
````
<details><summary>result, 3326 chars</summary>

````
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
?? backend/app/api/routes/invitations.py
 backend/app/api/main.py                      |  11 ++-
 backend/app/api/routes/item_shares.py        |  76 +++++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 118 +++++++++++++++++++++------
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  27 ++++++
 backend/app/utils.py                         |   7 +-
 packages/react-email/emails/item_shared.tsx  |  16 ++--
 8 files changed, 198 insertions(+), 60 deletions(-)
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemshare_invited_by_id' on '('invited_by_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (invited_by_id)(id) on table itemshare
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'itemshare'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py ...  done
"""Add invitation columns to itemshare

Revision ID: 4fe8251e1d11
Revises: c7da77eb8a43
Create Date: 2026-12-22 15:54:10.794911

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '4fe8251e1d11'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('itemshare', sa.Column('expires_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=True))
    op.add_column('itemshare', sa.Colum
... [826 more characters]
````
</details>

**18. Bash** 
````
f=$(ls app/alembic/versions/4fe8*.py) && python - "$f" <<'EOF'
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
s = s[:s.index("def upgrade")] + '''def upgrade():
    # Existing rows keep expires_at NULL, which means accepted
    op.add_column(
        "itemshare",
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.add_column("itemshare", sa.Column("invited_by_id", sa.Uuid(), nullable=True))
    op.create_index(
        op.f("ix_itemshare_invited_by_id"), "itemshare", ["invited_by_id"]
    )
    op.create_foreign_key(
        "itemshare_invited_by_id_fkey",
        "itemshare",
        "user",
        ["invited_by_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade():
    # Without expires_at every row is a share: unaccepted ones must not survive
    op.execute("DELETE FROM itemshare WHERE expires_at IS NOT NULL")
    op.drop_constraint("itemshare_invited_by_id_fkey", "itemshare", type_="foreignkey")
    op.drop_index(op.f("ix_itemshare_invited_by_id"), table_name="itemshare")
    op.drop_column("itemshare", "invited_by_id")
    op.drop_column("itemshare", "expires_at")
'''
s = s.replace("import sqlmodel.sql.sqltypes\n", "")
p.write_text(s)
EOF
alembic upgrade head && alembic check && alembic downgrade fe56fa70289e && alembic upgrade head && alembic check
````
<details><summary>result, 5738 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 4fe8251e1d11, Add invitation columns to itemshare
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
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.war
... [3238 more characters]
````
</details>

Now the tests: a new file for the invitation behaviour, a migration test, and updates to the sharing tests whose expected behaviour changed.


**19. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
import pathlib
p = pathlib.Path("tests/api/routes/test_item_shares.py")
s = p.read_text()
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

# create: a new share is a pending invitation
sub('''    assert response.status_code == 200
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
''', '''    assert response.status_code == 200
    content = response.json()
    assert content.pop("expires_at") is not None
    assert content == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
        "status": "pending",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    headers = headers_for(client, db, recipient)
    accept = client.post(f"{INVITATIONS}/{item.id}/accept", headers=headers)
    assert accept.status_code == 200
    read = client.get(f"{ITEMS}/{item.id}", headers=headers)
    assert read.status_code == 200
    assert read.json()["access"] == "edit"
''')
sub('''ITEMS = f"{settings.API_V1_STR}/items"
''', '''ITEMS = f"{settings.API_V1_STR}/items"
INVITATIONS = f"{settings.API_V1_STR}/invitations"
''')
sub('''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
''', '''    item, owner = make_item(db)
    recipient = make_user(db)
    item_id, user_id, owner_id = item.id, recipient.id, owner.id
''')
sub('''            return crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
            )
''', '''            is_new, _ = crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
                invited_by_id=owner_id,
            )
            return is_new
''')
sub('''            "permission": permission,
        }
        for user, permission''', '''            "permission": permission,
            "status": "accepted",
            "expires_at": None,
        }
        for user, permission''')
sub('''def test_share_email_sent_on_first_share_only(''', '''def test_invitation_email_sent_once_per_invitation(''')
sub('''        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
    )''', '''        f'{settings.PROJECT_NAME} - {shared_by} invited you to "{item.title}"'
    )''')
sub('''        'shared "<b>Tea</b> & biscuits" with you'
''', '''        'invited you to "<b>Tea</b> & biscuits"'
''')
p.write_text(s)
EOF
python 
... [18455 more characters]
````
<details><summary>result, 1272 chars</summary>

````
40 files left unchanged
All checks passed!
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

app/core/config.py:75
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_invitations.py: 16 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
    return self._jws.encode(

tests/api/routes/test_invitations.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
121 passed, 172 warnings in 57.25s
Success: no issues found in 21 source files
All checks passed!
[This command modified 1 file you've previously read: tests/api/routes/test_item_shares.py. Call Read before editing.]
````
</details>

All 121 tests pass. Next I check that they fail when each property is broken, one mutation at a time.


**20. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
C="app/crud.py"; R="app/api/routes/item_shares.py"; I="app/api/routes/items.py"; V="app/api/routes/invitations.py"; U="app/utils.py"
M = [
 ("lifetime 13d", C, "timedelta(days=14)", "timedelta(days=13)", 1),
 ("get access ignores pending", C, "accepted = share is not None and share.expires_at is None", "accepted = share is not None", 1),
 ("accesses ignores pending", C, "        col(ItemShare.expires_at).is_(None),\n    )\n    permissions", "    )\n    permissions", 1),
 ("list filter pending", I, "        col(ItemShare.expires_at).is_(None),\n", "", 1),
 ("revive lapsed", C, "where=col(ItemShare.expires_at) <= now,", "where=col(ItemShare.expires_at) <= now - INVITATION_LIFETIME,", 1),
 ("repeat extends", C, ".values(permission=permission)\n            .returning", ".values(permission=permission, expires_at=now + INVITATION_LIFETIME)\n            .returning", 1),
 ("accept lapsed", C, "col(ItemShare.expires_at) > get_datetime_utc(),\n        )\n        .values(expires_at=None)", "col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)", 1),
 ("decline accepted/lapsed", C, "delete(ItemShare)\n        .where(\n            col(ItemShare.item_id) == item_id,\n            col(ItemShare.user_id) == user_id,\n            col(ItemShare.expires_at) > get_datetime_utc(),", "delete(ItemShare)\n        .where(\n            col(ItemShare.item_id) == item_id,\n            col(ItemShare.user_id) == user_id,", 1),
 ("accept any user", C, "            col(ItemShare.user_id) == user_id,\n            col(ItemShare.expires_at) > get_datetime_utc(),\n        )\n        .values", "            col(ItemShare.expires_at) > get_datetime_utc(),\n        )\n        .values", 1),
 ("shares list lapsed", R, "count_statement = select(func.count()).select_from(ItemShare).where(*filters)", "count_statement = select(func.count()).select_from(ItemShare).where(filters[0])", 1),
 ("shares data lapsed", R, "        .where(*filters)\n        .order_by", "        .where(filters[0])\n        .order_by", 1),
 ("withdraw lapsed", R, " or crud.is_lapsed(share.expires_at)", "", 1),
 ("email each time", R, "if is_new and expires_at and", "if expires_at and", 1),
 ("inv list lapsed", V, "col(ItemShare.expires_at) > get_datetime_utc(),", "col(ItemShare.expires_at).is_not(None),", 1),
 ("inv list user", V, "        col(ItemShare.user_id) == current_user.id,\n", "", 1),
 ("inv order", V, "col(ItemShare.created_at).desc()", "col(ItemShare.created_at)", 1),
 ("inv paging", V, ".offset(skip)", ".offset(0)", 1),
 ("inv fallback", V, "func.coalesce(col(inviter.email), col(owner.email))", "col(inviter.email)", 1),
 ("inviter is owner", V, "func.coalesce(col(inviter.email), col(owner.email))", "col(owner.email)", 1),
 ("email date", U, '"accept_until": accept_until,', '"accept_until": "",', 1),
]
for name, f, old, new, n in M:
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == n, (name, s.count(old))
... [464 more characters]
````
<details><summary>result, 2183 chars</summary>

````
lifetime 13d CAUGHT 4 failed, 58 passed in 28.38s
get access ignores pending CAUGHT 2 failed, 60 passed in 34.12s
accesses ignores pending CAUGHT 2 failed, 60 passed in 34.53s
list filter pending CAUGHT 3 failed, 59 passed in 31.29s
Traceback (most recent call last):
  File "/tmp/mutate.py", line 30, in <module>
    r = subprocess.run("pytest -q -p no:warnings tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py", shell=True, capture_output=True, text=True, timeout=300)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1221, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 2154, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1268, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command 'pytest -q -p no:warnings tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py' timed out after 300 seconds
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_invitation_migration.py
````
</details>

The "revive lapsed" mutation made `set_item_share` retry forever, so the test run hung rather than failed. I'll kill any leftover pytest process and run the remaining mutations.


**21. Bash** 
````
pkill -f "[p]ytest -q -p no:warnings"; grep -c "now - INVITATION_LIFETIME" app/crud.py; python - <<'EOF'
import re, pathlib
p=pathlib.Path("/tmp/mutate.py"); s=p.read_text()
a=s.index(' ("lifetime 13d"'); b=s.index(' ("repeat extends"')
s=s[:a]+s[b:]
s=s.replace("timeout=300","timeout=150")
p.write_text(s)
EOF
timeout 590 python /tmp/mutate.py; git diff --stat
````
<details><summary>result, 1385 chars</summary>

````
0
repeat extends CAUGHT 2 failed, 60 passed in 17.03s
accept lapsed CAUGHT 1 failed, 61 passed in 18.16s
decline accepted/lapsed CAUGHT 3 failed, 59 passed in 20.75s
accept any user CAUGHT 4 failed, 58 passed in 19.94s
shares list lapsed CAUGHT 1 failed, 61 passed in 19.48s
shares data lapsed CAUGHT 1 failed, 61 passed in 20.84s
withdraw lapsed CAUGHT 1 failed, 61 passed in 34.05s
email each time CAUGHT 3 failed, 59 passed in 28.01s
inv list lapsed CAUGHT 2 failed, 60 passed in 33.06s
inv list user CAUGHT 8 failed, 54 passed in 32.39s
inv order CAUGHT 1 failed, 61 passed in 24.63s
inv paging CAUGHT 1 failed, 61 passed in 41.88s
inv fallback CAUGHT 1 failed, 61 passed in 28.05s
inviter is owner CAUGHT 2 failed, 60 passed in 37.11s
email date CAUGHT 1 failed, 61 passed in 28.15s
 backend/app/api/main.py                      |  11 ++-
 backend/app/api/routes/item_shares.py        |  76 +++++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 118 +++++++++++++++++++++------
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  27 ++++++
 backend/app/utils.py                         |   7 +-
 backend/tests/api/routes/test_item_shares.py |  27 ++++--
 packages/react-email/emails/item_shared.tsx  |  16 ++--
 9 files changed, 217 insertions(+), 68 deletions(-)
````
</details>

Every mutation was caught, including the hang. The code is restored. Now the graph.


**22. Bash** 
````
cd /work/full-stack-fastapi-template && T="cd backend && pytest tests/api/routes/test_invitations.py"
ursus new feature SHARE-INVITE --title "Invitations" --description "How the invited person sees, accepts and declines an invitation; endpoints under /invitations." --parent SHARE
ursus new domain DOM-INVITE --title "A share is an invitation until it is accepted" \
 --statement "Sharing an item invites a person. A share is \`pending\` (not yet accepted, \`expires_at\` = until when it can be) or \`accepted\` (\`expires_at\` null). Only an accepted share gives access or puts the item in a list. An invitation can be accepted for 14 days after it was sent (\`crud.INVITATION_LIFETIME\`); from \`expires_at\` on it has lapsed. An open invitation is a pending one that has not lapsed. A lapsed or declined invitation is treated as if it had never been sent: it is in no list, cannot be accepted, declined or withdrawn, and the same person can be invited again with a new 14 days. Accepted shares never lapse. Everything shared before invitations existed is accepted." \
 --verification "$T" --assert "pending and lapsed shares give no access and appear in no item list" --assert "an invitation expires 14 days after it was sent" --assert "a lapsed or declined invitation can be sent again with a new 14 days"
ursus link DOM-INVITE constrains SHARE
ursus new decision DEC-INVITE --category architecture --title "An invitation is the share row itself, marked by expires_at" \
 --statement "A pending invitation is an ItemShare row with a non-null \`expires_at\`; accepting sets it to null; declining deletes the row. There is no status column and no invitation table. Lapsed rows stay until the person is invited again (the row is then overwritten) and every reader filters them out: access and item lists take only rows with \`expires_at IS NULL\`, open invitations only \`expires_at > now\`, share management \`expires_at IS NULL OR expires_at > now\`. \`status\` in responses is derived from \`expires_at\`." \
 --rationale "Existing rows have no expiry and so stay accepted without a data migration, and the primary key keeps at most one share or invitation per person." \
 --verification "$T tests/api/routes/test_item_shares.py" --assert "each reader treats pending, lapsed and accepted rows as stated"
ursus link DEC-INVITE constrains SHARE
ursus new behavior INVITE-01 --parent SHARE-INVITE --title "The invited person sees their open invitations" \
 --expectation "When a user calls GET /invitations/, they get 200 with {data, count} holding their open invitations, each {item_id, item_title, permission, invited_by, expires_at}, where invited_by is the email of whoever shared the item." \
 --verification "$T::test_read_invitations $(echo tests/api/routes/test_invitations.py)::test_invitation_survives_deleted_inviter" \
 --assert "accepted, lapsed and other users' shares are not listed" --assert "invited_by is the caller of the share request, also a superuser; after that account is del
... [14021 more characters]
````
<details><summary>result, 560 chars</summary>

````
created nodes/features/SHARE-INVITE.json
created nodes/domains/DOM-INVITE.json
linked
created nodes/decisions/DEC-INVITE.json
linked
created nodes/behaviors/INVITE-01.json
created nodes/behaviors/INVITE-02.json
created nodes/behaviors/INVITE-03.json
created nodes/behaviors/INVITE-04.json
created nodes/behaviors/INVITE-05.json
created nodes/behaviors/INVITE-06.json
created nodes/behaviors/DATA-03.json
linked
linked
linked
linked
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 38 node(s))
````
</details>

`ursus new` put the domain node in a new `nodes/domains/` directory, although the repository already uses `nodes/domain/`. I'll move it, then run every verification command in the graph.


**23. Bash** 
````
mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/DOM-INVITE.json#nodes/domain/DOM-INVITE.json#' specgraph/graph.json && ursus fmt && ursus pin; ursus check --strict; cat specgraph/nodes/behaviors/INVITE-01.json
for n in DOM-ACCESS DOM-INVITE DEC-ACCESS DEC-INVITE DEC-MAIL POL-BACKEND DM-SHARE; do echo "== $n: $(ursus affected $n | awk '{print $2}' | tr '\n' ' ')"; done
cat > /tmp/verify.py <<'EOF'
import json, glob, subprocess
seen = {}
for f in sorted(glob.glob("specgraph/nodes/*/*.json")):
    d = json.load(open(f))
    for v in d.get("verification", []):
        c = v if isinstance(v, str) else v.get("command")
        if not c: continue
        key = (c, v.get("cwd", ".") if isinstance(v, dict) else ".")
        if key not in seen:
            r = subprocess.run(c, shell=True, cwd=key[1], capture_output=True, text=True, timeout=500)
            seen[key] = r.returncode
            if r.returncode: print(r.stdout[-2000:], r.stderr[-2000:])
        print(d["id"], "exit", seen[key])
EOF
timeout 590 python /tmp/verify.py; git status --short
````
<details><summary>result, 5082 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "INVITE-01",
  "type": "behavior",
  "title": "The invited person sees their open invitations",
  "expectation": "When a user calls GET /invitations/, they get 200 with {data, count} holding their open invitations, each {item_id, item_title, permission, invited_by, expires_at}, where invited_by is the email of whoever shared the item.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_read_invitations tests/api/routes/test_invitations.py::test_invitation_survives_deleted_inviter",
      "asserts": [
        "accepted, lapsed and other users' shares are not listed",
        "invited_by is the caller of the share request, also a superuser; after that account is deleted it is the owner's email",
        "newest first; count is the total while skip/limit page the data"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
== DOM-ACCESS: SHARE SHARE-DATA SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DM-SHARE DATA-01 DATA-02 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 MAIL-02 SHARE-INVITE INVITE-01 INVITE-02 INVITE-03 INVITE-04 INVITE-05 INVITE-06 DATA-03 
== DOM-INVITE: SHARE SHARE-DATA SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DM-SHARE DATA-01 DATA-02 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 MAIL-02 SHARE-INVITE INVITE-01 INVITE-02 INVITE-03 INVITE-04 INVITE-05 INVITE-06 DATA-03 
== DEC-ACCESS: SHARE-ITEMS SHARE-MANAGE ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 
== DEC-INVITE: SHARE SHARE-DATA SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DM-SHARE DATA-01 DATA-02 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 MAIL-02 SHARE-INVITE INVITE-01 INVITE-02 INVITE-03 INVITE-04 INVITE-05 INVITE-06 DATA-03 
== DEC-MAIL: SHARE-MAIL MAIL-01 MAIL-02 
== POL-BACKEND: SHARE SHARE-DATA SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DM-SHARE DATA-01 DATA-02 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 MAIL-02 SHARE-INVITE INVITE-01 INVITE-02 INVITE-03 INVITE-04 INV
... [2582 more characters]
````
</details>

All verification commands exit 0, including POL-BACKEND's full run of pytest, mypy, ty and ruff. Last come the repository's pre-commit hooks, the work log and the commit.


**24. Bash** 
````
git add -A && SKIP=generate-frontend-sdk,local-biome-check timeout 500 prek run 2>&1 | tail -25; git status --short | grep -v '^[AM] ' ; (cd packages/react-email && bunx biome check ./emails/item_shared.tsx 2>&1 | tail -10); ls /work/handoff
````
<details><summary>result, 1387 chars</summary>

````
check for added large files..............................................Passed
check toml...........................................(no files to check)Skipped
check yaml...........................................(no files to check)Skipped
fix end of files.........................................................Passed
trim trailing whitespace.................................................Passed
typos....................................................................Passed
biome check.............................................................Skipped
ruff check...............................................................Passed
ruff format..............................................................Passed
mypy check...............................................................Passed
ty check.................................................................Passed
Generate Frontend SDK...................................................Skipped
add date to latest release header....................(no files to check)Skipped
zizmor...............................................(no files to check)Skipped
    42 44 │         <Text style={supportingTextStyle}>
  

Checked 1 file in 3ms. No fixes applied.
Found 1 error.
check ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Some errors were emitted while running checks.
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email && bunx biome check ./emails/item_shared.tsx 2>&1 | head -30; git show HEAD:packages/react-email/emails/item_shared.tsx > /tmp/orig_item_shared.tsx; cp emails/item_shared.tsx /tmp/new.tsx; cp /tmp/orig_item_shared.tsx emails/item_shared.tsx; bunx biome check ./emails/item_shared.tsx 2>&1 | tail -6; cp /tmp/new.tsx emails/item_shared.tsx; git status --short emails
````
<details><summary>result, 1024 chars</summary>

````
emails/item_shared.tsx format ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Formatter would have printed the following content:
  
    37 37 │           <Detail label="Accept until" value={accept_until} />
    38 38 │         </Callout>
    39    │ - ······<Text·style={bodyTextStyle}>You·get·access·only·once·you·accept·the·invitation.·Sign·in·to·answer
    40    │ - ········it:</Text>
       39 │ + ······<Text·style={bodyTextStyle}>
       40 │ + ········You·get·access·only·once·you·accept·the·invitation.·Sign·in·to·answer
       41 │ + ········it:
       42 │ + ······</Text>
    41 43 │         <LinkButton href={link}>Go to Dashboard</LinkButton>
    42 44 │         <Text style={supportingTextStyle}>
  

Checked 1 file in 3ms. No fixes applied.
Found 1 error.
check ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Some errors were emitted while running checks.
  

Checked 1 file in 3ms. No fixes applied.
M  emails/item_shared.tsx
````
</details>

**26. Bash** 
````
bunx biome check --write ./emails/item_shared.tsx | tail -3; cd ../.. && bun run email:export >/dev/null 2>&1; git status --short | grep -v '^[AM]  '; mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor: graph vs. request.** DOM-ACCESS fixes the error order for "every endpoint that takes an item id" (unknown item -> `Item not found`), but the request wants 404 when there is no open invitation. I added an explicit exception to DOM-ACCESS: accept/decline always answer `Invitation not found`.
- **minor: graph.** POL-BACKEND said "Existing tests keep passing unchanged", which was written for the earlier sharing work and cannot hold when behaviour changes. Reworded to allow changes where a node changes the asserted behaviour.
- **minor: alembic.** Autogenerate emitted an unnamed foreign key, so the generated downgrade would have failed (no naming convention in the project). It would also have turned pending invitations into shares. I wrote the migration by hand.
- **minor: ursus.** `ursus new domain` created `nodes/domains/`, although this graph keeps domain nodes in `nodes/domain/`. I expected it to follow the existing directory. Moved the file and fixed the path in graph.json by hand.
- **minor: my own mutation check.** Breaking the "only overwrite a lapsed row" condition makes `set_item_share`'s retry loop spin, so the test run hung instead of failing and hit my script's timeout. I killed it and ran the other mutations.
- **minor: repo.** The react-email `lint` script writes with `--unsafe` and no pre-commit hook covers `packages/`, so I ran `biome check` on the changed template by hand.
EOF
git add -A && git commit -q -F - <<'EOF'
Make sharing an invitation that the recipient accepts

Sharing now creates a pending invitation that lapses after 14 days.
It gives no access until the invited person accepts it under
/invitations. Existing shares stay accepted. The email says it is an
invitation and until when it can be accepted.

The frontend and its generated client are unchanged (POL-BACKEND).

Open decisions:
- Answering without an open invitation, also for an unknown item: 404 `Invitation not found`; alternative `Item not found` for unknown items (DOM-ACCESS, INVITE-04)
- Accept and decline return a Message; alternative: the share or the item (INVITE-02, INVITE-03)
- Sharing again while pending changes the permission only, keeping expiry and inviter, no email; alternative: restart the 14 days and email again (MANAGE-02)
- A pending invitee cannot DELETE their own share (403) and uses decline; alternative: allow it as a decline (MANAGE-06)
- invited_by falls back to the owner's email if the inviter's account was deleted; alternative: drop the invitation (INVITE-01, DM-SHARE)
- GET /invitations/ pages with skip/limit, newest first (INVITE-01)
- Lapsed rows are kept and filtered out; alternative: a cleanup job (DEC-INVITE)
- Downgrading the migration deletes unaccepted invitations; alternative: keep them as shares (D
... [481 more characters]
````
<details><summary>result, 868 chars</summary>

````
Checked 1 file in 5ms. Fixed 1 file.
MM packages/react-email/emails/item_shared.tsx
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
........................................................................ [ 59%]
.................................................                        [100%]
121 passed in 59.67s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
1ca4d55 Make sharing an invitation that the recipient accepts
776b42e Initial commit
 specgraph/nodes/features/SHARE-INVITE.json         |  17 +
 specgraph/nodes/features/SHARE-MAIL.json           |   4 +-
 specgraph/nodes/features/SHARE.json                |   5 +-
 specgraph/nodes/policies/POL-BACKEND.json          |   2 +-
 41 files changed, 1200 insertions(+), 102 deletions(-)
````
</details>

**27. Bash** 
````
git show --name-only --format= HEAD | grep -v '^specgraph'; git status --short | wc -l
````
<details><summary>result, 507 chars</summary>

````
backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
backend/app/api/main.py
backend/app/api/routes/invitations.py
backend/app/api/routes/item_shares.py
backend/app/api/routes/items.py
backend/app/crud.py
backend/app/email-templates/item_shared.html
backend/app/models.py
backend/app/utils.py
backend/tests/api/routes/test_invitations.py
backend/tests/api/routes/test_item_shares.py
backend/tests/scripts/test_invitation_migration.py
packages/react-email/emails/item_shared.tsx
0
````
</details>

Sharing is now an invitation: the recipient gets no access until they accept. It's committed as one commit (`1ca4d55`), with code, tests and spec graph together.

**Before you release:** the web app has no screen for accepting or declining. The email asks people to sign in and answer, and its button leads to a dashboard where they can't. The spec limits sharing work to the backend, so new invitations can only be accepted through the API until the frontend catches up. I also did not regenerate the frontend client.

**What I built**
- `POST` and `GET /items/{id}/shares` now return `status` and `expires_at`.
- There are three new endpoints: `GET /invitations/`, and `accept` and `decline` under `/invitations/{item_id}/`.
- Pending and lapsed invitations give no access and appear in no item list.
- The email says it is an invitation and until when it can be accepted, and is sent once per invitation.
- A migration keeps everything already shared as accepted.
- The spec graph has new nodes for invitations, and the existing ones are updated.

**What I decided for you**
- **Sharing again while pending:** only the permission changes. The expiry date stays and no second email goes out.
- **404s:** accept and decline always answer `Invitation not found`, even for an item that doesn't exist, so they reveal nothing about items.
- **Accept and decline responses:** each returns a short message, not the share or item.
- **Removing a pending share:** the invited person can't use `DELETE` for this (403); they use decline.
- **Deleted inviter:** if a superuser sent the invitation and their account is later deleted, `invited_by` shows the owner's email.
- **Invitation list:** it is paged with `skip` and `limit`, newest first.
- **Lapsed invitations:** they stay in the database, hidden, until the person is invited again.
- **Rolling back the migration:** this deletes unaccepted invitations, so they don't turn into real shares.
- **Email wording:** the subject reads "… invited you to …" and the deadline is given in UTC.

**Checks**
- `pytest`: 121 passed.
- `mypy`, `ty`, `ruff check`, `ruff format --check` and `alembic check`: clean.
- `ursus check --strict` and `ursus sync`: ok.
- Every verification command in the graph exited 0.
- Pre-commit hooks passed on the changed files. I skipped the frontend client generator and the frontend lint.
- I deliberately broke the new rules one at a time, and the tests caught each one. In one case they hung instead of failing.
- After the hooks, I applied a formatting-only fix to the email template and re-exported it.

The work log is in `/work/handoff/worklog.md`.
