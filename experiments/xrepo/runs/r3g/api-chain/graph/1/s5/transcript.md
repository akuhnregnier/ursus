# 1 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls; cat CLAUDE.md AGENTS.md 2>/dev/null | head -80; ls .claude/skills specgraph specgraph/nodes /opt/ursus/docs /work/handoff; git log --oneline | head; git status --short
````
<details><summary>result, 925 chars</summary>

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
node_modules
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
f16dc62 Add assignees, due dates, a task list and time zones
a627d85 Add comments on items and a switch for notification mails
47aff6f Add archiving of items
e048aeb Add item history and show names instead of email addresses
a532044 Initial commit
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; cat specgraph/graph.json | head -150; ursus --help
````
<details><summary>result, 21613 chars</summary>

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
... [19113 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 12613 chars</summary>

````
# Nodes

APP [feature]: Items product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Look into the archive
    DM-ARCHIVE [data_model]: Archive time of an item
  COMMENTS [feature]: Comments on items
    COMM-01 [behavior]: Read the comments of an item
    COMM-02 [behavior]: Comment on an item
    COMM-03 [behavior]: Remove a comment
    COMM-04 [behavior]: A new comment is announced by mail
    DM-COMMENT [data_model]: Comment storage
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: Item history storage
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to who has a share are recorded
    HIST-04 [behavior]: Deleting an account records the end of its shares
    HIST-05 [behavior]: Comments are recorded, for those who may know of them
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
  TASKS [feature]: Who does what by when
    DM-TASK [data_model]: Assignee and due day of an item
    TASK-01 [behav
... [10113 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls -R app tests | grep -v pycache; cat app/main.py app/api/main.py app/api/deps.py app/models.py
````
<details><summary>result, 14222 chars</summary>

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
a4f1c9d27e35_add_item_archived_at.py
b7e2d91c4a10_add_comments_and_mail_setting.py
bb130f42c1d3_add_itemevent_table.py
c3f8a1d5b920_add_task_fields_and_time_zone.py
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
item_comments.py
item_shares.py
items.py
login.py
private.py
tasks.py
users.py
utils.py

app/core:
__init__.py
config.py
db.py
security.py

app/email-templates:
item_assigned.html
item_commented.html
item_shared.html
new_account.html
reset_password.html
test_email.html

app/frontend:
index.html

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
test_item_archive.py
test_item_comments.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_mail_settings.py
test_names.py
test_private.py
test_tasks.py
test_users.py

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
mail.py
user.py
utils.py
from pathlib import Path

import sentry_sdk
from fastapi import FastAPI
from fastapi.routing import APIRoute
from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.core.config import settings

FRONTEND_DIR = Path(__file__).parent / "frontend"


def custom_generate_unique_id(route: APIRoute) -> str:
    return f"{route.tags[0]}-{route.name}"


if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    generate_unique_id_function=custom_generate_unique_id,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_HOST],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)
app.frontend("/", directory=FRONTEND_DIR)
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shar
... [11722 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tool-results/b3beewiq6.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from typing import Any

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)


def create_user(*, session: Session, user_create: UserCreate) -> User:
    db_obj = User.model_validate(
        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/tasks.py app/api/routes/item_comments.py app/utils.py app/email-templates/item_assigned.html app/email-templates/item_shared.html; cat tests/conftest.py tests/utils/*.py; cat tests/api/routes/test_tasks.py | head -150; ls /opt/ursus/docs/examples
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (37.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tool-results/bbegl114z.txt

Preview (first 2KB):
from datetime import date
from typing import Annotated, Any
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import to_public, with_assignees
from app.models import Item, TaskPublic, TasksPublic, get_datetime_utc

router = APIRouter(prefix="/tasks", tags=["tasks"])


def today_in(time_zone: str) -> date:
    return get_datetime_utc().astimezone(ZoneInfo(time_zone)).date()


@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    The items assigned to you, the earliest due first, those without a due date
    last. `overdue` goes by the day in your time zone.
    """
    filters = [
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    ]
    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .options(with_assignees)
        .where(*filters)
        .order_by(
            col(Item.due_on).asc().nulls_last(),
            col(Item.created_at).desc(),
            col(Item.id).desc(),
        )
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    today = today_in(current_user.time_zone)
    # An item whose share was removed since the page was read is dropped
    tasks = [
        TaskPublic(
            **to_public(item, accesses[item.id]).model_dump(),
            overdue=item.due_on is not None and item.due_on < today,
        )
        for item in items
        if item.id in accesses
    ]
    return TasksPublic(data=tasks, count=count)
import logging
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASKS COMMENTS SHARE-MANAGE SHARE-ITEMS SHARE-MAIL ARCHIVE USERS --rule-titles
````
<details><summary>result, 3316 chars</summary>

````
# TASKS [feature]: Who does what by when

An item can be a task: somebody is responsible for it, by a certain day, is told so and finds it in a list of their own.

Rules: the shared ones
In: APP
Contains: DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05

# COMMENTS [feature]: Comments on items

People discuss an item at the item: everybody it belongs to or is shared with reads and writes comments there and is told of new ones by mail.

Rules: the shared ones, DEC-ACCESS
In: APP
Contains: COMM-01, COMM-02, COMM-03, COMM-04, DM-COMMENT

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE
Contains: MAIL-01, MAIL-02

# ARCHIVE [feature]: Put items away

Owners put items away without deleting them, look them up in the archive and bring them back.

Rules: the shared ones, DEC-ACCESS
In: APP
Contains: ARCH-01, ARCH-02, DM-ARCHIVE

# USERS [feature]: User accounts

Accounts and what others get to see of them.

Rules: the shared ones
In: APP
Contains: USER-01, USER-02, USER-03

# Binding: rules, by title (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions
- POL-NAMES [policy]: Nobody is shown another person's email address
- POL-NEW-API [policy]: Bounded lists and 201 in new parts of the API
- DEC-HISTORY [decision]: Changes to items and shares go through functions that record them
- POL-HISTORY [policy]: The history of an item is complete
- POL-CONTENT-ONLY [policy]: edit is for content; everything else is the owner's
- POL-ARCHIVE-HIDDEN [policy]: What is archived is out of the way
- POL-ARCHIVE-FROZEN [policy]: An archived item is frozen
- POL-COMMENT-PRIVACY [policy]: Comments are none of a superuser's business
- POL-MAIL [policy]: Mails can be switched off and are never about one's own doing
- POL-DAYS [policy]: A day is the day where the reader is
- DEC-ACCESS [decision]: One function decides item access
- DOM-ACCESS [domain]: Item acces
... [816 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tool-results/b3beewiq6.txt"
}
````
<details><summary>result, 34212 chars</summary>

````
1	import uuid
2	from collections.abc import Sequence
3	from typing import Any
4	
5	from fastapi import HTTPException
6	from sqlalchemy.dialects.postgresql import insert
7	from sqlmodel import Session, col, delete, or_, select, update
8	
9	from app.core.security import get_password_hash, verify_password
10	from app.models import (
11	    Item,
12	    ItemAccess,
13	    ItemAction,
14	    ItemComment,
15	    ItemCreate,
16	    ItemEvent,
17	    ItemShare,
18	    ItemUpdate,
19	    SharePermission,
20	    User,
21	    UserCreate,
22	    UserUpdate,
23	    get_datetime_utc,
24	)
25	
26	
27	def create_user(*, session: Session, user_create: UserCreate) -> User:
28	    db_obj = User.model_validate(
29	        user_create, update={"hashed_password": get_password_hash(user_create.password)}
30	    )
31	    session.add(db_obj)
32	    session.commit()
33	    session.refresh(db_obj)
34	    return db_obj
35	
36	
37	def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
38	    user_data = user_in.model_dump(exclude_unset=True)
39	    extra_data = {}
40	    if "password" in user_data:
41	        password = user_data["password"]
42	        hashed_password = get_password_hash(password)
43	        extra_data["hashed_password"] = hashed_password
44	    db_user.sqlmodel_update(user_data, update=extra_data)
45	    session.add(db_user)
46	    session.commit()
47	    session.refresh(db_user)
48	    return db_user
49	
50	
51	def get_user_by_email(*, session: Session, email: str) -> User | None:
52	    statement = select(User).where(User.email == email)
53	    session_user = session.exec(statement).first()
54	    return session_user
55	
56	
57	# Dummy hash to use for timing attack prevention when user is not found
58	# This is an Argon2 hash of a random password, used to ensure constant-time comparison
59	DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"
60	
61	
62	def authenticate(*, session: Session, email: str, password: str) -> User | None:
63	    db_user = get_user_by_email(session=session, email=email)
64	    if not db_user:
65	        # Prevent timing attacks by running password verification even when user doesn't exist
66	        # This ensures the response time is similar whether or not the email exists
67	        verify_password(password, DUMMY_HASH)
68	        return None
69	    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
70	    if not verifi
... [31712 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tool-results/bbegl114z.txt"
}
````
<details><summary>result, 38562 chars</summary>

````
1	from datetime import date
2	from typing import Annotated, Any
3	from zoneinfo import ZoneInfo
4	
5	from fastapi import APIRouter, Query
6	from sqlmodel import col, func, select
7	
8	from app import crud
9	from app.api.deps import CurrentUser, SessionDep
10	from app.api.routes.items import to_public, with_assignees
11	from app.models import Item, TaskPublic, TasksPublic, get_datetime_utc
12	
13	router = APIRouter(prefix="/tasks", tags=["tasks"])
14	
15	
16	def today_in(time_zone: str) -> date:
17	    return get_datetime_utc().astimezone(ZoneInfo(time_zone)).date()
18	
19	
20	@router.get("/", response_model=TasksPublic)
21	def read_tasks(
22	    session: SessionDep,
23	    current_user: CurrentUser,
24	    skip: Annotated[int, Query(ge=0)] = 0,
25	    limit: Annotated[int, Query(ge=0, le=100)] = 100,
26	) -> Any:
27	    """
28	    The items assigned to you, the earliest due first, those without a due date
29	    last. `overdue` goes by the day in your time zone.
30	    """
31	    filters = [
32	        col(Item.assignee_id) == current_user.id,
33	        col(Item.archived_at).is_(None),
34	    ]
35	    count_statement = select(func.count()).select_from(Item).where(*filters)
36	    count = session.exec(count_statement).one()
37	    statement = (
38	        select(Item)
39	        .options(with_assignees)
40	        .where(*filters)
41	        .order_by(
42	            col(Item.due_on).asc().nulls_last(),
43	            col(Item.created_at).desc(),
44	            col(Item.id).desc(),
45	        )
46	        .offset(skip)
47	        .limit(limit)
48	    )
49	    items = session.exec(statement).all()
50	
51	    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
52	    today = today_in(current_user.time_zone)
53	    # An item whose share was removed since the page was read is dropped
54	    tasks = [
55	        TaskPublic(
56	            **to_public(item, accesses[item.id]).model_dump(),
57	            overdue=item.due_on is not None and item.due_on < today,
58	        )
59	        for item in items
60	        if item.id in accesses
61	    ]
62	    return TasksPublic(data=tasks, count=count)
63	import logging
64	import uuid
65	from typing import Annotated, Any
66	
67	from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
68	from sqlmodel import col, func, select
69	
70	from app import crud
71	from app.api.deps import CurrentUser, SessionDep
72	from app.core.config import settings
73	from app.models import (
74	    I
... [36062 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context TASK-01 TASK-03 TASK-04 TASK-05 DM-TASK MANAGE-01 MANAGE-02 MANAGE-03 MAIL-01 HIST-03 DM-EVENT COMM-01 ITEM-07 ARCH-02 --rule-titles
````
<details><summary>result, 16657 chars</summary>

````
# TASK-01 [behavior]: Set who is responsible and by when

POST /items/ and PUT /items/{id} take assignee_id and due_on; null clears them and a field left out of a PUT stays. Every returned item has assignee_id, due_on and assignee_name, all null where not set.
Constraints:
- Only the owner and superusers may change them: a PUT by somebody with edit that would change either is refused with 403 and changes nothing, also its title; sending the values the item already has is accepted.
- The history gets assigned when somebody becomes the assignee, unassigned when the item is left with nobody, and due_changed when due_on changes, by the caller; changed stays for title and description.

Rules: the shared ones, DEC-ACCESS
In: TASKS
Implements: DOM-ACCESS
Depends on: DM-TASK

# TASK-03 [behavior]: Losing access ends the assignment

When the assignee's share is removed (by anybody, themselves included) or changed to view, or their account is deleted, the item is assigned to nobody, and its history gets unassigned by whoever did it.
Constraints:
- due_on stays. Other assignments stay. Deleting an account also ends assignments on archived items.

Rules: the shared ones, DEC-ACCESS
In: TASKS
Depends on: TASK-02

# TASK-04 [behavior]: A new assignee is told by mail

When somebody becomes the assignee of an item through another person's request, they get one mail with the item's title and its due day (YYYY-MM-DD), or that it has none.
Constraints:
- No mail when the assignee stays the same, also if due_on or the title changes, or when the request is refused. A mail problem never fails the request.
- Subject {PROJECT_NAME} - "{title}" is assigned to you, on one line; the title is HTML-escaped in the body. Template source packages/react-email/emails/item_assigned.tsx.

Rules: the shared ones, DEC-MAIL
In: TASKS
Depends on: TASK-02

# TASK-05 [behavior]: List my tasks

GET /tasks/ lists the items assigned to the caller as {data, count} with skip and limit, the earliest due_on first and those without one last. Each entry is the item as elsewhere plus overdue: true when due_on is before today.
Constraints:
- Superusers too get only what is assigned to them. Archived items are neither listed nor counted. Equal due days: the newest item first. skip below 0 is refused with 422.

Rules: the shared ones, DEC-ACCESS
In: TASKS
Implements: DOM-ACCESS
Depends on: TASK-01

# DM-TASK [data_model]: Assignee and due day of an item

An item has assignee_id (a user) and due_on (a date), bo
... [14157 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; python -c "import emails,inspect; from emails.backend.smtp import SMTPBackend as B; print(inspect.getsource(B.sendmail)); print(inspect.getsource(B.__init__))"; python -c "import inspect; from emails.backend.response import SMTPResponse as R; print(inspect.getsource(R))"; which bun; ls packages/react-email packages/react-email/emails; cat packages/react-email/package.json packages/react-email/emails/item_assigned.tsx; ls packages/react-email/node_modules node_modules | head; ls hooks scripts; cat .pre-commit-config.yaml; cat backend/scripts/lint.sh backend/scripts/test*.sh
````
<details><summary>result, 8519 chars</summary>

````
    def sendmail(self, from_addr: str, to_addrs: str | list[str],
                 msg: Any, mail_options: list[str] | None = None,
                 rcpt_options: list[str] | None = None) -> SMTPResponse | None:

        if not to_addrs:
            return None

        if not isinstance(to_addrs, (list, tuple)):
            to_addrs = [to_addrs, ]

        send = self.retry_on_disconnect(self._send)

        response = send(from_addr=from_addr,
                        to_addrs=to_addrs,
                        msg=msg.as_bytes(),
                        mail_options=mail_options or self.mail_options,
                        rcpt_options=rcpt_options)

        if response and not self.fail_silently:
            response.raise_if_needed()

        return response

    def __init__(self, ssl: bool = False, fail_silently: bool = True,
                 mail_options: list[str] | None = None, **kwargs: Any) -> None:

        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls

        self.ssl = ssl
        self.tls = kwargs.get('tls')
        if self.ssl and self.tls:
            raise ValueError(
                "ssl/tls are mutually exclusive, so only set "
                "one of those settings to True.")

        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
        kwargs.setdefault('local_hostname', DNS_NAME.get_fqdn())
        kwargs['port'] = int(kwargs.get('port', 0))  # Issue #85

        self.smtp_cls_kwargs = kwargs

        self.host: str | None = kwargs.get('host')
        self.port: int = kwargs['port']  # always set as int two lines above
        self.fail_silently = fail_silently
        self.mail_options = mail_options or []

        self._client: SMTPClientWithResponse | None = None

class SMTPResponse(Response):

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:

        super(SMTPResponse, self).__init__(exception=exception, backend=backend)

        self.responses: list[list] = []

        self.esmtp_opts: list[str] | None = None
        self.rcpt_options: list[str] | None = None

        self.status_code: int | None = None
        self.status_text: bytes | None = None
        self.last_command: str | None = None
        self.refused_recipients: dict[str, tuple[int, bytes]] = {}

    def set_status(self, command: str, code: int, text: bytes, **kwargs: Any) -> None:
        self.responses.append([command, code, text, kwargs])
        self.status_code = code
        self.
... [6019 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n email package.json; timeout 100 bun run email:export 2>&1 | tail -20; git status --short
````
<details><summary>result, 883 chars</summary>

````
13:    "email:dev": "bun run --filter emails dev",
14:    "email:export": "bun run --filter emails export"
emails export: Preparing files...
emails export: ✔ Preparing files...
emails export: rendering item_assigned.cjs
emails export: rendering item_commented.cjs
emails export: rendering item_shared.cjs
emails export: rendering new_account.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; ursus show TASK-04 --checks; ursus show MAIL-01 --checks; ursus show TASK-04 --json | head -60; ursus new --help | head -30; ursus edit DOM-ACCESS --help | head -30
````
<details><summary>result, 6397 chars</summary>

````
# TASK-04 [behavior]: A new assignee is told by mail

cd backend && pytest tests/api/routes/test_tasks.py -k mail
  - one mail to the new assignee with title and due day, or that there is none; escaped
  - none for oneself, a switched-off account, an unchanged assignee or a refused request
  - a failing mail does not fail the request
# MAIL-01 [behavior]: First share emails the recipient

cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer's address is in neither subject nor body
cd backend && pytest tests/api/routes/test_mail_settings.py -k share_mail
  - no mail to a recipient who switched mails off or to a superuser sharing with themselves
{
  "node": {
    "$schema": "https://ursus.invalid/schemas/node.schema.json",
    "id": "TASK-04",
    "type": "behavior",
    "title": "A new assignee is told by mail",
    "expectation": "When somebody becomes the assignee of an item through another person's request, they get one mail with the item's title and its due day (YYYY-MM-DD), or that it has none.",
    "constraints": [
      "No mail when the assignee stays the same, also if due_on or the title changes, or when the request is refused. A mail problem never fails the request.",
      "Subject {PROJECT_NAME} - \"{title}\" is assigned to you, on one line; the title is HTML-escaped in the body. Template source packages/react-email/emails/item_assigned.tsx."
    ],
    "verification": [
      {
        "command": "cd backend && pytest tests/api/routes/test_tasks.py -k mail",
        "asserts": [
          "one mail to the new assignee with title and due day, or that there is none; escaped",
          "none for oneself, a switched-off account, an unchanged assignee or a refused request",
          "a failing mail does not fail the request"
        ]
      }
    ],
    "links": {
      "depends_on": [
        "TASK-02"
      ]
    }
  },
  "links_out": [
    {
      "edge": "depends_on",
      "id": "TASK-02",
      "title": "Only the owner or an editor can be assigned"
    }
  ],
  "links_in": [
    {
      "edge": "constrains",
      "id": "DEC-MAIL",
      "title": "Notification mails are sent in the background and may fail silently"
    },
    {
      "edge": 
... [3897 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
ursus new feature HANDOVER --parent APP --title "Hand an item over" --text "An item can be given to somebody else, who then owns it; who had it before keeps working on its content."
ursus new feature OVERVIEW --parent APP --title "The morning overview" --text "People see in numbers where they stand, and are reminded by mail each morning of what is due."

ursus new behavior HAND-01 --parent HANDOVER --title "Hand an item to somebody else" \
 --text 'When the owner or a superuser sends POST /items/{id}/transfer with `email`, the active user with that address becomes the owner of the item and the previous owner gets an edit share on it. The answer is 200 with the item as elsewhere, with `access` as the caller has it afterwards.' \
 --constraint 'An address that belongs to nobody or to a deactivated account gives 404 `User not found`; the address of the current owner gives 400 `Item already belongs to this user`; both change nothing.' \
 --constraint 'A share the new owner had on the item is removed. The previous owner gets edit also when a superuser hands the item over. Other shares, the assignee and the due day stay. Superusers may hand an item to themselves.' \
 --constraint 'The history gets transferred, unshared if the new owner had a share, and shared for the previous owner, by the caller.' \
 --constraint 'Of two simultaneous handovers by the owner, only one succeeds; the item never ends up with a share for its own owner, also when it is shared at the same moment (that share is then refused with 400).' \
 --link implements:DOM-ACCESS --link depends_on:DM-SHARE --link depends_on:DM-EVENT \
 --verification "cd backend && pytest tests/api/routes/test_transfer.py -k 'not mail'" \
 --assert "owner changes, previous owner has edit, answer is the item with the caller's access" \
 --assert "only owner and superusers; 404 item before 403 before 409 archived before the user lookup" \
 --assert "404 for unknown or deactivated, 400 for the owner, nothing changed" \
 --assert "new owner's share removed, other shares, assignee and due day stay" \
 --assert "history: transferred, unshared, shared by the caller" \
 --assert "a second handover by somebody who is no longer owner is refused, and a share for the new owner is refused"

ursus new behavior HAND-02 --parent HANDOVER --title "The new owner is told by mail" \
 --text 'When an item is handed over, the new owner gets one mail naming the item title and who handed it over.' \
 --constraint 'Who handed it over is the caller (also when a superuser hands over another person'"'"'s item), by name only. No mail to a caller who takes the item themselves, to somebody who switched mails off, or for a refused request. A mail problem never fails the request.' \
 --constraint 'Subject {PROJECT_NAME} - {name} handed "{title}" to you, on one line; title and name are HTML-escaped in the body. Template source packages/react-email/emails/item_transferred.tsx.' \
 --link depends_
... [4069 more characters]
````
<details><summary>result, 3758 chars</summary>

````
created nodes/features/HANDOVER.json
created nodes/features/OVERVIEW.json
created nodes/behaviors/HAND-01.json
created nodes/behaviors/HAND-02.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
linked
linked
linked
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-MAIL, DM-EVENT, HANDOVER, OVERVIEW, HAND-01, HAND-02, OVER-01, OVER-02
Changed, but not in what they say: DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DOM-ACCESS
COMM-01	Read the comments of an item	via DOM-ACCESS
COMM-02	Comment on an item	via DOM-ACCESS
COMM-03	Remove a comment	via DOM-ACCESS
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
TASK-01	Set who is responsible and by when	via DOM-ACCESS
TASK-05	List my tasks	via DOM-ACCESS
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Changes to who has a share are recorded	via DM-EVENT
HIST-04	Deleting an account records the end of its shares	via DM-EVENT
HIST-05	Comments are recorded, for those who may know of them	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 24 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMM-04, TASK-04

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains SHARE)
DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains COMM-04, constrains HAND-02, constrains SHARE-MAIL, constrains TASK-04)
DM-EVENT [data_model]: Item history storage (in HISTORY)
HANDOVER [feature]: Hand an item over (in APP)
OVERVIEW [feature]: The morning overview (in APP)
HAND-01 [behavior]: Hand an item to somebody else (in HANDOVER, depends_on DM-EVENT, depends_on DM-SHARE, implements DOM-ACCESS)
HAND-02 [behavior]: The new owner is told by mail (in HANDOVER, depends_on HAND-01)
OVER-01 [behavior]: The numbers of the overview (in OVERVIEW, depends_on DM-ARCHIVE, depends_on DM-COMMENT, depends_on DM-SHARE, depends_on DM-TASK, implements DOM-ACCESS)
OVER-02 [behavior]: Morning reminders of what is due (in OVERVIEW, depends_on DM
... [1258 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link POL-BACKEND constrains HANDOVER && ursus link POL-BACKEND constrains OVERVIEW && ursus check --strict && ursus context --since HEAD --titles | grep -E "POL-BACKEND"; ursus show POL-BACKEND | head -30
````
<details><summary>result, 1579 chars</summary>

````
linked
linked
ok: 0 error(s), 0 warning(s)
- POL-BACKEND [policy]: Backend conventions (binds all of them)
# POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; one changes only where a requirement changed what it asserts or calls. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.
--- links out:
constrains	ARCHIVE	Put items away
constrains	COMMENTS	Comments on items
constrains	HANDOVER	Hand an item over
constrains	HISTORY	What happened to an item
constrains	OVERVIEW	The morning overview
constrains	SHARE	Share items with other users
constrains	TASKS	Who does what by when
constrains	USERS	User accounts
--- linked from:
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; cat ui/Callout.tsx; cat emails/item_shared.tsx; python -c "import aiosmtpd" 2>&1 | tail -1
````
<details><summary>result, 2714 chars</summary>

````
import { Section, Text } from "@react-email/components"

type CalloutProps = React.PropsWithChildren

export const Callout = ({ children }: CalloutProps) => (
  <Section style={calloutStyle}>{children}</Section>
)

type DetailProps = { label: string; value: string }

export const Detail = ({ label, value }: DetailProps) => (
  <Text style={detailStyle}>
    <span style={labelStyle}>{label}</span>
    <br />
    <span style={valueStyle}>{value}</span>
  </Text>
)

const calloutStyle = {
  backgroundColor: "#f2f8f7",
  borderLeft: "3px solid #00897b",
  margin: "24px 0 28px",
  padding: "6px 18px",
}

const detailStyle = {
  margin: "12px 0",
}

const labelStyle = {
  color: "#64748b",
  fontSize: "11px",
  fontWeight: "700",
  letterSpacing: "1px",
  lineHeight: "16px",
  textTransform: "uppercase" as const,
}

const valueStyle = {
  color: "#1e293b",
  fontFamily: 'Consolas, "Courier New", monospace',
  fontSize: "14px",
  fontWeight: "700",
  lineHeight: "22px",
  wordBreak: "break-all" as const,
}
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
      switch_off_note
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
  fontSize: "15p
... [214 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new, count=1):
    p=Path(path); s=p.read_text(); assert s.count(old)==count,(path,old,s.count(old)); p.write_text(s.replace(old,new))

# emails
base=Path("packages/react-email/emails")
shared=(base/"item_shared.tsx").read_text()
t=(shared.replace("ItemSharedProps","ItemTransferredProps").replace("ItemShared(","ItemTransferred(")
 .replace("shared_by","handed_by")
 .replace("Item shared with you","Item handed to you")
 .replace("An item was shared with you on ","An item was handed to you on ")
 .replace("An item was shared with you","An item was handed to you")
 .replace("You have been given access to an item on {project_name}:","An item on {project_name} belongs to you now:")
 .replace('label="Shared by"','label="Handed over by"'))
(base/"item_transferred.tsx").write_text(t)
start=shared.index("type ItemSharedProps"); end=shared.index("    <Layout")
due=shared[:start]+'''type ItemsDueProps = {
  project_name: string
  link: string
}

export default function ItemsDue({
  project_name = "{{ project_name }}",
  link = "{{ link }}",
}: ItemsDueProps) {
  return (
'''+shared[end:]
due=(due.replace("Item shared with you","Items due").replace("An item was shared with you on ","Items are due on ")
 .replace("An item was shared with you","Items are due"))
a=due.index("      <Text style={bodyTextStyle}>\n        You have"); b=due.index("      <Text style={bodyTextStyle}>Sign in")
due=due[:a]+'''      <Text style={bodyTextStyle}>
        These items on {project_name} are assigned to you and are due today or
        overdue:
      </Text>
      <Callout>
        {"{% for item in items %}"}
        <Detail label="Item" value="{{ item.title }}" />
        <Detail label="Due on" value="{{ item.due_on }}" />
        {"{% endfor %}"}
      </Callout>
'''+due[b:]
due=due.replace("to see it:","to see them:")
(base/"items_due.tsx").write_text(due)

c="backend/app/crud.py"
sub(c,'''    return user.is_active and user.email_notifications and user.id != actor_id
''','''    return wants_mail(user) and user.id != actor_id


def wants_mail(user: User) -> bool:
    """
    Whether `user` gets mails that can be switched off at all.
    """
    return user.is_active and user.email_notifications
''')
sub(c,'''def ensure_not_archived(item: Item) -> None:''','''class ShareWithOwnerError(HTTPException):
    def __init__(self) -> None:
        super().__init__(status_code=400, detail="Cannot share an item with its owner")


def ensure_not_archived(item: Item) -> None:''')
sub(c,'''    item = _lock_changeable_item(session, item_id)
    insert_statement = (''','''    item = _lock_changeable_item(session, item_id)
    # Checked under the lock: the item may just have been handed to this user
    if item and item.owner_id == user_id:
        raise ShareWithOwnerError
    insert_statement = (''')
sub(c,'''def add_comment(''','''def transfer_item(
    *, session: Sess
... [14253 more characters]
````
<details><summary>result, 3404 chars</summary>

````
0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/items_due.html
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/items_due.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
Success: no issues found in 23 source files
All checks passed!
All checks passed!
unformatted: File would be reformatted
   --> app/crud.py:472:17
    |
471 |         session.delete(share)
    -         _record(
    -             session, item_id=item_id, actor_id=actor_id, action=ItemAction.unshared
    -         )
472 +         _record(session, item_id=item_id, actor_id=actor_id, action=ItemAction.unshared)
473 |     item.owner_id = new_owner_id
    |

1 file would be reformatted, 22 files already formatted
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
Items are due on Full Stack FastAPI Project ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​
... [904 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format app >/dev/null; cat > tests/utils/smtp.py <<'EOF'
import socketserver
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from unittest.mock import patch


class _Handler(socketserver.StreamRequestHandler):
    """Just enough SMTP to accept a mail, or to refuse its recipient."""

    server: FakeSMTPServer

    def reply(self, line: str) -> None:
        self.wfile.write(f"{line}\r\n".encode())

    def handle(self) -> None:
        self.reply("220 fake")
        recipient = ""
        for raw in self.rfile:
            command = raw.decode(errors="replace").strip()
            verb = command[:4].upper()
            if verb == "RCPT":
                recipient = command.split("<", 1)[1].split(">", 1)[0]
                refused = recipient in self.server.refused
                self.reply("550 no such mailbox" if refused else "250 ok")
            elif verb == "DATA":
                self.reply("354 go on")
                for line in self.rfile:
                    if line == b".\r\n":
                        break
                self.server.accepted.append(recipient)
                self.reply("250 queued")
            elif verb == "QUIT":
                self.reply("221 bye")
                return
            else:
                self.reply("250 ok")


class FakeSMTPServer(socketserver.ThreadingTCPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.refused: set[str] = set()
        self.accepted: list[str] = []


@contextmanager
def fake_smtp() -> Iterator[FakeSMTPServer]:
    """A local mail server, set as the configured one."""
    with FakeSMTPServer() as server:
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            settings = "app.core.config.settings"
            with (
                patch(f"{settings}.SMTP_HOST", "127.0.0.1"),
                patch(f"{settings}.SMTP_PORT", server.server_address[1]),
                patch(f"{settings}.SMTP_TLS", False),
                patch(f"{settings}.SMTP_SSL", False),
                patch(f"{settings}.SMTP_USER", None),
                patch(f"{settings}.SMTP_PASSWORD", None),
                patch(f"{settings}.EMAILS_FROM_EMAIL", "info@example.com"),
            ):
                yield server
        finally:
            server.shutdown()
            thread.join()
EOF
cat > tests/utils/person.py <<'EOF'
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.models import ItemCreate, SharePermission, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string


class Person:
    """A new user with their login, and what they can be set up with."""

    def __init__(
        self,
        client: TestClient,
        db: Session,
 
... [21969 more characters]
````
<details><summary>result, 663 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bpoy22013). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tasks/bpoy22013.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**19. Bash** 
````
sleep 30; cat /tmp/claude-0/-work-full-stack-fastapi-template/9edf68a7-e209-4ed0-838d-72b04e4ca99d/tasks/bpoy22013.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,left(query,200) from pg_stat_activity where datname=current_database()"; ps aux | grep -c "[p]ytest"
````
<details><summary>result, 3327 chars</summary>

````
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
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
tests/api/routes/test_overview.py: 6 warnings
tests/api/routes/test_reminders.py: 7 warnings
tests/api/routes/test_tasks.py: 20 warnings
tests/api/routes/test_transfer.py: 12 warnings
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
tests/api/routes/test_overview.py: 6 warnings
tests/api/routes/test_reminders.py: 7 warnings
tests/api/routes/test_tasks.py: 25 warnings
tests/api/routes/test_transfer.py: 10 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
226 passed, 359 warnings in 141.61s (0:02:21)
unformatted: File would be reformatted
   --> tests/api/routes/test_transfer.py:106:38
    |
105 | @pytest.mark.parametrize("permission", list(SharePermission))
    - def test_new_owner_loses_their_share(
    -     world: World, permission: Sha
... [827 more characters]
````
</details>

All 226 tests pass. Now the mutation check the implement skill asks for: break each stated property in the source and confirm a test fails.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format tests; sed -i 's/crud_item = other.item/done_by_them = other.item/; s/other.share(crud_item, me)/other.share(done_by_them, me)/' tests/api/routes/test_overview.py; ruff check . ; ty check app | tail -1
cat > /tmp/mutate.py <<'EOF'
import subprocess
from pathlib import Path
T="tests/api/routes/test_transfer.py"; O="tests/api/routes/test_overview.py"; R="tests/api/routes/test_reminders.py"
c="app/crud.py"; i="app/api/routes/items.py"; o="app/api/routes/overview.py"; u="app/utils.py"
M=[
# transfer
("prev share view",c,"            permission=SharePermission.edit,\n","            permission=SharePermission.view,\n",T),
("keep new owner share",c,"        session.delete(share)\n        _record(session, item_id=item_id, actor_id=actor_id, action=ItemAction.unshared)\n    item.owner_id","        pass\n    item.owner_id",T),
("no shared event",c,"action=ItemAction.shared)\n    session.commit()\n    session.refresh(item)","action=ItemAction.changed)\n    session.commit()\n    session.refresh(item)",T),
("no access recheck",c,"    if get_item_access(session=session, user=actor, item=item) != ItemAccess.owner:\n","    if False:\n",T),
("no item lock",c,"        item = _lock_changeable_item(session, item_id)\n        if not item:","        item = session.get(Item, item_id, populate_existing=True)\n        if not item:",T),
("no share owner check",c,"    if item and item.owner_id == user_id:\n        raise","    if False:\n        raise",T),
("route 403",i,"        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud.ensure_not_archived(item)\n    new_owner","        pass\n    crud.ensure_not_archived(item)\n    new_owner",T),
("route archived",i,"    crud.ensure_not_archived(item)\n    new_owner","    new_owner",T),
("inactive",i,"not new_owner or not new_owner.is_active","not new_owner",T),
("caller access",i,"return to_public(updated_item, new_access)","return to_public(updated_item, ItemAccess.owner)",T),
("own mail",i,"wants_mail = crud.wants_mail_about(new_owner, actor_id=current_user.id)","wants_mail = crud.wants_mail(new_owner)",T),
("switched off",i,"wants_mail = crud.wants_mail_about(new_owner, actor_id=current_user.id)","wants_mail = new_owner.id != current_user.id",T),
("mail catch",i,'    except Exception:\n        logger.exception("Could not send the item transferred email")','    except ValueError:\n        logger.exception("Could not send the item transferred email")',T),
("title escape",u,'"item_title": html.escape(item_title),\n            "handed_by": html.escape(handed_by)','"item_title": item_title,\n            "handed_by": html.escape(handed_by)',T),
("name escape",u,'"handed_by": html.escape(handed_by)','"handed_by": handed_by',T),
("subject oneline",u,'subject = f\'{project_name} - {handed_by} handed','subject = f\'{project_name} - x handed',T),
# overview
("items not shared",o,"mine = or_(owned_by(current_user), shared_with(current_user))","mine = 
... [3190 more characters]
````
<details><summary>result, 1678 chars</summary>

````
1 file reformatted, 28 files left unchanged
All checks passed!
All checks passed!
ok prev share view 1
ok keep new owner share 1
ok no shared event 1
ok no access recheck 1
ok no item lock 1
ok no share owner check 1
ok route 403 1
ok route archived 1
SURVIVED inactive
ok caller access 1
ok own mail 1
ok switched off 1
ok mail catch 1
ok title escape 1
ok name escape 1
ok subject oneline 1
ok items not shared 1
ok items everybody 1
ok archived 1
ok assigned filter 1
ok overdue <= 1
ok week lower 1
ok week upper 7 1
ok week upper 5 1
ok own comments 1
ok null author 1
ok comments scope 1
ok comment days 8 1
ok comment days 6 1
ok comment tz 1
ok today utc 1
ok super only 1
ok recipient tz 1
ok due today incl 1
ok prefilter 1
ok rem archived 1
ok rem wants 1
ok rem active 1
ok rem order 1
ok rem escape 1
ok rem catch 1
ok count all 1
ok refused success 1
SURVIVED no config
 backend/app/api/main.py                   |  2 +
 backend/app/api/routes/item_shares.py     |  4 +-
 backend/app/api/routes/items.py           | 94 +++++++++++++++++++++++++++++--
 backend/app/crud.py                       | 79 +++++++++++++++++++++++++-
 backend/app/models.py                     | 17 ++++++
 backend/app/utils.py                      | 47 +++++++++++++++-
 specgraph/graph.json                      | 30 ++++++++++
 specgraph/nodes/data-models/DM-EVENT.json |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json |  4 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |  5 +-
 specgraph/nodes/domain/DOM-ACCESS.json    |  2 +-
 specgraph/nodes/features/APP.json         |  4 +-
 specgraph/nodes/policies/POL-BACKEND.json |  4 +-
 13 files changed, 276 insertions(+), 18 deletions(-)
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_transfer.py"); s=p.read_text()
s=s.replace('title="<b>Paint</b> & more")','title="<b>Paint</b> &\\nmore")')
p.write_text(s)
u=Path("app/utils.py"); src=u.read_text()
a=src.index("def generate_item_transferred_email"); b=src.index("def generate_items_due_email")
part=src[a:b].replace('subject=" ".join(subject.split())','subject=subject')
u.write_text(src[:a]+part+src[b:])
import subprocess
print("mutant rc", subprocess.run(["pytest","tests/api/routes/test_transfer.py","-q","-p","no:warnings","-k","mail_names_item"],capture_output=True).returncode)
u.write_text(src)
EOF
cd ..; ursus context --since HEAD --checks 2>&1 | grep -vE "^\s+- " 
````
<details><summary>result, 1813 chars</summary>

````
mutant rc 1
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_history.py -k 'goes_with_item or deleted_account or migration'  # DM-EVENT
cd backend && pytest tests/api/routes/test_transfer.py -k 'not mail'  # HAND-01
cd backend && pytest tests/api/routes/test_transfer.py -k mail  # HAND-02
cd backend && pytest tests/api/routes/test_overview.py  # OVER-01
cd backend && pytest tests/api/routes/test_reminders.py  # OVER-02

# Checks of the rules and contracts that bind them

(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
cd backend && pytest tests/api/routes/test_names.py  # POL-NAMES
cd backend && pytest tests/api/routes/test_item_history.py -k limit  # POL-NEW-API
cd backend && pytest tests/api/routes/test_item_history.py  # DEC-HISTORY, POL-HISTORY
cd backend && pytest tests/api/routes/test_item_archive.py -k only_owner  # POL-CONTENT-ONLY
cd backend && pytest tests/api/routes/test_item_archive.py -k list  # POL-ARCHIVE-HIDDEN
cd backend && pytest tests/api/routes/test_item_archive.py -k 'frozen or meanwhile'  # POL-ARCHIVE-FROZEN
cd backend && pytest tests/api/routes/test_item_comments.py -k 'superuser or mail_recipients'  # POL-COMMENT-PRIVACY
cd backend && pytest tests/api/routes/test_mail_settings.py  # POL-MAIL
cd backend && pytest tests/api/routes/test_tasks.py -k overdue  # POL-DAYS
# By hand: app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.  (DEC-ACCESS)
````
</details>

**22. Bash** 
````
rm -f /tmp/edit.py /tmp/mutate.py
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Repository: `send_email` hides refused mails** (major). The reminders answer needs the number of mails sent, but `app.utils.send_email` returned nothing and the `emails` library fails silently, so a refused address looked like success. Wanted: a result or an exception. Did: `send_email` now returns whether the server accepted the mail; tested against a small local SMTP stub.
- **Graph: backend rule not inherited from the root** (minor). The new features HANDOVER and OVERVIEW were not bound by POL-BACKEND, because it is linked feature by feature instead of to the root APP. `ursus context --since HEAD --titles` showed it; linked both.
- **Tooling: full test run takes about 140 s** (minor), more than the default 120 s command timeout; it moved to the background.
EOF
cd /work/full-stack-fastapi-template/backend && timeout 500 pytest -q -p no:warnings 2>&1 | tail -3; mypy app | tail -1; ty check app | tail -1; ruff check . ; ruff format --check . ; cd .. && ursus check --strict && ursus fmt --check && echo fmt-ok; git status --short
````
<details><summary>result, 1478 chars</summary>

````
........................................................................ [ 95%]
..........                                                               [100%]
226 passed in 146.84s (0:02:26)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
53 files already formatted
ok: 0 error(s), 0 warning(s)
fmt-ok
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/items_due.html
?? backend/tests/api/routes/test_overview.py
?? backend/tests/api/routes/test_reminders.py
?? backend/tests/api/routes/test_transfer.py
?? backend/tests/utils/person.py
?? backend/tests/utils/smtp.py
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/items_due.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**23. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
Add the morning overview, due reminders and handing items over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer,
with two new mail templates. send_email now says whether the mail server
accepted a mail. Sharing an item with its owner is now also refused under
the item lock, so that it cannot race a handover.

Open decisions:
- Archived items and comments on them count in no overview number and are not reminded of; alternative: count new comments on archived items (OVER-01, OVER-02)
- Superusers' overview counts only what is theirs, shared with or assigned to them; alternative: everything they can open (OVER-01)
- "Last seven days" is today and the six days before in the reader's time zone; alternative: the last 168 hours (OVER-01)
- Reminders are sent before the answer and count only mails the server accepted; a second call sends again; alternative: background sending, once per day (OVER-02)
- A superuser who calls the reminders gets their own (OVER-02)
- Deactivated accounts get 404 on transfer, like unknown addresses (HAND-01)
- A handover removes the new owner's share; assignee, due day and other shares stay (HAND-01)
- The history records transferred, plus shared and unshared for the share changes (HAND-01)
- The handover mail names the caller, not the previous owner, when a superuser hands over (HAND-02)
EOF
ursus sync --code backend packages; git status --short; git log --oneline | head -1
````
<details><summary>result, 116 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
c5e1209 Add the morning overview, due reminders and handing items over
````
</details>

I built the overview, the morning reminders and item transfer, and committed them with their spec nodes as one commit (`c5e1209`).

**What's new**
- `GET /api/v1/overview/` returns the four numbers.
- `POST /api/v1/overview/reminders` (superuser only) sends one mail per person and returns `{"sent": n}`.
- `POST /api/v1/items/{id}/transfer` moves ownership, leaves the previous owner with `edit` and mails the new owner.
- There are two new mail templates in `packages/react-email`, and the spec graph has two new features (the overview and the handover) with four behaviors.

Two changes touch existing code:
- **`send_email`:** it now says whether the mail server accepted the mail. Before, a refused address looked like success, so `sent` would have been wrong.
- **Sharing:** sharing an item with someone at the moment it is being handed to them is now refused, so an owner can't end up with a share on their own item.

**Decisions I made for you**
- **Archived items:** they count in none of the four numbers, including comments on them, and get no reminders.
- **Superusers:** their overview counts only what is theirs, shared with them or assigned to them.
- **"Today" and "last seven days":** both follow each reader's time zone. "Last seven days" means today and the six days before, not the last 168 hours.
- **Reminders:** they are sent before the answer comes back, and calling twice sends twice. People who switched mails off or are deactivated get none. A superuser who calls it gets their own.
- **Transfer:**
  - Deactivated accounts give 404, and archived items 409.
  - The new owner's old share is removed. Assignee, due day and other shares stay.
  - The history shows a new action, `transferred`.
  - The mail names whoever did the transfer, even when a superuser does it for someone else.

**Checks**
- `pytest`: 226 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check` are clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync` are ok.
- I deliberately broke the new code in 45 ways and the tests caught 43. The other two changed nothing a caller could see: a duplicate deactivated-account check, and the guard for a missing mail setup.

**Before you ship**
- **Slow reminder calls:** mails go out one after another within the request, so with many recipients the scheduler needs a generous timeout.
- **Comment privacy:** a superuser can transfer an item to themselves and then read its comments. Sharing it with themselves already allows this, but check it against what your privacy statement promises.
- **Frontend client:** I didn't regenerate it (backend only), so it doesn't know the new endpoints or the `transferred` action.

The work log is in `/work/handoff/worklog.md`.
