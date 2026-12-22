# 1 / author


**1. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md && ls /opt/ursus/docs specgraph specgraph/* && git log --oneline | head && git status --short
````
<details><summary>result, 7818 chars</summary>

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
... [5318 more characters]
````
</details>

**2. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/f0cf00a5-f9aa-4195-8b08-c484e22a54af/tool-results/bii94sk3f.txt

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

**3. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md node-types.md edge-types.md
````
<details><summary>result, 18818 chars</summary>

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
... [16318 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs && cat cli.md workflow.md layers.md
````
<details><summary>result, 24769 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [22269 more characters]
````
</details>

**5. Bash** 
````
ls . backend backend/app backend/app/* backend/tests backend/tests/*/* frontend/src; cat backend/app/models.py backend/app/api/routes/items.py backend/app/crud.py
````
<details><summary>result, 15503 chars</summary>

````
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/api/__init__.py
backend/tests/crud/__init__.py
backend/tests/crud/test_user.py
backend/tests/scripts/__init__.py
backend/tests/utils/__init__.py
backend/tests/utils/item.py
backend/tests/utils/user.py
backend/tests/utils/utils.py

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
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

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

backend/app/alembic:
README
env.py
script.py.mako
versions

backend/app/api:
__init__.py
deps.py
main.py
routes

backend/app/core:
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
index.html

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api/routes:
__init__.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_private.py
test_users.py

frontend/src:
client
components
hooks
index.css
lib
main.tsx
routeTree.gen.ts
routes
utils.ts
vite-env.d.ts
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
    full_name: str | None
