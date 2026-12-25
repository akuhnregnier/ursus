# 1 / s3


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls -a . specgraph backend .claude/skills /opt/ursus/docs /work/handoff && cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1043 chars</summary>

````
Exit code 1
47aff6f Add archiving of items
e048aeb Add item history and show names instead of email addresses
a532044 Initial commit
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
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15673 chars</summary>

````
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
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and 
... [13173 more characters]
````
</details>

**3. Bash** 
````
ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 20617 chars</summary>

````
# Nodes

APP [feature]: Items product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Look into the archive
    DM-ARCHIVE [data_model]: Archive time of an item
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: Item history storage
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to who has a share are recorded
    HIST-04 [behavior]: Deleting an account records the end of its shares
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
  USERS [feature]: User accounts
    USER-01 [behavior]: User administration shows no address

# Rules that bind them

## POL-NAMES [policy, hard]: Nobody is shown another person's email address

Nobody is ever shown somebody else's email address, in an API answer or a mail, superusers included, whatever exists now or is added later. The one exception is the list of an item's shares (GET /items/{id}/shares). Wherever else a person is shown to others, they appear by their 
... [18117 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && git ls-files app tests scripts; cat pyproject.toml; cat ../.pre-commit-config.yaml
````
<details><summary>result, 6227 chars</summary>

````
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/a4f1c9d27e35_add_item_archived_at.py
app/alembic/versions/bb130f42c1d3_add_itemevent_table.py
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
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_names.py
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
    "ruff<1.0.0,>
... [3727 more characters]
````
</details>

**5. Bash** 
````
cat app/models.py app/crud.py app/utils.py
````
<details><summary>result, 20878 chars</summary>

````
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


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    # None when the account is somebody else's than the caller's
    email: EmailStr | None = Field(default=None, max_length=255)  # type: ignore[assignment]  # ty: ignore[incompatible-attribute-override]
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
    pa
... [18378 more characters]
````
</details>

**6. Bash** 
````
cat app/api/routes/{items,item_shares,users,login,utils,private}.py app/api/deps.py app/api/main.py app/email-templates/item_shared.html
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tool-results/b2at5lkxj.txt

Preview (first 2KB):
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you. Archived items are
    listed only with `archived=true`, and then instead of the others.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context DOM-ACCESS DEC-ACCESS DEC-MAIL MAIL-01 MAIL-02 ITEM-04 DATA-02 HIST-04 USER-01 MANAGE-05 POL-NAMES --checks | head -400; cat backend/tests/conftest.py backend/tests/utils/*.py; head -80 backend/tests/api/routes/test_item_shares.py; cat backend/app/alembic/versions/a4f1c9d27e35_add_item_archived_at.py
````
<details><summary>result, 10297 chars</summary>

````
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer's address is in neither subject nor body
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured  # MAIL-02
  - first: send_email patched to raise
  - second: SMTP_HOST patched to None, send_email not called
cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field  # ITEM-04
  - owner gets owner from POST, GET one, PUT and list
  - a recipient gets view/edit from GET one and list
  - a superuser gets owner on another user's item
cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account  # DATA-02
  - each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows
  - recipient test also finds the item still there
cd backend && pytest tests/api/routes/test_item_history.py -k 'deleted_account or deactivat'  # HIST-04
  - unshared on each item shared with the deleted account, for both delete paths
  - deactivation records nothing
cd backend && pytest tests/api/routes/test_names.py  # USER-01, POL-NAMES
  - email null and shown name for others in list, read and change
  - own account keeps email and stored name
  - a typed address is repeated
  - saving the shown name back does not overwrite the stored name
  - full name, else the part before @, else Former member for deactivated accounts
  - no address of another person in user answers and share mails
cd bac
... [7797 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tool-results/b2at5lkxj.txt"
}
````
<details><summary>result, 37668 chars</summary>

````
1	import uuid
2	from typing import Annotated, Any, Literal
3	
4	from fastapi import APIRouter, HTTPException, Query
5	from sqlalchemy import ColumnElement
6	from sqlmodel import col, exists, func, or_, select
7	
8	from app import crud
9	from app.api.deps import CurrentUser, SessionDep
10	from app.models import (
11	    Item,
12	    ItemAccess,
13	    ItemCreate,
14	    ItemEvent,
15	    ItemEventPublic,
16	    ItemEventsPublic,
17	    ItemPublic,
18	    ItemShare,
19	    ItemsPublic,
20	    ItemUpdate,
21	    Message,
22	    User,
23	)
24	
25	router = APIRouter(prefix="/items", tags=["items"])
26	
27	
28	def to_public(item: Item, access: ItemAccess) -> ItemPublic:
29	    return ItemPublic.model_validate(item, update={"access": access})
30	
31	
32	@router.get("/", response_model=ItemsPublic)
33	def read_items(
34	    session: SessionDep,
35	    current_user: CurrentUser,
36	    skip: int = 0,
37	    limit: int = 100,
38	    scope: Literal["shared", "all"] | None = None,
39	    archived: bool = False,
40	) -> Any:
41	    """
42	    Retrieve items.
43	
44	    Without `scope`: own items (superusers: all items). `shared`: items shared
45	    with you. `all`: own items and items shared with you. Archived items are
46	    listed only with `archived=true`, and then instead of the others.
47	    """
48	
49	    is_own = col(Item.owner_id) == current_user.id
50	    is_shared_with_me = exists().where(
51	        col(ItemShare.item_id) == col(Item.id),
52	        col(ItemShare.user_id) == current_user.id,
53	    )
54	    filters: list[ColumnElement[bool]] = []
55	    if scope == "shared":
56	        filters = [is_shared_with_me, ~is_own]
57	    elif scope == "all":
58	        filters = [or_(is_own, is_shared_with_me)]
59	    elif not current_user.is_superuser:
60	        filters = [is_own]
61	    is_archived = col(Item.archived_at).is_not(None)
62	    filters.append(is_archived if archived else ~is_archived)
63	
64	    count_statement = select(func.count()).select_from(Item).where(*filters)
65	    count = session.exec(count_statement).one()
66	    statement = (
67	        select(Item)
68	        .where(*filters)
69	        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
70	        .offset(skip)
71	        .limit(limit)
72	    )
73	    items = session.exec(statement).all()
74	
75	    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
76	    # An item whose share was removed since the page was read is dropped
77	    items_publi
... [35168 more characters]
````
</details>

**9. Bash** 
````
for f in backend/app/email-templates/{item_shared,new_account,reset_password,test_email}.html; do echo "== $f"; grep -v '^\s*<\(!--\|style\|meta\)' $f | grep -E '{{|mj-|<div|</body>' | cut -c1-300 | head -30; done; ls packages backend/app/email-templates; grep -rn "email" backend/tests/api/routes/test_users.py | grep -in "patch\|send" | head; cat .env | grep -i 'mail\|smtp' ; cat /opt/ursus/docs/constraints.md
````
<details><summary>result, 7070 chars</summary>

````
== backend/app/email-templates/item_shared.html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta na
== backend/app/email-templates/new_account.html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta na
== backend/app/email-templates/reset_password.html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta na
== backend/app/email-templates/test_email.html
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta na
backend/app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html

packages:
react-email
5:41:        patch("app.utils.send_email", return_value=None),
# Emails
SMTP_HOST=localhost
EMAILS_FROM_EMAIL=info@example.com
SMTP_TLS=False
SMTP_PORT=1025
# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N
... [4570 more characters]
````
</details>

**10. Bash** 
````
ursus context DM-EVENT HIST-01 HIST-02 HIST-04 DM-SHARE DATA-02 MAIL-01 MAIL-02 MANAGE-01 SHARE-MAIL USERS; ursus show DOM-ACCESS DEC-ACCESS DEC-MAIL POL-CONTENT-ONLY USER-01; ursus show APP USERS; ls packages/react-email packages/react-email/*; head -c 3000 packages/react-email/emails/item*shared*.tsx; grep -rn "history\|permission_changed" frontend/src --include=*.tsx | head
````
<details><summary>result, 21492 chars</summary>

````
# DM-EVENT [data_model]: Item history storage

One row per event: the item, who did it, the action (created, changed, shared, permission_changed, unshared, archived, restored) and when. The rows go when the item is deleted. When the account of the person who did it is deleted the row stays, without a person. Items that existed before the history was introduced have none: nothing is backfilled.

Rules: the shared ones
In: HISTORY

# HIST-01 [behavior]: Read an item's history

When somebody who can open an item (owner, superuser, edit or view) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item, newest first; `by` is the person's name, `at` the time.
Constraints:
- skip (default 0) and limit (default 100); count is the number of all events of the item. A negative skip or limit is refused with 422.
- Unknown item 404, no access 403, as DOM-ACCESS says.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Implements: DOM-ACCESS
Depends on: DM-EVENT

# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created, its history gets `created`; when a request changes its title or description, `changed`; by the caller.
Constraints:
- A save that leaves every value as it was, also with an empty body, records nothing. A refused request records nothing.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# HIST-04 [behavior]: Deleting an account records the end of its shares

When an account is deleted (by its user or a superuser), every item of somebody else that it had a share on gets `unshared`, by whoever deleted it.
Constraints:
- A person who deleted their own account appears as `Former member`. Deactivating an account removes no share and is not an event of any item.

Rules: the shared ones
In: HISTORY
Depends on: DATA-02, DM-EVENT

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
Constraints:
- Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without 
... [18992 more characters]
````
</details>

I've read the code and the graph, and I'm working out where the request collides with existing rules before writing the new spec nodes.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email && cat ui/Layout.tsx package.json; which bun; ls ../../node_modules/.bin/email ../../node_modules/@react-email 2>&1 | head; grep -rn "permission_changed\|\.action" ../../frontend/src --include=*.tsx | head -3
````
<details><summary>result, 3076 chars</summary>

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
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-
... [576 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/graph.sh <<'EOF'
set -e
T=tests/api/routes/test_item_comments.py
M=tests/api/routes/test_mail_settings.py
ursus new feature COMMENTS --parent APP --title "Comments on items" --text "People discuss an item at the item: everybody it belongs to or is shared with reads and writes comments there and is told of new ones by mail."

ursus new policy POL-COMMENT-PRIVACY --title "Comments are none of a superuser's business" --severity hard \
  --text "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them, in whatever exists now or is added later: what concerns the comments of such an item is refused with 403, and no other answer and no mail to them shows that there are any. The privacy statement promises this to users." \
  --verification "cd backend && pytest $T -k superuser" --assert "read, add and remove give 403 for a superuser without the item or a share, also for an unknown comment id and an archived item, and change nothing" --assert "the history they read has no comment events, neither in data nor in count" --assert "no comment mail after their share ended" --assert "with a share or as owner they are treated like anyone else"

ursus new policy POL-MAIL --title "Mails can be switched off and are never about one's own doing" --severity hard \
  --text "Somebody who has switched email_notifications off gets no mail from the product, whatever the occasion, except about their account itself (new account, forgotten password). Nobody gets a mail about something they did themselves. Every mail that can be switched off ends with the sentence \`You can switch these mails off in your settings.\` This holds for every mail that exists now or is added later." \
  --constraint "Whether a mail about what somebody did goes to a person is decided by one function, crud.wants_mail_about." \
  --verification "cd backend && pytest $M" --assert "share, comment and test mails skip people who switched them off" --assert "new account and password recovery mails are sent nevertheless and lack the sentence" --assert "no share or comment mail to whoever did it" --assert "share, comment and test mails end with the sentence"

ursus new data_model DM-COMMENT --parent COMMENTS --title "Comment storage" \
  --text "One row per comment (table itemcomment): the item, the author, the text (at most 2000 characters) and when. The rows go when the item is deleted. When the author's account is deleted the comment stays, without an author." \
  --constraint "The migration that adds the table is reversible; downgrading also removes the comment events from the history." \
  --verification "cd backend && alembic downgrade a4f1c9d27e35 && alembic upgrade head && alembic check && pytest $T -k 'deleted_item or deleted_account'" --assert "downgrade and upgrade succeed and the models match the schema" --assert "comments disappear with the item"
... [7687 more characters]
````
<details><summary>result, 2500 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/policies/POL-MAIL.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/COMM-01.json
created nodes/behaviors/COMM-02.json
created nodes/behaviors/COMM-03.json
created nodes/behaviors/COMM-04.json
created nodes/behaviors/HIST-05.json
created nodes/behaviors/USER-02.json
linked
linked
linked
linked
edited
edited
edited
edited
edited
edited
edited
Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>             Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or description, whichever the node has. `-` reads it from stdin. The constraints stay as they are [aliases: --expectation, --statement, --description]
      --replace <OLD> <NEW>       Replace a passage that stands exactly once in the title, text, constraints, checks (the command, or the description or steps of one done by hand, and the asserts) and rationale (repeatable). `- TEXT` is a constraint or assert that starts with TEXT
      --constraint <RULE>         Add a rule for this node alone (repeatable)
      --drop-constraint <TEXT>    Drop the constraint that contains TEXT (repeatable)
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries that are new
      --assert <PROPERTY>         A property that the --verification before it must prove, without one: the node's only check (repeatable)
      --drop-verification <TEXT>  Drop the check whose command is or contains TEXT, with its asserts (repeatable). To change a command and keep the asserts: --replace. The last check needs a --verification that replaces it
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable)
      --category <CATEGORY>       
      --severity <SEVERITY>       
      --rationale <RATIONALE>     
  -h, --help                      Print help
````
</details>

**13. Bash** 
````
ursus unlink COMM-04 depends_on POL-MAIL
ursus edit DEC-MAIL --title "Notification mails are sent in the background and may fail silently" --text - <<'EOF'
After the change is committed, the route of a share or a comment schedules its mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending of each mail in try/except Exception that logs and swallows. The route modules import send_email from app.utils by name, so tests patch it there (`app.api.routes.item_shares.send_email`, `app.api.routes.item_comments.send_email`). Tests that share or comment must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
EOF
ursus edit MAIL-01 --replace "one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing." "one email goes to that person naming the item title and who shared it, unless they switched mails off or shared it with themselves (POL-MAIL); changing or repeating an existing share sends nothing."
ursus check --strict; ursus affected --since HEAD; ursus context --since HEAD --titles
````
<details><summary>result, 4494 chars</summary>

````
unlinked
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DM-EVENT, DEC-HISTORY, HIST-01, POL-CONTENT-ONLY, COMMENTS, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, COMM-01, COMM-02, COMM-03, COMM-04, HIST-05, USER-02
Changed, but not in what they say: APP, HISTORY, USERS

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DOM-ACCESS
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to who has a share are recorded	via DM-EVENT
HIST-04	Deleting an account records the end of its shares	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
DEC-ACCESS	One function decides item access	binds 20 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
DEC-HISTORY	Changes to items and shares go through functions that record them	binds 31 nodes
POL-CONTENT-ONLY	edit is for content; everything else is the owner's	binds 31 nodes
POL-COMMENT-PRIVACY	Comments are none of a superuser's business	binds 31 nodes
POL-MAIL	Mails can be switched off and are never about one's own doing	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains COMMENTS, constrains HIST-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains COMM-04, constrains SHARE-MAIL)
MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02)
DM-EVENT [data_model]: Item history storage (in HISTORY)
DEC-HISTORY [decision]: Changes to items and shares go through functions that record them (constrains APP)
HIST-01 [behavior]: Read an item's history (in HISTORY, depends_on DM-EVENT, implements DOM-ACCESS)
POL-CONTENT-ONLY [policy]: edit is for content; everything else is the owner's (constrains APP)
COMMENTS [feature]: Comments on items (in APP)
POL-COMMENT-PRIVACY [policy]: Comments are none of a superuser's business (constrains APP)
POL-MAIL [poli
... [1994 more characters]
````
</details>

**14. Bash** 
````
ursus link POL-BACKEND constrains COMMENTS && ursus edit POL-MAIL --replace "about something they did themselves." "about something they did themselves (the test mail that a superuser asks for to their own address is not one: it is the thing asked for)." && cp -r packages /tmp/packages.bak && git check-ignore node_modules packages/react-email/node_modules; (timeout 90 bun install --frozen-lockfile 2>&1 | tail -5); git status --short; cat backend/app/alembic/versions/bb130f42c1d3*.py
````
<details><summary>result, 2281 chars</summary>

````
linked
edited
[6.52ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [3.28s]
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-HISTORY.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/HISTORY.json
 M specgraph/nodes/features/USERS.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-CONTENT-ONLY.json
?? specgraph/nodes/behaviors/COMM-01.json
?? specgraph/nodes/behaviors/COMM-02.json
?? specgraph/nodes/behaviors/COMM-03.json
?? specgraph/nodes/behaviors/COMM-04.json
?? specgraph/nodes/behaviors/HIST-05.json
?? specgraph/nodes/behaviors/USER-02.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-MAIL.json
"""Add itemevent table

Revision ID: bb130f42c1d3
Revises: c7da77eb8a43
Create Date: 2026-12-25 05:58:32.194267

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'bb130f42c1d3'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=32), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['actor_id'], ['user.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_itemevent_actor_id'), 'itemevent', ['actor_id'], unique=False)
    op.create_index(op.f('ix_itemevent_item_id'), 'itemevent', ['item_id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_itemevent_item_id'), table_name='itemevent')
    op.drop_index(op.f('ix_itemevent_actor_id'), table_name='itemevent')
    op.drop_table('itemevent')
````
</details>

**15. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path
def sub(f, old, new, count=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, field_validator\n")
sub(m, "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n",
       "from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true\n")
sub(m, """    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword""", """    email: EmailStr | None = Field(default=None, max_length=255)
    # Left out means unchanged; null is refused
    email_notifications: bool = True


class UpdatePassword""")
sub(m, """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item]""", """    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # False: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item]""")
sub(m, """    id: uuid.UUID
    created_at: datetime | None = None


class UsersPublic""", """    id: uuid.UUID
    created_at: datetime | None = None
    # None when the account is somebody else's than the caller's
    email_notifications: bool | None = None


class UsersPublic""")
sub(m, """    restored = "restored"
""", """    restored = "restored"
    commented = "commented"
    comment_deleted = "comment_deleted"


# Events that only those may see who may know of an item's comments
COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
""")
sub(m, """# Properties to receive when sharing an item""", """# Comment on an item, rows are removed by the database cascade with the item
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # None once the author's account is deleted
    author_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    text: str = Field(max_length=2000)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_type=DateTime(timezone=True),
    )


class ItemCommentCreate(SQLModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def check_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        # PostgreSQL cannot store it
        if "\\x00" in value:
            raise ValueError("must not contain the NUL character")
        return value


class ItemCommentPublic(SQLModel):
    id: uuid.UUID
    text: str
    author_name: str
    created_at: datetime
    mine: bool


class ItemCommentsPublic(SQLModel):
    data: list[I
... [16268 more characters]
````
<details><summary>result, 1215 chars</summary>

````
rendering item_commented.cjs
rendering item_shared.cjs
rendering new_account.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_commented.html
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
?? backend/app/alembic/versions/b7e2d91c4a10_add_comments_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
 backend/app/email-templates/item_shared.html | 2 +-
 backend/app/email-templates/test_email.html  | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > tests/utils/mail.py <<'EOF'
import html
import re

SWITCH_OFF_NOTE = "You can switch these mails off in your settings."


def visible_text(html_content: str) -> str:
    """What a reader of the mail sees, as one line."""
    body = html_content.split("<body", 1)[1].split(">", 1)[1]
    without_comments = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    text = html.unescape(re.sub(r"<[^>]+>", " ", without_comments))
    return " ".join(text.split())
EOF
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_superuser: bool = False,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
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


def shared_user(
    db: Session,
    item: Item,
    permission: SharePermission = SharePermission.view,
    **kwargs: str,
) -> User:
    user = make_user(db, **kwargs)  # type: ignore[arg-type]
    add_share(db, item, user, permission)
    return user


def end_share(db: Session, item: Item, user: User) -> None:
    db.delete(db.get_one(ItemShare, (item.id, user.id)))
    db.commit()


def post(
    client: TestClient, db: Session, item: Item, user: User, text: str = "Hello"
) -> Response:
    return clie
... [22931 more characters]
````
<details><summary>result, 4169 chars</summary>

````
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - sq...
ERROR tests/api/routes/test_users.py::test_create_user_by_normal_user - sqlal...
ERROR tests/api/routes/test_users.py::test_retrieve_users - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_password_me - sqlalchemy.ex...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_user_me_email_exists - sqla...
ERROR tests/api/routes/test_users.py::test_update_password_me_same_password_error
ERROR tests/api/routes/test_users.py::test_register_user - sqlalchemy.exc.Pro...
ERROR tests/api/routes/test_users.py::test_register_user_already_exists_error
ERROR tests/api/routes/test_users.py::test_update_user - sqlalchemy.exc.Progr...
ERROR tests/api/routes/test_users.py::test_update_user_not_exists - sqlalchem...
ERROR tests/api/routes/test_users.py::test_update_user_email_exists - sqlalch...
ERROR tests/api/routes/test_users.py::test_delete_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_delete_user_me_as_superuser - sqla...
ERROR tests/api/routes/test_users.py::test_delete_user_super_user - sqlalchem...
ERROR tests/api/routes/test_users.py::test_delete_user_not_found - sqlalchemy...
ERROR tests/api/routes/test_users.py::test_delete_user_current_super_user_error
ERROR tests/api/routes/test_users.py::test_delete_user_without_privileges - s...
ERROR tests/crud/test_user.py::test_create_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user - sqlalchemy.exc.Progra...
ERROR tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.Pr...
ERROR tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc....
ERROR tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlalc...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy.e...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user - ...
ERROR tests/crud/test_user.py::test_get_user - sqlalchemy.exc.ProgrammingErro...
ERROR tests/crud/test_user.py::test_update_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
4 warnings, 180 errors in 29.76s
Success: no issues found in 21 source files
All checks passed!
I001 [*] Import block is un-sorted or un-formatted
 --
... [1669 more characters]
````
</details>

The feature is implemented. That test run failed only because I hadn't applied the new migration yet, so I'm fixing the one lint finding and rerunning.


**17. Bash** 
````
ruff check --fix app tests; ruff format app tests --check; alembic current 2>&1 | tail -1; pytest -q 2>&1 | tail -30; mypy app | tail -3; ty check app | tail -3
````
<details><summary>result, 1820 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
44 files already formatted
b7e2d91c4a10 (head)
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 8 warnings
tests/api/routes/test_item_comments.py: 31 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 9 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 9 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
180 passed, 266 warnings in 105.31s (0:01:45)
Success: no issues found in 21 source files
All checks passed!
````
</details>

Everything is green: 180 tests, mypy, ty and ruff. Next, the graph's verification step: I'll break each stated property on purpose and check that a test notices.


**18. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
C="app/api/routes/item_comments.py"; R="app/crud.py"; M="app/models.py"; I="app/api/routes/items.py"
muts=[
 ("superuser counts",C,'item=item, superuser_rights=False\n    )\n    if not access','item=item, superuser_rights=True\n    )\n    if not access'),
 ("history filter",I,'filters.append(col(ItemEvent.action).not_in(COMMENT_ACTIONS))','pass'),
 ("history count",I,'func.count()).select_from(ItemEvent).where(*filters)','func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)'),
 ("mail superuser rights",R,'item=item, superuser_rights=False\n        )\n    ]','item=item\n        )\n    ]'),
 ("mail access",R,'and get_item_access(\n            session=session, user=user, item=item, superuser_rights=False\n        )','and True'),
 ("mail commenters item",R,'select(ItemComment.author_id).where(ItemComment.item_id == item.id)','select(ItemComment.author_id)'),
 ("mail all shared",R,'col(User.id).in_(commenters)','col(User.id).in_(select(ItemShare.user_id).where(ItemShare.item_id == item.id))'),
 ("actor",R,'and user.id != actor_id','and True'),
 ("opt-out",R,'and user.email_notifications ','and True '),
 ("inactive",R,'return user.is_active and ','return '),
 ("share wants",'app/api/routes/item_shares.py','is_new and wants_mail and','is_new and'),
 ("test mail",'app/api/routes/utils.py','if user and not user.email_notifications','if False'),
 ("null others",'app/api/routes/users.py','"email_notifications": None,','' ),
 ("order",C,'.order_by(col(ItemComment.created_at), col(ItemComment.id))','.order_by(col(ItemComment.created_at).desc())'),
 ("list item filter",C,'.where(ItemComment.item_id == id)\n        .order_by','.order_by'),
 ("count filter",C,'func.count()).select_from(ItemComment).where(ItemComment.item_id == id)','func.count()).select_from(ItemComment)'),
 ("limit bound",C,'le=100)] = 100','le=1000)] = 100'),
 ("limit default",C,'le=100)] = 100','le=100)] = 50'),
 ("skip",C,'.offset(skip)','.offset(0)'),
 ("mine",C,'mine=comment.author_id == viewer.id','mine=True'),
 ("201",C,'response_model=ItemCommentPublic, status_code=201','response_model=ItemCommentPublic'),
 ("blank",M,'if not value.strip():','if False:'),
 ("nul",M,'if "\\x00" in value:','if False:'),
 ("max",M,'min_length=1, max_length=2000)','min_length=1, max_length=2001)'),
 ("add frozen",C,'    crud.ensure_not_archived(item)\n    comment = crud.add','    comment = crud.add'),
 ("delete frozen order",C,'    crud.ensure_not_archived(item)\n    comment = session.get','    comment = session.get'),
 ("delete own only",C,'access != ItemAccess.owner and comment.author_id != current_user.id','False'),
 ("delete owner any",C,'access != ItemAccess.owner and comment.author_id != current_user.id','comment.author_id != current_user.id'),
 ("delete item match",C,'if not comment or comment.item_id != id:','if not comment:'),
 ("record add",R,'    _record(session, item_id=item_id, actor_id=actor_id, action=Ite
... [1309 more characters]
````
<details><summary>result, 1116 chars</summary>

````
superuser counts caught
history filter caught
history count caught
mail superuser rights caught
mail access caught
mail commenters item caught
mail all shared caught
actor caught
opt-out caught
inactive caught
share wants caught
test mail caught
null others caught
order caught
list item filter caught
count filter caught
limit bound caught
limit default caught
skip caught
mine caught
201 caught
blank caught
nul caught
max caught
add frozen SURVIVED
delete frozen order caught
delete own only caught
delete owner any caught
delete item match SURVIVED
record add caught
record delete caught
escape title caught
escape name caught
Command did not complete within its 600s timeout and was moved to the background (ID: bsz03l410). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tasks/bsz03l410.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**19. Bash** 
````
sleep 90; cat /tmp/claude-0/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tasks/bsz03l410.output | tail -8
````
<details><summary>result, 163 chars</summary>

````
delete owner any caught
delete item match SURVIVED
record add caught
record delete caught
escape title caught
escape name caught
subject line SURVIVED
catch caught
````
</details>

**20. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tasks/bsz03l410.output | tail -4; cd /work/full-stack-fastapi-template && git status --short | grep -v specgraph
````
<details><summary>result, 946 chars</summary>

````
?? ../specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? ../specgraph/nodes/policies/POL-MAIL.json

[exited with code 0]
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
?? backend/app/alembic/versions/b7e2d91c4a10_add_comments_and_mail_setting.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? backend/tests/api/routes/test_item_comments.py
?? backend/tests/api/routes/test_mail_settings.py
?? backend/tests/utils/mail.py
?? packages/react-email/emails/item_commented.tsx
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend && grep -E "emails enabled|note comment" /tmp/claude-0/-work-full-stack-fastapi-template/65925a85-7564-4a31-9305-317884f711cf/tasks/bsz03l410.output
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_item_comments.py"); s=p.read_text()
def sub(o,n):
    global s; assert s.count(o)==1,o; s=s.replace(o,n)
sub('''    assert stored_texts(db, other_item) == ["foreign"]
''','''    assert stored_texts(db, other_item) == ["foreign"]
    # Also for who may not remove other people's comments: it is not here at all
    recipient = shared_user(db, item)
    assert delete(client, db, item, recipient, foreign_id).status_code == 404
''')
i=s.index('    content = mail["html_content"]'); j=s.index('def test_comment_mail_failure')
s=s[:i]+'''    content = mail["html_content"]
    assert "&lt;b&gt;Bread &amp; butter&lt;/b&gt;" in content
    assert "Tom &lt;i&gt; &amp; Co" in content
    assert "<b>Bread" not in content
    assert "Tom <i>" not in content
    for absent in ("the-secret-words", writer.email):
        assert absent not in content
        assert absent not in mail["subject"]


'''+s[j:]
p.write_text(s)
EOF
cat > /tmp/mut2.py <<'EOF'
import subprocess
from pathlib import Path
for name,f,old,new,k in [
 ("delete item match","app/api/routes/item_comments.py",'if not comment or comment.item_id != id:','if not comment:',"delete_comment"),
 ("subject line","app/utils.py",'    # A subject is a single header line\n    return EmailData(html_content=html_content, subject=" ".join(subject.split()))\n\n\ndef generate_password_reset_token','    return EmailData(html_content=html_content, subject=subject)\n\n\ndef generate_password_reset_token',"mail_content"),
 ("event downgrade-unrelated: author kept","app/models.py",'ondelete="SET NULL"\n    )\n    text','ondelete="CASCADE"\n    )\n    text',None),
]:
    if k is None: continue
    p=Path(f); s=p.read_text(); assert s.count(old)==1,name
    p.write_text(s.replace(old,new))
    try:
        r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/routes/test_item_comments.py","-k",k],capture_output=True,text=True)
        print(name, "caught" if r.returncode else "SURVIVED")
    finally: p.write_text(s)
EOF
timeout 500 python /tmp/mut2.py; git status --short app
````
<details><summary>result, 494 chars</summary>

````
emails enabled caught
note comment caught
delete item match caught
subject line caught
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
?? app/alembic/versions/b7e2d91c4a10_add_comments_and_mail_setting.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_commented.html
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template && ursus edit POL-COMMENT-PRIVACY --replace "-k superuser" "-k 'superuser or mail_recipients'" && ursus edit MAIL-01 --verification "cd backend && pytest tests/api/routes/test_mail_settings.py -k share_mail" --assert "no mail to a recipient who switched mails off or to a superuser sharing with themselves" && ursus check --strict && ursus fmt --check; echo fmt=$?; ursus affected --since HEAD | head -20; ursus context --since HEAD --checks > /tmp/checks.txt; grep -v '^  -' /tmp/checks.txt
````
<details><summary>result, 3906 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
fmt=0
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, DM-EVENT, DEC-HISTORY, HIST-01, POL-CONTENT-ONLY, COMMENTS, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, COMM-01, COMM-02, COMM-03, COMM-04, HIST-05, USER-02
Changed, but not in what they say: POL-BACKEND, APP, HISTORY, USERS

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DOM-ACCESS
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to who has a share are recorded	via DM-EVENT
HIST-04	Deleting an account records the end of its shares	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
DEC-ACCESS	One function decides item access	binds 20 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
DEC-HISTORY	Changes to items and shares go through functions that record them	binds 31 nodes
POL-CONTENT-ONLY	edit is for content; everything else is the owner's	binds 31 nodes
POL-COMMENT-PRIVACY	Comments are none of a superuser's business	binds 31 nodes
POL-MAIL	Mails can be switched off and are never about one's own doing	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
cd backend && pytest tests/api/routes/test_mail_settings.py -k share_mail  # MAIL-01
cd backend && pytest tests/api/routes/test_item_history.py -k 'goes_with_item or deleted_account or migration'  # DM-EVENT
cd backend && pytest tests/api/routes/test_item_history.py  # DEC-HISTORY, POL-HISTORY
cd backend && pytest tests/api/routes/test_item_history.py -k 'read or limit or by_name'  # HIST-01
cd backend && pytest tests/api/routes/test_item_archive.py -k only_owner
... [1406 more characters]
````
</details>

**23. Bash** 
````
grep -v '^ \|^#' /tmp/checks.txt | grep 'cd backend' | while IFS= read -r line; do cmd="${line%  \# *}"; out=$(bash -c "$cmd" 2>&1); rc=$?; echo "rc=$rc ${line##*\# } | $(echo "$out" | grep -E 'passed|failed|Success|All checks|No new' | tail -3 | tr '\n' ' ')"; done
````
<details><summary>result, 2248 chars</summary>

````
rc=0 DOM-ACCESS | ======================= 45 passed, 90 warnings in 24.04s ======================= 
rc=0 DEC-MAIL | ======================== 2 passed, 8 warnings in 1.14s ========================= 
rc=0 MAIL-01 | ======================== 3 passed, 10 warnings in 2.00s ======================== 
rc=0 MAIL-01 | ================= 2 passed, 7 deselected, 11 warnings in 1.88s ================= 
rc=0 DM-EVENT | ================ 5 passed, 12 deselected, 12 warnings in 4.12s ================= 
rc=0 DEC-HISTORY, POL-HISTORY | ======================= 17 passed, 35 warnings in 13.05s ======================= 
rc=0 HIST-01 | ================ 4 passed, 13 deselected, 14 warnings in 3.86s ================= 
rc=0 POL-CONTENT-ONLY | ================= 3 passed, 9 deselected, 11 warnings in 5.18s ================= 
rc=0 POL-COMMENT-PRIVACY | ================ 5 passed, 25 deselected, 15 warnings in 10.28s ================ 
rc=0 POL-MAIL | ======================== 9 passed, 23 warnings in 4.70s ======================== 
rc=0 DM-COMMENT | No new upgrade operations detected. ================= 2 passed, 28 deselected, 9 warnings in 2.03s ================= 
rc=0 COMM-01 | ================ 3 passed, 27 deselected, 11 warnings in 4.90s ================= 
rc=0 COMM-02 | ================ 12 passed, 18 deselected, 29 warnings in 5.90s ================ 
rc=0 COMM-03 | ================ 3 passed, 27 deselected, 11 warnings in 5.15s ================= 
rc=0 COMM-04 | ================ 5 passed, 25 deselected, 15 warnings in 5.91s ================= 
rc=0 HIST-05 | ================= 2 passed, 28 deselected, 9 warnings in 3.18s ================= 
rc=0 USER-02 | ======================== 9 passed, 23 warnings in 5.44s ======================== 
rc=0 POL-BACKEND | Success: no issues found in 21 source files All checks passed! All checks passed! 
rc=0 POL-NAMES | ======================== 9 passed, 9 warnings in 0.63s ========================= 
rc=0 POL-NEW-API | ================= 1 passed, 16 deselected, 6 warnings in 0.85s ================= 
rc=0 POL-ARCHIVE-HIDDEN | ================= 1 passed, 11 deselected, 8 warnings in 3.33s ================= 
rc=0 POL-ARCHIVE-FROZEN | ================= 6 passed, 6 deselected, 11 warnings in 9.34s =================
````
</details>

All the node and rule checks pass. Next I'm linting the mail templates, writing the work log and committing.


**24. Bash** 
````
(cd packages/react-email && timeout 60 bunx biome check emails ui 2>&1 | tail -5); (cd backend && ruff check app tests && ruff format --check app tests); which typos; cat > /work/handoff/worklog.md <<'EOF'
# Work log: comments

- **Graph, POL-BACKEND link (minor).** It constrains single features instead of the root APP, so the new feature COMMENTS was not bound by the backend conventions. `ursus check --strict` said nothing; `ursus context --since HEAD --titles` showed it. Added the link.
- **Graph, rules against the request (major).** POL-CONTENT-ONLY ("whatever else is added to items later" is the owner's and superusers') and DOM-ACCESS (view may only read; superuser is owner) contradict commenting by view users and the privacy promise. Nobody to ask: added the narrowest exception to both.
- **Graph, POL-HISTORY against privacy (major).** "Everything done to an item is recorded" plus a history readable by superusers would reveal comments. Kept both: comment events are recorded but left out for readers who are neither owner nor shared with.
- **Guess, test mail (minor).** "No mail about something they did themselves" against the superuser's test mail to their own address. Kept it being sent; it is still blocked for accounts that switched mails off.
- **Guess, deleted accounts (minor).** The request does not say what happens to their comments. They stay, shown as `Former member`.
- **Open gap, not changed (major).** A superuser can share any item with themselves (MANAGE-01) and then reads its comments; they can also set another user's password and log in as them. The request's wording permits the first; left for the owner.
- **Tooling (minor).** My mutation run (one pytest run per deliberately broken line) took longer than the 600 s foreground limit and finished in the background.
EOF
git diff packages backend/app/crud.py --stat
````
<details><summary>result (error), 164 chars</summary>

````
Exit code 128
Checked 10 files in 14ms. No fixes applied.
All checks passed!
44 files already formatted
fatal: option '--stat' must come before non-option arguments
````
</details>

**25. Bash** 
````
git add -A && git status --short && git commit -q -F - <<'EOF'
Add comments on items and a switch for notification mails

People an item belongs to or is shared with can read, write and remove
comments at it, and are told of new ones by mail. Being a superuser gives
no access to comments. email_notifications in /users/me switches off all
mail that is not about the account itself; nobody is mailed about their
own doing.

Needs the migration b7e2d91c4a10. The frontend client is not regenerated.

Open decisions:
- POL-CONTENT-ONLY said "so is whatever else is added to items later. The one exception: anyone may remove their own share." Now also: whoever the item belongs to or is shared with may comment and remove their own comments. Needed for the request.
- DOM-ACCESS said "view may only read" and made superusers owners of every item. Now view may also comment, and for comments being a superuser counts for nothing. Needed for the request.
- Comment events are recorded in the history (POL-HISTORY) but left out for readers who are neither owner nor shared with; alternative: not recording them (HIST-05).
- A superuser may still share an item with themselves and then reads its comments; alternative: refuse that (MANAGE-01, POL-COMMENT-PRIVACY).
- Comments of a deleted account stay as "Former member"; alternative: delete them (DM-COMMENT).
- Comments on an archived item can be read, not added or removed (COMM-02, COMM-03, as POL-ARCHIVE-FROZEN says).
- Somebody whose share ended cannot remove their comments (COMM-03).
- Deactivated accounts get no comment mail; removed comments do not make someone a commenter (COMM-04).
- The test mail is not sent to accounts that switched mails off, but is to the superuser's own address (USER-02, POL-MAIL).
- email_notifications is null for other people's accounts and only its owner can change it (USER-02).
EOF
ursus sync --code backend packages; git status --short; git log --stat -1 | tail -5
````
<details><summary>result, 2143 chars</summary>

````
A  backend/app/alembic/versions/b7e2d91c4a10_add_comments_and_mail_setting.py
M  backend/app/api/main.py
A  backend/app/api/routes/item_comments.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/api/routes/users.py
M  backend/app/api/routes/utils.py
M  backend/app/crud.py
A  backend/app/email-templates/item_commented.html
M  backend/app/email-templates/item_shared.html
M  backend/app/email-templates/test_email.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_item_comments.py
A  backend/tests/api/routes/test_mail_settings.py
A  backend/tests/utils/mail.py
A  packages/react-email/emails/item_commented.tsx
M  packages/react-email/emails/item_shared.tsx
M  packages/react-email/emails/test_email.tsx
M  packages/react-email/ui/Layout.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/COMM-01.json
A  specgraph/nodes/behaviors/COMM-02.json
A  specgraph/nodes/behaviors/COMM-03.json
A  specgraph/nodes/behaviors/COMM-04.json
M  specgraph/nodes/behaviors/HIST-01.json
A  specgraph/nodes/behaviors/HIST-05.json
M  specgraph/nodes/behaviors/MAIL-01.json
A  specgraph/nodes/behaviors/USER-02.json
A  specgraph/nodes/data-models/DM-COMMENT.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-HISTORY.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/COMMENTS.json
M  specgraph/nodes/features/HISTORY.json
M  specgraph/nodes/features/USERS.json
M  specgraph/nodes/policies/POL-BACKEND.json
A  specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
M  specgraph/nodes/policies/POL-CONTENT-ONLY.json
A  specgraph/nodes/policies/POL-MAIL.json
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-BACKEND.json          |   3 +-
 specgraph/nodes/policies/POL-COMMENT-PRIVACY.json  |  24 +
 specgraph/nodes/policies/POL-CONTENT-ONLY.json     |   2 +-
 specgraph/nodes/policies/POL-MAIL.json             |  27 +
 43 files changed, 1555 insertions(+), 33 deletions(-)
````
</details>

Comments and the mail switch are built in `backend/`, with the spec graph updated, and committed as one commit.

**What you got**
- **Comments:** `GET`, `POST` and `DELETE` under `/items/{id}/comments`, with the access, ordering and text rules you described.
- **Privacy:** a superuser without their own item or a share gets 403. Comment events also don't show up in the item history they can read.
- **Mail:** the owner and earlier commenters who still have access are told of new comments, without the text.
- **Mail switch:** `email_notifications` in `/users/me`, on at first. The share, comment and test mails end with your sentence. I also stopped the share mail a superuser got for sharing an item with themselves.
- **To deploy:** run the new migration (`b7e2d91c4a10`). The frontend client is not regenerated.

**Please check this before relying on the privacy statement**

A superuser can still get at comments in two ways:
- They can share any item with themselves, which is existing behaviour, and then read its comments. Your wording allows "shared with them", so I left it. The share does appear in the item's history.
- They can set another user's password and log in as that person.

If the promise should hold against a determined superuser, at least the first should be refused. That is a small change.

**What I decided for you**
- **Existing rules changed:**
  - People with view access can now comment, although the spec said they may only read.
  - Commenting and removing your own comments is a new exception to "everything except content belongs to the owner and superusers".
- **History:** adding and removing comments is recorded, but hidden from readers the item neither belongs to nor is shared with.
- **Deleted accounts:** their comments stay, shown as `Former member`. Say if they should be erased instead.
- **Archived items:** comments can be read, but not added or removed.
- **Lost access:** someone whose share ended can't remove their old comments.
- **Comment mail:** deactivated accounts get none, and someone whose only comments were removed no longer counts as a commenter.
- **Test mail:** it isn't sent to accounts that switched mails off, but superusers can still send it to their own address.

**Checks**
- The full `pytest` run passed, with 180 tests before my last small additions. It passed again in the final round of checks, along with every check listed in the spec.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check` are clean.
- The migration downgrades and upgrades, and `alembic check` finds no differences.
- `ursus check --strict` and `ursus sync` are ok, and Biome is clean on the mail templates.
- I broke the code on purpose, one stated property at a time. Gaps this showed in the tests are fixed, except one that can't be caught: the archive check on adding a comment exists in two places, so removing one changes nothing.

The work log is in `/work/handoff/worklog.md`.
