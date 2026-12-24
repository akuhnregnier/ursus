# 2 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . backend specgraph .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 6628 chars</summary>

````
b4a019e Add archiving of items
e030e6a Add item history, hide others' email addresses
24a5362 Initial commit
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - "Named or linked above but not included": read those that the work touches (`ursus s
... [4128 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 17175 chars</summary>

````
# Nodes

APP [feature]: Items app backend API
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Migration adds archived_at and is reversible
    ARCH-02 [behavior]: Archive and restore an item
    ARCH-03 [behavior]: Ask for the archive
    DM-ARCHIVE [data_model]: Item.archived_at
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Migration adds the history table, empty, and is reversible
    HIST-02 [behavior]: Read an item's history
    HIST-03 [behavior]: Creating and changing an item is recorded
    HIST-04 [behavior]: Sharing and unsharing are recorded
    HIST-05 [behavior]: Deleting an account records the shares it ends
  PEOPLE [feature]: How people are named to each other
    NAME-01 [behavior]: User endpoints hide other people's addresses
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
      ITEM-05 [behavior]: Listing without scope lists one's own items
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

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py
... [14675 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cd backend; ls app app/api app/api/routes tests tests/* app/alembic/versions app/email-templates/*; cat app/models.py app/crud.py app/utils.py
````
<details><summary>result, 23186 chars</summary>

````
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
tests/__init__.py
tests/conftest.py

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

app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
79653d14f8fa_add_itemevent_table.py
7fafc0d648fd_add_archived_at_to_item.py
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
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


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


... [20686 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/items.py app/api/routes/users.py app/api/main.py app/api/deps.py
````
<details><summary>result, 21644 chars</summary>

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
    # Before the recipient is looked at; set_item_share checks again under lock
    crud.check_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the o
... [19144 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MAIL-01 MAIL-02 SHARE-MAIL DEC-MAIL ITEM-04 HIST-02 NAME-01 MANAGE-05 ARCH-02 DM-EVENT HIST-01
````
<details><summary>result, 17761 chars</summary>

````
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item), named by their display name (crud.display_name), never with an email address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: POL-BACKEND, DOM-ACCESS, DEC-MAIL, POL-NAMES, POL-NEW-API, DOM-HISTORY, DOM-ARCHIVE
In: SHARE-MAIL
Depends on: MANAGE-02

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: POL-BACKEND, DOM-ACCESS, DEC-MAIL, POL-NAMES, POL-NEW-API, DOM-HISTORY, DOM-ARCHIVE
In: SHARE-MAIL
Depends on: MANAGE-01

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Rules: POL-BACKEND, DOM-ACCESS, DEC-MAIL, POL-NAMES, POL-NEW-API, DOM-HISTORY, DOM-ARCHIVE
In: SHARE
Contains: MAIL-01, MAIL-02

# DEC-MAIL [decision]: Share email is sent in the background and may fail silently

After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by
... [15261 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py; ls tests/api/routes; cat app/api/routes/login.py app/api/routes/utils.py app/api/routes/private.py app/alembic/versions/79653*.py app/email-templates/item_shared.html; grep -n "down_revision\|^revision" app/alembic/versions/*.py; grep -n "send_email\|generate_" -r app tests | grep -v "^app/utils.py"; cat pyproject.toml scripts/*.sh; sed -n 1,80p ../specgraph/graph.json
````
<details><summary>result, 28308 chars</summary>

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
... [25808 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; ursus new behavior --help 2>&1 | tail -20; cat specgraph/nodes/behaviors/ARCH-01.json specgraph/nodes/behaviors/MAIL-01.json specgraph/nodes/policies/POL-NEW-API.json specgraph/nodes/decisions/DEC-MAIL.json specgraph/nodes/domain/DOM-ACCESS.json; which bun; ls packages/react-email packages/react-email/emails; ls node_modules | head -3; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json; grep -n "alembic\|downgrade" -r backend/tests | head
````
<details><summary>result, 12544 chars</summary>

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
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depend
... [10044 more characters]
````
</details>

I've read the graph and code and settled the design. Next I'm checking the email template tooling, then writing the spec nodes before the code.


**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/ui/Layout.tsx package.json; ls ~/.bun/install/cache 2>/dev/null | head; git status --short; timeout 90 bun install --frozen-lockfile 2>&1 | tail -5; git status --short
````
<details><summary>result, 2993 chars</summary>

````
import {
  Body,
  Column,
  Container,
  Head,
  Hr,
  Html,
  Preview,
  Row,
  Section,
  Text,
} from "@react-email/components"

type LayoutProps = React.PropsWithChildren & {
  title: string
  project_name: string
  preview?: string
}

export const Layout = ({
  project_name,
  title,
  preview,
  children,
}: LayoutProps) => {
  return (
    <Html lang="en" dir="ltr">
      <Head>
        <title>{title}</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </Head>
      {preview ? <Preview>{preview}</Preview> : null}
      <Body style={bodyStyle}>
        <Container style={containerStyle}>
          <Row>
            <Column style={contentStyle}>
              <Section>
                <Hr style={brandRuleStyle} />
                <Text style={brandStyle}>{project_name}</Text>
              </Section>
              <Section>{children}</Section>
              <Hr style={footerRuleStyle} />
              <Section>
                <Text style={footerStyle}>
                  © {new Date().getFullYear()} {project_name}. All rights
                  reserved.
                </Text>
              </Section>
            </Column>
          </Row>
        </Container>
      </Body>
    </Html>
  )
}

const fontFamily =
  '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'

const bodyStyle = {
  backgroundColor: "#f4f7f6",
  color: "#1e293b",
  fontFamily,
  margin: "0",
  padding: "32px 12px",
}

const containerStyle = {
  backgroundColor: "#ffffff",
  border: "1px solid #dce7e5",
  borderRadius: "8px",
  boxSizing: "border-box" as const,
  margin: "0 auto",
  maxWidth: "560px",
  width: "100%",
}

const contentStyle = {
  padding: "40px 36px 32px",
}

const brandRuleStyle = {
  border: "0",
  borderTop: "3px solid #00897b",
  margin: "0 0 16px",
  width: "32px",
}

const brandStyle = {
  color: "#334155",
  fontSize: "13px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "20px",
  margin: "0 0 32px",
  textTransform: "uppercase" as const,
}

const footerRuleStyle = {
  border: "0",
  borderTop: "1px solid #dce7e5",
  margin: "36px 0 18px",
  width: "100%",
}

const footerStyle = {
  color: "#64748b",
  fontSize: "12px",
  lineHeight: "20px",
  margin: "0",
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
 
... [493 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/g.sh <<'EOF'
set -e
T='cd backend && pytest tests/api/routes/test_item_comments.py'
ursus new feature COMMENTS --title "Comments on items" --description "People an item belongs to or is shared with discuss it at the item. Backend only; all paths are below /api/v1." --parent APP
ursus new feature NOTIFY --title "Mail settings" --description "What people can do about the mail they get from us." --parent APP

ursus new policy POL-COMMENT-PRIVACY --title "Superusers learn nothing about other people's comments" --severity hard --link constrains:APP \
 --statement "Superusers look after accounts and items, but what people write to each other is none of their business; the privacy statement promises it. A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. This holds for every answer and mail that exists or will be added, including lists, counts, histories and error codes. Asking for such comments, or trying to write or remove one, is 403 \`Not enough permissions\`." \
 --verification "$T -k 'superuser or history'" --assert "a superuser who neither owns the item nor has a share gets 403 on list, add and delete, also for an unknown comment id and on an archived item" --assert "their history of the item shows no comment events and does not count them" --assert "they get no mail about a comment, also after having commented while the item was shared with them"

ursus new policy POL-MAIL --title "Rules for every mail" --severity hard --link constrains:APP \
 --statement "Every mail we send, now or later, follows these rules. Someone who switched \`email_notifications\` off gets no mail from us any more, whatever the occasion, except about their account itself (new account, forgotten password). Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence \`You can switch these mails off in your settings.\`; the mails about the account itself do not carry it." \
 --verification "cd backend && pytest tests/api/routes/test_notifications.py tests/api/routes/test_item_comments.py -k mail" --assert "share, comment and test mails are not sent to someone who switched them off" --assert "new account and password recovery mails are still sent to them" --assert "no share or comment mail goes to the person who acted" --assert "share, comment and test mails end with the sentence, account mails do not contain it"

ursus new data_model DM-COMMENT --title "ItemComment table" --parent COMMENTS \
 --statement "Table model \`ItemComment\` (table \`itemcomment\`): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); author_id (FK user.id, ondelete SET NULL, nullable, indexed); text (string of 2000, not null); created_at (timezone aware, not null). No ORM relationships. Comments stay when their author loses access or the account is deleted; the author's name
... [11949 more characters]
````
<details><summary>result, 2021 chars</summary>

````
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/decisions/DEC-ACCESS.json
formatted nodes/decisions/DEC-MAIL.json
formatted nodes/behaviors/MAIL-01.json
formatted nodes/domain/DOM-HISTORY.json
formatted nodes/data-models/DM-EVENT.json
formatted nodes/behaviors/HIST-02.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DOM-HISTORY, DM-EVENT, HIST-02, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, CMT-01, DEC-COMMENT-ACCESS, CMT-02, CMT-03, CMT-04, CMT-05, NOTIFY-01, NOTIFY-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 35 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
DOM-HISTORY	Item history is complete	binds 35 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 35 nodes
POL-MAIL	Rules for every mail	binds 35 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
 specgraph/graph.json                      | 65 +++++++++++++++++++++++++++++++
 specgraph/nodes/behaviors/HIST-02.json    |  2 +-
 specgraph/nodes/behaviors/MAIL-01.json    |  9 ++++-
 specgraph/nodes/data-models/DM-EVENT.json |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json |  2 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |  7 ++--
 specgraph/nodes/domain/DOM-ACCESS.json    |  2 +-
 specgraph/nodes/domain/DOM-HISTORY.json   |  4 +-
 specgraph/nodes/features/APP.json         |  4 +-
 9 files changed, 86 insertions(+), 11 deletions(-)
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /tmp/e.py <<'EOF'
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)>=1,(p,old)
    open(p,'w').write(s.replace(old,new,count))
m='backend/app/models.py'
sub(m,'from pydantic import EmailStr\n','from pydantic import EmailStr, field_validator\nfrom sqlalchemy import true\n')
sub(m,'''    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword''','''    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Only runs for a value that was sent: leaving it out is fine
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword''')
sub(m,'''    hashed_password: str
    created_at''','''    hashed_password: str
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at''')
sub(m,'''class UsersPublic(SQLModel):''','''# The caller's own account, as /users/me returns it
class UserMe(UserPublic):
    email_notifications: bool


class UsersPublic(SQLModel):''')
sub(m,'''    restored = "restored"
''','''    restored = "restored"
    commented = "commented"
    comment_removed = "comment_removed"
''')
sub(m,'''# Generic message''','''# Database model, no ORM relationships: rows are removed by database cascades
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # NULL once the person's account is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


# Properties to receive on a new comment
class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def readable(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("must not contain NUL characters")
        return value


# Properties to return via API
class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    mine: bool


class ItemCommentsPublic(SQLModel):
    data: list[ItemCommentPublic]
    count: int


# Generic message''')

c='backend/app/crud.py'
sub(c,'    ItemAction,\n','    ItemAction,\n    ItemComment,\n')
sub(c,'''def get_item_accesses(''','''def get_member_access(*, session: Session, user: 
... [13278 more characters]
````
<details><summary>result, 1906 chars</summary>

````
rendering item_comment.cjs
rendering item_shared.cjs
rendering new_account.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_comment.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/domain/DOM-HISTORY.json
 M specgraph/nodes/features/APP.json
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_comment.html
?? packages/react-email/emails/item_comment.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/CMT-05.json
?? specgraph/nodes/behaviors/NOTIFY-01.json
?? specgraph/nodes/behaviors/NOTIFY-02.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/decisions/DEC-COMMENT-ACCESS.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/NOTIFY.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; for f in item_shared test_email; do git show HEAD:backend/app/email-templates/$f.html | sed 's/></>\n</g' > /tmp/a; sed 's/></>\n</g' backend/app/email-templates/$f.html > /tmp/b; diff /tmp/a /tmp/b; done; grep -o ".\{100\}switch these.\{100\}" backend/app/email-templates/item_comment.html; cd backend; alembic revision --autogenerate -m "Add itemcomment table and user email_notifications" 2>&1 | tail -5; f=$(ls -t app/alembic/versions/*.py | head -1); echo $f; cat $f
````
<details><summary>result, 2891 chars</summary>

````
89a90
> <p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">You can switch these mails off in your settings.</p>
68a69
> <p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">You can switch these mails off in your settings.</p>
ight:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">You can switch these mails off in your settings.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbod
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemcomment'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_author_id' on '('author_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemcomment_item_id' on '('item_id',)'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.email_notifications'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py ...  done
app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
"""Add itemcomment table and user email_notifications

Revision ID: fc86abd1b9e1
Revises: 7fafc0d648fd
Create Date: 2026-12-23 23:15:12.789545

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'fc86abd1b9e1'
down_revision = '7fafc0d648fd'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemcomment',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('author_id', sa.Uuid(), nullable=True),
    sa.Column('text', sqlmodel.sql.sqltypes.AutoString(length=2000), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemcomment_author_id'), 'itemcomment', ['author_id'], unique=False)
    op.create_index(op.f('ix_itemcomment_item_id'), 'itemcomment', ['item_id'], unique=False)
    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))

... [391 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic upgrade head 2>&1 | tail -2; mkdir -p tests/scripts; cat > tests/scripts/test_migration_comments.py <<'EOF'
import uuid
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import inspect, text
from sqlmodel import Session

from app.core.db import engine

BACKEND = Path(__file__).parents[2]


def test_migration_adds_comments_and_setting_and_is_reversible(db: Session) -> None:
    # An open transaction of the test session would block the schema changes
    db.commit()
    config = Config(str(BACKEND / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND / "app" / "alembic"))
    user_id = uuid.uuid4()
    try:
        command.downgrade(config, "7fafc0d648fd")
        assert not inspect(engine).has_table("itemcomment")
        columns = {c["name"] for c in inspect(engine).get_columns("user")}
        assert "email_notifications" not in columns
        with engine.begin() as connection:
            connection.execute(
                text(
                    'INSERT INTO "user" (id, email, is_active, is_superuser,'
                    " hashed_password) VALUES (:id, :email, true, false, 'x')"
                ),
                {"id": user_id, "email": f"{user_id}@example.com"},
            )

        command.upgrade(config, "head")

        with engine.connect() as connection:
            on = connection.execute(
                text('SELECT email_notifications FROM "user" WHERE id = :id'),
                {"id": user_id},
            ).scalar_one()
            comments = connection.execute(
                text("SELECT count(*) FROM itemcomment")
            ).scalar_one()
        assert on is True
        assert comments == 0
    finally:
        command.upgrade(config, "head")
        with engine.begin() as connection:
            connection.execute(
                text('DELETE FROM "user" WHERE id = :id'), {"id": user_id}
            )
EOF
cat > tests/utils/comment.py <<'EOF'
from dataclasses import dataclass

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import Item, SharePermission, User
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user

Headers = dict[str, str]


@dataclass
class Person:
    user: User
    headers: Headers


def create_person(
    client: TestClient, db: Session, full_name: str | None = None
) -> Person:
    user = create_random_user(db)
    if full_name:
        user.full_name = full_name
        db.add(user)
        db.commit()
        db.refresh(user)
    headers = authentication_token_from_email(client=client, email=user.email, db=db)
    return Person(user=user, headers=headers)


@dataclass
class SharedItem:
    item: Item
    url: str
    owner: Person
    viewer: Person
    editor: Person


def create_shared_item(cli
... [22398 more characters]
````
<details><summary>result, 2352 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 7fafc0d648fd -> fc86abd1b9e1, Add itemcomment table and user email_notifications
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 11 warnings
tests/api/routes/test_item_comments.py: 28 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 5 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 12 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 6 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
170 passed, 254 warnings in 68.22s (0:01:08)
   - from app.api.routes import item_comments, item_shares, items, login, private, users, utils
3  + from app.api.routes import (
4  +     item_comments,
5  +     item_shares,
6  +     items,
7  +     login,
8  +     private,
9  +     users,
10 +     utils,
11 + )
12 | from app.core.config import settings
   |

Found 1 error.
[*] 1 fixable with `--fix`.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; bash scripts/format.sh >/dev/null 2>&1; bash scripts/lint.sh 2>&1 | tail -12; git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess
T='tests/api/routes/test_item_comments.py tests/api/routes/test_notifications.py'
R='app/api/routes/'
M=[
 (R+'item_comments.py','crud.get_member_access(session=session, user=current_user, item=item)','crud.get_item_access(session=session, user=current_user, item=item)'),
 (R+'item_comments.py','select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)','select(func.count()).select_from(ItemComment)'),
 (R+'item_comments.py','        .where(ItemComment.item_id == id)\n',''),
 (R+'item_comments.py','col(ItemComment.created_at), col','col(ItemComment.created_at).desc(), col'),
 (R+'item_comments.py','.offset(skip)\n','\n'),
 (R+'item_comments.py','le=100)] = 100','le=101)] = 100'),
 (R+'item_comments.py','skip: Annotated[int, Query(ge=0)]','skip: Annotated[int, Query()]'),
 (R+'item_comments.py','mine=comment.author_id == viewer.id','mine=True'),
 (R+'item_comments.py','status_code=201','status_code=200'),
 (R+'item_comments.py','    crud.check_not_archived(item)\n',''),
 (R+'item_comments.py','comment.item_id != id','False'),
 (R+'item_comments.py','access != ItemAccess.owner and comment.author_id != current_user.id','False'),
 (R+'item_comments.py','access != ItemAccess.owner and comment.author_id != current_user.id','comment.author_id != current_user.id'),
 (R+'item_comments.py','if settings.emails_enabled:','if True:'),
 (R+'item_comments.py','        except Exception:','        except KeyError:'),
 (R+'items.py','        filters.append(col(ItemEvent.action).not_in(comment_actions))','        pass'),
 (R+'items.py','    if not crud.get_member_access(session=session, user=current_user, item=item):','    if True:'),
 ('app/crud.py','    lock_item_for_change(session=session, item_id=item_id)\n    comment =','    comment ='),
 ('app/crud.py','        action=ItemAction.commented,\n    )','        action=ItemAction.changed,\n    )'),
 ('app/crud.py','        action=ItemAction.comment_removed,','        action=ItemAction.changed,'),
 ('app/crud.py','col(User.id) != author_id,',''),
 ('app/crud.py','col(User.is_active),',''),
 ('app/crud.py','col(User.email_notifications),\n    )','\n    )'),
 ('app/crud.py','if get_member_access(session=session, user=user, item=item)\n','\n'),
 ('app/crud.py','if get_member_access(session=session, user=user, item=item)\n','if get_item_access(session=session, user=user, item=item)\n'),
 ('app/crud.py','ItemEvent.item_id == item.id, ItemEvent.action','ItemEvent.action'),
 ('app/crud.py','ItemEvent.action == ItemAction.commented','ItemEvent.action != ItemAction.created'),
 ('app/models.py','max_length=2000)\n\n    @field','max_length=2001)\n\n    @field'),
 ('app/models.py','if not value.strip():','if False:'),
 ('app/models.py','        return value\n\n\n# Properties to return via API\nclass ItemComment','        re
... [1516 more characters]
````
<details><summary>result, 2214 chars</summary>

````
+ mypy app
Success: no issues found in 21 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
21 files already formatted
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/email-templates/test_email.html
 M app/models.py
 M app/utils.py
 M ../packages/react-email/emails/item_shared.tsx
 M ../packages/react-email/emails/test_email.tsx
 M ../packages/react-email/ui/Layout.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/domain/DOM-HISTORY.json
 M ../specgraph/nodes/features/APP.json
?? app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_comment.html
?? tests/api/routes/test_item_comments.py
?? tests/api/routes/test_notifications.py
?? tests/scripts/test_migration_comments.py
?? tests/utils/comment.py
?? ../packages/react-email/emails/item_comment.tsx
?? ../specgraph/nodes/behaviors/CMT-01.json
?? ../specgraph/nodes/behaviors/CMT-02.json
?? ../specgraph/nodes/behaviors/CMT-03.json
?? ../specgraph/nodes/behaviors/CMT-04.json
?? ../specgraph/nodes/behaviors/CMT-05.json
?? ../specgraph/nodes/behaviors/NOTIFY-01.json
?? ../specgraph/nodes/behaviors/NOTIFY-02.json
?? ../specgraph/nodes/data-models/DM-COMMENT.json
?? ../specgraph/nodes/decisions/DEC-COMMENT-ACCESS.json
?? ../specgraph/nodes/features/COMMENTS.json
?? ../specgraph/nodes/features/NOTIFY.json
?? ../specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? ../specgraph/nodes/policies/POL-MAIL.json
SURVIVED app/api/routes/item_comments.py 'comment.item_id != id' -> 'False'
SURVIVED app/crud.py 'ItemEvent.item_id == item.id, ItemEvent.action' -> 'ItemEvent.action'
SURVIVED app/crud.py 'ItemEvent.action == ItemAction.commented' -> 'ItemEvent.action != ItemAction.created'
43
````
</details>

The mutation run left three changes that no test noticed. I'm adding tests for them, then doing the base-revision check and the graph follow-up.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat >> tests/api/routes/test_item_comments.py <<'EOF'


def test_delete_comment_of_another_item_is_not_found_for_members(
    client: TestClient, db: Session, shared: SharedItem
) -> None:
    other = create_shared_item(client, db)
    elsewhere = comment(client, other, other.owner, "elsewhere")

    r = client.delete(
        f"{shared.url}/comments/{elsewhere}", headers=shared.viewer.headers
    )

    assert (r.status_code, r.json()) == (404, {"detail": "Comment not found"})


def test_mail_only_to_those_who_commented_on_this_item(
    client: TestClient, db: Session, shared: SharedItem, send_email: MagicMock
) -> None:
    # The editor has worked on this item and commented elsewhere, not here
    r = client.put(shared.url, headers=shared.editor.headers, json={"title": "New"})
    assert r.status_code == 200
    other = create_shared_item(client, db)
    crud.set_item_share(
        session=db,
        item_id=other.item.id,
        user_id=shared.editor.user.id,
        permission=SharePermission.view,
    )
    comment(client, other, shared.editor)
    send_email.reset_mock()

    comment(client, shared, shared.viewer)

    assert recipients(send_email) == [shared.owner.user.email]
EOF
sed -i 's/^from app.models import User$/from app.models import SharePermission, User/' tests/api/routes/test_item_comments.py
python - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index("M=[")+3; b=s.index("\nfor f,a,b in M:")
keep=[l for l in s[a:b].splitlines() if 'comment.item_id != id' in l or 'ItemEvent.' in l and 'crud.py' in l]
open('/tmp/mut2.py','w').write(s[:a]+"\n"+"\n".join(keep)+"\n]"+s[b:])
EOF
pytest -q -p no:warnings 2>&1 | tail -3; python /tmp/mut2.py
# base revision: new tests against old source
git stash push -q -- app ':!app/alembic' && { pytest -q -p no:warnings tests/api/routes/test_item_comments.py tests/api/routes/test_notifications.py 2>&1 | tail -6; }; mv app/api/routes/item_comments.py /tmp/ic.bak 2>/dev/null; git stash list; git status --short app
````
<details><summary>result, 888 chars</summary>

````
=========================== short test summary info ============================
FAILED tests/api/routes/test_notifications.py::test_share_with_oneself_sends_nothing
1 failed, 171 passed in 82.48s (0:01:22)
done 3
ERROR tests/api/routes/test_item_comments.py::test_mail_names_item_and_author_only
ERROR tests/api/routes/test_item_comments.py::test_mail_failure_does_not_fail_the_comment
ERROR tests/api/routes/test_item_comments.py::test_mail_not_sent_when_not_configured
ERROR tests/api/routes/test_item_comments.py::test_delete_comment_of_another_item_is_not_found_for_members
ERROR tests/api/routes/test_item_comments.py::test_mail_only_to_those_who_commented_on_this_item
5 failed, 1 passed, 29 errors in 4.51s
stash@{0}: WIP on main: b4a019e Add archiving of items
?? app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
?? app/email-templates/item_comment.html
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; mv /tmp/ic.bak app/api/routes/item_comments.py; git stash pop -q; git stash list; git status --short app; pytest -q -p no:warnings tests/api/routes/test_notifications.py 2>&1 | tail -30; for i in 1 2; do pytest -q -p no:warnings 2>&1 | tail -3; done
````
<details><summary>result, 12232 chars</summary>

````
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/email-templates/test_email.html
 M app/models.py
 M app/utils.py
?? app/alembic/versions/fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_comment.html
        admin: User,
    ) -> None:
        share(client, db, superuser_token_headers, admin.email)
>       send_email.assert_not_called()

tests/api/routes/test_notifications.py:119: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <MagicMock id='139748456755088'>

    def assert_not_called(self):
        """assert that the mock was never called.
        """
        if self.call_count != 0:
            msg = ("Expected '%s' to not have been called. Called %s times.%s"
                   % (self._mock_name or 'mock',
                      self.call_count,
                      self._calls_repr()))
>           raise AssertionError(msg)
E           AssertionError: Expected 'mock' to not have been called. Called 1 times.
E           Calls: [call(email_to='admin@example.com', subject='Full Stack FastAPI Project - admin shared "maddelvvzeypmkialiwxmupikewsaypm" with you', html_content='<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>Full Stack FastAPI Project - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on Full Stack FastAPI Project<div>\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\u200f\ufeff\xa0\u200c\u200b\u200d\u200e\
... [9732 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git diff app/api/routes/item_shares.py app/api/routes/utils.py
````
<details><summary>result, 2155 chars</summary>

````
diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
index d164a2d..a434326 100644
--- a/backend/app/api/routes/item_shares.py
+++ b/backend/app/api/routes/item_shares.py
@@ -85,6 +85,7 @@ def create_item_share(
         permission=share_in.permission,
     )
     item_title = item.title
+    wants_mail = recipient.email_notifications
     shared_by = crud.display_name(current_user)
 
     is_new = crud.set_item_share(
@@ -94,7 +95,7 @@ def create_item_share(
         permission=share_public.permission,
         actor_id=current_user.id,
     )
-    if is_new and settings.emails_enabled:
+    if is_new and wants_mail and settings.emails_enabled:
         background_tasks.add_task(
             send_item_shared_email,
             email_to=share_public.email,
diff --git a/backend/app/api/routes/utils.py b/backend/app/api/routes/utils.py
index fc09341..1659ee8 100644
--- a/backend/app/api/routes/utils.py
+++ b/backend/app/api/routes/utils.py
@@ -1,8 +1,9 @@
 from fastapi import APIRouter, Depends
 from pydantic.networks import EmailStr
+from sqlmodel import col, func, select
 
-from app.api.deps import get_current_active_superuser
-from app.models import Message
+from app.api.deps import SessionDep, get_current_active_superuser
+from app.models import Message, User
 from app.utils import generate_test_email, send_email
 
 router = APIRouter(prefix="/utils", tags=["utils"])
@@ -13,10 +14,18 @@ router = APIRouter(prefix="/utils", tags=["utils"])
     dependencies=[Depends(get_current_active_superuser)],
     status_code=201,
 )
-def test_email(email_to: EmailStr) -> Message:
+def test_email(session: SessionDep, email_to: EmailStr) -> Message:
     """
     Test emails.
     """
+    switched_off = select(User.id).where(
+        func.lower(User.email) == email_to.lower(),
+        col(User.email_notifications).is_(False),
+    )
+    if session.exec(switched_off).first():
+        return Message(
+            message="Test email not sent: this person has switched mails off"
+        )
     email_data = generate_test_email(email_to=email_to)
     send_email(
         email_to=email_to,
````
</details>

The failing test exposed my own slip: the 580 s limit killed the mutation script partway, leaving one mutated line in `item_shares.py`. I'm restoring it and running the mutations that never ran.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/    wants_mail = recipient.email_notifications$/    wants_mail = recipient.email_notifications and recipient.id != current_user.id/' app/api/routes/item_shares.py; grep -n "wants_mail =" app/api/routes/item_shares.py
python - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index("M=[")+3; b=s.index("\nfor f,a,b in M:")
lines=s[a:b].strip('\n').rstrip(']').splitlines()
i=next(n for n,l in enumerate(lines) if "' and recipient.id != current_user.id'" in l)
open('/tmp/mut3.py','w').write(s[:a]+"\n"+"\n".join(lines[i:])+"\n]"+s[b:])
EOF
timeout 560 python /tmp/mut3.py; git diff --stat; pytest -q -p no:warnings 2>&1 | tail -3
````
<details><summary>result, 1612 chars</summary>

````
88:    wants_mail = recipient.email_notifications and recipient.id != current_user.id
done 9
 backend/app/api/main.py                      | 11 +++-
 backend/app/api/routes/item_shares.py        |  3 +-
 backend/app/api/routes/items.py              | 12 +++--
 backend/app/api/routes/users.py              | 14 +++--
 backend/app/api/routes/utils.py              | 15 ++++--
 backend/app/crud.py                          | 79 +++++++++++++++++++++++++++-
 backend/app/email-templates/item_shared.html |  2 +-
 backend/app/email-templates/test_email.html  |  2 +-
 backend/app/models.py                        | 67 ++++++++++++++++++++++-
 backend/app/utils.py                         | 20 +++++++
 packages/react-email/emails/item_shared.tsx  |  1 +
 packages/react-email/emails/test_email.tsx   |  1 +
 packages/react-email/ui/Layout.tsx           |  8 +++
 specgraph/graph.json                         | 65 +++++++++++++++++++++++
 specgraph/nodes/behaviors/HIST-02.json       |  2 +-
 specgraph/nodes/behaviors/MAIL-01.json       |  9 +++-
 specgraph/nodes/data-models/DM-EVENT.json    |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json    |  2 +-
 specgraph/nodes/decisions/DEC-MAIL.json      |  7 +--
 specgraph/nodes/domain/DOM-ACCESS.json       |  2 +-
 specgraph/nodes/domain/DOM-HISTORY.json      |  4 +-
 specgraph/nodes/features/APP.json            |  4 +-
 22 files changed, 304 insertions(+), 28 deletions(-)
........................................................................ [ 83%]
............................                                             [100%]
172 passed in 92.58s (0:01:32)
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; cat >> backend/tests/api/routes/test_item_comments.py <<'EOF'


def test_delete_item_takes_its_comments(
    client: TestClient, db: Session, shared: SharedItem
) -> None:
    comment(client, shared, shared.viewer)
    statement = select(ItemComment).where(ItemComment.item_id == shared.item.id)
    r = client.delete(shared.url, headers=shared.owner.headers)

    assert r.status_code == 200
    db.expire_all()
    assert db.exec(statement).all() == []
EOF
cd backend; sed -i 's/^from sqlmodel import Session$/from sqlmodel import Session, select/; s/^from app.models import SharePermission, User$/from app.models import ItemComment, SharePermission, User/' tests/api/routes/test_item_comments.py; cd ..
python - <<'EOF'
import json,glob
def load(i):
    p=glob.glob(f'specgraph/nodes/*/{i}.json')[0]; return p,json.load(open(p))
def save(p,d): json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
T='cd backend && pytest tests/api/routes/test_item_comments.py'
p,d=load('CMT-02'); d['verification'][0]['command']=T+" -k 'list or superuser or strangers or archived'"; save(p,d)
p,d=load('POL-MAIL'); d['verification'][0]['command']="cd backend && pytest tests/api/routes/test_notifications.py tests/api/routes/test_item_comments.py"; save(p,d)
p,d=load('DM-COMMENT'); d['verification'].append({"command":T+" -k 'former or takes_its_comments'","asserts":["comments stay, unnamed, when the author's account is deleted","they go with their item"]}); save(p,d)
for i,k,a in [('POL-NEW-API',"paging or add",["comments: limit 100 is served, 101 is 422; a new comment is 201"]),
              ('DOM-ARCHIVE',"archived",["no comment can be added or removed on an archived item, by owner, author or superuser"]),
              ('DOM-HISTORY',"history or delete_only",["adding and removing a comment is recorded, a refused removal is not","someone who does not take part in the comments sees and counts no comment events"])]:
    p,d=load(i)
    if i=='DOM-HISTORY': k="history or delete_only or superuser"
    d['verification'].append({"command":T+f" -k '{k}'","asserts":a}); save(p,d)
EOF
ursus fmt; ursus check --strict; ursus affected --since HEAD
ursus context COMMENTS DM-COMMENT CMT-01 CMT-02 CMT-03 CMT-04 CMT-05 NOTIFY-01 NOTIFY-02 MAIL-01 HIST-02 --checks
````
<details><summary>result, 6664 chars</summary>

````
formatted nodes/policies/POL-NEW-API.json
formatted nodes/domain/DOM-HISTORY.json
formatted nodes/domain/DOM-ARCHIVE.json
formatted nodes/policies/POL-MAIL.json
formatted nodes/data-models/DM-COMMENT.json
formatted nodes/behaviors/CMT-02.json
6 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DOM-HISTORY, DM-EVENT, HIST-02, COMMENTS, NOTIFY, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, CMT-01, DEC-COMMENT-ACCESS, CMT-02, CMT-03, CMT-04, CMT-05, NOTIFY-01, NOTIFY-02
Changed, but not in what they say: APP, POL-NEW-API, DOM-ARCHIVE

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 35 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
DOM-HISTORY	Item history is complete	binds 35 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 35 nodes
POL-MAIL	Rules for every mail	binds 35 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd backend && alembic upgrade head && alembic check
  for DM-COMMENT
cd backend && pytest tests/api/routes/test_item_comments.py -k 'former or takes_its_comments'
  for DM-COMMENT
  - comments stay, unnamed, when the author's account is deleted
  - they go with their item
cd backend && pytest tests/scripts/test_migration_comments.py && alembic check
  for CMT-01
  - after downgrade to 7fafc0d648fd the table and the column are gone
  - an account that existed before the upgrade has email_notifications true
  - itemcomment is empty after the upgrade
cd backend && pytest tests/api/routes/test_item_comments.py -k 'list or superuser or strangers or archived'
  for CMT-02
  - owner, view and edit get the item's comments only, oldest first, with all five fields
  - count ignores skip and limit
  - limit 100 is served, 101 and negative values are 422
  - unknown item 404, stranger 403
  - a deleted or deactivated author shows as Former member
  - archived items' comments are readable
cd backend && pytest tests/api/routes/test_i
... [4164 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json
p='specgraph/nodes/behaviors/HIST-02.json'
d=json.load(open(p))
d['verification'].append({"command":"cd backend && pytest tests/api/routes/test_item_comments.py::test_superuser_learns_nothing","asserts":["count is the number of events the caller may see"]})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
EOF
ursus fmt; ursus fmt --check && ursus check --strict
ursus context COMMENTS DM-COMMENT CMT-01 CMT-02 CMT-03 CMT-04 CMT-05 NOTIFY-01 NOTIFY-02 MAIL-01 HIST-02 --checks | python -c '
import sys,json,subprocess
for l in sys.stdin.read().splitlines():
    if l.startswith("cd backend"): c=l
    elif l.startswith("{"): d=json.loads(l); c="cd "+d["cwd"]+" && "+d["command"]
    else: continue
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: print("FAIL",c,r.stdout[-1500:])
    else: print("ok",c[:110])
'
ursus context CMT-02 CMT-03 CMT-04 CMT-05 NOTIFY-01 NOTIFY-02 MAIL-01 DM-COMMENT | grep -c . ; ursus context CMT-04 CMT-05 | head -30
````
<details><summary>result, 6910 chars</summary>

````
formatted nodes/behaviors/HIST-02.json
1 file(s) changed
ok: 0 error(s), 0 warning(s)
ok cd backend && alembic upgrade head && alembic check
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'former or takes_its_comments'
ok cd backend && pytest tests/scripts/test_migration_comments.py && alembic check
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'list or superuser or strangers or archived'
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'add or history or superuser or archived'
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'delete or history or superuser or archived'
ok cd backend && pytest tests/api/routes/test_item_comments.py -k mail
ok cd backend && pytest tests/api/routes/test_notifications.py -k setting
ok cd backend && pytest tests/api/routes/test_notifications.py -k test_email
ok cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api
ok cd backend && pytest tests/api/routes/test_notifications.py -k share
ok cd backend && pytest tests/api/routes/test_item_history.py::test_history_access tests/api/routes/test_item_his
ok cd backend && pytest tests/api/routes/test_item_comments.py::test_superuser_learns_nothing
ok cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check
ok cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py
ok cd backend && pytest tests/api/routes/test_item_archive.py
ok cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share
ok cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_shares.py::test_share_email_sen
ok cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'paging or add'
ok cd backend && pytest tests/api/routes/test_item_history.py tests/api/routes/test_item_archive.py
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'history or delete_only or superuser'
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'archived'
ok cd backend && pytest tests/api/routes/test_item_comments.py -k 'superuser or history'
ok cd backend && pytest tests/api/routes/test_notifications.py tests/api/routes/test_item_comments.py
102
# CMT-04 [behavior]: Remove a comment

When a person who takes part in the item's comments calls DELETE /items/{i
... [4410 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; timeout 60 bunx biome check --no-errors-on-unmatched emails ui 2>&1 | tail -15; cd ../..; ls .git/hooks | grep -v sample; git status --short | grep -v "specgraph\|backend" 
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. DOM-ACCESS (guess, major).** The graph gives superusers `owner` access to every item and lets only the owner side do anything "whatever else is added to items"; view "may only read". Comments need the opposite on both counts. Wanted: a rule that already says who decides. Did: added the exception for comments to DOM-ACCESS and a separate `get_member_access` (DEC-COMMENT-ACCESS).
- **Request vs. DOM-HISTORY (guess, major).** Every operation on an item must be in its history, and superusers read every history, so recording comments would tell them there are some. Did: recorded them, but show and count them only for people who take part in the comments.
- **`ursus context --checks` output (minor).** Commands come in two forms, plain shell lines and `{"command":..,"cwd":..}` JSON. Wanted one runnable form. Did: wrote a small script that handles both.
- **Command time limit (minor).** A mutation run of about 40 full test runs hit the 10 minute limit and was killed with one source line still mutated; `-x` runs take longer than I assumed. The tests showed it; I restored the line and ran the remaining mutations.
EOF
````
<details><summary>result, 221 chars</summary>

````
Checked 10 files in 5ms. No fixes applied.
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
?? packages/react-email/emails/item_comment.tsx
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A; git status --short | grep -v "^[AM] " ; cat > /tmp/msg <<'EOF'
Add comments on items and a setting to switch mails off

Comments are listed, added and removed below /items/{id}/comments. Superusers
learn nothing about comments on items that are neither theirs nor shared with
them. The owner and earlier commenters get a mail about a new comment. People
switch mails off with email_notifications in /users/me. New migration
fc86abd1b9e1.

Open decisions:
- DOM-ACCESS changed. Old: "up to owner (the owner and superusers), whatever else is added to items. view may only read." New: comments are excepted (owner and everyone shared with, view included, read, write and remove their own; the item's owner removes any; superusers nothing beyond this); "Apart from comments, view may only read." Alternative: none that keeps the request. (DOM-ACCESS, DEC-COMMENT-ACCESS)
- DOM-HISTORY changed: comments are recorded (commented, comment_removed) but shown and counted only for those who take part; alternative: not recording them. HIST-02 now counts the events the caller may see. (DOM-HISTORY, HIST-02)
- A superuser can still share an item with themselves and then reads its comments, as "shared with them" says; the share shows in the history. Alternative: refuse self-sharing. (POL-COMMENT-PRIVACY)
- Archived items: comments can be read, not added or removed (409); alternative: keep discussing. (CMT-03, CMT-04)
- Comments of deleted accounts stay as "Former member"; alternative: delete them with the account. (DM-COMMENT)
- Deleting one's comment does not end the mails to its author; alternative: only authors of remaining comments. (CMT-05)
- No mail to deactivated accounts. (CMT-05)
- Comment text is stored as sent; NUL characters are refused. (CMT-03)
- email_notifications appears only in /users/me and only the person changes it; alternative: in every account answer. (NOTIFY-01)
- The superuser's test mail is not sent to someone who switched off (answer says so), and carries the sentence; sent to their own address if their mails are on. (NOTIFY-02)
- A superuser sharing an item with themselves gets no share mail. (MAIL-01)
EOF
git commit -q -F /tmp/msg; git status --short; ursus sync --code backend/app packages/react-email 2>&1 | tail -8; git log --oneline | head -2
````
<details><summary>result, 140 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
9a3c9c4 Add comments on items and a setting to switch mails off
b4a019e Add archiving of items
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings 2>&1 | tail -2; git status --short
````
<details><summary>result, 100 chars</summary>

````
.............................                                            [100%]
173 passed in 49.90s
````
</details>

Comments and the mail setting are built and committed as one commit (`9a3c9c4`); a last full test run just passed, so here is the summary.

**What I built**
- **Comments:** you can list, add and delete them at `/items/{id}/comments`, with the permissions you described. The new migration gives all existing accounts `email_notifications = true`.
- **Privacy:** a superuser who neither owns an item nor has it shared with them gets 403 on its comments. They also see no comment entries in its history and get no comment mails.
- **Mail:** the owner and earlier commenters are told about a new comment. The setting also applies to share mails and the test mail, and these now end with your sentence. Account mails are unchanged.
- **Spec graph:** updated with the new behaviour and the rules for comment privacy and mail.

**Please check this one:** a superuser can still share any item with themselves and then read its comments. That follows "unless … shared with them", and the share shows in the item's history. If your privacy statement is meant to rule this out, self-sharing by superusers should be refused.

**Other decisions I made for you**
- **Access rules:** the existing rules gave superusers full rights on every item and let view-only users only read. I made comments an exception to both.
- **History:** adding and removing comments is recorded, but only people who can see the comments see those entries.
- **Archived items:** comments can be read, but not added or removed (409).
- **Deleted accounts:** their comments stay, shown as "Former member".
- **Who gets mail:** deleting your own comment does not stop later mails about that item. Deactivated accounts get none.
- **Self-sharing mail:** a superuser who shares an item with themselves no longer gets a mail about it.
- **Test mail:** it is not sent to someone who switched mails off, and the response says so.
- **The setting:** it appears only in `/users/me`, and only the person themselves can change it.
- **Text:** comments are stored exactly as sent. NUL characters are rejected with 422.

The commit message lists these with the alternatives.

**Checks**
- `pytest`: 173 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`, including a downgrade and upgrade test of the migration: passed.
- `ursus check --strict`: no errors or warnings. `ursus sync`: ok.
- Biome on the email templates: clean.
- I deliberately broke the code line by line to see that the tests notice. Three changes slipped through at first, and I added tests for them.

I also edited the email template sources in `packages/react-email` and re-exported the HTML. I left `frontend/` untouched. The work log is in `/work/handoff/worklog.md`.