... [13003 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && for f in */*; do echo "=== $f"; cat $f; done | head -c 28000; echo; python3 -c "import json;[print(n['id'],end=' ') for n in json.load(open('../graph.json'))['nodes']]"
````
<details><summary>result, 27016 chars</summary>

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
... [24516 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/api/routes/main.py app/api/routes/users.py app/api/routes/private.py app/utils.py app/email-templates/item_shared.html; ls app/alembic/versions app/api/routes; cat app/api/routes/*share*.py
````
<details><summary>result, 24076 chars</summary>

````
cat: app/api/routes/main.py: No such file or directory
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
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
        existing_user = crud.get_user_by_email(session=session, email=user_in.ema
... [21576 more characters]
````
</details>

**8. Bash** 
````
cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/item.py; ls ../frontend/src/components ../frontend/src/components/*; grep -rniE "share" ../frontend/src --include=*.tsx -l; ls ../packages 2>/dev/null; ls app/email-templates ../frontend/src/routes
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (32.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/f0cf00a5-f9aa-4195-8b08-c484e22a54af/tool-results/bezqtjic0.txt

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

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/f0cf00a5-f9aa-4195-8b08-c484e22a54af/tool-results/bezqtjic0.txt"
}
````
<details><summary>result, 37487 chars</summary>

````
1	import uuid
2	from collections.abc import Generator
3	from concurrent.futures import ThreadPoolExecutor
4	from datetime import timedelta
5	from threading import Barrier
6	from unittest.mock import MagicMock, patch
7	
8	import pytest
9	from fastapi.testclient import TestClient
10	from sqlmodel import Session, select
11	
12	from app import crud
13	from app.core.config import settings
14	from app.core.db import engine
15	from app.models import (
16	    Item,
17	    ItemShare,
18	    SharePermission,
19	    User,
20	    UserCreate,
21	    get_datetime_utc,
22	)
23	from tests.utils.item import create_random_item
24	from tests.utils.user import authentication_token_from_email, create_random_user
25	from tests.utils.utils import random_email, random_lower_string
26	
27	ITEMS = f"{settings.API_V1_STR}/items"
28	
29	
30	@pytest.fixture(autouse=True)
31	def send_email() -> Generator[MagicMock]:
32	    """No test may reach SMTP; emails count as enabled unless a test says not."""
33	    with (
34	        patch("app.api.routes.item_shares.send_email") as mock,
35	        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
36	        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
37	    ):
38	        yield mock
39	
40	
41	def make_user(
42	    db: Session,
43	    *,
44	    full_name: str | None = None,
45	    is_active: bool = True,
46	    is_superuser: bool = False,
47	) -> User:
48	    user_in = UserCreate(
49	        email=random_email(),
50	        password=random_lower_string(),
51	        full_name=full_name,
52	        is_active=is_active,
53	        is_superuser=is_superuser,
54	    )
55	    return crud.create_user(session=db, user_create=user_in)
56	
57	
58	def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
59	    return authentication_token_from_email(client=client, email=user.email, db=db)
60	
61	
62	def make_item(db: Session) -> tuple[Item, User]:
63	    item = create_random_item(db)
64	    return item, db.get_one(User, item.owner_id)
65	
66	
67	def add_share(
68	    db: Session,
69	    item: Item,
70	    user: User,
71	    permission: SharePermission = SharePermission.view,
72	) -> None:
73	    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
74	    db.commit()
75	
76	
77	def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
78	    db.expire_all()
79	    statement = select(ItemShare).where(ItemShare.item_id == item.id)
80	    return {share.user_id: shar
... [34987 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ls packages/react-email packages/react-email/emails; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json; cat backend/app/alembic/versions/c7da77*.py; which bun node; cat backend/app/api/main.py; grep -n -A3 "emails_enabled\|FRONTEND_HOST:" backend/app/core/config.py
````
<details><summary>result, 4249 chars</summary>

````
packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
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
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create
... [1749 more characters]
````
</details>

**11. MarkChapter** 
````
{
 "title": "Editing the spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import json, subprocess, glob
def run(*a): subprocess.run(["ursus", *a], check=True, stdout=subprocess.DEVNULL)
def path(i): return glob.glob(f"specgraph/nodes/*/{i}.json")[0]
def load(i): return json.load(open(path(i)))
def save(i, d): open(path(i), "w").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
def upd(i, **kw):
    d = load(i); d.update(kw); save(i, d)
def pt(*names, f="tests/api/routes/test_item_shares.py"):
    return "cd backend && pytest " + " ".join(f"{f}::{n}" for n in names)
def chk(cmd, *asserts): return [{"command": cmd, "asserts": list(asserts)}]

# new nodes
run("new","feature","SHARE-INVITE","--title","Invitations","--description","Sharing takes effect only once the invited person accepts: /invitations endpoints for the invited person.","--parent","SHARE")
run("new","domain","DOM-INVITE","--title","A share starts as an invitation","--statement","x","--verification","x","--parent","SHARE-INVITE")
run("new","decision","DEC-INVITE","--title","An invitation is a pending itemshare row","--category","architecture","--statement","x","--verification","x","--rationale","placeholder text","--parent","SHARE-INVITE")
def beh(i, title, parent):
    run("new","behavior",i,"--title",title,"--expectation","placeholder text","--verification","x","--parent",parent)
beh("INV-01","Invited person lists open invitations","SHARE-INVITE")
beh("INV-02","Accepting an invitation makes the share take effect","SHARE-INVITE")
beh("INV-03","Declining an invitation discards it","SHARE-INVITE")
beh("DATA-03","Migration keeps existing shares accepted","SHARE-DATA")
beh("ITEM-08","An unaccepted invitation gives no access","SHARE-ITEMS")
beh("MANAGE-08","A lapsed invitation can be sent anew","SHARE-MANAGE")

upd("DOM-INVITE",
 statement="A share (one per item and person) is in exactly one state: `pending` (an invitation the person has not answered; it has an `expires_at`) or `accepted` (no expiry). Every share the API creates starts as pending with expires_at = time of inviting + 14 days. A pending share is OPEN while now < expires_at and LAPSED from expires_at on. Only the invited person can accept, and only an open invitation; accepted stays accepted until the share is removed and never lapses. Declining (invited person) or withdrawing (owner or superuser) removes the share. A lapsed invitation behaves in every API response exactly as if it had never been sent. Only an accepted share grants anything.",
 constraints=[
  "Decision: the lifetime is a fixed constant `INVITATION_LIFETIME = timedelta(days=14)` in app/models.py, not a setting. Times are compared with app.models.get_datetime_utc().",
  "Decision: after a decline or lapse there is no memory of the earlier invitation and no limit on how often someone may be invited again.",
  "Decision: superusers get no power to accept or decline for someone else."],
 verification=[{"kind":"command","command":"cd backend && pytest tests/api/routes/test_invitations.py tests/api/rout
... [18837 more characters]
````
<details><summary>result, 107 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 37 node(s))
````
</details>

The graph edits are in and `ursus check --strict` is clean. I'm now reading the two unit briefs as the developers will see them, to catch gaps or contradictions.


**13. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/units.json <<'EOF'
{"units": [
 {"id": "U1", "title": "Sharing creates an invitation: storage, access, owner endpoints, email",
  "nodes": ["DATA-03", "ITEM-08", "MANAGE-01", "MANAGE-02", "MANAGE-04", "MANAGE-05", "MANAGE-08", "MAIL-01"]},
 {"id": "U2", "title": "Invited person lists, accepts and declines invitations",
  "nodes": ["INV-01", "INV-02", "INV-03"]}
]}
EOF
ursus context DATA-03 ITEM-08 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-08 MAIL-01; echo ----------U2; ursus context INV-01 INV-02 INV-03 | head -80
````
<details><summary>result, 29186 chars</summary>

````
# DATA-03 [behavior]: Migration keeps existing shares accepted

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every one of them is an accepted share (expires_at NULL); downgrading to c7da77eb8a43 deletes the pending rows, keeps the accepted ones and drops the two new columns.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_invitation_migration",
      "asserts": [
        "a share inserted at c7da77eb8a43 has expires_at NULL and invited_by_id NULL after upgrade, permission unchanged",
        "after downgrade an open and a lapsed invitation are gone, the accepted share remains and both columns are absent",
        "upgrading again succeeds and `alembic check` reports no difference"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds itemshare.expires_at and itemshare.invited_by_id (with its foreign key). It updates no existing rows: invited_by_id stays NULL for them.",
    "Decision: downgrade first deletes all rows with expires_at not NULL (open and lapsed), because the older code would treat them as granted access.",
    "The test drives alembic itself and must leave the database at head, also when it fails. Commit the shared `db` session before altering tables, or the ALTER waits on its locks. Insert the old-revision rows with SQL, not with the models."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# ITEM-08 [behavior]: An unaccepted invitation gives no access

{
  "expectation": "When a user (not a superuser, not the owner) has only a pending invitation to an item, open or lapsed, GET, PUT and DELETE on the item and every call under /items/{id}/shares get 403, and the item appears in none of GET /items/ without scope, scope=shared or scope=all, neither in data nor in count.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access",
      "asserts": [
        "open and lapsed, view and edit, rows inserted directly: 403 on GET, PUT, DELETE item, on POST and GET shares and on DELETE of the own share",
        "item and row unchanged afterwards",
        "absent from data and count of all three listings",
        "a superuser with a pending invitation does not get the item fr
... [26686 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
import json
def edit(p,f):
    p="specgraph/nodes/"+p+".json"; d=json.load(open(p)); f(d); open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
edit("domain/DOM-INVITE", lambda d: d.update(verification=[{"kind":"command","command":"cd backend && pytest tests/api/routes"}]))
edit("behaviors/MANAGE-02", lambda d: d["constraints"].append("The signature and return value of crud.set_item_share may change as needed; adapt test_concurrent_first_shares_insert_once to it, keeping what it asserts."))
EOF
ursus link DEC-MAIL constrains SHARE-INVITE && ursus fmt && ursus check --strict && ursus lint && ursus affected DM-SHARE && ursus affected DOM-ACCESS | head -40
git add specgraph && git status --short
````
<details><summary>result, 4845 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "<stdin>", line 3, in edit
FileNotFoundError: [Errno 2] No such file or directory: 'specgraph/nodes/domain/DOM-INVITE.json'
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 37 node(s))
dependents	DATA-01	1	Migration adds the share table and is reversible
dependents	DATA-02	1	Shares disappear with the item or either account
dependents	DATA-03	1	Migration keeps existing shares accepted
dependents	ITEM-01	1	Shared users can read the item
dependents	ITEM-02	1	Edit permission allows changing the item
dependents	ITEM-03	1	Shared users cannot delete the item
dependents	ITEM-04	1	Every returned item says what the caller may do
dependents	ITEM-05	1	Listing without scope is unchanged
dependents	ITEM-06	1	scope=shared lists items others shared with me
dependents	ITEM-07	1	scope=all lists own and shared items together
dependents	ITEM-08	1	An unaccepted invitation gives no access
dependents	MANAGE-01	1	Owner invites a person to an item by email
dependents	INV-01	2	Invited person lists open invitations
dependents	MAIL-02	2	A mail problem never fails sharing
dependents	MANAGE-02	2	Sharing again changes the permission
dependents	MANAGE-03	2	Sharing with the owner or an unknown person is refused
dependents	MANAGE-04	2	List an item's shares
dependents	MANAGE-05	2	Owner ends a share or withdraws an invitation
dependents	MANAGE-08	2	A lapsed invitation can be sent anew
dependents	INV-02	3	Accepting an invitation makes the share take effect
dependents	INV-03	3	Declining an invitation discards it
dependents	MAIL-01	3	Each new invitation sends one email
dependents	MANAGE-06	3	Recipients can remove themselves
dependents	MANAGE-07	3	Others cannot manage shares
constrained	SHARE	0	Share items with other users
constrained	SHARE-DATA	0	Share storage
constrained	SHARE-ITEMS	0	Item endpoints for shared users
constrained	SHARE-MANAGE	0	Share management endpoints
constrained	SHARE-MAIL	0	Share notification email
constrained	DM-SHARE	0	ItemShare table
constrained	DATA-01	0	Migration adds the share table and is reversible
constrained	DATA-02	0	Shares disappear with the item or either account
constrained	ITEM-01	0	Shared users can read the item
constrained	ITEM-02	0	Edit permission allows changing the item
constrained	ITEM-03	0	Shared users cannot delete the item
constrained	ITEM-04	0	Every returned item says what the caller may do
constrained	ITEM-05	0	Listing without sc
... [2345 more characters]
````
</details>

**15. Bash** 
````
mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/DOM-INVITE.json#nodes/domain/DOM-INVITE.json#' specgraph/graph.json && python3 - <<'EOF'
import json
def edit(p,f):
    p="specgraph/nodes/"+p+".json"; d=json.load(open(p)); f(d); open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
edit("domain/DOM-INVITE", lambda d: d.update(verification=[{"kind":"command","command":"cd backend && pytest tests/api/routes"}]))
edit("behaviors/MANAGE-02", lambda d: d["constraints"].append("The signature and return value of crud.set_item_share may change as needed; adapt test_concurrent_first_shares_insert_once to it, keeping what it asserts."))
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- `ursus new domain ...` created `specgraph/nodes/domains/`, while the existing domain node lives in `nodes/domain/`. Expected it to follow the existing layout. Moved the file and fixed the path in graph.json by hand (there is no command for that). Minor.
EOF
ursus fmt && ursus check --strict && ursus fmt --check && ursus lint && git add specgraph && git commit -qm "spec: sharing becomes an invitation

Spec only; the code and the named tests follow in the implementation.

Open decisions:
- Not yet implemented: DATA-03, ITEM-08, MANAGE-01, MANAGE-02, MANAGE-04, MANAGE-05, MANAGE-08, MAIL-01, INV-01, INV-02, INV-03.
- Pending invitations are itemshare rows with expires_at; lapsed rows are not cleaned up (DEC-INVITE).
- Re-sharing an open invitation changes its permission only: same expiry, no email (MANAGE-02).
- Downgrading deletes pending invitations (DATA-03).
- invited_by falls back to the owner if the inviter's account is deleted (INV-01).
- Accept/decline answer with a Message; one 404 'Invitation not found' (INV-02, INV-03).
- No invitation page in the frontend; the email promises none (MAIL-01).
````
<details><summary>result, 254 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 37 node(s))
 specgraph/nodes/features/SHARE.json        |  5 ++--
 specgraph/nodes/policies/POL-BACKEND.json  |  2 +-
 26 files changed, 340 insertions(+), 45 deletions(-)
````
</details>

The spec graph now describes sharing as an invitation, and it is committed as one spec-only commit. `ursus check --strict`, `ursus lint` and `ursus fmt --check` are clean. No code or tests exist yet, so the new verifications name tests the developers still have to write.

**One thing to check before this ships:** the request is covered by API endpoints only, and the frontend has no invitation page. Someone using the web app gets the email but has nowhere to accept. The spec keeps the work backend-only and tells the email not to promise a button or page. A frontend follow-up is probably needed.

**Added**
- The invitation rules (pending, accepted or lapsed; 14 days) and how invitations are stored.
- A migration that leaves everything shared today accepted.
- No access for invited people until they accept.
- Re-inviting after an invitation lapses.
- `GET /invitations/`, accept and decline.

**Changed**
- Creating, listing, re-sharing and removing shares.
- The email.
- The share table and the access rules.
- The rule that existing tests stay unchanged: tests that assert the old behaviour may now be updated.

**Removed:** no nodes.

**Units:** `/work/handoff/units.json` has U1 (storage, access, owner endpoints, email) and then U2 (list, accept, decline). Between the two, invitations can be created but not accepted, so don't release U1 alone.

**Decisions I took for you**
- **Sharing again while an invitation is open:** only the permission changes, even from view to edit. The expiry stays and no second email is sent.
- **Declined and lapsed invitations:** there is no limit on inviting the same person again. Lapsed rows stay in the database, unused, until a new invitation replaces them.
- **Rolling back the migration:** pending invitations are deleted, because the old code would treat them as granted access.
- **Deleted inviter:** if a superuser sent the invitation and their account is later deleted, `invited_by` shows the item owner's email.
- **Accept and decline responses:** they return a short message. Every failure is the same 404, `Invitation not found`.
- **Superusers:** they keep their existing access to all items, and cannot accept or decline for anyone else.
- **Email deadline:** it is written in UTC.

**What was hard to express**
- The existing item behaviours still say "holding a share". I defined once, in the access rules, that this means an accepted share, instead of rewording each one.
- The check on the invitation rules just runs all the route tests, so the individual behaviours carry the precise assertions.

`/work/handoff/worklog.md` has one minor entry: `ursus new domain` created a `domains/` folder next to the existing `domain/`, and I moved the file by hand.
