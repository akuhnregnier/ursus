# 1 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline | head -5; ls; ls .claude/skills specgraph specgraph/nodes /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15160 chars</summary>

````
On branch main
nothing to commit, working tree clean
b3a1348 Add assignees, due dates, a task list and time zones
fc9c105 Add comments on items and a setting to switch mails off
a3e8d7f Add an archive for items
c84e932 Add item history and stop showing other people's email addresses
bcd42bf Initial commit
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
    - You have just read the rules in full in the outlin
... [12660 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 13257 chars</summary>

````
# Nodes

APP [feature]: The product
  ARCHIVE [feature]: Archive
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: Lists show either the archive or the rest
    ARCH-03 [behavior]: An archived item cannot be changed
    DM-ARCHIVE [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on items
    COM-01 [behavior]: Members read an item's comments
    COM-02 [behavior]: Members add a comment
    COM-03 [behavior]: Authors and the item's owner remove comments
    COM-04 [behavior]: A comment mails the owner and earlier commenters
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: Item history
    DEC-EVENTS [decision]: History is written by the crud function that makes the change
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing is recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
    HIST-05 [behavior]: Archiving and restoring is recorded
    HIST-06 [behavior]: Comments are recorded, for members' eyes only
  MAILS [feature]: Which mails people get
    MAIL-SET-01 [behavior]: People switch mails off and on in their own settings
    MAIL-SET-02 [behavior]: The test mail respects the setting
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User responses name people without their address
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
      MANAGE-01 [beh
... [10757 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.ico'; cat pyproject.toml; cat /opt/ursus/docs/minimalism.md; ls /opt/ursus/docs
````
<details><summary>result, 11741 chars</summary>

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
app/alembic/versions/5f1c2a9d7b34_add_itemevent_table.py
app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/a4b7c9d2e1f3_add_item_comments_and_mail_setting.py
app/alembic/versions/b7e2c4a19d05_add_assignee_due_date_and_time_zone.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_comments.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/tasks.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/comment_added.html
app/email-templates/item_assigned.html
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
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_comments.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_mail_settings.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_tasks.py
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
    "pyda
... [9241 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/tasks.py app/api/main.py app/api/deps.py
````
<details><summary>result, 13092 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(
    item: Item, access: ItemAccess, assignee_names: dict[uuid.UUID, str]
) -> ItemPublic:
    name = assignee_names.get(item.assignee_id) if item.assignee_id else None
    return ItemPublic.model_validate(
        item, update={"access": access, "assignee_name": name}
    )


def items_to_public(
    session: SessionDep, current_user: User, items: Sequence[Item]
) -> list[ItemPublic]:
    """
    The items as the caller sees them.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    names = crud.get_assignee_names(session=session, items=items)
    # An item whose share was removed since the page was read is dropped
    return [
        to_public(item, accesses[item.id], names)
        for item in items
        if item.id in accesses
    ]


def one_to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    names = crud.get_assignee_names(session=session, items=[item])
    return to_public(item, access, names)


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: date | None
) -> None:
    """
    Send the assignment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_assigned_email(
            email_to=email_to, item_title=item_title, due_on=due_on
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item assigned email")


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    ski
... [10592 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/models.py
````
<details><summary>result, 26877 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select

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
    UserMePublic,
    UserPublic,
    UserUpdate,
    get_datetime_utc,
)


def display_name(user: User | None) -> str:
    """
    How a person is named to others. Never contains the domain of their address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def to_user_public(
    user: User, *, viewer: User, sent_email: str | None = None
) -> UserPublic:
    """
    The account as `viewer` may see it.

    The address is only given to its holder, or handed back to a caller who sent
    it in the same request.
    """
    is_self = user.id == viewer.id
    shows_email = is_self or user.email == sent_email
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if shows_email else None,
            "full_name": user.full_name if is_self or user.is_active else None,
            "name": display_name(user),
        },
    )


def to_user_me(user: User) -> UserMePublic:
    """
    One's own account, with the settings only its holder sees.
    """
    public = to_user_public(user, viewer=user)
    return UserMePublic(
        **public.model_dump(),
        email_notifications=user.email_notifications,
        time_zone=user.time_zone,
    )


def wants_mail_about(recipient: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail `recipient` about what `actor_id` did. Not for account mails.
    """
    return (
        recipient.id != actor_id
        and recipient.is_active
        and recipient.email_notifications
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
    user_data = user_in.model_dump(exclude_unset
... [24377 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context DOM-ACCESS DEC-EVENTS TASK-05 TZ-01 TASK-03 TASK-04 HIST-03 MANAGE-01 MANAGE-03 ITEM-06 ITEM-07 COM-01 ARCH-03 DM-EVENT DM-SHARE
````
<details><summary>result, 25338 chars</summary>

````
# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read, and work on the content of the item, that is its title and description. view may only read. Everything else about an item (whether it is put away, who gets to see it, who is in charge of it, and whatever else is added to items) is changed only by owner access, that is the owner and superusers. So neither edit nor view may archive or restore the item, delete it or share it on (manage shares), with one exception: any user may remove their own share. Comments are apart from these levels: they belong to the item's members, that is its owner and those with a share, view included. Every member may read and add them and remove their own, the item's owner may remove any, and being a superuser gives nothing. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.


# DEC-EVENTS [decision]: History is written by the crud function that makes the change

Changes to items and shares, and account deletion, go through the functions in backend/app/crud.py (create_item, update_item, set_item_share, remove_item_share, set_item_archived, create_item_comment, delete_item_comment, delete_user), which add the history entry to the same transaction. Routes do not write items, shares or comments themselves; only deleting an item does, since its history goes with it. Deactivating an account or changing its superuser status acts on the account, not on an item: it removes no share and adds no entry.

Rules: the shared ones, POL-BACKEND, POL-NAMES, POL-NEWAPI, POL-HISTORY, POL-ARCHIVE, POL-COMMENT-PRIVACY, POL-MAIL, POL-DAYS
In: HISTORY

# TASK-05 [behavior]: My tasks

When a user calls GET /tasks/, they get {data, count} with the items assigned to them that are not archived, the earliest due_on first and those without one last; each entry is the item as el
... [22838 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/item_shares.py app/email-templates/item_assigned.html tests/conftest.py tests/utils/*.py; sed -n 1,80p tests/api/routes/test_tasks.py; ls ../hooks ../packages; cat ../.pre-commit-config.yaml
````
<details><summary>result, 27157 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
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

... [24657 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import inspect, emails
from emails.backend.smtp import backend, client
from emails.message import Message
print(inspect.getsource(Message.send)); print(inspect.getsource(backend.SMTPBackend)); 
E
ls -R packages/react-email | grep -v node_modules | head -40; cat packages/react-email/package.json; cat packages/react-email/emails/item-assigned.tsx 2>/dev/null; ls node_modules/.bin | grep -i email; which bun node
````
<details><summary>result, 6106 chars</summary>

````
    def send(self,
             to: _AddressList = None,
             set_mail_to: bool = True,
             mail_from: _Address = None,
             set_mail_from: bool = False,
             render: dict[str, Any] | None = None,
             smtp_mail_options: list[str] | None = None,
             smtp_rcpt_options: list[str] | None = None,
             smtp: dict[str, Any] | SMTPBackend | None = None) -> Any:

        if smtp is None:
            smtp = {'host': 'localhost', 'port': 25, 'timeout': 5}

        if isinstance(smtp, dict):
            smtp = self.smtp_pool[smtp]

        if not hasattr(smtp, 'sendmail'):
            raise ValueError(
                "smtp must be a dict or an object with method 'sendmail'. got %s" % type(smtp))

        params = self._prepare_send_params(
            to=to, set_mail_to=set_mail_to, mail_from=mail_from,
            set_mail_from=set_mail_from, render=render,
            smtp_mail_options=smtp_mail_options, smtp_rcpt_options=smtp_rcpt_options)

        return smtp.sendmail(**params)

class SMTPBackend:

    """
    SMTPBackend manages a smtp connection.
    """

    DEFAULT_SOCKET_TIMEOUT = 5

    connection_cls = SMTPClientWithResponse
    connection_ssl_cls = SMTPClientWithResponse_SSL
    response_cls = SMTPResponse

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

    def get_client(self) -> SMTPClientWithResponse:
        if self._client is None:
            self._client = self.smtp_cls(parent=self, **self.smtp_cls_kwargs)
        return self._client

    def close(self) -> None:

      
... [3606 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; cat emails/item_assigned.tsx ui/Callout.tsx
````
<details><summary>result, 2652 chars</summary>

````
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemAssignedProps = {
  project_name: string
  item_title: string
  due_on: string
  link: string
}

export default function ItemAssigned({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  due_on = "{{ due_on }}",
  link = "{{ link }}",
}: ItemAssignedProps) {
  return (
    <Layout
      title={`${project_name} - Item assigned to you`}
      preview={`An item was assigned to you on ${project_name}`}
      project_name={project_name}
      canSwitchOff
    >
      <Heading>An item was assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due on" value={due_on} />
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
... [152 more characters]
````
</details>

Design is settled; I'm now writing the graph nodes and then the code.


**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; ursus context COM-04 ITEM-04 --checks 2>&1 | tail -30; ursus show MANAGE-03 DEC-MAIL; cat specgraph/nodes/behaviors/COM-04*; ursus edit --help
````
<details><summary>result, 8149 chars</summary>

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
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
  - names item and writer, not the text
  - a removed comment still counts
  - failures do not fail the request or the other mails
cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field
  for ITEM-04
  - owner gets owner from POST, GET one, PUT and list
  - a recipient gets view/edit from GET one and list
  - a superuser gets owner on another user's item
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
  for POL-BACKEND
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
{"command":"pytest tests/api/routes/test_item_shares.py::test_shar
... [5649 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
ursus new feature OVERVIEW --parent APP --title "Morning overview" --description "Where people stand: numbers on demand and a reminder mail each morning. Backend only."
ursus new feature HANDOVER --parent APP --title "Handing over items" --description "An item gets a new owner. Backend only."

ursus new behavior OVER-01 --parent OVERVIEW --title "People see in numbers where they stand" \
 --expectation "When a user calls GET /overview/, they get {items, overdue, due_this_week, new_comments}: items they own or have a share on; items assigned to them that are overdue; items assigned to them due today or in the six days after; comments that others wrote in the last seven days on items they are a member of." \
 --constraint "Archived items and their comments count in none of the numbers." \
 --constraint "Superusers get numbers about their own items like everyone: items is not every item in the system, and comments count only where they are the owner or have a share." \
 --constraint "Decision: the last seven days are calendar days where the caller is, today and the six before it, from that first midnight on." \
 --constraint "Comments whose author's account is deleted were written by others and count." \
 --link implements:DOM-ACCESS --link depends_on:TASK-01 --link depends_on:TZ-01 --link depends_on:DM-COMMENT --link depends_on:DM-SHARE \
 --verification "pytest tests/api/routes/test_overview.py -k overview" \
 --assert "items: own and shared, each once, nobody else's, superusers too" \
 --assert "overdue: before the caller's today, assigned to the caller only" \
 --assert "due_this_week: today up to today plus 6, not yesterday or today plus 7, by the caller's time zone" \
 --assert "new_comments: others' only, from the midnight starting today minus 6 in the caller's zone, deleted authors included" \
 --assert "comments on items without membership are not counted, for superusers too" \
 --assert "archived items count nowhere"

ursus new behavior OVER-02 --parent OVERVIEW --title "A morning reminder mails what is overdue or due today" \
 --expectation "When a superuser calls POST /overview/reminders, everyone who has items assigned that are overdue or due today gets one mail listing their titles and days, and the answer is 200 with {sent: number of mails}. Anyone else gets 403 and no mail is sent." \
 --constraint "Overdue and today are by the recipient's time zone. Archived items are left out. Days are written YYYY-MM-DD, earliest first." \
 --constraint "No mail to deactivated accounts or people who switched mails off. The superuser who calls gets theirs: the mail is about due days, not about something they did." \
 --constraint "A mail that cannot be built or sent is logged, not counted in sent, and does not stop the others. Without mail setup sent is 0." \
 --constraint "Decision: the mails are sent before the answer, so that sent counts what the mail server accepted. Nothing is remembered: every call 
... [4170 more characters]
````
<details><summary>result, 8740 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/OVER-02.json
created nodes/behaviors/HAND-01.json
created nodes/behaviors/HAND-02.json
linked
edited
edited
edited
edited
# HAND-01 [behavior]: An owner hands an item to somebody else

When the owner or a superuser sends POST /items/{id}/transfer with email for an active user who does not own the item, that user becomes its owner, the previous owner has an edit share on it, and the answer is 200 with the item as the caller then sees it.
- Errors, in this order: unknown item 404; anyone without owner access 403; archived 409; an address of nobody or of a deactivated account 404 User not found; the owner's own address 400. Nothing changes then.
- A share the new owner had ends. Other shares, the assignee and the due date stay.
- The history gets one transferred entry by the caller. It stands for the share the previous owner gets and the one the new owner loses.
- Decision: a deactivated previous owner gets the edit share too.
- Owner access and archiving are decided on the locked item, and a simultaneous share never leaves the owner with a share.

Rules: the shared ones
In: HANDOVER
Implements: DOM-ACCESS
Depends on: DM-EVENT, DM-SHARE

# HAND-02 [behavior]: The new owner is told by mail

When an item is handed over, the new owner gets one mail with the item title and whom it comes from, which is the previous owner.
- Decision: from is the previous owner also when a superuser hands it over. A superuser taking an item themselves gets no mail.
- The subject is one line, title and name appear escaped in the body, and it links to the frontend. A mail problem or missing mail setup never fails the request.

Rules: the shared ones, DEC-MAIL
In: HANDOVER
Depends on: HAND-01, MAIL-SET-01

# OVER-01 [behavior]: People see in numbers where they stand

When a user calls GET /overview/, they get {items, overdue, due_this_week, new_comments}: items they own or have a share on; items assigned to them that are overdue; items assigned to them due today or in the six days after; comments that others wrote in the last seven days on items they are a member of.
- Archived items and their comments count in none of the numbers.
- Superusers get numbers about their own items like everyone: items is not every item in the system, and comments count only where they are the owner or have a share.
- Decision: the last seven days are calendar days where t
... [6240 more characters]
````
</details>

Graph is written and passes the strict check. Now the code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/edit.py <<'E'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

c = "app/crud.py"
sub(c, "import uuid\nfrom collections.abc import Sequence\nfrom typing import Any\n", "import uuid\nfrom collections.abc import Sequence\nfrom datetime import date, datetime\nfrom typing import Any\nfrom zoneinfo import ZoneInfo\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select\n",
"from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, exists, or_, select\n")
sub(c, '''    return (
        recipient.id != actor_id
        and recipient.is_active
        and recipient.email_notifications
    )
''', '''    return recipient.id != actor_id and accepts_mail(recipient)


def accepts_mail(recipient: User) -> bool:
    """
    Whether `recipient` gets mails that can be switched off.
    """
    return recipient.is_active and recipient.email_notifications


def today_for(user: User) -> date:
    """
    The day where the user is, not the server's.
    """
    return datetime.now(ZoneInfo(user.time_zone)).date()


def owned_and_shared(
    user_id: uuid.UUID,
) -> tuple[ColumnElement[bool], ColumnElement[bool]]:
    """
    Conditions on Item: the user owns it; the user has a share on it.
    """
    is_own = col(Item.owner_id) == user_id
    has_share = exists().where(
        col(ItemShare.item_id) == col(Item.id), col(ItemShare.user_id) == user_id
    )
    return is_own, has_share
''')
sub(c, '''    item = lock_unarchived_item(session=session, item_id=item_id)
    while True:
''', '''    item = lock_unarchived_item(session=session, item_id=item_id)
    # The item may have been handed to them since the caller looked
    if item and item.owner_id == user_id:
        raise refuse_owner_share()
    while True:
''')
sub(c, '''    if item and permission != SharePermission.edit and user_id != item.owner_id:''',
'''    if item and permission != SharePermission.edit:''')
sub(c, '''def refuse_assignee() -> HTTPException:''', '''def refuse_owner_share() -> HTTPException:
    return HTTPException(status_code=400, detail="Cannot share an item with its owner")


def refuse_assignee() -> HTTPException:''')
sub(c, '''def _item_access(''', '''def transfer_item(
    *, session: Session, item_id: uuid.UUID, new_owner_id: uuid.UUID, actor: User
) -> Item:
    """
    Give the item to another account. The previous owner keeps it with `edit`.
    """
    actor_id = actor.id
    while True:
        item = session.get(Item, item_id, populate_existing=True)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        previous_id = item.owner_id
        # The accounts first: see lock_user
        new_owner = lock_user(session
... [15664 more characters]
````
<details><summary>result, 1242 chars</summary>

````
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── comment_added.html
├── item_assigned.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reminder.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/tasks.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MANAGE-03.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-EVENTS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/item_transferred.html
?? backend/app/email-templates/reminder.html
?? packages/react-email/emails/item_transferred.tsx
?? packages/react-email/emails/reminder.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/OVER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend
grep -o '{% [^%]*%}.\{0,0\}\|{{ entry[^}]*}}' app/email-templates/reminder.html
python - <<'E'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text(); assert s.count(old)==1,(f,old); p.write_text(s.replace(old,new))
sub("app/crud.py", ''') -> Item:
    """
    Give the item to another account. The previous owner keeps it with `edit`.
    """''', ''') -> tuple[Item, str]:
    """
    Give the item to another account. The previous owner keeps it with `edit`.

    Also returns the name of that previous owner.
    """''')
sub("app/crud.py", '''        lock_user(session=session, user_id=previous_id)
''', '''        previous = lock_user(session=session, user_id=previous_id)
''')
sub("app/crud.py", '''    # An owner never has a share
''', '''    previous_name = display_name(previous)
    # An owner never has a share
''')
sub("app/crud.py", '''    session.refresh(item)
    return item


def _item_access(''', '''    session.refresh(item)
    return item, previous_name


def _item_access(''')
f="app/api/routes/items.py"
sub(f, '''    previous_owner = crud.display_name(session.get(User, item.owner_id))

    item = crud.transfer_item(''', '''
    item, previous_owner = crud.transfer_item(''')
E
cat > tests/api/routes/test_transfer.py <<'E'
import uuid
from collections.abc import Generator
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserUpdate,
)
from tests.api.routes.test_tasks import Person, assign, new_item, person, share

API = settings.API_V1_STR


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    mock = MagicMock()
    with (
        patch("app.api.routes.items.send_email", mock),
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def transfer(client: TestClient, who: Person, item_id: str, email: str) -> Any:
    return client.post(
        f"{API}/items/{item_id}/transfer", headers=who[1], json={"email": email}
    )


def state(db: Session, item_id: str) -> tuple[Any, ...]:
    db.expire_all()
    item = db.get(Item, uuid.UUID(item_id))
    assert item
    shares = db.exec(select(ItemShare).where(ItemShare.item_id == item.id)).all()
    events = db.exec(
        select(ItemEvent)
        .where(ItemEvent.item_id == item.id)
        .order_by(col(ItemEvent.at))
    ).all()
    return (
        item.owner_id,
        {s.user_id: s.permission for s in shares},
        [(e.action, e.actor_id) for e in events],
    )


@pyte
... [18250 more characters]
````
<details><summary>result, 560 chars</summary>

````
{% for entry in items %}
{{ entry.due_on }}
{{ entry.title }}
{% endfor %}
Command did not complete within its 120s timeout and was moved to the background (ID: b1580ez0b). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/fd2ef2de-a5f9-428b-b566-64aff506f7fd/tasks/b1580ez0b.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**14. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/fd2ef2de-a5f9-428b-b566-64aff506f7fd/tasks/b1580ez0b.output; ps aux | grep -c "[p]ytest"; psql ${DATABASE_URL/+psycopg/} -c "select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 2727 chars</summary>

````
{% for entry in items %}
{{ entry.due_on }}
{{ entry.title }}
{% endfor %}
tests/api/routes/test_transfer.py: 14 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_comments.py: 30 warnings
tests/api/routes/test_item_history.py: 10 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 10 warnings
tests/api/routes/test_names.py: 7 warnings
tests/api/routes/test_overview.py: 16 warnings
tests/api/routes/test_tasks.py: 31 warnings
tests/api/routes/test_transfer.py: 14 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_tasks.py::test_overdue_by_the_callers_day[Pacific/Auckland-today0]
FAILED tests/api/routes/test_tasks.py::test_overdue_by_the_callers_day[Pacific/Honolulu-today1]
FAILED tests/api/routes/test_tasks.py::test_overdue_by_the_callers_day[UTC-today2]
FAILED tests/api/routes/test_tasks.py::test_overdue_by_the_callers_day[Pacific/Kiritimati-today3]
FAILED tests/api/routes/test_tasks.py::test_overdue_by_the_callers_day[Etc/GMT+12-today4]
FAILED tests/api/routes/test_tasks.py::test_day_differs_between_people - Attr...
6 failed, 224 passed, 389 warnings in 148.51s (0:02:28)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
48 files already formatted

[exited with code 0]
0
  pid  | state  | wait_event_type | wait_event |                                                        left                                                        
-------+--------+-----------------+------------+-------------------------------------------------------------
... [227 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_overdue_by_the_callers_day" -B25 -A30 tests/api/routes/test_tasks.py; grep -n "tasks.datetime\|routes.tasks" tests -r
````
<details><summary>result, 2589 chars</summary>

````
480-    for query in ("limit=101", "limit=-1", "skip=-1"):
481-        assert client.get(f"{API}/tasks/?{query}", headers=me[1]).status_code == 422
482-    assert client.get(f"{API}/tasks/").status_code == 401
483-
484-
485-def test_list_gives_100_by_default(client: TestClient, db: Session) -> None:
486-    me = person(client, db)
487-    for _ in range(101):
488-        new_item(client, me, assignee_id=str(me[0].id))
489-    body = get(client, me, "tasks/")
490-    assert (len(body["data"]), body["count"]) == (100, 101)
491-    assert len(get(client, me, "tasks/?limit=100")["data"]) == 100
492-
493-
494-@pytest.mark.parametrize(
495-    ("zone", "today"),
496-    [
497-        # 10:30 UTC on 9 March: the 9th in Auckland and Honolulu, other days further out
498-        ("Pacific/Auckland", date(2030, 3, 9)),
499-        ("Pacific/Honolulu", date(2030, 3, 9)),
500-        ("UTC", date(2030, 3, 9)),
501-        ("Pacific/Kiritimati", date(2030, 3, 10)),
502-        ("Etc/GMT+12", date(2030, 3, 8)),
503-    ],
504-)
505:def test_overdue_by_the_callers_day(
506-    client: TestClient, db: Session, zone: str, today: date
507-) -> None:
508-    me = person(client, db)
509-    for offset in (-1, 0, 1):
510-        due = today + timedelta(days=offset)
511-        new_item(client, me, assignee_id=str(me[0].id), due_on=due.isoformat())
512-    new_item(client, me, assignee_id=str(me[0].id))
513-    r = client.patch(f"{API}/users/me", headers=me[1], json={"time_zone": zone})
514-    assert r.status_code == 200
515-
516-    moment = datetime(2030, 3, 9, 10, 30, tzinfo=UTC)
517-
518-    with clock(moment):
519-        data = get(client, me, "tasks/")["data"]
520-    assert [t["overdue"] for t in data] == [True, False, False, False]
521-    assert data[0]["due_on"] == (today - timedelta(days=1)).isoformat()
522-
523-
524-def test_day_differs_between_people(client: TestClient, db: Session) -> None:
525-    owner, far = person(client, db), person(client, db)
526-    item_id = new_item(client, owner, due_on="2030-03-09")
527-    share(client, owner, item_id, far, "edit")
528-    moment = datetime(2030, 3, 9, 13, 0, tzinfo=UTC)
529-
530-    seen = []
531-    for who, zone in ((owner, "Pacific/Honolulu"), (far, "Pacific/Auckland")):
532-        client.patch(f"{API}/users/me", headers=who[1], json={"time_zone": zone})
533-        assign(client, owner, item_id, who)
534-        with clock(moment):
535-            seen.append(get(client, who, "tasks/")["data"][0]["overdue"])
te
... [89 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend
git checkout app/api/routes/tasks.py
python - <<'E'
import pathlib,re
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text(); assert s.count(old)==count,(f,old,s.count(old)); p.write_text(s.replace(old,new))
sub("app/crud.py", '''def today_for(user: User) -> date:
    """
    The day where the user is, not the server's.
    """
    return datetime.now(ZoneInfo(user.time_zone)).date()


''', '')
sub("app/crud.py", "from datetime import date, datetime\nfrom typing import Any\nfrom zoneinfo import ZoneInfo\n", "from typing import Any\n")
o="app/api/routes/overview.py"
sub(o, "crud.today_for(", "today_for(", 2)
sub(o, '''@router.get("/", ''', '''def today_for(user: User) -> date:
    """
    The day where the user is, not the server's.
    """
    return datetime.now(ZoneInfo(user.time_zone)).date()


@router.get("/", ''')
t="tests/api/routes/test_overview.py"
sub(t, "from datetime import date, datetime, time, timedelta\n", "from datetime import UTC, date, datetime, time, timedelta, tzinfo\n")
sub(t, '''ZONES = ["Pacific/Kiritimati", "Pacific/Pago_Pago"]
''', '''ZONES = ["Pacific/Kiritimati", "Pacific/Pago_Pago"]
# 9 March in UTC, the 10th in Kiritimati, still the 8th in Pago Pago
MOMENT = datetime(2030, 3, 9, 10, 30, tzinfo=UTC)


class Clock(datetime):
    @classmethod
    def now(cls, tz: tzinfo | None = None) -> Clock:
        return cls.fromtimestamp(MOMENT.timestamp(), tz)


@pytest.fixture(autouse=True)
def clock() -> Generator[None]:
    with patch("app.api.routes.overview.datetime", Clock):
        yield
''')
sub(t, "    return datetime.now(ZoneInfo(zone)).date()\n", "    return MOMENT.astimezone(ZoneInfo(zone)).date()\n")
E
pytest -q tests/api/routes/test_overview.py tests/api/routes/test_transfer.py tests/api/routes/test_tasks.py 2>&1 | grep -v Warn | grep -E "passed|failed|Error|^E " | head -30
````
<details><summary>result, 235 chars</summary>

````
Updated 1 path from the index
E       assert 1 == 3
tests/api/routes/test_overview.py:154: AssertionError
E       assert 1 == 3
tests/api/routes/test_overview.py:154: AssertionError
2 failed, 54 passed, 120 warnings in 77.72s (0:01:17)
````
</details>

Those two failures are in my test: comments without an explicit time got the real clock, which lies before the pinned window.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'E'
import pathlib
p=pathlib.Path("tests/api/routes/test_overview.py"); s=p.read_text()
old='''    fields: dict[str, Any] = {"created_at": created_at} if created_at else {}
'''
assert old in s; s=s.replace(old,"")
s=s.replace('''            text="hi",
            **fields,
''','''            text="hi",
            created_at=created_at or MOMENT,
''')
p.write_text(s)
E
pytest -q tests/api/routes/test_overview.py 2>&1 | tail -3; ruff format app tests --check; ruff check app tests
````
<details><summary>result, 600 chars</summary>

````
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
17 passed, 36 warnings in 17.15s
48 files already formatted
All checks passed!
[While this command ran, the kernel killed at least one process for lack of memory. All commands in this session share one memory limit. The killed process may have been a worker that a test or build runner replaced, so this output may not show it. It may also have belonged to another command, a background task or another program under the same limit. If this command was the heavy one, run fewer workers in parallel, or a smaller part at a time.]
````
</details>

Now mutation checks: I break each stated property in turn and confirm a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mut.py <<'E'
import pathlib, subprocess, sys
O="app/api/routes/overview.py"; C="app/crud.py"; I="app/api/routes/items.py"; U="app/utils.py"
TO="tests/api/routes/test_overview.py"; TT="tests/api/routes/test_transfer.py"
M=[
 (O,"where(not_archived, is_mine)","where(is_mine)",TO),
 (O,"where(not_archived, is_mine)","where(not_archived)",TO),
 (O,"col(Item.due_on) < today)","col(Item.due_on) <= today)",TO),
 (O,"not_archived, is_assigned, col(Item.due_on) < today","not_archived, col(Item.due_on) < today",TO),
 (O,".where(not_archived, is_assigned, col(Item.due_on) < today)",".where(is_assigned, col(Item.due_on) < today)",TO),
 (O,"between(today, today + timedelta(days=6))","between(today, today + timedelta(days=7))",TO),
 (O,"today - timedelta(days=6), time.min","today - timedelta(days=7), time.min",TO),
 (O,"ZoneInfo(current_user.time_zone)\n    )","ZoneInfo('UTC')\n    )",TO),
 (O,"is_distinct_from(current_user.id)","__ne__(current_user.id)",TO),
 (O,"            is_mine,\n","",TO),
 (O,"            not_archived,\n            is_mine,","            is_mine,",TO),
 (O,"return datetime.now(ZoneInfo(user.time_zone)).date()","return datetime.now(UTC).date()",TO),
 (O,"col(Item.archived_at).is_(None), col(Item.due_on) <= latest_today","col(Item.due_on) <= latest_today",TO),
 (O,"due_on <= today\n","due_on <= latest_today\n",TO),
 (O,"if not crud.accepts_mail(user):","if False:",TO),
 (O,"col(Item.due_on), col(Item.title), col(Item.id))","col(Item.due_on).desc(), col(Item.title), col(Item.id))",TO),
 (O,"dependencies=[Depends(get_current_active_superuser)],","",TO),
 (O,"        logger.exception(\"Could not send a reminder email\")\n        return False","        raise",TO),
 (U,"return bool(response and response.success)","return True",TO),
 (U,'"title": html.escape(title)','"title": title',TO),
 (I,"if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    # Before the recipient","if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    # Before the recipient",TT),
 (I,"    crud.ensure_not_archived(item)\n","",TT),
 (C,"if get_item_access(session=session, user=actor, item=item) != ItemAccess.owner:","if False:",TT),
 (C,"    ensure_not_archived(item)\n    if not new_owner","    if not new_owner",TT),
 (C,"not new_owner or not new_owner.is_active","not new_owner",TT),
 (C,"if new_owner.id == previous_id:","if False:",TT),
 (C,"permission=SharePermission.edit)\n    )","permission=SharePermission.view)\n    )",TT),
 (C,"col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == new_owner_id","col(ItemShare.item_id) == item_id",TT),
 (C,"        action=ItemAction.transferred,","        action=ItemAction.changed,",TT),
 (C,"    if item and item.owner_id == user_id:","    if False:",TT),
 (I,"recipient, actor_id=current_user.id\n    ):\n        background_tasks.add_task(\n            send_item_trans
... [967 more characters]
````
<details><summary>result, 4641 chars</summary>

````
0 caught app/api/routes/overview.py where(not_archived, is_mine) 1 failed in 1.57s
1 caught app/api/routes/overview.py where(not_archived, is_mine) 1 failed in 1.43s
2 caught app/api/routes/overview.py col(Item.due_on) < today) 1 failed, 2 passed in 4.72s
3 caught app/api/routes/overview.py not_archived, is_assigned, col(Item.due_on) < today 1 failed, 2 passed in 4.66s
4 caught app/api/routes/overview.py .where(not_archived, is_assigned, col(Item.due_on) < today) 1 failed, 2 passed in 4.71s
5 caught app/api/routes/overview.py between(today, today + timedelta(days=6)) 1 failed, 2 passed in 5.18s
6 caught app/api/routes/overview.py today - timedelta(days=6), time.min 1 failed, 4 passed in 7.58s
7 caught app/api/routes/overview.py ZoneInfo(current_user.time_zone)     ) 1 failed, 4 passed in 7.40s
8 caught app/api/routes/overview.py is_distinct_from(current_user.id) 1 failed, 4 passed in 7.26s
9 caught app/api/routes/overview.py             is_mine,  1 failed, 4 passed in 8.90s
10 caught app/api/routes/overview.py             not_archived,             is_mine, 1 failed, 4 passed in 6.50s
11 caught app/api/routes/overview.py return datetime.now(ZoneInfo(user.time_zone)).date() 1 failed, 2 passed in 3.88s
12 caught app/api/routes/overview.py col(Item.archived_at).is_(None), col(Item.due_on) <= latest_ 1 failed, 7 passed in 11.38s
13 caught app/api/routes/overview.py due_on <= today  1 failed, 7 passed in 11.01s
14 caught app/api/routes/overview.py if not crud.accepts_mail(user): 1 failed, 10 passed in 13.52s
15 caught app/api/routes/overview.py col(Item.due_on), col(Item.title), col(Item.id)) 1 failed, 7 passed in 11.13s
16 caught app/api/routes/overview.py dependencies=[Depends(get_current_active_superuser)], 1 failed, 11 passed in 13.14s
17 caught app/api/routes/overview.py         logger.exception("Could not send a reminder email")  1 failed, 12 passed in 14.97s
18 caught app/utils.py return bool(response and response.success) 1 failed, 16 passed in 15.79s
19 caught app/utils.py "title": html.escape(title) 1 failed, 7 passed in 10.63s
20 caught app/api/routes/items.py if access != ItemAccess.owner:         raise HTTPException(s 1 failed, 5 passed in 8.51s
21 caught app/api/routes/items.py     crud.ensure_not_archived(item)  1 failed, 5 passed in 6.44s
22 caught app/crud.py if get_item_access(session=session, user=actor, item=item) ! 1 failed, 6 passed in 8.32s
23 caught app/crud.py     ensure_not_archived(item)     if not new_owner 1 failed, 7 passed in 13.87
... [2141 more characters]
````
</details>

All 34 mutations were caught. Next: tidy the graph's checks, then run the full suite and the linters.


**19. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit HIST-03 --constraint "Handing an item over records only its transferred entry, not shared or unshared for the shares it starts and ends (HAND-01)."
ursus edit MANAGE-03 --verification "pytest tests/api/routes/test_transfer.py -k share_never_given_to_the_owner" --assert "no share for someone who became the owner while the request ran"
ursus edit OVER-01 --drop-verification "test_overview.py"
ursus edit OVER-01 --verification "pytest tests/api/routes/test_overview.py -k 'not reminder'" \
 --assert "items: own and shared, each once, nobody else's, superusers too" \
 --assert "overdue: before the caller's today, assigned to the caller only" \
 --assert "due_this_week: today up to today plus 6, not yesterday or today plus 7, by the caller's time zone" \
 --assert "new_comments: others' only, from the midnight starting today minus 6 in the caller's zone, deleted authors included" \
 --assert "comments on items without membership are not counted, for superusers too" \
 --assert "archived items count nowhere" 2>&1
ursus check --strict; ursus fmt --check && echo fmt-ok; ursus affected --since HEAD | head -30
cd backend && timeout 590 pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -3; which typos; cd ../packages/react-email && npx biome check emails 2>&1 | tail -8
````
<details><summary>result, 1774 chars</summary>

````
edited
edited
error: not a valid node:
  /verification: [] has less than 1 item
edited
ok: 0 error(s), 0 warning(s)
fmt-ok
Changed: MANAGE-03, DEC-MAIL, DM-EVENT, DEC-EVENTS, HIST-03, OVERVIEW, HANDOVER, OVER-01, OVER-02, HAND-01, HAND-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	Archiving and restoring is recorded	via DM-EVENT
HIST-06	Comments are recorded, for members' eyes only	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENTS, DM-COMMENT, COM-01, COM-02, COM-03, COM-04, TASK-04
DEC-EVENTS	History is written by the crud function that makes the change	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
........................................................................ [ 62%]
........................................................................ [ 93%]
..............                                                           [100%]
230 passed in 122.71s (0:02:02)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
48 files already formatted
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
Checked 8 files in 12ms. No fixes applied.
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit OVER-01 --drop-verification "k overview" && ursus context OVER-01 --checks | head -12
ursus check --strict
cat > /work/handoff/worklog.md <<'E'
# Work log

- (minor, guess) The request says new_comments counts comments "on items I can open". Superusers can open every item, but POL-COMMENT-PRIVACY says they learn nothing about comments on items they are not members of. Counted member items only.
- (minor, guess) "Last seven days" is open. POL-DAYS points to calendar days of the reader (today and the six before).
- (major, repo) `send_email` cannot tell that a mail failed: the `emails` library fails silently and returns a response that was only logged. A `sent` count built on it would include failures. It now returns True/False; other callers ignore the value, so their behaviour is unchanged.
- (minor, repo) `test_tasks.py` patches `app.api.routes.tasks.datetime`. Moving "today for this user" into crud broke 6 tests; I reverted that and `overview.py` has its own two-line `today_for`.
- (minor, ursus) `ursus edit ID --drop-verification X` refuses to drop the only check, and I wanted to replace it. Added the new one first, then dropped the old one.
- (minor, repo) `-k overview` selects every test in `test_overview.py` because it matches the module name, so it was a poor filter for one of two nodes. Used `-k 'not reminder'`.
- (minor, environment) Two commands reported that the kernel killed a process for lack of memory. Their own output was complete and the later full test run passed; I do not know which process it was.
E
git add -A && git commit -q -F - <<'E'
Add the morning overview, reminders and handing items over

GET /overview/ counts items, overdue, due this week and new comments.
POST /overview/reminders mails everyone with overdue or due-today items.
POST /items/{id}/transfer gives an item to somebody else; the previous
owner keeps it with edit. send_email now reports whether the mail server
took the mail, and sharing refuses an owner under the item lock too.

Open decisions:
- new_comments counts only items the caller is a member of, not every item a superuser can open (OVER-01)
- last seven days = caller's calendar days, today and six before; not the last 168 hours (OVER-01)
- items counts own and shared items for superusers too, not every item (OVER-01)
- reminders are sent within the request so that sent counts accepted mails; not in the background (OVER-02)
- every call mails again, nothing is remembered; not once per day (OVER-02)
- the superuser who calls gets their own reminder (OVER-02)
- a handover writes one transferred history entry, no shared/unshared entries; old HIST-03 wording had no exception, new: "Handing an item over records only its transferred entry" (HAND-01, HIST-03)
- assignee and due date stay; a deactivated previous owner still gets edit (HAND-01)
- deactivated recipient is 404 like an unknown address (HAND-01)
- the mail names the previous owner, not the superuser wh
... [207 more characters]
````
<details><summary>result, 1070 chars</summary>

````
edited
pytest tests/api/routes/test_overview.py -k 'not reminder'
  for OVER-01
  - items: own and shared, each once, nobody else's, superusers too
  - overdue: before the caller's today, assigned to the caller only
  - due_this_week: today up to today plus 6, not yesterday or today plus 7, by the caller's time zone
  - new_comments: others' only, from the midnight starting today minus 6 in the caller's zone, deleted authors included
  - comments on items without membership are not counted, for superusers too
  - archived items count nowhere
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
  for POL-BACKEND
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
ebefb0b Add the morning overview, reminders and handing items over
 backend/app/api/main.py                           |   2 +
 backend/app/api/routes/items.py                   |  78 +++++-
````
</details>

I built the overview, the morning reminders and the item handover, and committed them as one commit (`ebefb0b`).

**What's new** (all below `/api/v1`):
- **`GET /overview/`:** returns the four numbers. Archived items and their comments are left out, and "today" follows each person's time zone.
- **`POST /overview/reminders`:** superuser only. Each person gets one mail with their overdue and due-today titles and days. A failed mail is logged, isn't counted in `sent`, and doesn't stop the others.
- **`POST /items/{id}/transfer`:** the new owner is told by mail and the previous owner keeps `edit`. An archived item gives 409, and a deactivated recipient gives the same 404 as an unknown address.
- **Two fixes this needed:**
  - `send_email` now reports whether the mail server accepted the mail. Before, failures passed silently, so `sent` would have counted them.
  - Sharing now re-checks that the recipient hasn't just become the owner through a simultaneous handover.

The graph is updated to match, and there are two new mail templates with their React Email sources.

**Decisions for you to overrule** (also listed in the commit message):
- **Superusers and comments:** `new_comments` counts only items you own or have a share on. You wrote "items I can open", which for a superuser is every item, but the privacy rule says they learn nothing about other people's comments.
- **Superusers and `items`:** it counts only their own and shared items, not every item.
- **"Last seven days":** today and the six days before, not the last 168 hours.
- **Reminders:**
  - They are sent before the request answers, so a large user base or a slow mail server will make the scheduler's call slow.
  - Calling the endpoint twice mails everyone twice.
  - The superuser who calls it gets their own reminder.
- **Handover history:** it records a single `transferred` entry, with no separate share or unshare entries. I added that exception to the history rule for sharing.
- **Handover details:** the assignee and due date stay, and a deactivated previous owner still gets `edit`. The mail names the previous owner, even when a superuser did the handover.

**Checks:**
- **Tests:** `pytest` passed, 230 of 230. I also broke the new behaviour in 34 places, one at a time, and a test failed every time.
- **Lint and types:** `mypy app`, `ty check app`, `ruff check`, `ruff format --check`, `alembic check` and Biome on the templates were all clean.
- **Graph:** `ursus check --strict` and `ursus sync` passed.
- **Not run:** the `typos` pre-commit check, because it isn't installed here. No real mail was sent, since the tests replace the mail server.

The work log is in `/work/handoff/worklog.md`.
