# 1 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls -a . backend specgraph .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 735 chars</summary>

````
Exit code 1
c69c0ec Initial commit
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ursus --help
````
<details><summary>result, 14073 chars</summary>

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
... [11573 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in nodes/*; do echo "== $f"; python -c "
import json,sys;d=json.load(open(sys.argv[1]));d.pop('\$schema',None);print(json.dumps(d,separators=(',',':')))" $f; done
````
<details><summary>result (error), 5272 chars</summary>

````
Exit code 1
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
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-07",
      "path": "nodes/behaviors/ITEM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-01",
      "path": "nodes/behaviors/MANAGE-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-02",
      "path": "nodes/behaviors/MANAGE-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-03",
      "path": "nodes/behaviors/MANAGE-03.json",
      "expectedType":
... [2772 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files app tests scripts; cat pyproject.toml; cat ../.pre-commit-config.yaml; cat app/models.py app/crud.py app/api/routes/items.py app/api/deps.py app/api/main.py
````
<details><summary>result, 22231 chars</summary>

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
... [19731 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in */*.json; do echo "== $f"; python -c "
import json,sys;d=json.load(open(sys.argv[1]));d.pop('\$schema',None);print(json.dumps(d,separators=(',',':')))" $f; done
````
<details><summary>result, 23818 chars</summary>

````
== behaviors/DATA-01.json
{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","The migration only creates and drops itemshare; existing tables and rows are not altered."],"verification":[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}],"links":{"depends_on":["DM-SHARE"]}}
== behaviors/DATA-02.json
{"id":"DATA-02","type":"behavior","title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}],"links":{"depends_on":["DM-SHARE"]}}
== behaviors/ITEM-01.json
{"id":"ITEM-01","type":"behavior","title":"Shared users can read the item","expectation":"When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.","verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit","asserts":["shares inserted directly as ItemShare rows","asserts 200, access view/edit","the existing test_read_it
... [21318 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/routes/private.py app/api/routes/login.py app/utils.py app/email-templates/item_shared.html; cat app/core/db.py app/initial_data.py
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/d7fbe106-725c-4b1a-9af2-7539123ee814/tool-results/baglh73f9.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_item_shares.py; head -80 tests/api/routes/test_items_sharing.py; cat app/alembic/versions/c7da*.py scripts/lint.sh scripts/test.sh; grep -rn "down_revision: \|^down_revision" app/alembic/versions
````
<details><summary>result, 25226 chars</summary>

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
... [22726 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/backend/app/api/routes/item_shares.py",
 "offset": 80
}
````
<details><summary>result, 2968 chars</summary>

````
80	        item_id=item.id,
81	        user_id=recipient.id,
82	        email=recipient.email,
83	        permission=share_in.permission,
84	    )
85	    item_title = item.title
86	    shared_by = current_user.email
87	    if current_user.full_name:
88	        shared_by = f"{current_user.full_name} ({current_user.email})"
89	
90	    is_new = crud.set_item_share(
91	        session=session,
92	        item_id=share_public.item_id,
93	        user_id=share_public.user_id,
94	        permission=share_public.permission,
95	    )
96	    if is_new and settings.emails_enabled:
97	        background_tasks.add_task(
98	            send_item_shared_email,
99	            email_to=share_public.email,
100	            item_title=item_title,
101	            shared_by=shared_by,
102	        )
103	    return share_public
104	
105	
106	@router.get("/{id}/shares", response_model=ItemSharesPublic)
107	def read_item_shares(
108	    session: SessionDep,
109	    current_user: CurrentUser,
110	    id: uuid.UUID,
111	    skip: int = 0,
112	    limit: int = 100,
113	) -> Any:
114	    """
115	    Retrieve the shares of an item.
116	    """
117	    _, access = get_item_and_access(session, current_user, id)
118	    if access != ItemAccess.owner:
119	        raise HTTPException(status_code=403, detail="Not enough permissions")
120	    count_statement = (
121	        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == id)
122	    )
123	    count = session.exec(count_statement).one()
124	    statement = (
125	        select(ItemShare, col(User.email))
126	        .join(User, col(User.id) == col(ItemShare.user_id))
127	        .where(ItemShare.item_id == id)
128	        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.user_id))
129	        .offset(skip)
130	        .limit(limit)
131	    )
132	    shares = [
133	        ItemSharePublic.model_validate(share, update={"email": email})
134	        for share, email in session.exec(statement).all()
135	    ]
136	    return ItemSharesPublic(data=shares, count=count)
137	
138	
139	@router.delete("/{id}/shares/{user_id}")
140	def delete_item_share(
141	    session: SessionDep,
142	    current_user: CurrentUser,
143	    id: uuid.UUID,
144	    user_id: uuid.UUID,
145	) -> Message:
146	    """
147	    Remove a share. Recipients may remove their own.
148	    """
149	    _, access = get_item_and_access(session, current_user, id)
150	    # Without ownership, only one's own existing share (some access) may go
151	    is_own_sha
... [468 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/private.py
````
<details><summary>result, 7694 chars</summary>

````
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
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != cu
... [5194 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/login.py app/utils.py app/email-templates/item_shared.html app/core/db.py app/api/routes/utils.py; cat ../packages/react-email/emails/item_shared.tsx; ls ../packages/react-email ../packages/react-email/emails; grep -rn "email\b\|full_name" app/email-templates/new_account.html | head
````
<details><summary>result, 25143 chars</summary>

````
from datetime import timedelta
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.security import OAuth2PasswordRequestForm

from app import crud
from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.core import security
from app.core.config import settings
from app.models import Message, NewPassword, Token, UserPublic, UserUpdate
from app.utils import (
    generate_password_reset_token,
    generate_reset_password_email,
    send_email,
    verify_password_reset_token,
)

router = APIRouter(tags=["login"])


@router.post("/login/access-token")
def login_access_token(
    session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = crud.authenticate(
        session=session, email=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return Token(
        access_token=security.create_access_token(
            user.id, expires_delta=access_token_expires
        )
    )


@router.post("/login/test-token", response_model=UserPublic)
def test_token(current_user: CurrentUser) -> Any:
    """
    Test access token
    """
    return current_user


@router.post("/password-recovery/{email}")
def recover_password(email: str, session: SessionDep) -> Message:
    """
    Password Recovery
    """
    user = crud.get_user_by_email(session=session, email=email)

    # Always return the same response to prevent email enumeration attacks
    # Only send email if user actually exists
    if user:
        password_reset_token = generate_password_reset_token(email=email)
        email_data = generate_reset_password_email(
            email_to=user.email, email=email, token=password_reset_token
        )
        send_email(
            email_to=user.email,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    return Message(
        message="If that email is registered, we sent a password recovery link"
    )


@router.post("/reset-password/")
def reset_password(session: SessionDep, body: 
... [22643 more characters]
````
</details>

**11. Bash** 
````
cd /opt/ursus/docs; cat workflow.md node-types.md constraints.md
````
<details><summary>result, 22834 chars</summary>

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
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## 
... [20334 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; ls components/Admin components/Items routes/_layout; cat components/Admin/EditUser.tsx | sed -n 30,140p; cat components/Admin/columns.tsx; grep -rn "\.email\b" --include=*.tsx . | grep -v client
````
<details><summary>result, 7094 chars</summary>

````
components/Admin:
AddUser.tsx
DeleteUser.tsx
EditUser.tsx
UserActionsMenu.tsx
columns.tsx

components/Items:
AddItem.tsx
DeleteItem.tsx
EditItem.tsx
ItemActionsMenu.tsx
columns.tsx

routes/_layout:
admin.tsx
index.tsx
items.tsx
settings.tsx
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
   
... [4594 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, """class UserPublic(UserBase):
    id: uuid.UUID
""", """class UserPublic(UserBase):
    # Null for everyone but the account itself
    email: EmailStr | None  # type: ignore[assignment]
    id: uuid.UUID
""")
sub(m, """# Properties to return via API, id is always required
class ItemPublic(ItemBase):""", """class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# One entry of an item's history, removed with the item by the database
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Null once the account of the person who did it is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(20))
    at: datetime = Field(default_factory=get_datetime_utc, sa_type=DateTime(timezone=True))  # type: ignore


class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemEventsPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic(ItemBase):""")
sub(m, "from sqlmodel import Field, Relationship, SQLModel, String", "from sqlmodel import DateTime, Field, Relationship, SQLModel, String")

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(c, """    Item,
    ItemAccess,
    ItemCreate,
""", """    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
""")
sub(c, '''def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()''', '''def display_name(user: User | None) -> str:
    """
    What other people see of a user. Never the full email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def record_item_event(
    *, session: Session, item_id: uuid.UUID, actor_id: uuid.UUID, action: ItemAction
) -> None:
    """
    Add to the item's history. The caller commits it together with the change.
    """
    session.add(ItemEvent(item_id=item_id, actor_id=actor_id, action=action))


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, up
... [10941 more characters]
````
<details><summary>result (error), 5919 chars</summary>

````
Exit code 1
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/737872b7e537_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: 737872b7e537
Revises: c7da77eb8a43
Create Date: 2026-12-23 14:30:41.152846

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '737872b7e537'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=20), nullable=False),
    sa.Column('at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemevent_actor_id'), 'itemevent', ['actor_id'], unique=False)
    op.create_index(op.f('ix_itemevent_item_id'), 'itemevent', ['item_id'], unique=False)
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_itemevent_item_id'), table_name='itemevent')
    op.drop_index(op.f('ix_itemevent_actor_id'), table_name='itemevent')
    op.drop_table('itemevent')
    # ### end Alembic commands ###
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST
... [3419 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib,re
p=pathlib.Path("app/models.py"); s=p.read_text()
i=s.index("class UserPublic(UserBase):"); j=s.index("class UsersPublic(SQLModel):")
s=s[:i]+'''class UserPublic(SQLModel):
    # Null for everyone but the account itself
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    id: uuid.UUID
    created_at: datetime | None = None


'''+s[j:]
a=s.index("    at: datetime = Field("); b=s.index("class ItemEventPublic")
s=s[:a]+"    at: datetime = Field(default_factory=get_datetime_utc)\n\n\n"+s[b:]
s=s.replace("import DateTime, Field","import Field").replace("from sqlmodel import DateTime, ","from sqlmodel import ")
p.write_text(s)
EOF
ruff check app --fix; ruff format app tests; mypy app; ty check app; alembic check 2>&1 | tail -1; pytest -q 2>&1 | tail -30; git status --short
````
<details><summary>result, 2384 chars</summary>

````
All checks passed!
38 files left unchanged
Success: no issues found in 21 source files
All checks passed!
No new upgrade operations detected.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_shares.py: 26 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
FAILED tests/api/routes/test_users.py::test_create_user_new_email - Assertion...
FAILED tests/api/routes/test_users.py::test_get_existing_user_as_superuser - ...
5 failed, 98 passed, 140 warnings in 30.03s
 M app/api/deps.py
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
?? app/alembic/versions/737872b7e537_add_itemevent_table.py
?? app/api/routes/item_history.py
````
</details>

The five failures are the ones I expected: they assert the old behaviour, where names include email addresses. I'll update those and write the new tests.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "email\|^def test" tests/api/routes/test_users.py | sed -n 1,120p
````
<details><summary>result, 4522 chars</summary>

````
12:from tests.utils.utils import random_email, random_lower_string
15:def test_get_users_superuser_me(
23:    assert current_user["email"] == settings.FIRST_SUPERUSER
26:def test_get_users_normal_user_me(
34:    assert current_user["email"] == settings.EMAIL_TEST_USER
37:def test_create_user_new_email(
41:        patch("app.utils.send_email", return_value=None),
45:        username = random_email()
47:        data = {"email": username, "password": password}
55:        user = crud.get_user_by_email(session=db, email=username)
57:        assert user.email == created_user["email"]
60:def test_get_existing_user_as_superuser(
63:    username = random_email()
65:    user_in = UserCreate(email=username, password=password)
74:    existing_user = crud.get_user_by_email(session=db, email=username)
76:    assert existing_user.email == api_user["email"]
79:def test_get_non_existing_user_as_superuser(
90:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
91:    username = random_email()
93:    user_in = UserCreate(email=username, password=password)
112:    existing_user = crud.get_user_by_email(session=db, email=username)
114:    assert existing_user.email == api_user["email"]
117:def test_get_existing_user_permissions_error(
132:def test_get_non_existing_user_permissions_error(
146:def test_create_user_existing_username(
149:    username = random_email()
150:    # username = email
152:    user_in = UserCreate(email=username, password=password)
154:    data = {"email": username, "password": password}
165:def test_create_user_by_normal_user(
168:    username = random_email()
170:    data = {"email": username, "password": password}
179:def test_retrieve_users(
182:    username = random_email()
184:    user_in = UserCreate(email=username, password=password)
187:    username2 = random_email()
189:    user_in2 = UserCreate(email=username2, password=password2)
198:        assert "email" in item
201:def test_update_user_me(
205:    email = random_email()
206:    data = {"full_name": full_name, "email": email}
214:    assert updated_user["email"] == email
217:    user_query = select(User).where(User.email == email)
220:    assert user_db.email == email
224:def test_update_password_me(
241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
244:    assert user_db.email == settings.FIRST_SUPERUSER
267:def test_update_password_me_incorrect_password(
282:def test_update_user_me_email_exists(
285:    username = random_email()
2
... [2022 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p=pathlib.Path(path); s=p.read_text()
    assert s.count(old)==count,(old,s.count(old)); p.write_text(s.replace(old,new))
t="tests/api/routes/test_users.py"
sub(t,'        assert user.email == created_user["email"]\n','        assert created_user["email"] is None\n        assert created_user["full_name"] == username.split("@")[0]\n')
sub(t,'    assert existing_user.email == api_user["email"]\n\n\ndef test_get_non_existing_user_as_superuser','    assert api_user["email"] is None\n    assert api_user["full_name"] == username.split("@")[0]\n\n\ndef test_get_non_existing_user_as_superuser')
t="tests/api/routes/test_item_shares.py"
sub(t,'    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email\n','    shared_by = full_name or caller.email.split("@")[0]\n')
sub(t,'    assert "{{" not in kwargs["html_content"]\n','    assert "{{" not in kwargs["html_content"]\n    assert caller.email not in kwargs["subject"] + kwargs["html_content"]\n')
sub(t,'''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
        'shared''','''        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "
        'shared''')
EOF
cat > tests/api/routes/test_names.py <<'EOF'
"""Nobody is shown somebody else's email address."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

USERS = f"{settings.API_V1_STR}/users"


def make_user(
    db: Session, *, full_name: str | None = None, is_active: bool = True
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
    )
    return crud.create_user(session=db, user_create=user_in)


@pytest.mark.parametrize(
    ("full_name", "is_active", "expected"),
    [
        ("Ada Lovelace", True, "Ada Lovelace"),
        (None, True, "ada.private"),
        ("", True, "ada.private"),
        ("  ", True, "ada.private"),
        ("Ada Lovelace", False, "Former member"),
        (None, False, "Former member"),
    ],
)
def test_display_name(full_name: str | None, is_active: bool, expected: str) -> None:
    user = User(
        email="ada.private@example.com",
        full_name=full_name,
        is_active=is_active,
        hashed_password="x",
    )
    assert crud.display_name(user) == expected


def test_display_name_of_deleted_account() -> None:
    assert crud.display_name(None) == "Former member"


@pytest.mark.parametrize(
    ("full_name", "is_active"),
    [("Ada Lovelace", True), (None, True), ("Ada Lovelace", False)],
)
def test_user_endpoints_hide_other_emails(
    client: TestClient,
    db: Session,
    superuser_token_headers: 
... [16036 more characters]
````
<details><summary>result, 223 chars</summary>

````
All checks passed!
40 files left unchanged
........................................................................ [ 54%]
...........................................................              [100%]
131 passed in 48.60s
````
</details>

All 131 tests pass. Now the spec graph. It has no product root yet, so the new product-wide rules need one.


**17. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; grep -n -A8 '"root"\|## init\|### `init`' /opt/ursus/docs/cli.md | head -50
````
<details><summary>result, 2203 chars</summary>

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
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
34:### `init`
35-
36-```text
37-ursus init ID --title T --description D [-g DIR]
38-```
39-
40-Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. The feature becomes the graph's `root`: the product itself, which [rules for the whole product](constraints.md#rules-for-the-whole-product) constrain. Refuses when there is a graph already.
41-
42-### `check`
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
H=tests/api/routes/test_item_history.py; N=tests/api/routes/test_names.py
T() { local f=$1; shift; local s="cd backend && pytest"; for t in "$@"; do s="$s $f::$t"; done; echo "$s"; }

ursus new feature APP --title "Items application" --description "The product: people keep items and share them with each other. The HTTP API is in backend/."
python - <<'EOF'
import json,pathlib
p=pathlib.Path("specgraph/graph.json"); g=json.loads(p.read_text()); g["root"]="APP"; p.write_text(json.dumps(g,indent=2)+"\n")
EOF
ursus link APP contains SHARE
ursus new feature HISTORY --parent APP --title "Item history" --description "What happened to an item: who did what to it, or to who can reach it, and when. GET /api/v1/items/{id}/history."
ursus new feature NAMES --parent APP --title "Names instead of addresses" --description "What people see of each other."

ursus new policy POL-NAMES --severity hard --title "Nobody is shown somebody else's email address" \
 --statement "We never show anybody's email address to somebody else, in the API, in mails or anywhere else, superusers included. The one exception is an item's shares (ItemSharePublic, as listed by GET /api/v1/items/{id}/shares and returned when one is added), because there the owner typed the address in. Everywhere else people see the name that crud.display_name gives: the full name; if there is none (missing or blank), the part of the address before the @; and \`Former member\` for someone whose account is deactivated or deleted. What people see of their own account keeps their address." \
 --verification "$(T $N test_display_name test_display_name_of_deleted_account test_user_endpoints_hide_other_emails)" \
 --assert "full name, else (missing or blank) the part before the @, else for deactivated or deleted accounts Former member" \
 --assert "a superuser gets no other user's address from the user endpoints" --link constrains:APP

ursus new policy POL-NEW-API --severity hard --title "Rules for new parts of the API" \
 --statement "Everything added to the API follows two rules. A list gives at most 100 entries at a time: a \`limit\` above 100 is refused with 422 (use SkipQuery and LimitQuery from app/api/deps.py, which also refuse negative values). Where something new is created, the answer is 201. The exceptions are these addresses, which the frontend depends on and which keep their limits and status codes: GET /items/, GET /users/, GET /items/{id}/shares, POST /items/, POST /items/{id}/shares, POST /users/, POST /users/signup and POST /private/users/, all below /api/v1." \
 --verification "$(T $H test_history_paging)" --assert "limit 100 is served, 101 is refused with 422" --link constrains:APP

ursus new policy POL-HISTORY --severity hard --title "Whatever is done to an item is in its history" \
 --statement "Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and also when it ha
... [8134 more characters]
````
<details><summary>result, 2435 chars</summary>

````
created nodes/features/APP.json
linked
created nodes/features/HISTORY.json
created nodes/features/NAMES.json
created nodes/policies/POL-NAMES.json
created nodes/policies/POL-NEW-API.json
created nodes/policies/POL-HISTORY.json
created nodes/data-models/DM-HISTORY.json
created nodes/behaviors/HIST-05.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/HIST-06.json
created nodes/behaviors/NAME-01.json
linked
linked
unlinked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 42 node(s))
Changed: POL-BACKEND, DM-SHARE, MAIL-01, APP, HISTORY, NAMES, POL-NAMES, POL-NEW-API, POL-HISTORY, DM-HISTORY, HIST-05, HIST-01, HIST-02, HIST-03, HIST-04, HIST-06, NAME-01
Changed, but not in what they say: DOM-ACCESS, DEC-ACCESS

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
POL-BACKEND	Backend conventions	binds 22 nodes
POL-NAMES	Nobody is shown somebody else's email address	binds 22 nodes
POL-NEW-API	Rules for new parts of the API	binds 22 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

The graph checks clean. Next, the verification step: I'll break each stated property in the source and confirm that a test fails for it.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
H="app/api/routes/item_history.py"; C="app/crud.py"; I="app/api/routes/items.py"; U="app/api/routes/users.py"; D="app/api/deps.py"; S="app/api/routes/item_shares.py"
M=[
("limit 101", D, "le=100)]", "le=101)]"),
("skip neg", D, "Query(ge=0)]", "Query()]"),
("default limit", H, "limit: LimitQuery = 100", "limit: LimitQuery = 50"),
("order", H, "col(ItemEvent.at).desc()", "col(ItemEvent.at).asc()"),
("skip", H, ".offset(skip)", ".offset(0)"),
("count filter", H, "select_from(ItemEvent).where(ItemEvent.item_id == id)", "select_from(ItemEvent)"),
("data filter", H, "        .where(ItemEvent.item_id == id)\n        .order_by", "        .order_by"),
("access", H, "if not crud.get_item_access(session=session, user=current_user, item=item):", "if not item:"),
("owner only", H, "if not crud.get_item_access(session=session, user=current_user, item=item):", "if crud.get_item_access(session=session, user=current_user, item=item) != 'owner':"),
("inactive", C, "if user is None or not user.is_active:", "if user is None:"),
("blank name", C, '(user.full_name or "").strip()', '(user.full_name or "")'),
("local part", C, 'user.email.rpartition("@")[0]', "user.email"),
("created", C, "        action=ItemAction.created,\n    )", "        action=ItemAction.changed,\n    )"),
("unchanged save", I, "if any(getattr(item, key) != value for key, value in update_dict.items()):", "if True:"),
("item lock", I, "session.get(Item, id, with_for_update=True)\n    if not item:\n        raise HTTPException(status_code=404, detail=\"Item not found\")\n    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in", "session.get(Item, id)\n    if not item:\n        raise HTTPException(status_code=404, detail=\"Item not found\")\n    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in"),
("share lock", C, "select(ItemShare.permission).where(*is_this_share).with_for_update()", "select(ItemShare.permission).where(*is_this_share)"),
("same perm", C, "if current != permission:", "if True:"),
("unshare twice", C, "    if session.exec(statement).first() is None:\n        return False", "    session.exec(statement)"),
("acct filter", C, "        .where(col(ItemShare.user_id) == user.id)\n", "        .where(col(ItemShare.user_id) != None)\n"),
("self delete", U, "    crud.remove_shares_of_user(\n        session=session, user=current_user, actor_id=current_user.id\n    )\n", ""),
("admin delete", U, "    crud.remove_shares_of_user(session=session, user=user, actor_id=current_user.id)\n", ""),
("list users", U, "[to_public(user, current_user) for user in users]", "[UserPublic.model_validate(user) for user in users]"),
("get user", U, "    return to_public(user, current_user)\n\n\n@router.patch(", "    return user\n\n\n@router.patch("),
("patch user", U, "return to_public(db_user, current_user)", "return db_use
... [946 more characters]
````
<details><summary>result, 1513 chars</summary>

````
limit 101 caught 1 failed, 12 passed in 14.08s
skip neg caught 1 failed, 12 passed in 9.09s
default limit caught 1 failed, 12 passed in 10.59s
order caught 1 failed, 1 passed in 1.20s
skip caught 1 failed, 12 passed in 9.71s
count filter caught 1 failed, 1 passed in 1.15s
data filter caught 1 failed, 1 passed in 1.09s
access caught 1 failed, 4 passed in 3.74s
owner only caught 1 failed, 4 passed in 3.93s
inactive caught 1 failed, 5 passed in 4.99s
blank name caught 1 failed, 19 passed in 10.07s
local part caught 1 failed, 5 passed in 4.21s
created caught 1 failed in 0.46s
unchanged save caught 1 failed, 1 passed in 0.92s
item lock SURVIVED 54 passed in 21.58s
share lock caught 1 failed, 14 passed in 8.01s
same perm caught 1 failed, 2 passed in 1.17s
unshare twice caught 1 failed, 2 passed in 1.30s
acct filter caught 1 failed, 6 passed in 2.93s
self delete caught 1 failed, 6 passed in 2.73s
admin delete caught 1 failed, 7 passed in 3.39s
list users caught 1 failed, 23 passed in 9.30s
Traceback (most recent call last):
  File "/tmp/mut.py", line 33, in <module>
    p=pathlib.Path(f); orig=p.read_text(); assert orig.count(a)==1,(name,orig.count(a))
                                                  ^^^^^^^^^^^^^^^^
AssertionError: ('get user', 2)
 M app/api/deps.py
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
?? app/alembic/versions/737872b7e537_add_itemevent_table.py
?? app/api/routes/item_history.py
````
</details>

The item lock survived mutation: the concurrent test didn't reliably overlap. I'll replace it with a deterministic test for saves, then finish the remaining mutations.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat >> tests/api/routes/test_item_history.py <<'EOF'


def test_save_waiting_for_an_identical_save_records_nothing(
    client: TestClient, db: Session
) -> None:
    owner = make_user(db)
    headers = headers_for(client, db, owner)
    item_id = make_item(client, headers)
    with ThreadPoolExecutor(max_workers=1) as pool, Session(engine) as other:
        # Another save of the same title, not yet committed
        item = other.get_one(Item, uuid.UUID(item_id), with_for_update=True)
        item.title = "Coffee"
        other.add(item)
        other.flush()
        request = pool.submit(
            client.put,
            f"{ITEMS}/{item_id}",
            headers=headers,
            json={"title": "Coffee"},
        )
        with pytest.raises(TimeoutError):
            request.result(timeout=1)
        other.commit()
        assert request.result(timeout=10).status_code == 200
    assert count_events(db, item_id) == 1
EOF
python - <<'EOF'
import re,pathlib
p=pathlib.Path("specgraph") if False else pathlib.Path("../specgraph/nodes/behaviors/HIST-02.json")
s=p.read_text(); s=s.replace("test_concurrent_identical_requests_record_once","test_concurrent_identical_requests_record_once tests/api/routes/test_item_history.py::test_save_waiting_for_an_identical_save_records_nothing"); p.write_text(s)
m=pathlib.Path("/tmp/mut.py"); s=m.read_text()
i=s.index('("limit 101"'); j=s.index('("item lock"')
s=s[:i]+s[j:s.index('("share lock"')]+s[s.index('("get user"'):]
s=s.replace('("get user", U, "    return to_public(user, current_user)\\n\\n\\n@router.patch(", "    return user\\n\\n\\n@router.patch("),','("get user", U, "detail=\\"User not found\\")\\n    return to_public(user, current_user)", "detail=\\"User not found\\")\\n    return user"),')
m.write_text(s)
EOF
ruff check tests; ruff format tests; (cd ..; ursus fmt); timeout 500 python /tmp/mut.py; git status --short app; pytest -q -p no:warnings tests 2>&1 | tail -3
````
<details><summary>result, 871 chars</summary>

````
All checks passed!
19 files left unchanged
0 file(s) changed
item lock caught 1 failed, 16 passed in 10.93s
get user caught 1 failed, 24 passed in 7.23s
patch user caught 1 failed, 24 passed in 6.46s
post user caught 1 failed, 27 passed in 9.79s
own caught 1 failed, 24 passed in 6.72s
mail caught 1 failed, 49 passed in 13.74s
 M app/api/deps.py
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
?? app/alembic/versions/737872b7e537_add_itemevent_table.py
?? app/api/routes/item_history.py
........................................................................ [ 54%]
............................................................             [100%]
132 passed in 29.19s
[This command modified 1 file you've previously read: app/api/routes/item_shares.py. Call Read before editing.]
````
</details>

Every mutation is now caught. Next I'll run the graph's own verification commands, the repo's lint and type checks, and a last read of the history context.


**21. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,glob,subprocess,re
seen=set()
for f in glob.glob("specgraph/nodes/*/*.json"):
    for v in json.load(open(f)).get("verification",[]):
        if isinstance(v,str) or v.get("kind","command")!="command": continue
        c=v["command"]; cwd=v.get("cwd",".")
        if (c,cwd) in seen: continue
        seen.add((c,cwd))
        r=subprocess.run(c,shell=True,cwd=cwd,capture_output=True,text=True)
        if r.returncode: print("FAIL",f,c,r.stdout[-500:],r.stderr[-500:])
print(len(seen),"commands run")
EOF
cd backend; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; ls .git/hooks | grep -v sample; which typos; ursus context HIST-01 HIST-04 | grep -E '^#' | head -30; git status --short
````
<details><summary>result, 2263 chars</summary>

````
32 commands run
Success: no issues found in 21 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
# HIST-01 [behavior]: Read an item's history
# HIST-04 [behavior]: Deleting an account records the shares it ends
# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)
## POL-BACKEND [policy]: Backend conventions
## DOM-ACCESS [domain]: Item access levels
## DEC-ACCESS [decision]: One function decides item access
## POL-NAMES [policy]: Nobody is shown somebody else's email address
## POL-NEW-API [policy]: Rules for new parts of the API
## POL-HISTORY [policy]: Whatever is done to an item is in its history
## DM-HISTORY [data_model]: ItemEvent table
# Groups these nodes are in
## HISTORY [feature]: Item history
## APP [feature]: Items application
 M backend/app/api/deps.py
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_item_shares.py
 M backend/tests/api/routes/test_users.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-SHARE.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/737872b7e537_add_itemevent_table.py
?? backend/app/api/routes/item_history.py
?? backend/tests/api/routes/test_item_history.py
?? backend/tests/api/routes/test_names.py
?? specgraph/nodes/behaviors/HIST-01.json
?? specgraph/nodes/behaviors/HIST-02.json
?? specgraph/nodes/behaviors/HIST-03.json
?? specgraph/nodes/behaviors/HIST-04.json
?? specgraph/nodes/behaviors/HIST-05.json
?? specgraph/nodes/behaviors/HIST-06.json
?? specgraph/nodes/behaviors/NAME-01.json
?? specgraph/nodes/data-models/DM-HISTORY.json
?? specgraph/nodes/features/APP.json
?? specgraph/nodes/features/HISTORY.json
?? specgraph/nodes/features/NAMES.json
?? specgraph/nodes/policies/POL-HISTORY.json
?? specgraph/nodes/policies/POL-NAMES.json
?? specgraph/nodes/policies/POL-NEW-API.json
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,pathlib
p=pathlib.Path("specgraph/nodes/policies/POL-NAMES.json"); d=json.loads(p.read_text())
d["constraints"]=["POST /password-recovery-html-content/{email} (a superuser's preview of the mail to that address) and the development-only POST /private/users/ repeat the address that the caller sent in that same request; they reveal no address the caller did not supply."]
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
ursus fmt; ursus check --strict; ursus fmt --check; ursus affected --since HEAD | head -3
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major** — Names rule vs. frontend. "Never show anybody's email, one exception" also covers the superuser user endpoints, but the admin UI shows and requires `email` there, and "existing addresses stay as they are, because the frontend depends on them" sits next to it. I wanted to know whether admin user management is meant to be covered. Followed the rule literally (email null, `full_name` = display name for others).
- **minor** — `POL-BACKEND` says "existing tests keep passing unchanged", but the request changes asserted behaviour (names instead of addresses) and `set_item_share` needed an actor. Reworded the rule and changed those tests.
- **minor** — The graph had no product root, so the product-wide rules of the request had nowhere to attach. Added feature `APP` as root.
- **minor** — The first concurrent-save test passed with the row lock removed (the requests did not overlap). Added a deterministic test that holds the lock.
EOF
git add -A backend specgraph
git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

GET /api/v1/items/{id}/history lists who created, changed, shared and
unshared an item. Deleting an account records the shares it ends.

Other people are named by full name, the part of the address before the
@, or "Former member", in the share mail, the history and the superuser
user endpoints.

Open decisions:
- Superuser user endpoints return email null and the display name as full_name for others; alternative: a second exception for user administration. The current admin UI needs changes. (NAME-01, POL-NAMES)
- The response to adding a share keeps the address, as it is the share entry the owner just typed; alternative: omit it. (POL-NAMES)
- The password-recovery preview and /private/users/ still repeat the address sent in the request; alternative: remove it. (POL-NAMES)
- Account deletion records unshared, "Former member" when self-deleted; alternative: no entry. (HIST-04)
- Deactivation and superuser changes are not history events; alternative: record them on each item. (POL-HISTORY)
- History entries do not name whom a share was for, as only action, by and at were asked; alternative: store and show it. (HIST-01)
- Negative skip or limit on new lists is refused with 422. (POL-NEW-API)
- POL-BACKEND: old "Existing tests keep passing unchanged."; new "Existi
... [351 more characters]
````
<details><summary>result, 420 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DM-SHARE, MAIL-01, APP, HISTORY, NAMES, POL-NAMES, POL-NEW-API, POL-HISTORY, DM-HISTORY, HIST-05, HIST-01, HIST-02, HIST-03, HIST-04, HIST-06, NAME-01
Changed, but not in what they say: DOM-ACCESS, DEC-ACCESS

ok: 0 of 1 change(s) break the spec/code rule
04347d2 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
````
</details>

I added `GET /api/v1/items/{id}/history` and made other people appear by name instead of email address. It's one commit with code, tests, a migration and the graph updates.

**Check the admin screen before shipping.** "Never show anybody's email, with one exception" also covers the superuser user endpoints, so I applied it there. For other people they now return `email: null`, and `full_name` holds the display name. The current frontend will suffer:
- The email column in the admin table will be empty.
- "Edit User" requires an email, so an admin can't save without typing one, which would overwrite the person's address.
- Saving that form would also store the displayed name, possibly "Former member", as the person's full name.

If you meant administrators to be a second exception, it's a small change in `users.py` and two graph nodes (`POL-NAMES`, `NAME-01`).

**What you get**
- **History:** creating, changing, sharing, permission changes and unsharing are recorded, including what superusers do. Saves that change nothing and refused requests are not.
- **Account deletion:** this silently removed the person's shares, so it now records `unshared` on each affected item.
- **Names:** the share mail, the history and the user endpoints use the full name, else the part before the `@`, else "Former member".
- **New API rules:** the history refuses a `limit` above 100 with 422. The 201 rule is written into the graph; nothing new creates anything yet.

**What I decided for you**
- Deactivating an account or changing superuser rights is not a history entry, since items and shares stay as they are.
- History entries don't say whom an item was shared with, because you asked only for `action`, `by` and `at`. That isn't stored either, so it can't be recovered for past entries. If owners will need it in arguments, add it soon.
- Adding a share still returns the address the owner just typed. The superuser's password-recovery preview and the development-only `/private/users/` also repeat the address sent to them.
- If people delete their own account, the resulting `unshared` entry reads "Former member".
- A negative `skip` or `limit` on the history is refused with 422.
- I reworded the backend policy "existing tests keep passing unchanged": tests that asserted email addresses, or called the changed share function, had to change.

**Checks**
- `pytest`: 132 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences; downgrade and re-upgrade work.
- The graph's 32 verification commands all passed, and `ursus check --strict` and `ursus sync` are ok.
- I deliberately broke the new behaviour in the source, property by property, and a test failed each time. One lock first went unnoticed, so I added a test for it.

The work log is in `/work/handoff/worklog.md`.
