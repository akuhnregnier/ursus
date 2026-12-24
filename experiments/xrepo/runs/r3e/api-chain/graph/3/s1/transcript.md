# 3 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls; cat CLAUDE.md AGENTS.md 2>/dev/null; git log --oneline | head -5; git status; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 6777 chars</summary>

````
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
b812a01 Initial commit
On branch main
nothing to commit, working tree clean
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
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus sh
... [4277 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; ursus context --outline; ls specgraph/nodes/*
````
<details><summary>result, 14158 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it; then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T --text TEXT --verification CMD --assert P ...`: `--text` is what the node says, for every type. Features and layers have no verification; a policy also needs `--severity`, a decision `--category` and `--rationale`. `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --text "When somebody orders with an empty cart, the answer is 400 and no order exists." \
      --constraint "A cart with only sold out goods counts as empty." --link depends_on:CART-01 \
      --verification "pytest tests/test_cart.py -k empty" --assert "400 and no order" --assert "sold out goods do not count"
    ```

    Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or g
... [11658 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png'; wc -l app/*.py app/api/*.py app/api/routes/*.py; cat ../CONTRIBUTING.md | head -80; cat scripts/lint.sh scripts/test.sh
````
<details><summary>result, 5492 chars</summary>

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
    0 app/__init__.py
  156 app/crud.py
   23 app/initial_data.py
   36 app/main.py
  171 app/models.py
  146 app/utils.py
    0 app/api/__init__.py
   57 app/api/deps.py
   15 app/api/main.py
    0 app/api/routes/__init__.py
  159 app/api/routes/item_shares.py
  143 app/api/routes/items.py
  123 app/api/routes/login.py
   38 app/api/routes/private.py
  232 app/api/routes/users.py
   31 app/api/routes/utils.py
 1330 total
# Contributing

Thank you for your interest in contributing to the Full Stack FastAPI Template! 🙇

## Discussions First

For **big changes** (new features, architectural changes, significant refactoring), please start by opening a [GitHub Discussion](https://github.com/fastapi/full-stack-fastapi-template/discussions) first. This allows the community and maintainers to provide feedback on the approach before you invest sig
... [2992 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/api/deps.py
````
<details><summary>result, 20852 chars</summary>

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
... [18352 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/utils.py app/api/routes/private.py app/api/routes/login.py app/email-templates/item_shared.html app/email-templates/new_account.html app/email-templates/reset_password.html; ls ../packages ../packages/* | head -30
````
<details><summary>result, 2238 chars</summary>

````
<persisted-output>
Output too large (37.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/35c9e232-fcdc-4b12-ac3e-26ea1405fd10/tool-results/be766e93y.txt

Preview (start and end):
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
[… 36KB omitted …]
t-width:466.6666666666667%" hidden>&#8202;&#8202;&#8202;&#8203;</i><![endif]--></span></a><p style="font-size:14px;line-height:23px;color:#64748b;margin:0 0 16px;margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0">Or copy and paste this link into your browser:<br/><a href="{{ link }}" style="color:#00695c;text-decoration-line:none;text-decoration:underline;word-break:break-all" target="_blank">{{ link }}</a></p><p style="font-size:14px;line-height:23px;color:#64748b;margin:0 0 16px;margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0">This link will expire in <!-- -->{{ valid_hours }}<!-- --> hours.</p><p style="font-size:14px;line-height:23px;color:#64748b;margin:0 0 16px;margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0">If you didn&#x27;t request a password recovery, you can safely ignore this email.</p></td></tr></tbody></table><hr style="width:100%;border:0;border-top:1px solid #dce7e5;margin:36px 0 18px"/><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">© <!-- -->2026<!-- --> <!-- -->{{ project_name }}<!-- -->. All rights reserved.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>../packages:
react-email

../packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE-ITEMS SHARE-MANAGE SHARE-MAIL DATA-01 DATA-02 DM-SHARE --rule-titles; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/minimalism.md
````
<details><summary>result, 21721 chars</summary>

````
# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Rules: the shared ones, DEC-MAIL
In: SHARE
Contains: MAIL-01, MAIL-02

# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones
In: SHARE-DATA
Depends on: DM-SHARE

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
- Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)
- The row does not record who created the share; `either person` in the request means the item's owner and the reci
... [19221 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py app/alembic/versions/c7da*.py; cat tests/api/routes/test_item_shares.py | head -80; grep -n "DATA\|alembic\|def test" tests/scripts/*.py tests/api/routes/test_items_sharing.py | head -40
````
<details><summary>result, 9105 chars</summary>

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
... [6605 more characters]
````
</details>

**8. Bash** 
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

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/login.py app/api/routes/utils.py; for f in ../packages/react-email/emails/*.tsx ../packages/react-email/emails/**/*.tsx; do echo "== $f"; grep -nE "\{[a-zA-Z_{}. ]*(name|email|shared|user)[a-zA-Z_ {}]*\}|username|shared_by|\{\{" $f; done; ls ../packages/react-email/emails ../packages/react-email/ui; grep -rn "email\|username" app/email-templates/*.html | grep -o "{{[^}]*}}" | sort | uniq -c; cat app/core/db.py app/initial_data.py
````
<details><summary>result, 13535 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
      
... [11035 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MANAGE-04 MAIL-01 MAIL-02 DATA-02 ITEM-02 ITEM-04 DEC-ACCESS --checks | head -150; ursus new --help; ursus edit --help
````
<details><summary>result, 6455 chars</summary>

````
# Checks of the nodes

cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body
  for MANAGE-01
  - the recipient can then GET the item with that access
  - bad permission or bad email gives 422
cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging
  for MANAGE-04
  - only this item's shares
  - count is the total while skip/limit page the data
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  for MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured
  for MAIL-02
  - first: send_email patched to raise
  - second: SMTP_HOST patched to None, send_email not called
cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account
  for DATA-02
  - each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows
  - recipient test also finds the item still there
cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden
  for ITEM-02
  - the second re-reads the row and finds title and description unchanged
cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field
  for ITEM-04
  - owner gets owner from POST, GET one, PUT and list
  - a recipient gets view/edit from GET one and list
  - a superuser gets owner on another user's item
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
  for DEC-ACCESS

# Checks of the rules and contracts that bind them

(cd backend && pytest 
... [3955 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "email" backend/tests/api/routes/test_users.py | head -60; grep -n '\["email"\]\|"email" in' -r backend/tests; grep -rn "\.email\b" frontend/src --include=*.tsx | grep -v client | head -30; grep -rn "shares\|ItemShare" frontend/src --include=*.ts* | head; cat hooks/* 2>/dev/null | head -30; ls hooks; cat .pre-commit-config.yaml
````
<details><summary>result, 8194 chars</summary>

````
12:from tests.utils.utils import random_email, random_lower_string
23:    assert current_user["email"] == settings.FIRST_SUPERUSER
34:    assert current_user["email"] == settings.EMAIL_TEST_USER
37:def test_create_user_new_email(
41:        patch("app.utils.send_email", return_value=None),
45:        username = random_email()
47:        data = {"email": username, "password": password}
55:        user = crud.get_user_by_email(session=db, email=username)
57:        assert user.email == created_user["email"]
63:    username = random_email()
65:    user_in = UserCreate(email=username, password=password)
74:    existing_user = crud.get_user_by_email(session=db, email=username)
76:    assert existing_user.email == api_user["email"]
91:    username = random_email()
93:    user_in = UserCreate(email=username, password=password)
112:    existing_user = crud.get_user_by_email(session=db, email=username)
114:    assert existing_user.email == api_user["email"]
149:    username = random_email()
150:    # username = email
152:    user_in = UserCreate(email=username, password=password)
154:    data = {"email": username, "password": password}
168:    username = random_email()
170:    data = {"email": username, "password": password}
182:    username = random_email()
184:    user_in = UserCreate(email=username, password=password)
187:    username2 = random_email()
189:    user_in2 = UserCreate(email=username2, password=password2)
198:        assert "email" in item
205:    email = random_email()
206:    data = {"full_name": full_name, "email": email}
214:    assert updated_user["email"] == email
217:    user_query = select(User).where(User.email == email)
220:    assert user_db.email == email
241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
244:    assert user_db.email == settings.FIRST_SUPERUSER
282:def test_update_user_me_email_exists(
285:    username = random_email()
287:    user_in = UserCreate(email=username, password=password)
290:    data = {"email": user.email}
297:    assert r.json()["detail"] == "User with this email already exists"
320:    username = random_email()
323:    data = {"email": username, "password": password, "full_name": full_name}
330:    assert created_user["email"] == username
333:    user_query = select(User).where(User.email == username)
336:    assert user_db.email == username
346:        "email": settings.FIRST_SUPERUSER,
355:    assert r.json()["detail"] == "The user with this email already exists in the system"
... [5694 more characters]
````
</details>

Progress so far: I've read the graph and code. I'm now settling the design, mainly where other people's email addresses currently show up, and then writing the graph nodes before the code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json | head -60; ursus show MAIL-01 MANAGE-01 MANAGE-04 --checks; grep -n "shared_by\|current_user.email\|\.email in\|def test_share_email\|def test_create_share\b" -A0 backend/tests/api/routes/test_item_shares.py; sed -n 55,120p backend/tests/api/routes/test_users.py
````
<details><summary>result, 8127 chars</summary>

````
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
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run ema
... [5627 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
H="cd backend && pytest tests/api/routes/test_item_history.py"
N="cd backend && pytest tests/api/routes/test_user_names.py"
ursus new feature APP --title "Items and the people who use them" --text "The product: people keep items, share them, and can see what happened to them. Backend rules here hold for every part of the API, below /api/v1."
ursus link APP contains SHARE
ursus root APP
ursus new feature HISTORY --parent APP --title "What happened to an item" --text "A history per item, so that people can see who changed what was done to it and settle arguments with it."
ursus new feature NAMES --parent APP --title "How people are shown to each other" --text "People see each other by name, not by email address."

ursus new policy POL-HISTORY --severity hard --title "Everything done to an item is in its history" \
 --text "Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and by whatever way: an endpoint, or something else that has that effect such as deleting an account. This binds every action added from now on: what can be done to an item is found in its history, because owners settle arguments with it. The record is stored together with the change: there is never one without the other. A request that changes nothing records nothing. Today's actions are created, changed, shared, permission_changed and unshared; a new kind of action gets its own name. The one thing that leaves no entry is deleting the item, since the history goes with it." \
 --verification "$H::test_every_write_route_is_covered" --assert "every writing route under /items is one whose recording is tested; a new one fails the check until it is covered"

ursus new policy POL-NAMES --severity hard --title "Nobody's email address is shown to somebody else" \
 --text "We never show anybody's email address to somebody else, in the API, in mails or anywhere else, including to superusers. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed the address in. Everywhere else a person appears as their name: the full name; if there is none (or it is blank), the part of the address before the @; and 'Former member' for someone whose account is deactivated or deleted. Sending a caller back the address that they themselves sent in that same request shows them nothing and is allowed. A person's own address may be shown to them and written in mails sent to them." \
 --verification "$N" --assert "no response or mail to somebody else carries an address they did not send themselves" --assert "names follow full name, then local part, then Former member"

ursus new policy POL-NEW-API --severity hard --title "Limits and status codes of new parts of the API" \
 --text "Clients know what to expect of every part of the API added from now on. A list gives at most 100 entries at a time: a limit above 100 is refused with 422. Wh
... [6710 more characters]
````
<details><summary>result, 1791 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/HISTORY.json
created nodes/features/NAMES.json
created nodes/policies/POL-HISTORY.json
created nodes/policies/POL-NAMES.json
created nodes/policies/POL-NEW-API.json
linked
linked
linked
created nodes/data-models/DM-HISTORY.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/NAME-01.json
created nodes/behaviors/NAME-02.json
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, MAIL-01, APP, HISTORY, NAMES, POL-HISTORY, POL-NAMES, POL-NEW-API, DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01, NAME-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 23 nodes
POL-HISTORY	Everything done to an item is in its history	binds 23 nodes
POL-NAMES	Nobody's email address is shown to somebody else	binds 23 nodes
POL-NEW-API	Limits and status codes of new parts of the API	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# Checks of the nodes

cd backend && pytest tests/api/routes/test_user_names.py -k 'named'
  for NAME-01
  - full name, local part for none or blank, Former member for deactivated and deleted
  - no address in history or share mail

# Checks of the rules and contracts that bind them

cd backend && pytest tests/api/routes/test_item_history.py::test_every_write_route_is_covered  # POL-HISTORY
cd backend && pytest tests/api/routes/test_user_names.py  # POL-NAMES
cd backend && pytest tests/api/test_api_conventions.py  # POL-NEW-API
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(p, old, new, count=1):
    f = pathlib.Path(p); s = f.read_text()
    assert s.count(old) == count, (p, old, s.count(old))
    f.write_text(s.replace(old, new))

m="app/models.py"
sub(m, '''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''# Properties to return via API, id is always required. Build it with
# crud.to_user_public, which decides whether the address may be shown
class UserPublic(SQLModel):
    id: uuid.UUID
    name: str
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None = None
    created_at: datetime | None = None
''')
sub(m, '''# Generic message
''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# One entry of an item's history, removed with the item by database cascade
class ItemEvent(SQLModel, table=True):
    __table_args__ = (Index("ix_itemevent_item_id_at", "item_id", "at"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", ondelete="CASCADE")
    # None once the account of the person who did it is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(32))
    at: datetime = Field(default_factory=get_datetime_utc)


class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Generic message
''')
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr\nfrom sqlalchemy import Index\n")

c="app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(c, '''    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
''', '''    Item,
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
''')
sub(c, '''def get_user_by_email(''', '''def display_name(user: User | None) -> str:
    """
    How a person is named to others. Never their address; None is a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def to_user_public(user: User, *, show_email: bool) -> UserPublic:
    """
    `show_email` only for the caller's own address or one they sent themselves.
    """
    return UserPublic.model_validate(
        user,
        update
... [12337 more characters]
````
<details><summary>result, 5646 chars</summary>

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
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id_at' on '('item_id', 'at')'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/37e88b85e0f2_add_itemevent_table.py ...  done
20 files left unchanged
All checks passed!
"""Add itemevent table

Revision ID: 37e88b85e0f2
Revises: c7da77eb8a43
Create Date: 2026-12-24 21:56:09.350875

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '37e88b85e0f2'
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
    sa.
... [3146 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/test_api_conventions.py <<'EOF'
"""
Rules for every part of the API added after the addresses listed here: lists
give at most 100 entries, and creating answers 201.
"""

from typing import Any

from app.core.config import settings
from app.main import app

# The older addresses, which keep their limits and status codes. Do not add to it.
OLDER = {
    ("get", "/items/"),
    ("get", "/items/{id}/shares"),
    ("get", "/users/"),
    ("post", "/items/"),
    ("post", "/items/{id}/shares"),
    ("post", "/login/access-token"),
    ("post", "/login/test-token"),
    ("post", "/password-recovery/{email}"),
    ("post", "/password-recovery-html-content/{email}"),
    ("post", "/private/users/"),
    ("post", "/reset-password/"),
    ("post", "/users/"),
    ("post", "/users/signup"),
    ("post", "/utils/test-email/"),
}


def newer_operations() -> list[tuple[str, str, dict[str, Any]]]:
    return [
        (method, path.removeprefix(settings.API_V1_STR), operation)
        for path, operations in app.openapi()["paths"].items()
        for method, operation in operations.items()
        if (method, path.removeprefix(settings.API_V1_STR)) not in OLDER
    ]


def is_list(operation: dict[str, Any]) -> bool:
    schema = operation["responses"].get("200", {})
    schema = schema.get("content", {}).get("application/json", {}).get("schema", {})
    if "$ref" in schema:
        name = schema["$ref"].rsplit("/", 1)[1]
        schema = app.openapi()["components"]["schemas"][name]
    if schema.get("type") == "array":
        return True
    return schema.get("properties", {}).get("data", {}).get("type") == "array"


def test_newer_lists_give_at_most_100_entries() -> None:
    lists = {
        path: operation
        for method, path, operation in newer_operations()
        if method == "get" and is_list(operation)
    }
    assert "/items/{id}/history" in lists
    for path, operation in lists.items():
        limits = [p["schema"] for p in operation["parameters"] if p["name"] == "limit"]
        assert limits and limits[0].get("maximum", 101) <= 100, path


def test_newer_creations_answer_201() -> None:
    for method, path, operation in newer_operations():
        if method == "post":
            assert "201" in operation["responses"], path
EOF
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.user import authentic
... [20481 more characters]
````
<details><summary>result, 1860 chars</summary>

````
All checks passed!

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_history.py: 19 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_history.py: 18 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
2 failed, 136 passed, 196 warnings in 25.55s
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 370,412p tests/api/routes/test_item_shares.py; sed -n 453,485p tests/api/routes/test_item_shares.py
````
<details><summary>result, 2817 chars</summary>

````
    before = shares_of(db, item)

    for caller in (viewer, editor, stranger):
        headers = headers_for(client, db, caller)
        other = editor if caller is viewer else viewer
        responses = [
            client.post(
                shares_url(item), headers=headers, json=share_body(stranger, "edit")
            ),
            client.post(
                shares_url(item),
                headers=headers,
                json={"email": random_email(), "permission": "view"},
            ),
            client.get(shares_url(item), headers=headers),
            client.delete(f"{shares_url(item)}/{other.id}", headers=headers),
            client.delete(f"{shares_url(item)}/{uuid.uuid4()}", headers=headers),
        ]
        if caller is stranger:
            url = f"{shares_url(item)}/{stranger.id}"
            responses.append(client.delete(url, headers=headers))
        for response in responses:
            assert response.status_code == 403
            assert response.json() == {"detail": "Not enough permissions"}
    assert shares_of(db, item) == before
    send_email.assert_not_called()


def test_manage_shares_item_not_found(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    user = make_user(db)
    url = f"{ITEMS}/{uuid.uuid4()}/shares"
    for headers in (headers_for(client, db, user), superuser_token_headers):
        for response in (
            client.post(url, headers=headers, json=share_body(user)),
            client.get(url, headers=headers),
            client.delete(f"{url}/{user.id}", headers=headers),
        ):
            assert response.status_code == 404
            assert response.json() == {"detail": "Item not found"}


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
    assert "&lt;b&g
... [317 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/f"{settings.PROJECT_NAME} - <b>Bo<\/b> \& Co ({owner.email}) "/f"{settings.PROJECT_NAME} - <b>Bo<\/b> \& Co "/' tests/api/routes/test_item_shares.py; grep -n "def test_concurrent_first_shares_insert_once" -A40 tests/api/routes/test_item_shares.py; pytest -q tests/api/routes/test_item_shares.py -p no:warnings 2>&1 | grep -v "^ " | head -40; pytest -q tests/api/routes/test_item_shares.py -k concurrent_first -p no:warnings 2>&1 | grep -E "^E|Error" | head
````
<details><summary>result, 3354 chars</summary>

````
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
........F.................                                               [100%]
=================================== FAILURES ===================================
___________________ test_concurrent_first_shares_insert_once ___________________

db = <sqlmodel.orm.session.Session object at 0x7fd1ada3fcb0>

>           results = list(pool.map(share, range(workers)))

tests/api/routes/test_item_shares.py:191: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/concurrent/futures/_base.py:645: in result_iterator
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/concurrent/futures/_base.py:312: in _result_or_cancel
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/concurrent/futures/_base.py:447: in result
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/concurrent/futures/_base.py:396: in __get_
... [854 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
f=pathlib.Path("tests/api/routes/test_item_shares.py"); s=f.read_text()
for a,b in [('''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
    workers = 8''','''    item, owner = make_item(db)
    recipient = make_user(db)
    item_id, user_id, owner_id = item.id, recipient.id, owner.id
    workers = 8'''),('''                permission=SharePermission.edit,
            )

    with ThreadPoolExecutor(max_workers=workers)''','''                permission=SharePermission.edit,
                actor_id=owner_id,
            )

    with ThreadPoolExecutor(max_workers=workers)''')]:
    assert s.count(a)==1; s=s.replace(a,b)
f.write_text(s)
EOF
cd ..; ursus edit POL-BACKEND --replace "except where a later requirement changes the behaviour they assert." "except where a later requirement changes the behaviour they assert or what the function they call needs to be told."
cd backend; ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -5
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (major) POL-BACKEND said "Existing tests keep passing unchanged". The new name rule changes what some assert (sharer address in the share mail, superuser reading another user's email), and recording history needs `set_item_share` to be told who acts (one existing concurrency test calls it). I did not want an optional actor, which would let a caller record the wrong person. Changed those assertions/calls and reworded the sentence; listed as an open decision.
- (major, guessed) "Never show an address, one exception" meets the admin user endpoints, which the frontend admin pages use (frontend is out of scope). Followed the request: superusers get `email: null` for others. The admin table will show no address and the Edit User form will ask for one.
EOF
````
<details><summary>result, 230 chars</summary>

````
edited
20 files left unchanged
All checks passed!
........................................................................ [ 52%]
..................................................................       [100%]
138 passed in 38.64s
````
</details>

All 138 tests pass. Next I'm breaking each stated property on purpose to check that a test notices.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
R="app/api/routes/"; C="app/crud.py"
M=[
 ("history access check", R+"items.py", 'if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    count_statement', 'if False:\n        pass\n    count_statement'),
 ("item filter data", R+"items.py", ".outerjoin(User, col(User.id) == col(ItemEvent.actor_id))\n        .where(ItemEvent.item_id == id)", ".outerjoin(User, col(User.id) == col(ItemEvent.actor_id))"),
 ("item filter count", R+"items.py", "select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)", "select(func.count()).select_from(ItemEvent)"),
 ("order", R+"items.py", "col(ItemEvent.at).desc()", "col(ItemEvent.at).asc()"),
 ("skip", R+"items.py", ".offset(skip)\n        .limit(limit)\n    )\n    events", ".limit(limit)\n    )\n    events"),
 ("max 101", R+"items.py", "le=100", "le=101"),
 ("no max", R+"items.py", "Query(ge=0, le=100)", "Query(ge=0)"),
 ("default 50", R+"items.py", "le=100)] = 100", "le=100)] = 50"),
 ("neg skip", R+"items.py", "skip: Annotated[int, Query(ge=0)]", "skip: int"),
 ("created", C, "action=ItemAction.created,", "action=ItemAction.changed,"),
 ("same value", C, "if any(getattr(db_item, key) != value for key, value in update_dict.items()):", "if update_dict:"),
 ("item lock", C, "session.refresh(db_item, with_for_update=True)", "pass"),
 ("share lock", C, "select(col(ItemShare.permission)).where(*is_this_share).with_for_update()", "select(col(ItemShare.permission)).where(*is_this_share)"),
 ("same perm", C, "if current != permission:", "if True:"),
 ("unshare none", C, "if session.exec(statement).first() is None:", "if session.exec(statement).first() is None and False:"),
 ("account me", R+"users.py", "    crud.remove_shares_of_user(\n        session=session, user_id=current_user.id, actor_id=current_user.id\n    )\n", ""),
 ("account admin", R+"users.py", "    crud.remove_shares_of_user(\n        session=session, user_id=user_id, actor_id=current_user.id\n    )\n", ""),
 ("all users' shares", C, ".where(col(ItemShare.user_id) == user_id)\n        .returning(col(ItemShare.item_id))", ".returning(col(ItemShare.item_id))"),
 ("inactive", C, "user is None or not user.is_active", "user is None"),
 ("blank name", C, "user.full_name and user.full_name.strip()", "user.full_name"),
 ("fallback address", C, 'return user.email.rsplit("@", 1)[0]', "return user.email"),
 ("mail address", R+"item_shares.py", "shared_by = crud.display_name(current_user)", "shared_by = current_user.email"),
 ("list shows", R+"users.py", "show_email=user.id == current_user.id", "show_email=True"),
 ("list own", R+"users.py", "show_email=user.id == current_user.id", "show_email=False"),
 ("read shows", R+"users.py", "return crud.to_user_public(user, show_email=False)", "return crud.to_user_public(user, show_email=True)"),
 ("patch shows"
... [1164 more characters]
````
<details><summary>result, 4215 chars</summary>

````
history access check -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history_refused - ass...
item filter data -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history - AssertionEr...
item filter count -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history - assert 4 == 3
order -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history - AssertionEr...
skip -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history - AssertionEr...
max 101 -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history_limits - Asse...
no max -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history_limits - Asse...
default 50 -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history_limits - Asse...
neg skip -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_read_history_limits - sqla...
created -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_create_is_recorded - Asser...
same value -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_change_of_nothing_is_not_recorded[body1]
item lock -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_concurrent_identical_changes_are_recorded_once
share lock -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_concurrent_identical_shares_are_recorded_once[view]
same perm -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_share_actions_are_recorded[False]
unshare none -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_share_actions_are_recorded[False]
account me -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_account_deletion_is_recorded[False]
account admin -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_account_deletion_is_recorded[True]
all users' shares -> CAUGHT FAILED tests/api/routes/test_item_history.py::test_account_deletion_is_recorded[False]
inactive -> CAUGHT FAILED tests/api/routes/test_user_names.py::test_named_former_member[deactivated]
blank name -> CAUGHT FAILED tests/api/routes/test_user_names.py::test_named_in_history[   ] - Asse...
fallback address -> CAUGHT FAILED tests/api/routes/test_user_names.py::test_named_in_history[None] - Ass...
mail address -> CAUGHT FAILED tests/api/routes/test_user_names.py::test_named_in_share_mail[Ada Lovelace]
list shows -> CAUGHT FAILED tests/api/routes/test_user_names.py::test_user_endpoints_hide_other_addresses
list own -> CAUGHT FAILED tests/api/routes/test_user_name
... [1715 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib, subprocess
p=pathlib.Path("app/api/routes/items.py"); s=p.read_text()
for name,a,b,t in [("201",'@router.delete("/{id}")','@router.post("/{id}/x")\ndef x(id: str) -> None: ...\n\n\n@router.delete("/{id}")',"creations"),("list max","Query(ge=0, le=100)","Query(ge=0)","lists")]:
    p.write_text(s.replace(a,b))
    r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/test_api_conventions.py","-k",t],capture_output=True,text=True); print(name, r.returncode, r.stdout.splitlines()[-1]); p.write_text(s)
EOF
H=tests/api/routes/test_item_history.py; N=tests/api/routes/test_user_names.py
for k in read_history "create or change" share account; do echo "$k: $(pytest -q -p no:warnings $H -k "$k" | tail -1)"; done
for k in named user_endpoints; do echo "$k: $(pytest -q -p no:warnings $N -k "$k" | tail -1)"; done
alembic downgrade c7da77eb8a43 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1; pytest -q -p no:warnings $H::test_history_is_removed_with_the_item | tail -1
for i in 1 2 3 4 5 6; do pytest -q -p no:warnings $H -k concurrent | tail -1; done
pytest -q -p no:warnings 2>&1 | tail -1; bash scripts/lint.sh 2>&1 | tail -8; cd ..; ursus check --strict; ursus fmt --check && echo fmt ok; git diff --stat HEAD -- frontend | tail -1
````

**21. Bash** 
````
cd /work/full-stack-fastapi-template; git diff app 2>/dev/null; git diff backend/app/api/routes/users.py | head -80; ursus context HIST-01 HIST-02 HIST-03 HIST-04 DM-HISTORY NAME-01 NAME-02 MAIL-01 --rule-titles | head -90
````
<details><summary>result, 834 chars</summary>

````
201 1 1 failed, 1 deselected in 0.15s
list max 1 1 failed, 1 deselected in 0.17s
read_history: 3 passed, 20 deselected in 1.64s
create or change: 9 passed, 14 deselected in 1.93s
share: 7 passed, 16 deselected in 2.23s
account: 2 passed, 21 deselected in 1.53s
named: 8 passed, 2 deselected in 2.35s
user_endpoints: 2 passed, 8 deselected in 0.68s
No new upgrade operations detected.
1 passed in 0.33s
4 passed, 19 deselected in 0.61s
4 passed, 19 deselected in 0.56s
4 passed, 19 deselected in 0.83s
4 passed, 19 deselected in 0.56s
4 passed, 19 deselected in 0.64s
4 passed, 19 deselected in 0.64s
138 passed in 28.92s
+ mypy app
Success: no issues found in 20 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
20 files already formatted
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>
<details><summary>result, 9629 chars</summary>

````
diff --git a/backend/app/api/routes/users.py b/backend/app/api/routes/users.py
index 1748f58..4a2b5cb 100644
--- a/backend/app/api/routes/users.py
+++ b/backend/app/api/routes/users.py
@@ -34,7 +34,9 @@ router = APIRouter(prefix="/users", tags=["users"])
     dependencies=[Depends(get_current_active_superuser)],
     response_model=UsersPublic,
 )
-def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
+def read_users(
+    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
+) -> Any:
     """
     Retrieve users.
     """
@@ -47,7 +49,10 @@ def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
     )
     users = session.exec(statement).all()
 
-    users_public = [UserPublic.model_validate(user) for user in users]
+    users_public = [
+        crud.to_user_public(user, show_email=user.id == current_user.id)
+        for user in users
+    ]
     return UsersPublic(data=users_public, count=count)
 
 
@@ -75,7 +80,7 @@ def create_user(*, session: SessionDep, user_in: UserCreate) -> Any:
             subject=email_data.subject,
             html_content=email_data.html_content,
         )
-    return user
+    return crud.to_user_public(user, show_email=True)
 
 
 @router.patch("/me", response_model=UserPublic)
@@ -97,7 +102,7 @@ def update_user_me(
     session.add(current_user)
     session.commit()
     session.refresh(current_user)
-    return current_user
+    return crud.to_user_public(current_user, show_email=True)
 
 
 @router.patch("/me/password", response_model=Message)
@@ -126,7 +131,7 @@ def read_user_me(current_user: CurrentUser) -> Any:
     """
     Get current user.
     """
-    return current_user
+    return crud.to_user_public(current_user, show_email=True)
 
 
 @router.delete("/me", response_model=Message)
@@ -138,6 +143,9 @@ def delete_user_me(session: SessionDep, current_user: CurrentUser) -> Any:
         raise HTTPException(
             status_code=403, detail="Super users are not allowed to delete themselves"
         )
+    crud.remove_shares_of_user(
+        session=session, user_id=current_user.id, actor_id=current_user.id
+    )
     session.delete(current_user)
     session.commit()
     return Message(message="User deleted successfully")
@@ -156,7 +164,7 @@ def register_user(session: SessionDep, user_in: UserRegister) -> Any:
         )
     user_create = UserCreate.model_validate(user_in)
     user = crud.create_user(session=session, user_create=use
... [7129 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit MAIL-01 --drop-constraint "Who shared it" --drop-constraint "sharing again after" --drop-constraint "generate_item_shared_email(" --drop-constraint "render_email_template does not" --drop-constraint "Template source"
ursus edit POL-HISTORY --replace "The one thing that leaves no entry is deleting the item, since the history goes with it." "The one thing that leaves no entry is deleting the item, since the history goes with it. Changing an account as such (deactivating or reactivating it, making it a superuser) is not an action on an item and leaves no entry: shares stay as they are."
ursus show MAIL-01 | head -20; ursus check --strict; ursus affected --since HEAD | head -20
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) `ursus edit MAIL-01 --text` replaced only the expectation; the old bullet text was stored as constraints and stayed, contradicting the new one. `ursus show` had printed them as one block, so I only noticed in `ursus context` afterwards. Dropped them with `--drop-constraint`.
EOF
git add -A && git commit -q -F - <<'EOF'
Add item history and stop showing email addresses to others

- GET /api/v1/items/{id}/history lists who did what to an item, newest
  first. New table itemevent (migration 37e88b85e0f2, no backfill).
- Recorded in the same transaction as the change: create, change, share,
  permission change, unshare, and the shares lost when an account is
  deleted.
- People are named by full name, the local part of the address, or
  "Former member". The share mail no longer contains the sharer's address,
  and user responses give `email: null` for other people, plus a new
  `name` field.
- The graph gets a product root and rules for history completeness,
  addresses, and limits and status codes of new API parts.

Note: the frontend admin pages read other users' addresses. Until they
are adapted, the address column is empty and Edit User asks for one.

Open decisions:
- Superuser user endpoints give `email: null` for others; alternative: treat user administration as a second exception (NAME-02, POL-NAMES)
- An address the caller sent in the same request is returned (share POST, create/update user); alternative: omit it too (POL-NAMES)
- Deactivating an account or changing superuser rights leaves no history entry; alternative: record on every affected item (POL-HISTORY)
- Deleting an account records `unshared` by whoever deleted it; a self-deletion shows "Former member" (HIST-04)
- Entries do not say whom a share action concerned; alternative: add that person's name (HIST-01)
- "Former member" applies in history and `name`; the stored `full_name` is still returned to superusers (NAME-02)
- History limit defaults to 100; negative skip or limit is 422 (HIST-01)
- POL-BACKEND old: "Existing tests keep passing unchanged." New: "..., except where a later requirement changes the behaviour they assert or what the function they call needs to be told." Reason: share mail and user email asser
... [204 more characters]
````
<details><summary>result, 2627 chars</summary>

````
edited
edited
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- Who shared it is the caller (also when a superuser shares another's item), by name and never by address.
- Decision: sharing again after the share was removed is a first share and emails again.
- Subject `{PROJECT_NAME} - {name} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to the frontend.
- Title and name are user input: they appear escaped in the html.
--- links out:
depends_on	MANAGE-02	Sharing again changes the permission
--- linked from:
contains	SHARE-MAIL	Share notification email
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, MAIL-01, APP, HISTORY, NAMES, POL-HISTORY, POL-NAMES, POL-NEW-API, DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01, NAME-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 23 nodes
POL-HISTORY	Everything done to an item is in its history	binds 23 nodes
POL-NAMES	Nobody's email address is shown to somebody else	binds 23 nodes
POL-NEW-API	Limits and status codes of new parts of the API	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 of 1 change(s) break the spec/code rule
# Work log

- (major) POL-BACKEND said "Existing tests keep passing unchanged". The new name rule changes what some assert (sharer address in the share mail, superuser reading another user's email), and recording history needs `set_item_share` to be told who acts (one existing concurrency test calls it). I did not want an optional actor, which would let a caller record the wrong person. Changed those assertions/calls and reworded the sentence; listed as an open decision.
- (major, guessed) "Never show an address, one exception" meets the admin user endpoints, which the frontend admin pages use (frontend is out of scope). Followed the request: superusers get `email: null` for others. The admin table will show no address and the Edit User form will ask for one.
- (minor) `ursus edit MAIL-01 --text` replaced only the expectation; the old bullet text was stored as constraints and stayed, contradicting the new one. `urs
... [127 more characters]
````
</details>

I added `GET /api/v1/items/{id}/history` and stopped showing people's email addresses to others, all in one commit. **The admin pages in the frontend will be affected:** they read other users' addresses, which the API no longer returns. The address column will be empty, and Edit User will ask for an address before saving. I didn't touch `frontend/`.

**What you get**
- **History:** it lists `action`, `by` and `at`, newest first, for anyone who can open the item. Existing items start empty, and the history is deleted with the item.
- **Accounts:** deleting an account also removes its shares, so each affected item records `unshared`.
- **Names:** history and the share mail show the full name, else the part before the `@`, else `Former member`. User responses have a new `name` field, and `email` is `null` for other people.
- **Spec graph:** it now has a product root, with your rules on history, addresses, and limits and status codes written so they also cover later features.

**Decisions I made for you** (also in the commit message)
- **Superusers:** they don't see other users' addresses either, because you named only one exception. If user administration should be a second one, it's a small change.
- **Your own input:** an address you send is returned in the answer to that same request (sharing, or creating or updating a user).
- **Not recorded:** deactivating an account or making someone a superuser adds no history entry.
- **Deleting your own account:** the `unshared` entry shows `Former member`.
- **Who was affected:** an entry doesn't say whom a share was with. If owners need that to settle arguments, I'd add it next.
- **Admin list:** a deactivated user's `name` is `Former member`, but superusers still get the stored `full_name`.
- **Paging:** the history returns 100 entries by default, and negative `skip` or `limit` is refused with 422.

**Changes to existing tests and rules**
- I updated existing tests where they expected the sharer's address in the mail or another user's address in a response, or where `set_item_share` now needs to know who is acting.
- I reworded the graph rule "Existing tests keep passing unchanged" to allow for that.

**Checks**
- `pytest`: 138 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- The new migration downgrades and upgrades again, and `alembic check` finds no differences.
- `ursus check --strict` and `ursus sync`: ok.
- I broke the main behaviours on purpose, one at a time, and a test failed each time. The "new items answer 201" rule has nothing to apply to yet, since this adds no create endpoint.

The work log is in `/work/handoff/worklog.md`.
