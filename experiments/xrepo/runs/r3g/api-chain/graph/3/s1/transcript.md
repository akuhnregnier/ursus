# 3 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls -a . backend specgraph .claude/skills /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16569 chars</summary>

````
877fd00 Initial commit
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

/opt/ursus/docs:
.
..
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
.
..

backend:
.
..
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

specgraph:
.
..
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
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and do
... [14069 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ursus check --strict
````
<details><summary>result, 5070 chars</summary>

````
# Nodes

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
POL-BACKEND [policy]: Backend conventions for the sharing work
DOM-ACCESS [domain]: Item access levels
DEC-ACCESS [decision]: One function decides item access
DEC-MAIL [decision]: Share email is sent in the background and may fail silently

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers
... [2570 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png$'; cat app/models.py app/api/routes/items.py app/api/deps.py app/api/main.py app/crud.py
````
<details><summary>result, 17874 chars</summary>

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


# Properties to receive via API on update, all are opti
... [15374 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/routes/private.py app/api/routes/login.py app/utils.py app/email-templates/item_shared.html; 
````
<details><summary>result, 27723 chars</summary>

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
... [25223 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(ursus context --outline | grep -oE '(DATA-0[0-9]|DM-SHARE|ITEM-0[0-9]|MAIL-0[0-9]|MANAGE-0[0-9]):' | tr -d :)
````
<details><summary>result (error), 147 chars</summary>

````
Exit code 2
error: the following required arguments were not provided:
  <ID>...

Usage: ursus context <ID>...

For more information, try '--help'.
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; cat tests/api/routes/test_item_shares.py | head -150; cat app/core/db.py app/initial_data.py app/core/config.py; cat scripts/lint.sh scripts/test.sh ../.pre-commit-config.yaml
````
<details><summary>result, 16881 chars</summary>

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
... [14381 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(grep -oE '"(DATA-0[0-9]|DM-SHARE|ITEM-0[0-9]|MAIL-0[0-9]|MANAGE-0[0-9])"' specgraph/graph.json | tr -d '"' | sort -u) ; ls specgraph/nodes; cat specgraph/graph.json | head -60; cat .gitignore
````
<details><summary>result, 16158 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
Constraints:
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
Constraints:
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
Constraints:
- Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)
- The row does not record who created the share; `either person` in the request means the item's owner and the recipient.

Rules: the shared ones
In: SHARE-DATA

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
Constraints:
- The owner_id of the item does not change.

Rules: the 
... [13658 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_users.py; grep -n "email" tests/api/routes/test_login.py tests/api/routes/test_private.py tests/api/routes/test_items*.py | head -40; grep -rn "email" ../frontend/src --include=*.tsx | grep -v client/ | head -30
````
<details><summary>result, 21959 chars</summary>

````
import uuid
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.security import verify_password
from app.models import User, UserCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_email, random_lower_string


def test_get_users_superuser_me(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    r = client.get(f"{settings.API_V1_STR}/users/me", headers=superuser_token_headers)
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["is_superuser"]
    assert current_user["email"] == settings.FIRST_SUPERUSER


def test_get_users_normal_user_me(
    client: TestClient, normal_user_token_headers: dict[str, str]
) -> None:
    r = client.get(f"{settings.API_V1_STR}/users/me", headers=normal_user_token_headers)
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["is_superuser"] is False
    assert current_user["email"] == settings.EMAIL_TEST_USER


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
    assert 200 <= r.
... [19459 more characters]
````
</details>

I've read the graph, the code and the existing tests. Next I'm checking how the frontend uses email addresses, because the new privacy rule touches the user endpoints.


**9. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; cat components/Admin/EditUser.tsx | sed -n 25,110p; cat components/Admin/columns.tsx; cat routes/_layout/admin.tsx | sed -n 1,70p; grep -n "email\|shared_by\|username" ../../backend/app/email-templates/reset_password.html -o | head; ls ../../packages/react-email/emails
````
<details><summary>result, 6597 chars</summary>

````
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
  .refine((data) => !data.password || data.password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

type FormData = z.infer<typeof formSchema>

interface EditUserProps {
  user: UserPublic
  onSuccess: () => void
}

const EditUser = ({ user, onSuccess }: EditUserProps) => {
  const [isOpen, setIsOpen] = useState(false)
  const queryClient = useQueryClient()
  const { showSuccessToast, showErrorToast } = useCustomToast()

  const form = useForm<FormData>({
    resolver: zodResolver(formSchema),
    mode: "onBlur",
    criteriaMode: "all",
    defaultValues: {
      email: user.email,
      full_name: user.full_name ?? undefined,
      is_superuser: user.is_superuser,
      is_active: user.is_active,
    },
  })

  const mutation = useMutation({
    mutationFn: (data: FormData) =>
      UsersService.updateUser({ path: { user_id: user.id }, body: data }),
    onSuccess: () => {
      showSuccessToast("User updated successfully")
      setIsOpen(false)
      onSuccess()
    },
    onError: handleError.bind(showErrorToast),
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["users"] })
    },
  })

  const onSubmit = (data: FormData) => {
    // exclude confirm_password from submission data and remove password if empty
    const { confirm_password: _, ...submitData } = data
    if (!submitData.password) {
      delete submitData.password
    }
    mutation.mutate(submitData)
  }

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <DropdownMenuItem
        onSelect={(e) => e.preventDefault()}
        onClick={() => setIsOpen(true)}
      >
        <Pencil />
        Edit User
      </DropdownMenuItem>
      <DialogContent className="sm:max-w-md">
        <Form {...form}>
          <form onSubmit={form.
... [4097 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; grep -o '.\{80\}{{ *\(email\|username\) *}}.\{40\}' backend/app/email-templates/reset_password.html; python -c "import json;d=json.load(open('specgraph/graph.json'));print({k:v for k,v in d.items() if k!='nodes'})"; ursus show POL-BACKEND --checks; ursus show MAIL-01 --checks; ursus new --help
````
<details><summary>result, 2500 chars</summary>

````
0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Hi <!-- -->{{ username }}<!-- -->,</p><p style="font-size:15px;li
{'specgraphVersion': '1.0.0'}
# POL-BACKEND [policy]: Backend conventions for the sharing work

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)
# MAIL-01 [behavior]: First share emails the recipient

cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>           Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>           
      --text <TEXT>             What the node says: the expectation of a behavior, the description of a feature or layer, the statement of any other node. `-` reads it from stdin [aliases: --expectation, --statement, --description]
      --category <CATEGORY>     For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>     For a policy: hard or soft
      --verification <COMMAND>  What to run to verify the node (repeatable)
      --assert <PROPERTY>       A property that the --verification before it must prove (repeatable)
      --rationale <RATIONALE>   
      --constraint <RULE>       A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>         Add `PARENT contains ID`
      --link <EDGE:TARGET>      A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                    Print help

Required besides --title, by type:
  feature, layer   --text
  decision         --text --category --verification --rationale
  policy           --text --severity --verification
  behavior, domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --text --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show DATA-01 DATA-02 DM-SHARE --checks; ursus root --help; ursus edit --help | head -40
````
<details><summary>result, 3706 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check

# DATA-02 [behavior]: Shares disappear with the item or either account

cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account
  - each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows
  - recipient test also finds the item still there

# DM-SHARE [data_model]: ItemShare table

(cd backend && alembic upgrade head && alembic check && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2")
Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain

Usage: ursus root [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>             Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or description, whichever the node has. `-` reads it from stdin. The constraints stay as they are [aliases: --expectation, -
... [1206 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature APP --title "Item management" --text "The product: people keep items and share them. Backend only (backend/); all paths are below /api/v1."
ursus link APP contains SHARE; ursus root APP
ursus new feature HIST --parent APP --title "Item history" --text "Who did what to an item, and when."
ursus new feature NAMES --parent APP --title "How people are named" --text "What one person gets to see to identify another."

ursus new policy POL-HISTORY --severity hard --link constrains:APP --title "Everything done to an item is in its history" --text "Everything people do to an item or to who can reach it adds an entry to the item's history, no matter who does it (superusers included) and by which route, also indirectly (for example by deleting an account that has a share). This holds for whatever is added from now on: whatever can be done to an item is found in its history. A request that changes nothing adds no entry. The entry is stored in the same transaction as the change, so neither exists without the other. Deleting the item removes its history, and is the one action without an entry. Changes to an account that leave the item and its shares as they are (deactivating it, making it a superuser) are not actions on an item." \
  --verification "cd backend && pytest tests/api/routes/test_item_history.py" --assert "every existing way of changing an item or its shares leaves exactly one entry, superusers and account deletion included" --assert "requests that change nothing and refused requests leave none"

ursus new policy POL-API --severity hard --link constrains:APP --title "Rules for new parts of the API" --text "Every part of the API that is added from now on follows two rules. A list gives at most 100 entries at a time: a \`limit\` above 100 is refused with 422. Where something new is created, the answer is 201. The addresses that existed before the item history (among them GET /items/, GET /users/, GET /items/{id}/shares and the POST routes) stay as they are, because the frontend depends on them." \
  --verification "cd backend && pytest tests/api/test_new_api_rules.py" --assert "every GET with a limit, other than the ones that existed before, refuses more than 100" --assert "every POST other than the ones that existed before answers 201"

ursus new policy POL-NAMES --severity hard --link constrains:APP --title "Nobody sees another person's email address" --text "Nobody is ever shown somebody else's email address, in the API or in a mail, superusers included. The one exception is the list of an item's shares, because there the owner typed it in: the \`email\` of a share entry, as GET /items/{id}/shares lists it and POST /items/{id}/shares returns the one just typed. Everywhere else people are named by their full name; if there is none (or it is blank), by the part of the address before the \`@\`; and as \`Former member\` when the account is deactivated or deleted. One function, \`display_na
... [6147 more characters]
````
<details><summary>result, 4458 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/HIST.json
created nodes/features/NAMES.json
created nodes/policies/POL-HISTORY.json
created nodes/policies/POL-API.json
created nodes/policies/POL-NAMES.json
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
note: HIST-01 depends_on HIST-02: there is no node HIST-02 yet. Create it, or `ursus unlink HIST-01 depends_on HIST-02`; until then `ursus check` fails
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/NAME-01.json
created nodes/behaviors/NAME-02.json
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DM-SHARE, MAIL-01, APP, HIST, NAMES, POL-HISTORY, POL-API, POL-NAMES, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01, NAME-02

Not edited, but built on a change. Read each one:
DATA-01	Migration adds the share table and is reversible	via DM-SHARE
DATA-02	Shares disappear with the item or either account	via DM-SHARE
ITEM-01	Shared users can read the item	via DM-SHARE
ITEM-02	Edit permission allows changing the item	via DM-SHARE
ITEM-03	Shared users cannot delete the item	via DM-SHARE
ITEM-04	Every returned item says what the caller may do	via DM-SHARE
ITEM-05	Listing without scope is unchanged	via DM-SHARE
ITEM-06	scope=shared lists items others shared with me	via DM-SHARE
ITEM-07	scope=all lists own and shared items together	via DM-SHARE
MANAGE-01	Owner shares an item by email	via DM-SHARE
MAIL-02	A mail problem never fails sharing	via DM-SHARE
MANAGE-02	Sharing again changes the permission	via DM-SHARE
MANAGE-03	Sharing with the owner or an unknown person is refused	via DM-SHARE
MANAGE-04	List an item's shares	via DM-SHARE
MANAGE-05	Owner ends a share	via DM-SHARE
MANAGE-06	Recipients can remove themselves	via DM-SHARE
MANAGE-07	Others cannot manage shares	via DM-SHARE

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 22 nodes
POL-HISTORY	Everything done to an item is in its history	binds 22 nodes
POL-API	Rules for new parts of the API	binds 22 nodes
POL-NAMES	Nobody sees another person's email address	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules 
... [1958 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus link POL-BACKEND constrains APP; ursus unlink POL-BACKEND constrains SHARE
ursus link DOM-ACCESS constrains HIST
ursus link DEC-ACCESS constrains HIST-01
ursus edit DEC-ACCESS --replace "Read, update, delete and share-management routes" "Read, update, delete, history and share-management routes"
ursus check --strict; ursus context --since HEAD --titles | sed -n '/# Rules/,$p'
````
<details><summary>result, 720 chars</summary>

````
linked
unlinked
linked
linked
edited
ok: 0 error(s), 0 warning(s)
# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions for the sharing work (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all but APP, NAMES, NAME-01, NAME-02)
- POL-HISTORY [policy]: Everything done to an item is in its history (binds all of them)
- POL-API [policy]: Rules for new parts of the API (binds all of them)
- POL-NAMES [policy]: Nobody sees another person's email address (binds all of them)
- DEC-MAIL [decision]: Share email is sent in the background and may fail silently (binds only MAIL-01)
- DEC-ACCESS [decision]: One function decides item access (binds only HIST-01)
````
</details>

Graph is written. Now the code.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

M = "app/models.py"
sub(M, """class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
""", """class UserPublic(SQLModel):
    id: uuid.UUID
    # Only set on the caller's own account: nobody sees another person's address
    email: EmailStr | None = None
    name: str
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    created_at: datetime | None = None
""")
sub(M, """# Properties to receive when sharing an item""", """class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model: one thing somebody did to an item or to who can reach it
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(32))
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore
    )


class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemEventsPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Properties to receive when sharing an item""")
sub(M, "from sqlmodel import Field, Relationship, SQLModel, String", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String")

C = "app/crud.py"
sub(C, """    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
""", """    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
""")
sub(C, """    User,
    UserCreate,
    UserUpdate,""", """    User,
    UserCreate,
    UserPublic,
    UserUpdate,""")
sub(C, """def get_user_by_email(""", """def display_name(user: User | None) -> str:
    \"\"\"
    How a person is named to others: never by their email address.
    \"\"\"
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, viewer: User | None) -> UserPublic:
    \"\"\"
    The account as `viewer` may see it: the address only on their own.
    \"\"\"
    is_own = viewer is not None and viewer.id == user.id
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if is_own else None,
            "name": display_name(user),
        },
    )


def get_user_b
... [13898 more characters]
````
<details><summary>result (error), 6515 chars</summary>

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
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/8a3dcfe021fd_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: 8a3dcfe021fd
Revises: c7da77eb8a43
Create Date: 2026-12-25 07:19:01.479416

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '8a3dcfe021fd'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=32), nullable=False),
    sa.Column('created_at', sa.DateTime(timezo
... [4015 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib,re
p=pathlib.Path("app/models.py"); s=p.read_text()
s=s.replace('''    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),  # type: ignore
    )
''','''    created_at: datetime = Field(default_factory=get_datetime_utc)
''').replace("from sqlmodel import DateTime, Field,","from sqlmodel import Field,")
p.write_text(s)
EOF
ruff format app
mkdir -p tests/api
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, delete, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(
    client: TestClient,
    db: Session,
    name: str | None = None,
    *,
    is_superuser: bool = False,
) -> tuple[User, dict[str, str]]:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
            full_name=name,
            is_superuser=is_superuser,
        ),
    )
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    return user, headers


def create_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Title"})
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
    client: TestClient, headers: dict[str, str], item_id: str
) -> list[tuple[str, str]]:
    response = client.get(f"{ITEMS}/{item_id}/history", headers=headers)
    assert response.status_code == 200
    return [(entry["action"], entry["by"]) for entry in response.json()["data"]]


def stored_events(db: Session, item_id: str) -> list[ItemEvent]:
    db.expire_all()
    statement = select(ItemEvent).where(ItemEvent.item_id == uuid.UUID(item_id))
    return list(db.exec(statement).all())


def test_record_every_action(client:
... [17466 more characters]
````
<details><summary>result, 7258 chars</summary>

````
1 file reformatted, 19 files left unchanged
['def test_share_email_sent_on_first_share_only(', 'def test_share_email_escapes_html(', 'def test_share_email_failure_does_not_fail_share(']
def test_share_email_sent_on_first_share_only(
    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
) -> None:
    item, _ = make_item(db)
    # The sharer is the caller, here a superuser rather than the item's owner
    caller = make_user(db, full_name=full_name, is_superuser=True)
    recipient = make_user(db)
    headers = headers_for(client, db, caller)
    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email

    def share(permission: str) -> None:
        response = client.post(
            shares_url(item),
            headers=headers,
            json=share_body(recipient, permission),
        )
        assert response.status_code == 200

    share("view")
    send_email.assert_called_once()
    kwargs = send_email.call_args.kwargs
    assert kwargs["email_to"] == recipient.email
    assert kwargs["subject"] == (
        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
    )
    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
    assert "{{" not in kwargs["html_content"]

    share("edit")
    share("edit")
    send_email.assert_called_once()

    response = client.delete(f"{shares_url(item)}/{recipient.id}", headers=headers)
    assert response.status_code == 200
    share("view")
    assert send_email.call_count == 2


def test_share_email_escapes_html(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
    item = Item(title="<b>Tea</b> &\n\n biscuits", owner_id=owner.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(make_user(db)),
    )
    assert response.status_code == 200
    kwargs = send_email.call_args.kwargs
    assert kwargs["subject"] == (
        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
        'shared "<b>Tea</b> & biscuits" with you'
    )
    html_content = kwargs["html_content"]
    assert "<b>" not in html_content
    assert "&lt;b&gt;Tea&lt;/b&gt; &amp;" in html_content
    assert "&lt;b&gt;Bo&lt;/b&gt; &amp;" in html_content


@pytest.mark.parametrize(
    "failing",
    [
    
... [4758 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_names.py"); s=p.read_text()
s=s.replace('''def test_history_names(client: TestClient, db: Session) -> None:''','''def test_history_names(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:''').replace('''    admin = authentication_token_from_email(
        client=client, email=settings.FIRST_SUPERUSER, db=db
    )
''','''    admin = superuser_token_headers
''')
p.write_text(s)
p=pathlib.Path("tests/api/routes/test_item_history.py"); s=p.read_text()
s=s.replace('''        def send(_: int) -> int:
            barrier.wait()
            return client.request(
                method, target, headers=owner, json=body
            ).status_code

        with ThreadPoolExecutor(max_workers=4) as pool:
            statuses = list(pool.map(send, range(4)))
''','''        send = partial(client.request, method, target, headers=owner, json=body)

        def send_together(_: int, barrier: Barrier, send: partial[Any]) -> int:
            barrier.wait()
            return int(send().status_code)

        together = partial(send_together, barrier=barrier, send=send)
        with ThreadPoolExecutor(max_workers=4) as pool:
            statuses = list(pool.map(together, range(4)))
''').replace("from datetime import datetime, timedelta\n","from datetime import datetime, timedelta\nfrom functools import partial\n")
p.write_text(s)
p=pathlib.Path("tests/api/routes/test_item_shares.py"); s=p.read_text()
a='shared_by = f"{full_name} ({caller.email})" if full_name else caller.email'
assert a in s
s=s.replace(a,'shared_by = full_name or caller.email.split("@")[0]')
a='''    assert "{{" not in kwargs["html_content"]
'''
s=s.replace(a,a+'''    assert caller.email not in kwargs["subject"] + kwargs["html_content"]
''',1)
a='''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
        'shared "<b>Tea</b> & biscuits" with you'
'''
assert a in s
s=s.replace(a,'''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "
        'shared "<b>Tea</b> & biscuits" with you'
''')
p.write_text(s)
EOF
ruff check app tests; ruff format app tests --check; grep -n "def test_concurrent_first" -B8 -A45 tests/api/routes/test_item_shares.py; pytest -q -p no:warnings 2>&1 | grep -E "Error|FAILED|passed|^E " | head -30
````
<details><summary>result, 3062 chars</summary>

````
All checks passed!
unformatted: File would be reformatted
   --> tests/api/routes/test_names.py:113:21
    |
112 |     email, password = random_email(), random_lower_string()
    -     r = client.post(
    -         f"{API}/users/signup", json={"email": email, "password": password}
    -     )
113 +     r = client.post(f"{API}/users/signup", json={"email": email, "password": password})
114 |     assert (r.json()["email"], r.json()["name"]) == (email, local_part(email))
    |

1 file would be reformatted, 39 files already formatted
165-            json=share_body(recipient, permission),
166-        )
167-        assert response.status_code == 200
168-        assert response.json()["permission"] == permission
169-        assert shares_of(db, item) == {recipient.id: permission}
170-    assert client.get(shares_url(item), headers=headers).json()["count"] == 1
171-
172-
173:def test_concurrent_first_shares_insert_once(db: Session) -> None:
174-    item, _ = make_item(db)
175-    recipient = make_user(db)
176-    item_id, user_id = item.id, recipient.id
177-    workers = 8
178-    barrier = Barrier(workers)
179-
180-    def share(_: int) -> bool:
181-        with Session(engine) as session:
182-            barrier.wait()
183-            return crud.set_item_share(
184-                session=session,
185-                item_id=item_id,
186-                user_id=user_id,
187-                permission=SharePermission.edit,
188-            )
189-
190-    with ThreadPoolExecutor(max_workers=workers) as pool:
191-        results = list(pool.map(share, range(workers)))
192-    assert results.count(True) == 1
193-    assert shares_of(db, item) == {user_id: "edit"}
194-
195-
196-def assert_refused(
197-    client: TestClient,
198-    db: Session,
199-    send_email: MagicMock,
200-    *,
201-    email: str,
202-    status_code: int,
203-    detail: str,
204-) -> None:
205-    """Both the owner and a superuser are refused; nothing is stored or sent."""
206-    item, owner = make_item(db)
207-    body = {"email": email or owner.email, "permission": "view"}
208-    for caller in (owner, make_user(db, is_superuser=True)):
209-        response = client.post(
210-            shares_url(item), headers=headers_for(client, db, caller), json=body
211-        )
212-        assert response.status_code == status_code
213-        assert response.json() == {"detail": detail}
214-    assert shares_of(db, item) == {}
215-    send_email.assert_not_called()
216-
217-
218-def test_crea
... [562 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert a in s,(f,a); p.write_text(s.replace(a,b,1))
f="tests/api/routes/test_item_shares.py"
sub(f,'''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
    workers''','''    item, owner = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
    # Loaded now: the threads must not load it through the shared session
    db.refresh(owner)
    workers''')
sub(f,'''                permission=SharePermission.edit,
            )
''','''                permission=SharePermission.edit,
                actor=owner,
            )
''')
sub("app/api/routes/login.py",'''    # A header is a single line of Latin-1, a name can be anything
    subject = " ".join(email_data.subject.split())
    subject = subject.encode("latin-1", errors="replace").decode("latin-1")
''','''    # A header is a single line of ASCII, a name can be anything
    subject = " ".join(email_data.subject.split())
    subject = subject.encode("ascii", errors="replace").decode("ascii")
''')
sub("tests/api/routes/test_names.py",'for user Zoë <b> ?")','for user Zo? <b> ?")')
EOF
ruff format app tests; ruff check app tests; mypy app; ty check app; FASTAPI_ENV=development pytest -q -p no:warnings 2>&1 | tail -5; alembic downgrade c7da77eb8a43 && alembic upgrade head && alembic check 2>&1 | tail -1; git status --short
````
<details><summary>result, 3444 chars</summary>

````
1 file reformatted, 39 files left unchanged
All checks passed!
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 57%]
......................................................                   [100%]
126 passed in 29.98s
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 8a3dcfe021fd -> c7da77eb8a43, Add itemevent table
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 8a3dcfe021fd, Add itemevent table
No new upgrade operations detected.
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/login.py
 M app/api/routes/private.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
 M tests/utils/item.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/MAIL-0
... [944 more characters]
````
</details>

Everything is green. Next I'll break each stated property on purpose to check that a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess, os
M = [
 ("app/crud.py", "        session=session, item_id=db_item.id, actor=actor, action=ItemAction.created", "        session=session, item_id=db_item.id, actor=actor, action=ItemAction.changed"),
 ("app/crud.py", "    if is_changed:", "    if True:"),
 ("app/crud.py", ", col(ItemShare.permission) != permission)", ")"),
 ("app/crud.py", "            action = ItemAction.permission_changed\n", "            pass\n"),
 ("app/crud.py", '''    if session.exec(statement).first() is None:
        return False''', "    session.exec(statement)"),
 ("app/crud.py", '''        record_item_event(
            session=session, item_id=item_id, actor=actor, action=ItemAction.unshared
        )
    # The''', '''        pass
    # The'''),
 ("app/api/routes/items.py", 'session.get(Item, id, with_for_update={"key_share": True})', "session.get(Item, id)"),
 ("app/api/routes/item_shares.py", "Query(ge=0, le=100)] = 100", "Query(ge=0)] = 100"),
 ("app/api/routes/item_shares.py", "Query(ge=0)] = 0", "Query()] = 0"),
 ("app/api/routes/item_shares.py", "    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    count_statement", "    count_statement"),
 ("app/api/routes/item_shares.py", "select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", "select(func.count()).select_from(ItemEvent)"),
 ("app/api/routes/item_shares.py", "        .where(ItemEvent.item_id == id)\n", ""),
 ("app/api/routes/item_shares.py", "col(ItemEvent.created_at).desc()", "col(ItemEvent.created_at)"),
 ("app/api/routes/item_shares.py", "isouter=True", "isouter=False"),
 ("app/crud.py", "user is None or not user.is_active", "user is None"),
 ("app/crud.py", '(user.full_name or "").strip()', '(user.full_name or "")'),
 ("app/crud.py", "user.email if is_own else None", "user.email"),
 ("app/api/routes/login.py", "email=crud.display_name(user),", "email=email,"),
 ("app/utils.py", '"username": html.escape(email),', '"username": email,'),
 ("app/api/routes/item_shares.py", "shared_by = crud.display_name(current_user)", "shared_by = current_user.email"),
]
for f, a, b in M:
    p = pathlib.Path(f); s = p.read_text(); assert a in s, (f, a)
    p.write_text(s.replace(a, b, 1))
    try:
        r = subprocess.run("pytest -q -x -p no:warnings tests/api/routes/test_item_history.py tests/api/routes/test_names.py tests/api/routes/test_item_shares.py tests/api/test_new_api_rules.py", shell=True, capture_output=True, text=True, env={**os.environ, "FASTAPI_ENV": "development"}, timeout=120)
        print("CAUGHT" if r.returncode else "MISSED", "|", f, "|", a.strip()[:70])
    finally:
        p.write_text(s)
EOF
python /tmp/mut.py; git diff --stat
````
<details><summary>result, 2505 chars</summary>

````
CAUGHT | app/crud.py | session=session, item_id=db_item.id, actor=actor, action=ItemAction.cr
CAUGHT | app/crud.py | if is_changed:
CAUGHT | app/crud.py | , col(ItemShare.permission) != permission)
CAUGHT | app/crud.py | action = ItemAction.permission_changed
CAUGHT | app/crud.py | if session.exec(statement).first() is None:
        return False
CAUGHT | app/crud.py | record_item_event(
            session=session, item_id=item_id, actor
CAUGHT | app/api/routes/items.py | session.get(Item, id, with_for_update={"key_share": True})
CAUGHT | app/api/routes/item_shares.py | Query(ge=0, le=100)] = 100
CAUGHT | app/api/routes/item_shares.py | Query(ge=0)] = 0
CAUGHT | app/api/routes/item_shares.py | if not access:
        raise HTTPException(status_code=403, detail="No
CAUGHT | app/api/routes/item_shares.py | select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id ==
CAUGHT | app/api/routes/item_shares.py | .where(ItemEvent.item_id == id)
CAUGHT | app/api/routes/item_shares.py | col(ItemEvent.created_at).desc()
CAUGHT | app/api/routes/item_shares.py | isouter=True
CAUGHT | app/crud.py | user is None or not user.is_active
CAUGHT | app/crud.py | (user.full_name or "").strip()
CAUGHT | app/crud.py | user.email if is_own else None
CAUGHT | app/api/routes/login.py | email=crud.display_name(user),
CAUGHT | app/utils.py | "username": html.escape(email),
CAUGHT | app/api/routes/item_shares.py | shared_by = crud.display_name(current_user)
 backend/app/api/routes/item_shares.py        |  54 ++++++++--
 backend/app/api/routes/items.py              |  16 ++-
 backend/app/api/routes/login.py              |  14 ++-
 backend/app/api/routes/private.py            |   4 +-
 backend/app/api/routes/users.py              |  36 +++----
 backend/app/crud.py                          | 143 +++++++++++++++++++++++++--
 backend/app/models.py                        |  39 +++++++-
 backend/app/utils.py                         |   3 +-
 backend/tests/api/routes/test_item_shares.py |  10 +-
 backend/tests/api/routes/test_users.py       |   6 +-
 backend/tests/utils/item.py                  |   4 +-
 specgraph/graph.json                         |  66 +++++++++++++
 specgraph/nodes/behaviors/MAIL-01.json       |   5 +-
 specgraph/nodes/data-models/DM-SHARE.json    |   2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json    |   5 +-
 specgraph/nodes/domain/DOM-ACCESS.json       |   3 +-
 specgraph/nodes/policies/POL-BACKEND.json    |   4 +-
 17 files changed, 344 insertions(+), 70 deletio
... [5 more characters]
````
</details>

**19. Bash** 
````
mkdir -p /work/full-stack-fastapi-template 2>/dev/null; cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. existing tests and POL-BACKEND** (major). "Never show anybody's address" contradicts two tests in `test_users.py` (a superuser sees another user's email) and the policy line "Existing tests keep passing unchanged". Followed the request, changed those assertions, added an exception clause to the policy.
- **Request vs. frontend** (major). The admin table and "Edit user" dialog read `UserPublic.email`, which is now null for other people. The task is backend only, so the frontend was not adapted.
- **`authentication_token_from_email` resets the password** (minor). Used it for the first superuser in a new test; every later superuser login in the run failed with `KeyError: 'access_token'`. Switched to the `superuser_token_headers` fixture.
- **POL-BACKEND was linked to the sharing feature only** (minor). New nodes outside SHARE were not bound by it. Moved the link to the new product root.
- **`set_item_share` is called directly by an existing test** (minor). Making the actor required (so no write can skip the history) meant editing that test.
EOF
ursus affected --since HEAD | head -40; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus context --since HEAD --checks; ls .git/hooks | grep -v sample
````
<details><summary>result, 5459 chars</summary>

````
Changed: POL-BACKEND, DEC-ACCESS, DM-SHARE, MAIL-01, APP, HIST, NAMES, POL-HISTORY, POL-API, POL-NAMES, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01, NAME-02
Changed, but not in what they say: DOM-ACCESS

Not edited, but built on a change. Read each one:
DATA-01	Migration adds the share table and is reversible	via DM-SHARE
DATA-02	Shares disappear with the item or either account	via DM-SHARE
ITEM-01	Shared users can read the item	via DM-SHARE
ITEM-02	Edit permission allows changing the item	via DM-SHARE
ITEM-03	Shared users cannot delete the item	via DM-SHARE
ITEM-04	Every returned item says what the caller may do	via DM-SHARE
ITEM-05	Listing without scope is unchanged	via DM-SHARE
ITEM-06	scope=shared lists items others shared with me	via DM-SHARE
ITEM-07	scope=all lists own and shared items together	via DM-SHARE
MANAGE-01	Owner shares an item by email	via DM-SHARE
MAIL-02	A mail problem never fails sharing	via DM-SHARE
MANAGE-02	Sharing again changes the permission	via DM-SHARE
MANAGE-03	Sharing with the owner or an unknown person is refused	via DM-SHARE
MANAGE-04	List an item's shares	via DM-SHARE
MANAGE-05	Owner ends a share	via DM-SHARE
MANAGE-06	Recipients can remove themselves	via DM-SHARE
MANAGE-07	Others cannot manage shares	via DM-SHARE

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 22 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
POL-HISTORY	Everything done to an item is in its history	binds 22 nodes
POL-API	Rules for new parts of the API	binds 22 nodes
POL-NAMES	Nobody sees another person's email address	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
ok: 0 error(s), 0 warning(s)
fmt=0
# Checks of the nodes

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
(cd backend && alembic upgrade head && alembic check && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_i
... [2959 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; export FASTAPI_ENV=development PYTHONWARNINGS=ignore
pytest -q -p no:warnings 2>&1 | tail -2; mypy app && ty check app && ruff check app && ruff format app --check
alembic upgrade head >/dev/null 2>&1; alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
for k in read_history record account removed_with_item; do echo $k; pytest -q -p no:warnings tests/api/routes/test_item_history.py -k $k | tail -1; done
for k in user_record recovery; do echo $k; pytest -q -p no:warnings tests/api/routes/test_names.py -k $k | tail -1; done
python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2" && echo dm-ok
cd ..; which typos; git add -A; git status --short | grep -v '^[AM] ' ; git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

- GET /items/{id}/history lists created, changed, shared,
  permission_changed and unshared entries, newest first. Every write to
  an item or its shares records its entry in the same transaction,
  including shares ended by deleting an account.
- UserPublic carries `name`; `email` is null unless it is the caller's
  own account. The share mail and the password mail preview name people
  without their address.
- Migration adds the itemevent table.
- Spec: new product root with rules for the history, names and new API.

The frontend's admin user table and "Edit user" dialog read the email of
other users and now get null.

Open decisions:
- Superusers no longer get others' email from /users endpoints, although the admin frontend reads it; alternative: exempt user administration (POL-NAMES, NAME-01).
- POST /items/{id}/shares still returns the address just typed, as the entry of the share list; alternative: null there (POL-NAMES).
- UserPublic gets a new `name`; `full_name` stays the stored value, also for deactivated accounts; alternative: overwrite full_name, which the edit dialog would save back (NAME-01).
- A blank full name counts as none (POL-NAMES).
- Password mail preview shows the name, its reset link still encodes the address; non-ASCII characters become ? in its subject header (NAME-02).
- Deleting an account records `unshared` naming the deleter, `Former member` for self-deletion (HIST-03).
- Deactivating an account or making it a superuser is not recorded (POL-HISTORY).
- History entries do not say whom a share was for; only action, by, at as requested (HIST-01).
- History skip/limit refuse negative values with 422 (HIST-01).
- POL-BACKEND: "Existing tests keep passing unchanged." became "Existing tests keep passing unchanged, except where a later request changes the behaviour they assert."; two tests in test_users.py and the share mail tests asserted addresses.
EO
... [102 more characters]
````
<details><summary>result, 684 chars</summary>

````
......................................................                   [100%]
126 passed in 34.22s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
No new upgrade operations detected.
read_history
3 passed, 11 deselected in 1.51s
record
8 passed, 6 deselected in 3.94s
account
4 passed, 10 deselected in 2.05s
removed_with_item
3 passed, 11 deselected in 0.66s
user_record
3 passed, 4 deselected in 0.80s
recovery
2 passed, 5 deselected in 0.39s
dm-ok
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
d033e61 Add item history and stop showing other people's email addresses
877fd00 Initial commit
````
</details>

The item history and the new naming rules are built and committed as one commit (`d033e61`), with the spec graph updated to match.

**Check this before deploying:** the frontend's admin pages will be affected. You asked that nobody ever see another person's address except in the share list, so superusers no longer get it from the `/users` endpoints either. The admin table's email column will be empty, and "Edit user" will demand an address before it saves. I didn't touch the frontend. If superusers should keep seeing addresses, that is a small change.

**What you get**
- **History:** `GET /items/{id}/history` records every change to an item or its shares, including shares that end because someone's account is deleted. It has a new database table and migration.
- **Names:** user records now have a `name` field, and `email` is filled only on your own account. The share mail and the password-mail preview no longer show another person's address.
- **Your two API rules:** they are written into the spec, and a test checks future endpoints for the 100 limit and the 201 answer. Existing addresses behave as before apart from the email change.

**Decisions I made for you**
- **Share response:** adding a share still returns the address the owner just typed, as part of the share list.
- **Full name:** user records keep the stored `full_name`, even for deactivated accounts. Overwriting it with "Former member" could get saved back over the real name.
- **Account deletion:** it records `unshared` under whoever deleted the account, shown as "Former member" if people deleted their own.
- **Not recorded:** deactivating an account or making someone a superuser leaves no history entry.
- **History entries:** they don't say whom a share was for, since you asked only for `action`, `by` and `at`. For settling arguments you may want that added; it isn't being stored, so earlier entries couldn't be filled in later.
- **Password-mail preview:** the reset link in it still encodes the address the superuser typed, and non-English characters show as `?` in its subject header.
- **Existing tests:** I changed assertions in `test_users.py` and the share-mail tests that expected addresses, and updated one test and a test helper for new function signatures. The project rule that existing tests stay unchanged now makes an exception for requested behaviour changes.

**Checks**
- `pytest`: 126 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- Migration: downgrade and upgrade both work, and `alembic check` finds no differences.
- `ursus check --strict` and `ursus sync`: ok.
- I broke 20 behaviours on purpose, one at a time, and the tests caught each one.
- I didn't run the pre-commit hooks, including the spelling check.

The work log is in `/work/handoff/worklog.md`.
