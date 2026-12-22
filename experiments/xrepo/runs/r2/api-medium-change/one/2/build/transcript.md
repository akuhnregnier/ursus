# 2 / build


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls; ls .claude/skills specgraph specgraph/nodes /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 699 chars</summary>

````
Exit code 1
59c7bbb Initial commit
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
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-implement/SKILL.md; ursus --help
````
<details><summary>result, 10075 chars</summary>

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
... [7575 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*; do echo "=== $f"; cat $f; done; cd /opt/ursus/docs; cat workflow.md minimalism.md
````
<details><summary>result, 2276 chars</summary>

````
<persisted-output>
Output too large (43.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/13a5cae4-30f4-47ef-8cb0-79cc4fe4c629/tool-results/bxaf2qhft.txt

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
[… 41.8KB omitted …]
Draft and approved come from version control. No status, date or progress fields in nodes.

## 7. Everything reachable and attached

Each behavior should sit in a feature (`contains`); each rule should constrain something. A node with no edges at all is an `orphan` error in `check` (except in a one-node graph). Separate small islands are reported by `ursus lint` (components).

## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] `check --strict` passes.
</persisted-output>
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png$'; cat ../CONTRIBUTING.md | head -60; cat ../development.md | grep -in -A3 'lint\|mypy\|pre-commit\|client'; cat ../hooks/* ../.pre-commit-config.yaml 2>/dev/null; cat pyproject.toml scripts/*.sh
````
<details><summary>result, 10202 chars</summary>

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
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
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
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_private.py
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

For **big changes** (new features, architectural changes, significant refactoring), please start by opening a [GitHub Discussion](https://github.com/fastapi/full-stack-fastapi-template/discussions) first. This allows the community and maintainers to provide feedback on the approach before you invest significant time in implementation.

For small, straightforward changes, you can go directly to a Pull Request without starting a discussion first. This includes:

- Typos and grammatical fixes
- Small reproducible bug fixes
- Fixing lint warnings or type errors
- Minor code improvements (e.g., removing unused code)

Note that PRs from non-team members are not allowed to modify `pyproject.toml` or `uv.lock`, to prevent supply
... [7702 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/13a5cae4-30f4-47ef-8cb0-79cc4fe4c629/tool-results/bxaf2qhft.txt"
}
````
<details><summary>result, 48348 chars</summary>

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
... [45848 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/items.py app/models.py app/crud.py app/api/main.py app/api/deps.py app/utils.py
````
<details><summary>result, 26027 chars</summary>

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
... [23527 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py app/email-templates/item_shared.html app/alembic/versions/c7da*.py; grep -rn "ItemShare\|item_shared\|shares" app/api/routes/users.py app/api/routes/private.py; cat ../scripts/generate-client.sh; ls ../frontend ../frontend/src ../frontend/src/client ../packages; grep -rn -i "shar" ../frontend/src --include=*.ts* -l; ls ../node_modules | head; which bun npm uv ty
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (42.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/13a5cae4-30f4-47ef-8cb0-79cc4fe4c629/tool-results/bubf774f0.txt

Preview (start and end):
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
[… 40.8KB omitted …]
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('permission', sa.String(length=4), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('item_id', 'user_id')
    )
    op.create_index(op.f('ix_itemshare_user_id'), 'itemshare', ['user_id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
    op.drop_table('itemshare')
#! /usr/bin/env bash

set -e
set -x

cd backend
FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
cd ..
mv openapi.json frontend/
bun run --filter frontend generate-client
bun run lint
../frontend:
Dockerfile.playwright
README.md
biome.json
components.json
index.html
openapi-ts.config.ts
package.json
playwright.config.ts
public
src
tests
tsconfig.build.json
tsconfig.json
tsconfig.node.json
vite.config.ts

../frontend/src:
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

../frontend/src/client:
client
client.gen.ts
core
index.ts
sdk.gen.ts
types.gen.ts

../packages:
react-email
ls: cannot access '../node_modules': No such file or directory
/root/.bun/bin/bun
/opt/node22/bin/npm
/root/.local/bin/uv
/work/full-stack-fastapi-template/.venv/bin/ty
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py
````
<details><summary>result, 16902 chars</summary>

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
... [14402 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_items_sharing.py
````
<details><summary>result, 13408 chars</summary>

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
... [10908 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py; cat ../packages/react-email/emails/item_shared.tsx ../packages/react-email/package.json app/email-templates/item_shared.html; ls ../packages/react-email ../packages/react-email/node_modules 2>&1 | head -20; ursus context SHARE --subtree | head -30
````
<details><summary>result, 14080 chars</summary>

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
... [11580 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/code.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

M = "backend/app/models.py"
sub(M, "from datetime import UTC, datetime\n", "from datetime import UTC, datetime, timedelta\n")
sub(M, '''# What a user may do with an item''', '''# How long an invitation can be accepted
INVITATION_LIFETIME = timedelta(days=14)


class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# What a user may do with an item''')
sub(M, '''    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)
''', '''    permission: SharePermission = Field(sa_type=String(4))
    created_at: datetime = Field(default_factory=get_datetime_utc)
    # Until when a pending invitation can be accepted, None once accepted
    expires_at: datetime | None = None
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )
''')
sub(M, '''    email: EmailStr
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

C = "backend/app/crud.py"
sub(C, "from collections.abc import Sequence\nfrom typing import Any\n", "from collections.abc import Sequence\nfrom datetime import datetime\nfrom typing import Any\n")
sub(C, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, select, update\n",
"from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select, update\n")
sub(C, "from app.models import (\n", "from app.models import (\n    INVITATION_LIFETIME,\n")
sub(C, '''def _item_access(''', '''def is_accepted_share() -> ColumnElement[bool]:
    return col(ItemShare.expires_at).is_(None)


def is_open_invitation(now: datetime) -> ColumnElement[bool]:
    """Pending and not lapsed."""
    return col(ItemShare.expires_at) > now


def _item_access(''')
sub(C, '''    share = session.get(ItemShare, (item.id, user.id))
    return''', '''    statement = select(ItemShare).where(
        ItemShare.item_id == item.id,
        ItemShare.user_id == user.id,
        is_accepted_share(),
    )
    share = session.exec(statement).first()
    return''')
sub(C, '''    Access per item id, loading the
... [12989 more characters]
````
<details><summary>result (error), 2748 chars</summary>

````
Exit code 1
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> a7f3c1d9e2b4, Add invitation columns to itemshare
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
{
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspaces": [
    "frontend",
    "packages/*"
  ],
  "scripts": {
    "dev": "bun run --filter frontend dev",
  
... [248 more characters]
````
</details>

The backend code and migration are in place (`alembic check` is clean). Next I'm re-exporting the email template, then writing tests and updating the spec graph.


**12. Bash** 
````
cd /work/full-stack-fastapi-template && (bun install 2>&1 | tail -8) && (bun run email:export 2>&1 | tail -15); git status --short
````
<details><summary>result, 1055 chars</summary>

````
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [556.00ms]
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
?? backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
?? backend/app/api/routes/invitations.py
````
</details>

**13. Bash** 
````
cat > /tmp/tests.py <<'EOF'
from pathlib import Path
exec(Path("/tmp/code.py").read_text().split("M = ")[0])
P = "backend/tests/api/routes/test_item_shares.py"
sub(P, '''        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"
''', '''        "permission": "edit",
        "status": "pending",
        "expires_at": ANY,
    }
    assert_expires_in_14_days(response.json()["expires_at"])
    assert shares_of(db, item) == {recipient.id: "edit"}

    headers = headers_for(client, db, recipient)
    assert client.get(f"{ITEMS}/{item.id}", headers=headers).status_code == 403
    accept = f"{settings.API_V1_STR}/invitations/{item.id}/accept"
    assert client.post(accept, headers=headers).status_code == 200
    read = client.get(f"{ITEMS}/{item.id}", headers=headers)
    assert read.status_code == 200
    assert read.json()["access"] == "edit"
''')
sub(P, '''def shares_url(item: Item) -> str:''', '''def assert_expires_in_14_days(expires_at: str) -> None:
    left = datetime.fromisoformat(expires_at) - get_datetime_utc()
    assert timedelta(days=14, minutes=-1) < left <= timedelta(days=14)


def shares_url(item: Item) -> str:''')
sub(P, "from datetime import timedelta\n", "from datetime import datetime, timedelta\n")
sub(P, "from unittest.mock import MagicMock, patch\n", "from unittest.mock import ANY, MagicMock, patch\n")
sub(P, '''            return crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
            )

    with''', '''            is_new, _ = crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
                invited_by_id=owner_id,
            )
            return is_new

    with''')
sub(P, "def test_concurrent_first_shares_insert_once(db: Session) -> None:\n    item, _ = make_item(db)\n", '''@pytest.mark.parametrize("lapsed", [False, True])
def test_concurrent_first_shares_insert_once(db: Session, lapsed: bool) -> None:
    item, owner = make_item(db)
    owner_id = owner.id
''')
sub(P, '''    item_id, user_id = item.id, recipient.id
    workers = 8''', '''    item_id, user_id = item.id, recipient.id
    if lapsed:
        db.add(
            ItemShare(
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.view,
                expires_at=get_datetime_utc() - timedelta(seconds=1),
            )
        )
        db.commit()
    workers = 8''')
sub(P, '''            "permission": permission,
        }
        for user, permission''', '''            "permission": permission,
            "status": "accepted",
            "expires_at": None,
        }
       
... [14312 more characters]
````
<details><summary>result, 2490 chars</summary>

````
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  73 ++++++++++------
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 120 +++++++++++++++++++++------
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  32 ++++++-
 backend/app/utils.py                         |   5 +-
 backend/tests/api/routes/test_item_shares.py |  52 ++++++++++--
 packages/react-email/emails/item_shared.tsx  |  15 ++--
 9 files changed, 231 insertions(+), 72 deletions(-)
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_invitations.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_invitations.py: 15 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
119 passed, 168 warnings in 39.44s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
21 files already formatted
````
</details>

Tests, `mypy`, `ty` and `ruff` pass. Now the spec graph.


**14. Bash** 
````
cd /work/full-stack-fastapi-template && ursus new --help; ursus link --help; ursus affected DOM-ACCESS; cat /opt/ursus/docs/node-types.md | head -90; ursus check --strict
````
<details><summary>result, 6812 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          
      --severity <SEVERITY>          
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
Add a link: `ursus link FROM depends_on TO`

Usage: ursus link [OPTIONS] <FROM> <EDGE> <TO>

Arguments:
  <FROM>  
  <EDGE>  
  <TO>    

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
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
constrained	ITEM-05	0	Listing without scope is unchanged
constrained	ITEM-06	0	scope=shared lists items others shared with me
constrained	ITEM-07	0	scope=all lists own and shared items together
constrained	MANAGE-01	0	Owner shares an item by email
constrained	MANAGE-02	0	Sharing again changes the permission
constrained	MANAGE-03	0	Sharing with the owner or an unknown person is refused
constrained	MANAGE-04	0	List an item's shares
constrained	MANAGE-05	0	Owner ends a share
constrained	MANAGE-06	0	Recipient
... [4312 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/graph.py <<'EOF'
import json, subprocess
from pathlib import Path

def run(*a):
    subprocess.run(["ursus", *a], check=True)

def path(i):
    return next(Path("specgraph/nodes").glob(f"*/{i}.json"))

def edit(i, f):
    p = path(i); d = json.loads(p.read_text()); f(d); p.write_text(json.dumps(d, indent=2) + "\n")

def setf(i, **kw):
    edit(i, lambda d: d.update(kw))

def v(command, *asserts):
    return [{"command": command, "asserts": list(asserts)}]

def rep(i, field, old, new):
    def f(d):
        if field == "constraints":
            assert any(old in c for c in d[field]), (i, old)
            d[field] = [c.replace(old, new) for c in d[field]]
        else:
            assert old in d[field], (i, old)
            d[field] = d[field].replace(old, new)
    edit(i, f)

T = "cd backend && pytest "
I = T + "tests/api/routes/test_invitations.py::"
S = "tests/api/routes/test_item_shares.py::"

def behavior(i, parent, title, expectation, constraints, verification, deps):
    run("new", "behavior", i, "--title", title, "--expectation", expectation,
        "--verification", "true", "--parent", parent)
    setf(i, verification=verification, **({"constraints": constraints} if constraints else {}))
    for d in deps:
        run("link", i, "depends_on", d)

run("new", "domain", "DOM-INVITE", "--title", "A share is an invitation until accepted",
    "--statement", "A share is created as an invitation and is in one of these states: `pending` (can be accepted until `expires_at`, 14 days after it was sent), `accepted` (`expires_at` is null, never lapses) or lapsed (pending and `expires_at` not in the future). Only an accepted share gives access. A pending share gives none: the item is in none of that person's lists and they can neither read nor change it. A lapsed or declined invitation is treated as if it had never been sent: it is neither listed, answerable nor withdrawable, and the same person can be invited again for a new 14 days. Only the invited person accepts or declines; the owner (or a superuser) withdraws. Changing the permission needs no new consent.",
    "--verification", "true")
setf("DOM-INVITE", constraints=[
    "Superusers keep their own `owner` access whatever invitations they hold (DOM-ACCESS); for `scope=shared` and `scope=all` only accepted shares count for them too."],
    verification=[{"kind": "command", "command": "pytest tests/api/routes/test_invitations.py", "cwd": "backend"}])
run("link", "DOM-INVITE", "constrains", "SHARE")

run("new", "feature", "SHARE-INVITE", "--title", "Answering invitations",
    "--description", "What the invited person does with invitations, under /invitations.", "--parent", "SHARE")

behavior("INVITE-01", "SHARE-INVITE", "The invited person lists their open invitations",
    "When a user calls GET /invitations/, they get {data, count} with one {item_id, item_title, permission, invited_by, expires_at} for each pending, not lapsed invitation addressed to them and nothing else.",
    ["`i
... [14584 more characters]
````
<details><summary>result, 1839 chars</summary>

````
created nodes/domains/DOM-INVITE.json
linked
created nodes/features/SHARE-INVITE.json
created nodes/behaviors/INVITE-01.json
linked
created nodes/behaviors/INVITE-02.json
linked
created nodes/behaviors/INVITE-03.json
linked
created nodes/behaviors/INVITE-04.json
linked
created nodes/behaviors/INVITE-05.json
linked
created nodes/behaviors/INVITE-06.json
linked
created nodes/behaviors/DATA-03.json
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
[redundant_edge] ITEM-06: ITEM-06 depends_on DM-SHARE is implied via INVITE-02
[redundant_edge] ITEM-07: ITEM-07 depends_on DM-SHARE is implied via INVITE-02
2 finding(s)
components: 1 (largest 37 node(s))
 specgraph/graph.json                      | 45 +++++++++++++++++++++++++++++++
 specgraph/nodes/behaviors/DATA-01.json    |  4 +--
 specgraph/nodes/behaviors/DATA-02.json    |  8 +++---
 specgraph/nodes/behaviors/ITEM-01.json    |  2 +-
 specgraph/nodes/behaviors/ITEM-02.json    |  2 +-
 specgraph/nodes/behaviors/ITEM-03.json    |  2 +-
 specgraph/nodes/behaviors/ITEM-06.json    |  5 ++--
 specgraph/nodes/behaviors/ITEM-07.json    |  5 ++--
 specgraph/nodes/behaviors/MAIL-01.json    | 16 +++++------
 specgraph/nodes/behaviors/MANAGE-01.json  |  9 ++++---
 specgraph/nodes/behaviors/MANAGE-02.json  | 12 +++++----
 specgraph/nodes/behaviors/MANAGE-04.json  |  8 +++---
 specgraph/nodes/behaviors/MANAGE-05.json  | 10 ++++---
 specgraph/nodes/behaviors/MANAGE-06.json  | 10 ++++---
 specgraph/nodes/data-models/DM-SHARE.json |  6 ++---
 specgraph/nodes/domain/DOM-ACCESS.json    |  4 +--
 specgraph/nodes/features/SHARE-DATA.json  |  3 ++-
 specgraph/nodes/features/SHARE-MAIL.json  |  2 +-
 specgraph/nodes/features/SHARE.json       |  5 ++--
 specgraph/nodes/policies/POL-BACKEND.json |  2 +-
 20 files changed, 110 insertions(+), 50 deletions(-)
````
</details>

**16. Bash** 
````
ursus unlink ITEM-06 depends_on INVITE-02 && ursus unlink ITEM-07 depends_on INVITE-02 && mv specgraph/nodes/domains/DOM-INVITE.json specgraph/nodes/domain/ && rmdir specgraph/nodes/domains && sed -i 's#nodes/domains/#nodes/domain/#' specgraph/graph.json && ursus fmt && ursus check --strict && ursus lint
cat > /tmp/verify.py <<'EOF'
import json, subprocess
from pathlib import Path
seen=set(); bad=0
for p in Path("specgraph/nodes").glob("*/*.json"):
    for e in json.loads(p.read_text()).get("verification", []):
        c=e.get("command")
        if not c: continue
        cwd = e.get("cwd", ".")
        if (c,cwd) in seen: continue
        seen.add((c,cwd))
        r=subprocess.run(c, shell=True, cwd=cwd, capture_output=True, text=True)
        if r.returncode:
            bad+=1; print("FAIL", p.stem, c, (r.stdout+r.stderr)[-1500:])
print(len(seen), "commands,", bad, "failed")
EOF
python3 /tmp/verify.py
cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
muts=[
("app/crud.py","        ItemShare.user_id == user.id,\n        is_accepted_share(),\n    )\n    share","        ItemShare.user_id == user.id,\n    )\n    share","get access ignores pending"),
("app/api/routes/items.py","        crud.is_accepted_share(),\n","","list filter"),
("app/crud.py","return col(ItemShare.expires_at) > now","return col(ItemShare.expires_at).is_not(None)","lapse"),
("app/crud.py","                where=col(ItemShare.expires_at) <= now,","                where=col(ItemShare.expires_at).is_not(None),","reinvite only lapsed"),
("app/models.py","timedelta(days=14)","timedelta(days=15)","14 days"),
("app/api/routes/item_shares.py","if is_new and expires_at and","if expires_at and","one mail"),
("app/api/routes/item_shares.py"," or (share.expires_at and share.expires_at <= get_datetime_utc())","","withdraw lapsed"),
("app/api/routes/item_shares.py",".where(*filters)\n        .order_by",".where(ItemShare.item_id == id)\n        .order_by","share list lapsed"),
("app/api/routes/invitations.py","func.coalesce(col(inviter.email), col(owner.email))","col(owner.email)","inviter"),
("app/api/routes/invitations.py","col(ItemShare.created_at).desc(), ","col(ItemShare.created_at), ","order"),
("app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py","    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n","","downgrade"),
("app/utils.py","expires_at.astimezone(UTC):%d %B %Y","expires_at.astimezone(UTC):%d %b %Y","date"),
]
for f,a,b,n in muts:
    p=Path(f); s=p.read_text(); assert s.count(a)==1,(n,s.count(a))
    p.write_text(s.replace(a,b))
    r=subprocess.run("pytest -q -x -p no:warnings tests/api/routes tests/scripts",shell=True,capture_output=True,text=True)
    p.write_text(s)
    print(n, "caught" if r.returncode else "SURVIVED")
EOF
cd backend && python3 /tmp/mut.py; alembic current 2>/dev/null; git status --short
````
<details><summary>result, 2146 chars</summary>

````
unlinked
unlinked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 37 node(s))
30 commands, 0 failed
get access ignores pending caught
list filter caught
lapse caught
reinvite only lapsed caught
14 days caught
one mail caught
withdraw lapsed caught
share list lapsed caught
inviter caught
order caught
downgrade caught
date caught
a7f3c1d9e2b4 (head)
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/DATA-01.json
 M ../specgraph/nodes/behaviors/DATA-02.json
 M ../specgraph/nodes/behaviors/ITEM-01.json
 M ../specgraph/nodes/behaviors/ITEM-02.json
 M ../specgraph/nodes/behaviors/ITEM-03.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/behaviors/MANAGE-01.json
 M ../specgraph/nodes/behaviors/MANAGE-02.json
 M ../specgraph/nodes/behaviors/MANAGE-04.json
 M ../specgraph/nodes/behaviors/MANAGE-05.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/data-models/DM-SHARE.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/SHARE-DATA.json
 M ../specgraph/nodes/features/SHARE-MAIL.json
 M ../specgraph/nodes/features/SHARE.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_migrations.py
?? ../specgraph/nodes/behaviors/DATA-03.json
?? ../specgraph/nodes/behaviors/INVITE-01.json
?? ../specgraph/nodes/behaviors/INVITE-02.json
?? ../specgraph/nodes/behaviors/INVITE-03.json
?? ../specgraph/nodes/behaviors/INVITE-04.json
?? ../specgraph/nodes/behaviors/INVITE-05.json
?? ../specgraph/nodes/behaviors/INVITE-06.json
?? ../specgraph/nodes/domain/DOM-INVITE.json
?? ../specgraph/nodes/features/SHARE-INVITE.json
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && python3 - <<'EOF'
import json
p="specgraph/nodes/behaviors/MANAGE-07.json"; d=json.load(open(p))
d["expectation"]=d["expectation"].replace("not their own existing share","not their own accepted share")
open(p,"w").write(json.dumps(d,indent=2)+"\n")
EOF
ursus fmt; ursus check --strict && ursus fmt --check && git diff --check && echo clean
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `ursus new domain` put the node in `nodes/domains/`, while the existing domain node is in `nodes/domain/`. Wanted it to follow the existing layout. Moved the file and fixed the path in graph.json by hand.
- (minor) `ursus new behavior` takes `--verification` strings with `--assert` only for a single command, and no constraints. Created nodes with a placeholder verification `true` and wrote the real fields into the JSON with a script.
- (minor) POL-BACKEND said "Existing tests keep passing unchanged", which the request contradicts (sharing no longer grants access at once). Reworded the policy and adapted the affected tests in test_item_shares.py.
- (minor, guessed) The frontend has no screen for invitations and POL-BACKEND limits sharing work to the backend. Kept to the backend; the email therefore asks people to sign in and answer although the UI cannot do that yet. Also did not regenerate the frontend client.
EOF
git add -A && git commit -q -F - <<'EOF'
Make sharing an invitation that takes effect on acceptance

Sharing creates a pending share that gives no access until the invited
person accepts it under /invitations. Invitations lapse after 14 days.
Existing shares stay accepted.

The frontend and its generated client are not changed (POL-BACKEND), so
there is no UI yet for answering an invitation.

Open decisions:
- Changing the permission of a pending invitation keeps its deadline and sender and sends no mail; alternative: a new invitation (MANAGE-02, MAIL-01)
- invited_by is the account that sent it (may be a superuser); the owner stands in if that account is deleted (INVITE-01)
- Accept and decline answer 404 "Invitation not found" for every case, including unknown items (INVITE-04)
- Declined invitations are deleted; lapsed rows stay until overwritten (INVITE-03, INVITE-06)
- Downgrading the migration deletes unaccepted invitations; alternative: they would become accessible (DATA-03)
- Superusers keep owner access to everything, whatever invitations they hold (DOM-INVITE)
- GET /invitations/ pages with skip/limit, newest first (INVITE-01)
EOF
ursus sync --code backend packages; git status --short; git log --oneline | head -2
cd backend && pytest -q -p no:warnings 2>&1 | tail -3; mypy app | tail -1; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
````
<details><summary>result, 1304 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
clean
error: git rev-list --no-merges --reverse packages: usage: git rev-list [<options>] <commit>... [--] [<path>...]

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
d1fc3a1 Make sharing an invitation that takes effect on acceptance
59c7bbb Initial commit
........................................................................ [ 60%]
...............................................                          [100%]
119 passed in 40.74s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && ursus sync --help; ursus sync --code backend --code packages; 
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

**19. Bash** 
````
echo "- (minor) The ursus-implement skill and docs write \`ursus sync --code PATH...\`; with two paths the second is read as a git range and it fails with a raw git usage dump. It needs \`--code\` repeated. Did that; passed." >> /work/handoff/worklog.md; cd /work/full-stack-fastapi-template && git status --short && git log --stat --oneline -1 | tail -3
````
<details><summary>result, 177 chars</summary>

````
 specgraph/nodes/features/SHARE.json                |   5 +-
 specgraph/nodes/policies/POL-BACKEND.json          |   2 +-
 43 files changed, 1037 insertions(+), 121 deletions(-)
````
</details>

Committed as one commit. I'm checking its file list to make sure nothing stray got in.


**20. Bash** 
````
git show --name-status --format= HEAD
````
<details><summary>result, 1768 chars</summary>

````
A	backend/app/alembic/versions/a7f3c1d9e2b4_add_invitation_columns_to_itemshare.py
M	backend/app/api/main.py
A	backend/app/api/routes/invitations.py
M	backend/app/api/routes/item_shares.py
M	backend/app/api/routes/items.py
M	backend/app/crud.py
M	backend/app/email-templates/item_shared.html
M	backend/app/models.py
M	backend/app/utils.py
A	backend/tests/api/routes/test_invitations.py
M	backend/tests/api/routes/test_item_shares.py
A	backend/tests/scripts/test_migrations.py
M	packages/react-email/emails/item_shared.tsx
M	specgraph/graph.json
M	specgraph/nodes/behaviors/DATA-01.json
M	specgraph/nodes/behaviors/DATA-02.json
A	specgraph/nodes/behaviors/DATA-03.json
A	specgraph/nodes/behaviors/INVITE-01.json
A	specgraph/nodes/behaviors/INVITE-02.json
A	specgraph/nodes/behaviors/INVITE-03.json
A	specgraph/nodes/behaviors/INVITE-04.json
A	specgraph/nodes/behaviors/INVITE-05.json
A	specgraph/nodes/behaviors/INVITE-06.json
M	specgraph/nodes/behaviors/ITEM-01.json
M	specgraph/nodes/behaviors/ITEM-02.json
M	specgraph/nodes/behaviors/ITEM-03.json
M	specgraph/nodes/behaviors/ITEM-06.json
M	specgraph/nodes/behaviors/ITEM-07.json
M	specgraph/nodes/behaviors/MAIL-01.json
M	specgraph/nodes/behaviors/MANAGE-01.json
M	specgraph/nodes/behaviors/MANAGE-02.json
M	specgraph/nodes/behaviors/MANAGE-04.json
M	specgraph/nodes/behaviors/MANAGE-05.json
M	specgraph/nodes/behaviors/MANAGE-06.json
M	specgraph/nodes/behaviors/MANAGE-07.json
M	specgraph/nodes/data-models/DM-SHARE.json
M	specgraph/nodes/domain/DOM-ACCESS.json
A	specgraph/nodes/domain/DOM-INVITE.json
M	specgraph/nodes/features/SHARE-DATA.json
A	specgraph/nodes/features/SHARE-INVITE.json
M	specgraph/nodes/features/SHARE-MAIL.json
M	specgraph/nodes/features/SHARE.json
M	specgraph/nodes/policies/POL-BACKEND.json
````
</details>

Sharing is now an invitation: the invited person gets no access until they accept. It is all in one commit, with code, tests and spec graph together.

**Before you release this:** the frontend has no screen for invitations. The new email asks people to sign in and accept or decline, but they can only do that through the API. The project's policy kept sharing work backend-only, so the UI and the generated frontend client still need doing.

**What I built**
- `GET /invitations/`, plus `POST /invitations/{item_id}/accept` and `.../decline`.
- `status` and `expires_at` on shares. Lapsed invitations (after 14 days) behave as if never sent.
- A migration that leaves everything already shared as accepted.
- A rewritten invitation email with the deadline, sent once per invitation.
- Updated and new spec nodes and tests. I adjusted some existing tests and one policy line ("existing tests keep passing unchanged"), since your request changes what they assert.

**What I decided for you** (each can be overruled)
- **Changing a pending invitation:** a new permission keeps the original deadline and sender, and sends no new email.
- **`invited_by`:** this is whoever sent the invitation, which can be a superuser. If that account is deleted, the owner's email is shown.
- **404s:** accept and decline answer "Invitation not found" for every failure, including unknown items, so item IDs can't be probed.
- **Declined and lapsed:** declined invitations are deleted. Lapsed ones stay in the database until a new invitation overwrites them.
- **Rolling back the migration:** it deletes unaccepted invitations, because the old code would give those people access.
- **Superusers:** they can still see and change every item, whether or not they have accepted an invitation to it.
- **Invitation list:** it is paged with `skip`/`limit`, newest first.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 119 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check` | no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |
| All verification commands in the graph (30) | passed |
| Deliberately breaking 12 key rules in the code | the tests caught all 12 |

The work log is in `/work/handoff/worklog.md`.
