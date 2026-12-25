# 2 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16290 chars</summary>

````
8f2bae3 Add comments on items and an opt-out for notification mails
937dac7 Let owners archive and restore items
6970374 Add item history, hide other people's addresses, rules for new API parts
ad85475 Initial commit
On branch main
nothing to commit, working tree clean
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
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it
... [13790 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/workflow.md; cat hooks/* 2>/dev/null | head -60; ls hooks .pre-commit* ; ls -a; ls -R backend/app backend/tests; ls backend; cat backend/pyproject.toml
````
<details><summary>result, 26502 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: List the archive
  COMMENT [feature]: Comments on items
    COMMENT-01 [behavior]: Read an item's comments
    COMMENT-02 [behavior]: Comment on an item
    COMMENT-03 [behavior]: Remove a comment
    COMMENT-04 [behavior]: A comment is announced by mail
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Actions on items and shares are recorded
    HIST-03 [behavior]: Removing an account records the lost shares
  NOTIFY [feature]: Mail to people
    NOTIFY-01 [behavior]: Switch mails off and on
  PEOPLE [feature]: How people are shown
    NAME-01 [behavior]: User responses hide other people's addresses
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

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend l
... [24002 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 2123 chars</summary>

````
<persisted-output>
Output too large (32.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/dcdd3dde-f7d7-421c-aca3-6d887c7394ad/tool-results/bj5r9qxar.txt

Preview (start and end):
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
[… 31KB omitted …]
    )
    count = session.exec(count_statement).one()
    statement = (
        select(ItemShare, col(User.email))
        .join(User, col(User.id) == col(ItemShare.user_id))
        .where(ItemShare.item_id == id)
        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.user_id))
        .offset(skip)
        .limit(limit)
    )
    shares = [
        ItemSharePublic.model_validate(share, update={"email": email})
        for share, email in session.exec(statement).all()
    ]
    return ItemSharesPublic(data=shares, count=count)


@router.delete("/{id}/shares/{user_id}")
def delete_item_share(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    user_id: uuid.UUID,
) -> Message:
    """
    Remove a share. Recipients may remove their own.
    """
    item, access = get_item_and_access(session, current_user, id, for_change=True)
    # Without ownership, only one's own existing share (some access) may go
    is_own_share = access is not None and user_id == current_user.id
    if access != ItemAccess.owner and not is_own_share:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    check_not_archived(item)
    if not crud.remove_item_share(
        session=session, item_id=id, user_id=user_id, actor_id=current_user.id
    ):
        raise HTTPException(status_code=404, detail="Share not found")
    return Message(message="Share removed successfully")
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/item_comments.py app/api/main.py app/api/routes/private.py app/utils.py app/email-templates/item_shared.html app/email-templates/item_commented.html
````
<details><summary>result, 2241 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/dcdd3dde-f7d7-421c-aca3-6d887c7394ad/tool-results/bh2mxdhu2.txt

Preview (start and end):
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserMePublic,
    UserPublic,
    UserRegister,
[… 32.4KB omitted …]
om:13px;padding-left:28px" target="_blank"><span><!--[if mso]><i style="mso-font-width:466.6666666666667%;mso-text-raise:19.5" hidden>&#8202;&#8202;&#8202;</i><![endif]--></span><span style="max-width:100%;display:inline-block;line-height:120%;mso-padding-alt:0px;mso-text-raise:9.75px">Go to Dashboard</span><span><!--[if mso]><i style="mso-font-width:466.6666666666667%" hidden>&#8202;&#8202;&#8202;&#8203;</i><![endif]--></span></a><p style="font-size:14px;line-height:23px;color:#64748b;margin:0 0 16px;margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0">Or copy and paste this link into your browser:<br/><a href="{{ link }}" style="color:#00695c;text-decoration-line:none;text-decoration:underline;word-break:break-all" target="_blank">{{ link }}</a></p></td></tr></tbody></table><hr style="width:100%;border:0;border-top:1px solid #dce7e5;margin:36px 0 18px"/><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">© <!-- -->2026<!-- --> <!-- -->{{ project_name }}<!-- -->. All rights reserved.</p><p style="font-size:12px;line-height:20px;color:#64748b;margin:0;margin-top:0;margin-bottom:0;margin-left:0;margin-right:0">You can switch these mails off in your settings.</p></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/test_api_rules.py tests/conftest.py tests/utils/*.py; cat tests/api/routes/test_notifications.py; head -80 tests/api/routes/test_item_history.py; cat app/alembic/versions/ac5018*.py; alembic heads; grep -rn "time_zone\|tzdata\|zoneinfo" app ../uv.lock | head; cat Dockerfile
````

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-02 ITEM-04 HIST-01 HIST-02 HIST-03 NOTIFY-01 MANAGE-05 MANAGE-06 MANAGE-02 DATA-02 COMMENT-04
````
<details><summary>result, 21757 chars</summary>

````
cat: tests/test_api_rules.py: No such file or directory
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
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import Item, ItemShare, SharePermission, User, UserCreate
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_active: bool = True,
    is_superuser: bool = False,
    email_notifications: bool = True,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
        is_superuser=is_superuser,
    )
    user = crud.create_user(session=db, user_create=user_in)
    if not email_notifications:
        user.email_notifications = False
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    ite
... [19257 more characters]
````
</details>
<details><summary>result, 19128 chars</summary>

````
# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# HIST-01 [behavior]: Read an item's history

GET /items/{id}/history answers anybody with access to the item (owner, edit, view) with {data, count}: the item's events newest first, each {action, by, at}, where `by` is the display name of the person who acted, as it is at the time of reading. Events about comments (commented, comment_deleted) are left out, of `data` and `count`, for a caller the item neither belongs to nor is shared with (POL-COMMENT-PRIVACY).
- skip (default 0, not negative) and limit (default 100, 0 to 100); values outside are refused with 422.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Depends on: DM-EVENT

# HIST-02 [behavior]: Actions on items and shares are recorded

Creating an item records created; saving different values records changed; sharing with a new person records shared; giving an existing share another permission records permission_changed; removing a share, by the owner, a superuser or the recipient, records unshared; archiving records archived and restoring records restored (ARCH-01). Each event names the person who sent the request.
- Saving the values an item already has, or repeating a share with the same permission, is not an event.
- Simultaneous requests record only what each of them actually changed.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Depends on: HIST-01

# HIST-03 [behavior]: Removing an account records the lost shares

When an account is deleted (DELETE /users/me or DELETE /users/{user_id}), every item of somebody else that was shared with it records unshared, by the person who deleted the account. 
... [16628 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/dcdd3dde-f7d7-421c-aca3-6d887c7394ad/tool-results/bj5r9qxar.txt"
}
````
<details><summary>result, 37841 chars</summary>

````
1	import uuid
2	from datetime import UTC, datetime
3	from enum import StrEnum
4	
5	from pydantic import EmailStr, field_validator
6	from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true
7	
8	
9	def get_datetime_utc() -> datetime:
10	    return datetime.now(UTC)
11	
12	
13	# Shared properties
14	class UserBase(SQLModel):
15	    email: EmailStr = Field(unique=True, index=True, max_length=255)
16	    is_active: bool = True
17	    is_superuser: bool = False
18	    full_name: str | None = Field(default=None, max_length=255)
19	
20	
21	# Properties to receive via API on creation
22	class UserCreate(UserBase):
23	    password: str = Field(min_length=8, max_length=128)
24	
25	
26	class UserRegister(SQLModel):
27	    email: EmailStr = Field(max_length=255)
28	    password: str = Field(min_length=8, max_length=128)
29	    full_name: str | None = Field(default=None, max_length=255)
30	
31	
32	# Properties to receive via API on update, all are optional
33	class UserUpdate(SQLModel):
34	    email: EmailStr | None = Field(default=None, max_length=255)
35	    is_active: bool | None = None
36	    is_superuser: bool | None = None
37	    full_name: str | None = Field(default=None, max_length=255)
38	    password: str | None = Field(default=None, min_length=8, max_length=128)
39	
40	
41	class UserUpdateMe(SQLModel):
42	    full_name: str | None = Field(default=None, max_length=255)
43	    email: EmailStr | None = Field(default=None, max_length=255)
44	    email_notifications: bool | None = None
45	
46	    @field_validator("email_notifications")
47	    @classmethod
48	    def not_null(cls, value: bool | None) -> bool:
49	        # Leaving the field out keeps the setting; null is not a setting
50	        if value is None:
51	            raise ValueError("must be true or false")
52	        return value
53	
54	
55	class UpdatePassword(SQLModel):
56	    current_password: str = Field(min_length=8, max_length=128)
57	    new_password: str = Field(min_length=8, max_length=128)
58	
59	
60	# Database model, database table inferred from class name
61	class User(UserBase, table=True):
62	    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
63	    hashed_password: str
64	    # Off: no mail except about the account itself
65	    email_notifications: bool = Field(
66	        default=True, sa_column_kwargs={"server_default": true()}
67	    )
68	    created_at: datetime | None = Field(default_factory=get_datetime_utc)
69	    items: list[Item] = Relatio
... [35341 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/item_comments.py app/api/routes/private.py app/utils.py; head -c 1500 app/email-templates/item_shared.html; ls ../packages; ls ../packages/*
````
<details><summary>result, 20063 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserMePublic,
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
def read_users(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [
        crud.user_public(user, show_email=user.id == current_user.id) for user in users
    ]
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
    return crud.user_public(user, show_email=True)


def to_me(user: User) -> UserMePublic:
    public = crud.user_public(user, show_email=True)
    return UserMePublic(
        **public.model_dump(), email_notifications=user.email_notifications
    )


@router.patch("/me", response_model=Us
... [17563 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ARCH-01 ARCH-02 ITEM-05 NAME-01 DM-COMMENT MAIL-01 --rule-titles; ursus context ITEM-02 --checks | head -50; cat backend/tests/api/test_api_rules.py; cat .pre-commit-config.yaml
````
<details><summary>result, 19156 chars</summary>

````
# ARCH-01 [behavior]: Archive and restore an item

POST /items/{id}/archive and POST /items/{id}/restore, for the owner and superusers, answer 200 with the item. Archiving sets `archived_at` to the current time, restoring sets it to null; every returned item has this field. Archiving an archived item or restoring one that is not archived changes nothing, keeps the time and records no event. Otherwise the history records archived or restored.
- Only these two requests set `archived_at`; creating and updating an item ignore it.
- Items that existed before the field are not archived.

Rules: the shared ones, DEC-ACCESS
In: ARCHIVE
Depends on: DM-EVENT, DM-SHARE

# ARCH-02 [behavior]: List the archive

GET /items/?archived=true returns the archived items instead of the others, under the same rules otherwise: without scope and with every scope it holds what that listing would hold of archived items, and `count` counts those. `archived` defaults to false.

Rules: the shared ones, DEC-ACCESS
In: ARCHIVE
Depends on: ARCH-01

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones) and a superuser gets all items, archived ones aside (ARCH-02), newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- Decision: ties in created_at are broken by id desc (all scopes), so that pages are stable.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# NAME-01 [behavior]: User responses hide other people's addresses

Every user the API returns carries `name`, the display name, and `email` only when it is the caller's own account or the request itself sent that address (creating a user, signing up); otherwise `email` is null. This holds for superusers administering accounts too. `full_name` stays the stored value of the account.

Rules: the shared ones
In: PEOPLE

# DM-COMMENT [data_model]: ItemComment table

Table `itemcomment` holds one row per comment: the item, the author, the text (up to 2000 characters) and the time it was written. Rows disappear with their item. Deleting the author's account keeps the comment and forgets who wrote it. Removing a comment deletes its row. Losing the share keeps what one wrote.

Rules: the shared ones
In: COMMENT

# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item
... [16656 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; which bun; ls packages/react-email/emails; cat packages/react-email/emails/item_commented.tsx packages/react-email/package.json; ursus show DATA-01 --checks; ursus show DM-COMMENT --checks; ursus edit --help; ls .git/hooks | grep -v sample
````
<details><summary>result, 5126 chars</summary>

````
/root/.bun/bin/bun
item_commented.tsx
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

type ItemCommentedProps = {
  project_name: string
  item_title: string
  author: string
  link: string
}

export default function ItemCommented({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  author = "{{ author }}",
  link = "{{ link }}",
}: ItemCommentedProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`New comment on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>New comment on an item</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Somebody commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={author} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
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
# DATA-01 [behavior]: Migration adds the share table and is reversible

cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db 
... [2626 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; mkdir -p /work/handoff
T="cd backend && pytest tests/api/routes/test_tasks.py"
set -e
ursus new feature TASK --parent APP --title "Who does what by when" --text "Items are tasks: somebody is in charge of them, by a certain day."
ursus new policy POL-DAYS --severity hard --title "A day is the day where the reader is" --text "Wherever the product speaks of a day (today, overdue, and whatever is added later: due soon, per day, digests), it means the day in the time zone of the person who gets to see it: their \`time_zone\`, not the server's, not UTC and not the sender's. A date such as \`due_on\` is a calendar day: it is stored and shown as entered and never shifted between zones." --link constrains:APP \
 --verification "$T -k overdue_is_the_readers_day" --assert "the same item is overdue for a reader whose day is past due_on and not for one whose day is not"
ursus new data_model DM-TASK --parent TASK --title "Assignee, due day and time zone columns" --text "\`item.assignee_id\` (user, nullable) and \`item.due_on\` (date, nullable), both null for items that existed before. \`user.time_zone\` (not null), \`UTC\` for every account, also those that existed before. An item outlives its assignee's account: the database forgets the assignee." \
 --verification "cd backend && alembic upgrade head && alembic check && alembic downgrade ac5018b45e14 && alembic upgrade head" --assert "the migrations build the columns of the models and are reversible" \
 --verification "$T -k database_forgets" --assert "deleting the account row keeps the item and nulls its assignee"
ursus new behavior TASK-01 --parent TASK --title "Put somebody in charge of an item, by a day" --text "POST /items/ and PUT /items/{id} take \`assignee_id\` and \`due_on\` (a date); null clears, and in PUT a field left out stays. Every returned item has \`assignee_id\`, \`due_on\` and \`assignee_name\` (the display name), each null when unset. An item can be assigned to its owner or to somebody who has it shared with edit, never to anyone else (being a superuser gives no part): 400 \`Item can only be assigned to its owner or someone who can edit it\`, and nothing is saved. An inactive account cannot be newly assigned (same 400); it can stay where it is." \
 --constraint "Only the owner and superusers change assignee_id or due_on. A caller with an edit share who sends a different value gets 403 and nothing of the request is saved; sending the current value is accepted." \
 --constraint "An assignment made at the same time as the assignee loses access or their account is deleted is either undone with it or refused; it never remains and never answers 500." \
 --link implements:DOM-ACCESS --link depends_on:DM-TASK \
 --verification "$T -k 'assign or due_on or database_forgets or concurrent'" --assert "set and cleared with POST and PUT, omitted fields stay" --assert "assignee_name in every item answer" --assert "owner and edit sharee accepted; view sharee, stranger,
... [4100 more characters]
````
<details><summary>result, 3244 chars</summary>

````
created nodes/features/TASK.json
created nodes/policies/POL-DAYS.json
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
note: TASK-04 depends_on TIME-01: there is no node TIME-01 yet. Create it, or `ursus unlink TASK-04 depends_on TIME-01`; until then `ursus check` fails
created nodes/behaviors/TIME-01.json
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, POL-ARCHIVE, TASK, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TIME-01
Changed, but not in what they say: APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04
POL-ARCHIVE	Archived items are out of the way and frozen	binds 42 nodes
POL-DAYS	A day is the day where the reader is	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-MAIL [decision]: Notification mails are sent in the background and may fail silently (constrains COMMENT-04, constrains SHARE-MAIL, constrains TASK-03)
POL-ARCHIVE [policy]: Archived items are out of the way and frozen (constrains APP)
TASK [feature]: Who does what by when (in APP)
POL-DAYS [policy]: A day is the day where the reader is (constrains APP)
DM-TASK [data_model]: Assignee, due day and time zone columns (in TASK)
TASK-01 [behavior]: Put somebody in charge of an item, by a day (in TASK, depends_on DM-TASK, implements DOM-ACCESS)
TASK-02 [behavior]: The assignment ends with the access (in TASK, depends_on HIST-02, depends_on TASK-01)
TASK-03 [behavior]: A new assignee is told by mail (in TASK, depends_on TASK-01)
TASK-04 [behavior]: List my tasks (in TASK, depends_on TASK-01, depends_on TIME-01)
TIME-01 [behavior]: Set one's time zone (in TASK, depends_on DM-TASK)

# Rules that bind them (`ursus show ID` has the text)

- POL-BACKEND [policy]: Backend conventions (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all of them)
- POL-HISTORY [policy]: Whatever is done to an item is in its history (binds all of them)
- POL-NAMES [policy]: Nobody sees somebody else's email address (bin
... [744 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link DEC-ACCESS constrains TASK; ursus edit TASK-01 --constraint "Who can be assigned is not the access level of that person (a superuser has owner access without being assignable): it is decided in one place in backend/app/crud.py, apart from get_item_access."
cat > /tmp/impl.py <<'EOF'
import re
from pathlib import Path

def sub(f, old, new, count=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, "from datetime import UTC, datetime\n", "from datetime import UTC, date, datetime\n")
sub(m, "from enum import StrEnum\n", "from enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(m, '''    return datetime.now(UTC)
''', '''    return datetime.now(UTC)


# Names a user can pick. "localtime" is the server's own zone and "Factory" is
# no zone at all
TIME_ZONES = frozenset(available_timezones()) - {"localtime", "Factory"}
''')
sub(m, '''    email_notifications: bool | None = None

    @field_validator("email_notifications")''', '''    email_notifications: bool | None = None
    time_zone: str | None = Field(default=None, max_length=255)

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in TIME_ZONES:
            raise ValueError("must be a time zone name such as Pacific/Auckland")
        return value

    @field_validator("email_notifications")''')
sub(m, '''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''', '''    # Where the user is: decides which day it is for them
    time_zone: str = Field(
        default="UTC", max_length=255, sa_column_kwargs={"server_default": "UTC"}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''')
sub(m, '''class UserMePublic(UserPublic):
    email_notifications: bool
''', '''class UserMePublic(UserPublic):
    email_notifications: bool
    time_zone: str
''')
sub(m, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database''')
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # Who is in charge: the owner or somebody with an edit share, else nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: d
... [14508 more characters]
````
<details><summary>result, 1961 chars</summary>

````
linked
edited
1:from fastapi import APIRouter
3:from app.api.routes import (
4:    item_comments,
5:    item_shares,
6:    items,
7:    login,
8:    private,
9:    users,
10:    utils,
11:)
12:from app.core.config import settings
14:api_router = APIRouter()
15:api_router.include_router(login.router)
16:api_router.include_router(users.router)
17:api_router.include_router(utils.router)
18:api_router.include_router(items.router)
19:api_router.include_router(item_shares.router)
20:api_router.include_router(item_comments.router)
23:if settings.FASTAPI_ENV == "development":
24:    api_router.include_router(private.router)
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   backend/app/api/routes/items.py
	modified:   backend/app/api/routes/users.py
	modified:   backend/app/crud.py
	modified:   backend/app/models.py
	modified:   backend/app/utils.py
	modified:   specgraph/graph.json
	modified:   specgraph/nodes/decisions/DEC-ACCESS.json
	modified:   specgraph/nodes/decisions/DEC-MAIL.json
	modified:   specgraph/nodes/features/APP.json
	modified:   specgraph/nodes/policies/POL-ARCHIVE.json

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	backend/app/api/routes/tasks.py
	backend/app/email-templates/item_assigned.html
	packages/react-email/emails/item_assigned.tsx
	specgraph/nodes/behaviors/TASK-01.json
	specgraph/nodes/behaviors/TASK-02.json
	specgraph/nodes/behaviors/TASK-03.json
	specgraph/nodes/behaviors/TASK-04.json
	specgraph/nodes/behaviors/TIME-01.json
	specgraph/nodes/data-models/DM-TASK.json
	specgraph/nodes/features/TASK.json
	specgraph/nodes/policies/POL-DAYS.json

no changes added to commit (use "git add" and/or "git commit -a")
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/    items,\n    login,/&/; s/^    private,$/    private,\n    tasks,/; s/^api_router.include_router(item_comments.router)$/&\napi_router.include_router(tasks.router)/' app/api/main.py
python - <<'EOF'
from pathlib import Path
# owner relationship needs to say which of the two user foreign keys it follows
p=Path("app/models.py"); s=p.read_text()
s=s.replace('owner: User | None = Relationship(back_populates="items")','''owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "[Item.owner_id]"},
    )''')
s=s.replace('items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)','''items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "[Item.owner_id]"},
    )''')
p.write_text(s)
EOF
alembic revision --autogenerate -m "Add assignee, due day and time zone" && f=$(ls -t app/alembic/versions/*.py | head -1); cat $f; grep -n "assignee\|foreign" $f
````
<details><summary>result, 4315 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/f86655749c2b_add_assignee_due_day_and_time_zone.py ...  done
"""Add assignee, due day and time zone

Revision ID: f86655749c2b
Revises: ac5018b45e14
Create Date: 2026-12-25 01:27:25.446917

"""
from alembic impor
... [1815 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=$(ls app/alembic/versions/f866*.py)
sed -i "s/op.create_foreign_key(None, 'item'/op.create_foreign_key('item_assignee_id_fkey', 'item'/; s/op.drop_constraint(None, 'item'/op.drop_constraint('item_assignee_id_fkey', 'item'/; /# WARNING: constraint name/,/# https:\/\/alembic/d" $f
alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; alembic downgrade ac5018b45e14 2>&1 | tail -1; alembic upgrade head 2>&1 | tail -1
cat > tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, col, delete, select

from app.core.config import settings
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
)
from tests.utils.comments import (
    ITEMS,
    add_share,
    headers_for,
    make_item,
    make_user,
)
from tests.utils.utils import random_email

API = settings.API_V1_STR
TASKS = f"{API}/tasks/"
ME = f"{API}/users/me"
REFUSED = "Item can only be assigned to its owner or someone who can edit it"
EDIT = SharePermission.edit
VIEW = SharePermission.view


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    mock = MagicMock()
    with (
        patch("app.api.routes.items.send_email", mock),
        patch("app.api.routes.item_shares.send_email", mock),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def put(
    client: TestClient, headers: dict[str, str], item: Item, **body: Any
) -> Response:
    return client.put(f"{ITEMS}/{item.id}", headers=headers, json=body)


def stored(db: Session, item: Item) -> Item:
    db.expire_all()
    return db.get_one(Item, item.id)


def changes(db: Session, item: Item) -> list[uuid.UUID | None]:
    """Who is recorded as having changed the item."""
    db.expire_all()
    statement = select(ItemEvent.actor_id).where(
        ItemEvent.item_id == item.id, ItemEvent.action == ItemAction.changed
    )
    return list(db.exec(statement).all())


def assigned(db: Session, permission: SharePermission = EDIT) -> tuple[Item, User, User]:
    """An item assigned to somebody who has it shared."""
    item, owner = make_item(db)
    user = make_user(db)
    add_share(db, item, user, permission)
    item.assignee_id = user.id
    db.add(item)
    db.commit()
    return item, owner, user


def test_assign_and_due_on(client: TestClient, db: Session) -> None:
    owner = make_user(db, full_name="Olive")
    headers = headers_for(client, db, owner)
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    body = response.json()
    assert (body["assig
... [16579 more characters]
````
<details><summary>result, 2231 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade ac5018b45e14 -> f86655749c2b, Add assignee, due day and time zone
No new upgrade operations detected.
INFO  [alembic.runtime.migration] Running downgrade f86655749c2b -> ac5018b45e14, Add assignee, due day and time zone
INFO  [alembic.runtime.migration] Running upgrade ac5018b45e14 -> f86655749c2b, Add assignee, due day and time zone
1 file reformatted, 23 files left unchanged
All checks passed!
tests/api/routes/test_item_archive.py: 27 warnings
tests/api/routes/test_item_comments.py: 10 warnings
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 8 warnings
tests/api/routes/test_tasks.py: 18 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 29 warnings
tests/api/routes/test_item_comments.py: 12 warnings
tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 9 warnings
tests/api/routes/test_tasks.py: 25 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
195 passed, 309 warnings in 71.97s (0:01:11)
Success: no issues found in 22 source files
All checks passed!
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
R="app/api/routes/items.py"; C="app/crud.py"; T="app/api/routes/tasks.py"; M="app/models.py"; U="app/utils.py"
muts=[
 ("owner-only",R,'access != ItemAccess.owner and any(','False and any('),
 ("owner-only due",R,'for field in ("assignee_id", "due_on")\n    ):','for field in ("assignee_id",)\n    ):'),
 ("check put",R,'        check_assignee(session, item, new_assignee_id)\n','        pass\n'),
 ("check post",R,'        check_assignee(session, new_item, item_in.assignee_id)','        pass'),
 ("recheck same",R,'new_assignee_id and new_assignee_id != item.assignee_id','new_assignee_id'),
 ("inactive",C,'if not user or not user.is_active:','if not user:'),
 ("view ok",C,'share is not None and share.permission == SharePermission.edit','share is not None'),
 ("user lock",C,'user = session.get(User, user_id, with_for_update={"read": True, "key_share": True})','user = session.get(User, user_id)'),
 ("item lock order",C,'        .with_for_update(of=Item, key_share=True)\n',''),
 ("un view",C,'        if permission != SharePermission.edit:','        if False:'),
 ("un edit too",C,'        if permission != SharePermission.edit:','        if True:'),
 ("un remove",C,'    unassign(session=session, item_id=item_id, user_id=user_id, actor_id=actor_id)\n    session.commit()','    session.commit()'),
 ("un account",C,'    unassign(session=session, user_id=user.id, actor_id=actor_id)\n',''),
 ("un item filter",C,'    if item_id:\n','    if False:\n'),
 ("un user filter",C,'filters = [col(Item.assignee_id) == user_id]','filters = [col(Item.assignee_id).is_not(None)]'),
 ("may_notify",R,'if assignee and crud.may_notify(assignee, actor_id=current_user.id):','if assignee:'),
 ("escape",U,'"item_title": html.escape(item_title),\n            "due_on"','"item_title": item_title,\n            "due_on"'),
 ("oneline",U,'''"due_on": due_on.isoformat() if due_on else "No due date",
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    # A subject is a single header line
    return EmailData(html_content=html_content, subject=" ".join(subject.split()))''','''"due_on": due_on.isoformat() if due_on else "No due date",
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    return EmailData(html_content=html_content, subject=subject)'''),
 ("try",R,'    except Exception:\n        logger','    except ZeroDivisionError:\n        logger'),
 ("mine",T,'col(Item.assignee_id) == current_user.id,','col(Item.assignee_id).is_not(None),'),
 ("archived",T,'        col(Item.archived_at).is_(None),\n',''),
 ("nulls",T,'.asc().nulls_last()','.asc().nulls_first()'),
 ("tie created",T,'col(Item.created_at).desc(),','col(Item.created_at).asc(),'),
 ("limit max",T,'ge=0, le=100','ge=0, le=1000'),
 ("limit def",T,'default=100, ge=0','default=50, ge=0'),
 ("skip",T,'skip: int = Query(default=0, ge=0)','
... [797 more characters]
````
<details><summary>result, 3805 chars</summary>

````
owner-only -> caught FAILED tests/api/routes/test_tasks.py::test_assign_and_due_on_are_up_to_owner
owner-only due -> caught FAILED tests/api/routes/test_tasks.py::test_assign_and_due_on_are_up_to_owner
check put -> caught FAILED tests/api/routes/test_tasks.py::test_assign_who_is_accepted - assert 2...
check post -> caught FAILED tests/api/routes/test_tasks.py::test_assign_at_creation_only_oneself
recheck same -> caught FAILED tests/api/routes/test_tasks.py::test_assign_who_is_accepted - assert 4...
inactive -> caught FAILED tests/api/routes/test_tasks.py::test_assign_who_is_accepted - assert 2...
view ok -> caught FAILED tests/api/routes/test_tasks.py::test_assign_who_is_accepted - assert 2...
user lock -> SURVIVED
item lock order -> SURVIVED
un view -> caught FAILED tests/api/routes/test_tasks.py::test_unassigned_when_access_goes[view]
un edit too -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_stays - AssertionError...
un remove -> caught FAILED tests/api/routes/test_tasks.py::test_concurrent_assign_and_loss[share]
un account -> caught FAILED tests/api/routes/test_tasks.py::test_unassigned_when_account_goes[True]
un item filter -> caught FAILED tests/api/routes/test_tasks.py::test_unassigned_when_access_goes[owner]
un user filter -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_stays - AssertionError...
may_notify -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_mail - AssertionError:...
escape -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_mail - assert 'Tea &lt...
oneline -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_mail - assert 'Full St...
try -> caught FAILED tests/api/routes/test_tasks.py::test_assignment_mail_opt_out_and_problems
mine -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - AssertionError: asse...
archived -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - AssertionError: asse...
nulls -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - AssertionError: asse...
tie created -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - AssertionError: asse...
limit max -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - AssertionError: asse...
limit def -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list_default_limit - Assert...
skip -> caught FAILED tests/api/routes/test_tasks.py::test_tasks_list - sqlalchemy.exc.DataE...
overdue <= -> caught FAILED tests/api/routes/test_ta
... [1305 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_tasks.py"); s=p.read_text()
s=s.replace("import uuid\nfrom collections.abc import Generator\n","import time\nimport uuid\nfrom collections.abc import Generator\n")
s=s.replace("from app.core.config import settings\n","from app.core.config import settings\nfrom app.core.db import engine\n")
s=s.replace('''@pytest.mark.parametrize("how", ["owner", "self", "view"])''','''def test_concurrent_assign_waits_for_account_deletion(
    client: TestClient, db: Session
) -> None:
    item, owner = make_item(db)
    user = make_user(db)
    add_share(db, item, user, EDIT)
    headers = headers_for(client, db, owner)
    url, body = f"{ITEMS}/{item.id}", {"assignee_id": str(user.id)}
    with ThreadPoolExecutor(1) as pool, Session(engine) as deleting:
        deleting.exec(delete(User).where(col(User.id) == user.id))
        assigning = pool.submit(client.put, url, headers=headers, json=body)
        time.sleep(0.5)
        assert not assigning.done()
        deleting.commit()
        assert assigning.result().status_code == 400


def test_concurrent_account_deletion_locks_items_first(
    client: TestClient, db: Session
) -> None:
    item, _, user = assigned(db)
    headers = headers_for(client, db, user)
    item_id, user_id = item.id, user.id
    with ThreadPoolExecutor(1) as pool, Session(engine) as assigning:
        # As a change of the item does: lock the item, then the account
        assigning.get(Item, item_id, with_for_update={"key_share": True})
        deleting = pool.submit(client.delete, ME, headers=headers)
        time.sleep(0.5)
        assert not deleting.done()
        statement = select(User.id).where(User.id == user_id)
        # Fails if the deletion already holds the account
        assigning.exec(statement.with_for_update(read=True, key_share=True, nowait=True))
        assigning.commit()
        assert deleting.result().status_code == 200


@pytest.mark.parametrize("how", ["owner", "self", "view"])''')
p.write_text(s)
EOF
ruff format tests/api/routes/test_tasks.py; ruff check tests; python - <<'EOF'
import re,subprocess
src=open('/tmp/mut.py').read()
src=re.sub(r'for name,f,old,new in muts:',"for name,f,old,new in [m for m in muts if m[0] in ('user lock','item lock order')]:",src)
open('/tmp/mut2.py','w').write(src)
EOF
python /tmp/mut2.py; pytest -q -W ignore tests/api/routes/test_tasks.py 2>&1 | tail -3
````
<details><summary>result, 362 chars</summary>

````
1 file reformatted
All checks passed!
user lock -> caught FAILED tests/api/routes/test_tasks.py::test_concurrent_assign_waits_for_account_deletion
item lock order -> caught FAILED tests/api/routes/test_tasks.py::test_concurrent_account_deletion_locks_items_first
.....................                                                    [100%]
21 passed in 26.25s
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template; T="cd backend && pytest tests/api/routes/test_tasks.py"
ursus edit POL-ARCHIVE --verification "$T -k 'unassigned_when_account_goes or tasks_list'" --assert "account deletion clears assignments on archived items too" --assert "GET /tasks/ leaves archived items out" >/dev/null
ursus check --strict; ursus fmt --check && echo fmt-ok; ursus affected --since HEAD
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (major, guess) Request: `assignee_id`/`due_on` are "set like the title". DOM-ACCESS: who is in charge and whatever is added to items later is up to owner. Tried to read both as true: same requests (POST/PUT), but owner/superuser only; edit sharees get 403 on a different value. If "like the title" meant "edit sharees may too", DOM-ACCESS has to be changed by the owner.
- (minor, conflict) POL-ARCHIVE lets account deletion remove only *shares* on archived items; the request needs the assignment removed too. Extended the exception to assignments.
- (minor, guess) Request does not say whether deactivating an account counts as the account "going". Treated it as not (as for shares, DATA-02); no new assignment to an inactive account.
- (minor, repository) The threaded race test did not fail when either lock was removed. Added two tests that hold the lock from a second session.
EOF
cd backend && ursus show DATA-01 --checks | sed -n 3p > /tmp/d.sh; (cd .. && bash /tmp/d.sh 2>&1 | tail -1); alembic current 2>&1 | tail -1
pytest -q -W ignore 2>&1 | tail -3; mypy app; ty check app; ruff check app; ruff format app --check; cd ../packages/react-email && bunx biome check emails/item_assigned.tsx 2>&1 | tail -15; cd ../..; git status --short; which typos
````
<details><summary>result (error), 2217 chars</summary>

````
Exit code 1
ok: 0 error(s), 0 warning(s)
fmt-ok
Changed: DEC-MAIL, POL-ARCHIVE, TASK, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TIME-01
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENT-04
POL-ARCHIVE	Archived items are out of the way and frozen	binds 42 nodes
POL-DAYS	A day is the day where the reader is	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
No new upgrade operations detected.
f86655749c2b (head)
........................................................................ [ 73%]
.....................................................                    [100%]
197 passed in 120.99s (0:02:00)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
22 files already formatted
Checked 1 file in 4ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/test_api_rules.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-ARCHIVE.json
?? backend/app/alembic/versions/f86655749c2b_add_assignee_due_day_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? backend/tests/api/routes/test_tasks.py
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TIME-01.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/features/TASK.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A backend packages specgraph; git commit -q -F - <<'EOF'
Add assignees, due days, a task list and time zones

Items get assignee_id and due_on, GET /tasks/ lists what is assigned to the
caller, new assignees are told by mail, and /users/me has a time_zone that
decides which day "overdue" refers to.

Open decisions:
- Only owner and superusers change assignee_id/due_on; edit sharees get 403 on a different value (alternative: they may, as with the title; needs DOM-ACCESS changed). TASK-01
- POL-ARCHIVE old: "it still removes that account's shares, those on archived items too, and records them." new: "... removes that account's shares and assignments, ..." (an assignment cannot outlive its account). POL-ARCHIVE
- Losing the assignment records `changed` in the history (alternative: a new action). TASK-02
- Deactivating an account keeps its assignments; it cannot be newly assigned (alternative: unassign). TASK-01, TASK-02
- A superuser without an edit share is not assignable. TASK-01
- Mail only when the assignee changes, not when only the day does. TASK-03
- Ties in /tasks/: newest item first; limit is 0 to 100. TASK-04
EOF
ursus sync --code backend packages; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 221 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-ARCHIVE.json          |   9 +-
 specgraph/nodes/policies/POL-DAYS.json             |  21 +
 25 files changed, 1196 insertions(+), 23 deletions(-)
````
</details>

The feature is built in `backend/` and committed as one commit, with the spec graph updated to match.

**What you get**
- Items now have `assignee_id` and `due_on`, set through `POST /items/` and `PUT /items/{id}`, and answers include `assignee_name`.
- Only the owner or somebody with an `edit` share can be assigned; anyone else gets 400.
- The assignment is cleared when that person's share is removed or downgraded to `view`, or their account is deleted. The item's history records the change.
- A new assignee is mailed the title and due day, unless they assigned themselves or have mails switched off.
- `GET /tasks/` lists your assigned items, earliest due first and undated last, with `overdue` worked out in your own time zone.
- `/users/me` has the new `time_zone` setting.
- There is a database migration, a new mail template, and a new rule in the graph (`POL-DAYS`) so that future features count days the same way.

**Decisions I made for you**
- **Who can change assignee and due day:** only the owner and superusers. You wrote "set like the title", and `edit` users can change the title. But an existing rule (`DOM-ACCESS`) says who is in charge is up to the owner, so they get 403. If you meant they should be able to, that rule needs changing.
- **Archived items:** I widened one rule (`POL-ARCHIVE`) so that deleting an account also clears its assignments on archived items, not just its shares.
- **Deactivated accounts:** they keep their existing assignments and show as `Former member`, but can't be newly assigned.
- **Superusers:** they can't be assigned to an item unless they own it or have an `edit` share.
- **Mail:** it goes out only when the assignee changes, not when only the due day does.
- **History:** losing an assignment is recorded as `changed` rather than as a new kind of event.
- **Task list:** items with the same due day are ordered newest first, and `limit` can be at most 100.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 197 passed |
| `mypy app`, `ty check app`, `ruff check app`, `ruff format app --check` | clean |
| `alembic check`, downgrade and upgrade | clean |
| Biome on the new mail template source | clean |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |

I also broke the new behaviour on purpose, one property at a time, to see whether the tests notice. Two locks that protect against simultaneous requests could be removed without any test failing, so I added a test for each, and both now catch it.

The pre-commit hooks didn't run, so the spelling check (`typos`) was skipped. I didn't regenerate the frontend client, since this work is backend only. The work log is in `/work/handoff/worklog.md`.
