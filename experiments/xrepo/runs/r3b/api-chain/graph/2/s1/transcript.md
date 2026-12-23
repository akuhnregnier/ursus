# 2 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; ls; ls specgraph specgraph/nodes; cat CLAUDE.md AGENTS.md 2>/dev/null; ls .claude/skills; ls /opt/ursus/docs; ls /work/handoff
````
<details><summary>result, 636 chars</summary>

````
c69c0ec Initial commit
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
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 13924 chars</summary>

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
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committi
... [11424 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/147f6ec9-659f-4baf-b644-a24b16d22676/tool-results/bzji4a6c3.txt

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
cd /work/full-stack-fastapi-template/backend; git ls-files app tests scripts | grep -v email-templates/build; cat pyproject.toml; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/users.py app/api/deps.py
````
<details><summary>result, 26150 chars</summary>

````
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
e
... [23650 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in features/*.json policies/*.json domain/*.json decisions/*.json data-models/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 8581 chars</summary>

````
== features/SHARE-DATA.json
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
== features/SHARE-ITEMS.json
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
== features/SHARE-MAIL.json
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
== features/SHARE-MANAGE.json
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
== features/SHARE.json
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
== policies/POL-BACKEND.json
{
  "id": "POL-BACKEND",
  "type": "policy",
  "title": "Backend conventions for the sharing work",
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=
... [6081 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in behaviors/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 18142 chars</summary>

````
== behaviors/DATA-01.json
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
== behaviors/DATA-02.json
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
== behaviors/ITEM-01.json
{
  "id": "ITEM-01",
  "type": "behavior",
  "title": "Shared users can read the item",
  "expectation": "When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/route
... [15642 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/private.py app/api/routes/login.py app/api/main.py app/utils.py app/email-templates/item_shared.html app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; alembic heads; cat app/core/db.py app/initial_data.py
````

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py; sed -n 1,80p tests/api/routes/test_item_shares.py; cat scripts/lint.sh scripts/test.sh; ls ../hooks ../scripts ../.pre-commit-config.yaml; cat ../.pre-commit-config.yaml; ls ../packages/*; pytest -q 2>&1 | tail -5; ursus check --strict
````
<details><summary>result, 23898 chars</summary>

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
... [21398 more characters]
````
</details>
<details><summary>result, 9845 chars</summary>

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
... [7345 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; ls routes routes/* components/*; cat components/Admin/EditUser.tsx components/Admin/columns.tsx; grep -rn "email" --include=*.tsx . | grep -v "client/" | grep -iv "login\|signup\|recover\|reset" 
````
<details><summary>result, 12514 chars</summary>

````
components/theme-provider.tsx
routes/__root.tsx
routes/_layout.tsx
routes/login.tsx
routes/recover-password.tsx
routes/reset-password.tsx
routes/signup.tsx

components/Admin:
AddUser.tsx
DeleteUser.tsx
EditUser.tsx
UserActionsMenu.tsx
columns.tsx

components/Common:
Appearance.tsx
AuthLayout.tsx
DataTable.tsx
ErrorComponent.tsx
Footer.tsx
Logo.tsx
NotFound.tsx

components/Items:
AddItem.tsx
DeleteItem.tsx
EditItem.tsx
ItemActionsMenu.tsx
columns.tsx

components/Pending:
PendingItems.tsx
PendingUsers.tsx

components/Sidebar:
AppSidebar.tsx
Main.tsx
User.tsx

components/UserSettings:
ChangePassword.tsx
DeleteAccount.tsx
DeleteConfirmation.tsx
UserInformation.tsx

components/ui:
alert.tsx
avatar.tsx
badge.tsx
button-group.tsx
button.tsx
card.tsx
checkbox.tsx
dialog.tsx
dropdown-menu.tsx
form.tsx
input.tsx
label.tsx
loading-button.tsx
pagination.tsx
password-input.tsx
select.tsx
separator.tsx
sheet.tsx
sidebar.tsx
skeleton.tsx
sonner.tsx
table.tsx
tabs.tsx
tooltip.tsx

routes:
__root.tsx
_layout
_layout.tsx
login.tsx
recover-password.tsx
reset-password.tsx
signup.tsx

routes/_layout:
admin.tsx
index.tsx
items.tsx
settings.tsx
import { zodResolver } from "@hookform/resolvers/zod"
import { useMutation, useQueryClient } from "@tanstack/react-query"
import { Pencil } from "lucide-react"
import { useState } from "react"
import { useForm } from "react-hook-form"
import { z } from "zod"

import { type UserPublic, UsersService } from "@/client"
import { Button } from "@/components/ui/button"
import { Checkbox } from "@/components/ui/checkbox"
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog"
import { DropdownMenuItem } from "@/components/ui/dropdown-menu"
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from "@/components/ui/form"
import { Input } from "@/components/ui/input"
import { LoadingButton } from "@/components/ui/loading-button"
import useCustomToast from "@/hooks/useCustomToast"
import { handleError } from "@/utils"

const formSchema = z
  .object({
    email: z.email({ message: "Invalid email address" }),
    full_name: z.string().optional(),
    password: z
      .string()
      .min(8, { message: "Password must be at least 8 characters" })
      .optional()
      .or(z.literal("")),
    confirm_password: z.string().optional(),
    is_superuser: z.boolean().optional(),
    is_active: z.boolean().optional(),
  })
  .refi
... [10014 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 80,600p tests/api/routes/test_item_shares.py; grep -n "email" tests/api/routes/test_users.py | head -60; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/minimalism.md | head -150
````
<details><summary>result, 26110 chars</summary>

````
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.email, "permission": permission}


def test_create_share(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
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
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item), headers=superuser_token_headers, json=share_body(recipient)
    )
    assert response.status_code == 200

    superuser = make_user(db, is_superuser=True)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, superuser),
        json=share_body(superuser),
    )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view", superuser.id: "view"}


@pytest.mark.parametrize(
    "body",
    [
        {"email": "a@example.com", "permission": "owner"},
        {"email": "not-an-email", "permission": "view"},
        {
            "email": f"{'a' * 64}@{'b' * 63}.{'c' * 63}.{'d' * 63}.com",
            "permission": "view",
        },
        {"email": "a@example.com"},
        {"permission": "view"},
    ],
)
def test_create_share_invalid_body(
    client: TestClient, db: Session, body: dict[str, str]
) -> None:
    item, owner = make_item(db)
    response = client.post(
        shares_url(item), headers=headers_for(client, db, owner), json=body
    )
    assert response.status_code == 422
    assert shares_of(db, item) == {}


def test_create_share_again_updates_permission(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make
... [23610 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import json;g=json.load(open('specgraph/graph.json'));g.pop('nodes');print(g)
E
sed -n 36,140p backend/tests/api/routes/test_users.py; sed -n 190,200p backend/tests/api/routes/test_users.py; sed -n 418,520p backend/tests/api/routes/test_users.py; grep -rn "email" backend/tests/api/routes/test_private.py backend/tests/api/routes/test_login.py | grep assert; mkdir -p /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 7254 chars</summary>

````
Exit code 1
{'specgraphVersion': '1.0.0'}

def test_create_user_new_email(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    with (
        patch("app.utils.send_email", return_value=None),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.SMTP_USER", "admin@example.com"),
    ):
        username = random_email()
        password = random_lower_string()
        data = {"email": username, "password": password}
        r = client.post(
            f"{settings.API_V1_STR}/users/",
            headers=superuser_token_headers,
            json=data,
        )
        assert 200 <= r.status_code < 300
        created_user = r.json()
        user = crud.get_user_by_email(session=db, email=username)
        assert user
        assert user.email == created_user["email"]


def test_get_existing_user_as_superuser(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    user_id = user.id
    r = client.get(
        f"{settings.API_V1_STR}/users/{user_id}",
        headers=superuser_token_headers,
    )
    assert 200 <= r.status_code < 300
    api_user = r.json()
    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_non_existing_user_as_superuser(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    r = client.get(
        f"{settings.API_V1_STR}/users/{uuid.uuid4()}",
        headers=superuser_token_headers,
    )
    assert r.status_code == 404
    assert r.json() == {"detail": "User not found"}


def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    user_id = user.id

    login_data = {
        "username": username,
        "password": password,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    a_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {a_token}"}

    r = client.get(
        f"{settings.API_V1_STR}/
... [4754 more characters]
````
</details>

I've read the spec graph and the code. Next I'm building the history and the name rule. The name rule also reaches the superuser `/users` endpoints, which currently return other people's addresses.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import re,pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)>=1,(f,old)
    p.write_text(s.replace(old,new) if count==0 else s.replace(old,new,count))

m='app/models.py'
sub(m,'''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''','''# Properties to return via API. Built only by crud.to_user_public
class UserPublic(SQLModel):
    id: uuid.UUID
    # What to call this person; never an email address
    name: str
    # Null unless the caller is this person
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None
    created_at: datetime | None = None
''')
sub(m,'''# Generic message
''','''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# One entry of an item's history. Removed with the item by database cascade
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the person who did it is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(18))
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )


class ItemHistoryEntry(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistory(SQLModel):
    data: list[ItemHistoryEntry]
    count: int


# Generic message
''')
sub(m,'from sqlmodel import Field, Relationship, SQLModel, String','from sqlmodel import DateTime, Field, Relationship, SQLModel, String')

c='app/crud.py'
sub(c,'from sqlmodel import Session, col, select, update','from sqlmodel import Session, col, delete, select, update')
sub(c,'''    ItemAccess,
    ItemCreate,
    ItemShare,''','''    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,''')
sub(c,'''    UserCreate,
    UserUpdate,''','''    UserCreate,
    UserPublic,
    UserUpdate,''')
sub(c,'''def get_user_by_email(''','''def display_name(user: User | None) -> str:
    """
    What other people call this user. Never the email address.

    None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    """
    The user as `viewer` may see them: the email only if it is their own.

    `viewer` is None only where the caller has just supplied the address.
    """
    own
... [13026 more characters]
````
<details><summary>result, 7883 chars</summary>

````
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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/606f5dd8632c_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: 606f5dd8632c
Revises: c7da77eb8a43
Create Date: 2026-12-23 14:30:55.194265

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '606f5dd8632c'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=18), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nu
... [5383 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit2.py <<'EOF'
import pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)>=1,(f,old)
    p.write_text(s.replace(old,new) if count==0 else s.replace(old,new,count))
sub('app/models.py','''    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )


class ItemHistoryEntry''','''    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemHistoryEntry''')
sub('app/models.py','DateTime, Field','Field')
t='tests/api/routes/test_item_shares.py'
sub(t,'''    item_id, user_id = item.id, recipient.id
    workers''','''    item_id, user_id, owner_id = item.id, recipient.id, item.owner_id
    workers''')
sub(t,'''                permission=SharePermission.edit,
            )
''','''                permission=SharePermission.edit,
                actor_id=owner_id,
            )
''')
sub(t,'''    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
''','''    shared_by = full_name or caller.email.split("@")[0]
''')
sub(t,'''    assert "{{" not in kwargs["html_content"]
''','''    assert "{{" not in kwargs["html_content"]
    assert caller.email not in kwargs["subject"] + kwargs["html_content"]
''')
sub(t,'''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "''','''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "''')
u='tests/api/routes/test_users.py'
sub(u,'''        assert user.email == created_user["email"]
''','''        assert created_user["email"] is None
        assert created_user["name"] == username.split("@")[0]
''')
p=pathlib.Path(u); s=p.read_text()
a=s.index('def test_get_existing_user_as_superuser'); b=s.index('def test_get_non_existing_user_as_superuser')
blk=s[a:b].replace('''    assert existing_user.email == api_user["email"]''','''    assert api_user["id"] == str(existing_user.id)
    assert api_user["email"] is None
    assert api_user["name"] == username.split("@")[0]''')
p.write_text(s[:a]+blk+s[b:])
EOF
python /tmp/edit2.py
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
d
... [17593 more characters]
````
<details><summary>result, 1028 chars</summary>

````
All checks passed!
1 file reformatted, 39 files left unchanged
Success: no issues found in 20 source files
All checks passed!
All checks passed!
12:    "/test-email/",
119 passed, 162 warnings in 44.88s
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   app/api/routes/item_shares.py
	modified:   app/api/routes/items.py
	modified:   app/api/routes/login.py
	modified:   app/api/routes/private.py
	modified:   app/api/routes/users.py
	modified:   app/crud.py
	modified:   app/models.py
	modified:   tests/api/routes/test_item_shares.py
	modified:   tests/api/routes/test_users.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	app/alembic/versions/606f5dd8632c_add_itemevent_table.py
	tests/api/routes/test_item_history.py
	tests/api/routes/test_names.py
	tests/api/test_api_rules.py

no changes added to commit (use "git add" and/or "git commit -a")
````
</details>

All 119 tests, mypy, ty and ruff pass. Before writing the graph, I'll break the source line behind each property and check that a test notices.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib,subprocess
M=[
('crud','        if getattr(db_item, key) != value\n','        if True\n'),
('crud','            if current != permission:','            if True:'),
('crud','        Item, item_id, populate_existing=True, with_for_update={"key_share": True}\n','        Item, item_id, populate_existing=True\n'),
('crud','            action=ItemAction.created,','            action=ItemAction.changed,'),
('crud','    if removed:\n','    if True:\n'),
('crud','    for (item_id,) in session.exec(statement).all():','    for (item_id,) in session.exec(statement).all()[:0]:'),
('crud','if user is None or not user.is_active:','if user is None:'),
('crud','(user.full_name or "").strip() or','user.full_name or'),
('crud','own = viewer is None or viewer.id == user.id','own = True'),
('api/routes/items','Query(default=100, ge=0, le=100)','Query(default=100, ge=0, le=101)'),
('api/routes/items','Query(default=100, ge=0, le=100)','Query(default=50, ge=0, le=100)'),
('api/routes/items','.order_by(col(ItemEvent.created_at).desc()','.order_by(col(ItemEvent.created_at).asc()'),
('api/routes/items','select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)','select(func.count()).select_from(ItemEvent)'),
('api/routes/items','        .where(ItemEvent.item_id == id)\n        .order','        .order'),
('api/routes/items','    if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    count','    count'),
('api/routes/item_shares','shared_by = crud.display_name(current_user)','shared_by = current_user.email'),
]
for f,a,b in M:
    p=pathlib.Path(f'app/{f}.py'); s=p.read_text(); assert a in s,a
    p.write_text(s.replace(a,b,1))
    r=subprocess.run('pytest -q -x -p no:warnings tests/api 2>&1|tail -1',shell=True,capture_output=True,text=True)
    p.write_text(s); print(('CAUGHT ' if 'failed' in r.stdout else 'MISSED ')+a.strip()[:60])
EOF
python /tmp/mut.py; git diff --stat
````
<details><summary>result, 999 chars</summary>

````
CAUGHT if getattr(db_item, key) != value
CAUGHT if current != permission:
CAUGHT Item, item_id, populate_existing=True, with_for_update={"key
Traceback (most recent call last):
  File "/tmp/mut.py", line 21, in <module>
    p=pathlib.Path(f'app/{f}.py'); s=p.read_text(); assert a in s,a
                                                           ^^^^^^
AssertionError:             action=ItemAction.created,
 backend/app/api/routes/item_shares.py        |  13 +--
 backend/app/api/routes/items.py              |  60 ++++++++--
 backend/app/api/routes/login.py              |   2 +-
 backend/app/api/routes/private.py            |   4 +-
 backend/app/api/routes/users.py              |  37 +++---
 backend/app/crud.py                          | 167 +++++++++++++++++++++++++--
 backend/app/models.py                        |  42 ++++++-
 backend/tests/api/routes/test_item_shares.py |   8 +-
 backend/tests/api/routes/test_users.py       |   7 +-
 9 files changed, 285 insertions(+), 55 deletions(-)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i "s/'            action=ItemAction.created,','            action=ItemAction.changed,'/'action=ItemAction.created','action=ItemAction.changed'/; s/^M=\[$/M=[/" /tmp/mut.py; python - <<'E'
s=open('/tmp/mut.py').read()
a=s.index("('crud','        if getattr"); b=s.index("('crud','action=ItemAction.created'")
open('/tmp/mut.py','w').write(s[:a]+s[b:])
E
python /tmp/mut.py; git status --short
````
<details><summary>result, 1032 chars</summary>

````
CAUGHT action=ItemAction.created
CAUGHT if removed:
CAUGHT for (item_id,) in session.exec(statement).all():
CAUGHT if user is None or not user.is_active:
CAUGHT (user.full_name or "").strip() or
CAUGHT own = viewer is None or viewer.id == user.id
CAUGHT Query(default=100, ge=0, le=100)
CAUGHT Query(default=100, ge=0, le=100)
CAUGHT .order_by(col(ItemEvent.created_at).desc()
CAUGHT select(func.count()).select_from(ItemEvent).where(ItemEvent.
CAUGHT .where(ItemEvent.item_id == id)
        .order
CAUGHT if not crud.get_item_access(session=session, user=current_us
CAUGHT shared_by = crud.display_name(current_user)
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/login.py
 M app/api/routes/private.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
?? app/alembic/versions/606f5dd8632c_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? tests/api/test_api_rules.py
````
</details>

Every mutation was caught. Next, the graph.


**16. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
H="cd backend && pytest tests/api/routes/test_item_history.py"
ursus new feature APP --title "Item app backend" --description "The product's backend API (backend/). Rules for the whole product constrain this node." --link contains:SHARE
ursus new feature HISTORY --title "Item history" --description "What happened to an item and who did it." 
ursus link APP contains HISTORY
ursus new policy POL-NAMES --severity hard --title "No one is shown another person's email address" \
 --statement "Nobody is ever shown another person's email address: not in any API response, not in any mail, not in anything added later. The one exception is the list of an item's shares (GET /items/{id}/shares, and the single entry of that list which POST /items/{id}/shares answers with), because there the owner typed the address in. Wherever a person is named to others they are called by their full name; without one (or a blank one) by the part of their address before the @; and 'Former member' when their account is deactivated or deleted. crud.display_name is the one place that decides this." \
 --verification "cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_history.py::test_history_names_former_members" \
 --assert "full name, else the local part (also for a blank name), 'Former member' for deactivated and deleted accounts" \
 --assert "user routes give a null email for every other person, superusers included, and the caller's own address" \
 --assert "signup answers with the address just registered" \
 --assert "the share mail names the sharer without their address" \
 --constraint "API responses that describe a user (UserPublic) are built only by crud.to_user_public: 'name' is the display name; 'email' is null unless the caller is that person. 'full_name' stays the stored account field, which account administration reads and writes back." \
 --constraint "An answer may repeat an address to the request that supplied it for that very person: POST /users/signup, POST /private/users/ (development only) and the superuser's preview POST /password-recovery-html-content/{email}. Mails to a person may hold their own address." \
 --link constrains:APP
ursus new policy POL-NEW-API --severity hard --title "Limits and status codes of new API addresses" \
 --statement "Every address added to the API from now on follows two rules. A list gives at most 100 entries at a time: a limit above 100 is refused with 422. Where something new is created, the answer is 201. The addresses that existed before these rules stay as they are, because the frontend depends on them; the exception covers only these: the limit of GET /users/, GET /items/ and GET /items/{id}/shares, and the 200 of POST /users/, POST /users/signup, POST /items/, POST /items/{id}/shares and POST /private/users/." \
 --verification "cd backend && pytest tests/api/test_api_rul
... [5394 more characters]
````
<details><summary>result, 2206 chars</summary>

````
created nodes/features/APP.json
created nodes/features/HISTORY.json
linked
created nodes/policies/POL-NAMES.json
created nodes/policies/POL-NEW-API.json
created nodes/domain/DOM-HISTORY.json
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 35 node(s))
Changed: POL-BACKEND, MAIL-01, APP, HISTORY, POL-NAMES, POL-NEW-API, DOM-HISTORY, DM-EVENT, HIST-01
Changed, but not in what they say: DOM-ACCESS, DEC-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions	binds 23 nodes
POL-NAMES	No one is shown another person's email address	binds 23 nodes
POL-NEW-API	Limits and status codes of new API addresses	binds 23 nodes
DOM-HISTORY	An item's history is complete	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST-01",
  "type": "behavior",
  "title": "Read an item's history",
  "expectation": "When anyone who can open an item calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item, newest first.",
  "constraints": [
    "skip defaults to 0 and limit to 100; both must be 0 or more. Order: created_at desc, then id desc. 'by' is the display name of the person at the time of reading."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_records_every_action tests/api/routes/test_item_history.py::test_history_visible_to_everyone_who_can_open_the_item tests/api/routes/test_item_history.py::test_history_paging",
      "asserts": [
        "owner, view, edit and superuser get 200; a stranger 403; an unknown item 404",
        "newest first; entries hold exactly action, by, at; only this item's events",
        "skip and limit page the data, default limit 100, count is the total; negative values give 422"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-EVENT"
    ]
  }
}
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (major) The new privacy rule meets the frontend. The request forbids showing others' addresses anywhere but the share list, and also says existing addresses stay because the frontend depends on them (in the context of the two new API rules). The superuser /users routes show addresses, and frontend Admin/EditUser.tsx prefills and requires one. Wanted: an owner to ask. Decided: privacy rule wins; `email` is null for others, new `name` field. Frontend effect reported to the owner.
- (minor) POL-BACKEND said "Existing tests keep passing unchanged", a sharing-task instruction stored as a lasting hard rule. The privacy rule changes asserted behaviour, so I reworded it and edited tests in test_users.py and test_item_shares.py.
- (minor) The graph had no root, so there was nowhere to hang product-wide rules; `ursus check --strict` and `lint` did not point this out. Added feature APP as root.
EOF
(alembic upgrade head && alembic check && alembic downgrade fe56fa70289e && alembic upgrade head && alembic check) 2>&1 | grep -iE "no new|error|Running"
pytest -q -p no:warnings 2>&1 | tail -2; mypy app; ty check app; ruff check app tests; ruff format app tests --check
cd ..; ursus context HIST-01 DM-EVENT | grep -E "^#" | head -30; ursus fmt --check; ursus check --strict; ls .git/hooks | grep -v sample; which typos; git status --short
````
<details><summary>result, 2418 chars</summary>

````
No new upgrade operations detected.
INFO  [alembic.runtime.migration] Running downgrade 606f5dd8632c -> c7da77eb8a43, Add itemevent table
INFO  [alembic.runtime.migration] Running downgrade c7da77eb8a43 -> fe56fa70289e, Add itemshare table
INFO  [alembic.runtime.migration] Running upgrade fe56fa70289e -> c7da77eb8a43, Add itemshare table
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 606f5dd8632c, Add itemevent table
No new upgrade operations detected.
...............................................                          [100%]
119 passed in 26.92s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
# HIST-01 [behavior]: Read an item's history
# DM-EVENT [data_model]: ItemEvent table
# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)
## POL-BACKEND [policy]: Backend conventions
## DOM-ACCESS [domain]: Item access levels
## DEC-ACCESS [decision]: One function decides item access
## POL-NAMES [policy]: No one is shown another person's email address
## POL-NEW-API [policy]: Limits and status codes of new API addresses
## DOM-HISTORY [domain]: An item's history is complete
# Groups these nodes are in
## HISTORY [feature]: Item history
## APP [feature]: Item app backend
ok: 0 error(s), 0 warning(s)
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/login.py
 M backend/app/api/routes/private.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_item_shares.py
 M backend/tests/api/routes/test_users.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/606f5dd8632c_add_itemevent_table.py
?? backend/tests/api/routes/test_item_history.py
?? backend/tests/api/routes/test_names.py
?? backend/tests/api/test_api_rules.py
?? specgraph/nodes/behaviors/HIST-01.json
?? specgraph/nodes/data-models/DM-EVENT.json
?? specgraph/nodes/domain/DOM-HISTORY.json
?? specgraph/nodes/features/APP.json
?? specgraph/nodes/features/HISTORY.json
?? specgraph/nodes/policies/POL-NAMES.json
?? specgraph/nodes/policies/POL-NEW-API.json
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A backend specgraph && git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

GET /items/{id}/history lists what happened to an item. Every change to an
item or its shares, including shares ended by deleting an account, is
recorded in the same transaction. Other people are named by display name:
in the user routes (`email` is null, new `name` field) and in the share mail.

Spec: HIST-01, DM-EVENT, DOM-HISTORY, POL-NAMES, POL-NEW-API, MAIL-01

Open decisions:
- Superuser /users routes return email null for others (alternative: keep it for account administration; the frontend admin page relies on it). POL-NAMES
- `full_name` stays the stored field even for deactivated accounts; `name` is what to call them (alternative: overwrite full_name). POL-NAMES
- POST /items/{id}/shares still answers with the address the caller sent, as an entry of the share list (alternative: null). POL-NAMES
- Signup, the dev-only private route and the reset-mail preview may repeat the address they were given. POL-NAMES
- A blank full name counts as none. POL-NAMES
- Account deactivation/reactivation and superuser grants are not history events. DOM-HISTORY
- Deleting an account records `unshared` for its shares, by whoever deleted it. DOM-HISTORY
- History entries do not name who a share was for (only action, by, at, as requested). HIST-01
- History rejects negative skip/limit with 422. HIST-01
- POL-BACKEND: was "Existing tests keep passing unchanged.", now "Existing tests keep passing; they change only where the spec changes the behaviour they assert." Reason: the email rule changes asserted behaviour. Its backend-only sentence now names sharing and history.
- New root feature APP so product-wide rules have a place. APP
EOF
ursus sync --code backend/app; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 222 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-NAMES.json            |  28 ++
 specgraph/nodes/policies/POL-NEW-API.json          |  23 ++
 25 files changed, 1027 insertions(+), 61 deletions(-)
````
</details>

I've built item history and stopped other people's email addresses being shown, all in one commit. **One thing needs your attention first: the name rule affects the current admin page.**

**The admin page.** You said nobody sees another person's address except in the share list, so I applied that to superusers too: the `/users` routes now return `email: null` for everyone but yourself. The frontend admin table will show an empty email column. Its "Edit User" dialog requires an email, so a superuser would have to type one to save, and that overwrites the stored address. I didn't touch the frontend. Fix that dialog before releasing this, or tell me superusers should still see addresses.

**What you get**
- `GET /api/v1/items/{id}/history` returns `action`, `by` and `at`, newest first. `limit` above 100 gets 422.
- Every change to an item or its shares is recorded, including shares that end because someone's account is deleted.
- User responses have a new `name` field, and the share mail names the sharer without their address.
- The name rule, the two API rules and "history is complete" are now product-wide rules in the spec graph. A test catches new lists without the 100 cap and new `POST` routes that don't answer 201.
- There is one new database migration, for the history table.

**What I decided for you**
- Deactivating or reactivating an account, or making someone a superuser, is not recorded in any item's history.
- History doesn't say who an item was shared with or removed from, since you asked only for `action`, `by` and `at`. This may matter for settling arguments.
- The `full_name` field still holds the stored name, even for deactivated accounts, because the admin form saves it back. `name` shows "Former member".
- Creating a share still answers with the address you just sent. Signup, the development-only user route and the password-reset preview also repeat the address they were given.
- A blank full name counts as none, and negative `skip` or `limit` on history gets 422.
- I changed some existing tests that expected addresses or the old sharer text, and one that calls the share function. I reworded the spec rule that said existing tests must not change.

**Checks**
- `pytest`: 119 passed.
- `mypy app`, `ty check app`, `ruff check` and the format check are clean.
- The migration downgrades and upgrades cleanly, and `alembic check` finds no differences.
- `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync` is ok.
- I deliberately broke the code behind the main history, paging, access and name behaviour, and a test failed each time.

The work log is in `/work/handoff/worklog.md`.
