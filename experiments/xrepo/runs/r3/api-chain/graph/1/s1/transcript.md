# 1 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10277 chars</summary>

````
c923287 Initial commit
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those t
... [7777 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; for f in specgraph/nodes/*/*; do echo "== $f"; cat $f; done; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (39.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/0674d01d-1995-4f99-a259-ec467364ca8e/tool-results/b4azt34k5.txt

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

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find app tests scripts -name '*.py' | xargs wc -l; ls; cat pyproject.toml
````
<details><summary>result, 3543 chars</summary>

````
   156 app/crud.py
    57 app/api/deps.py
   123 app/api/routes/login.py
   232 app/api/routes/users.py
   159 app/api/routes/item_shares.py
    31 app/api/routes/utils.py
     0 app/api/routes/__init__.py
   143 app/api/routes/items.py
    38 app/api/routes/private.py
    15 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    34 app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    86 app/alembic/env.py
    36 app/main.py
   146 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   171 app/models.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   512 tests/api/routes/test_item_shares.py
   521 tests/api/routes/test_users.py
     0 tests/api/routes/__init__.py
   386 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  3954 total
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests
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
exclude
... [1043 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/0674d01d-1995-4f99-a259-ec467364ca8e/tool-results/b4azt34k5.txt"
}
````
<details><summary>result, 43554 chars</summary>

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
... [41054 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/{items,item_shares,users,private}.py app/api/deps.py
````
<details><summary>result, 28547 chars</summary>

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
... [26047 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/api/routes/{login,utils}.py app/api/main.py app/initial_data.py app/core/db.py; cat tests/conftest.py tests/utils/*.py; sed -n 1,80p tests/api/routes/test_item_shares.py; grep -n "email\b.*==\|shared_by\|def test_share_email" -n tests/api/routes/test_item_shares.py; ls app/email-templates ../packages/react-email/emails ../hooks; ls -a ..; cat ../.pre-commit-config.yaml; grep -rn "full_name\|email" app/email-templates/item_shared.html | head
````
<details><summary>result, 27828 chars</summary>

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
      
... [25328 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; cat components/Admin/EditUser.tsx | sed -n 30,110p; cat components/Admin/columns.tsx; grep -rnE "\.email\b|full_name" --include=*.tsx . | grep -v client/ | head -30
````
<details><summary>result, 6962 chars</summary>

````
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
          <form onSubmit={form.handleSubmit(onSubmit)}>
import type { ColumnDef } from "@tanstack/react-table"

import type { UserPublic } from "@/
... [4462 more characters]
````
</details>

I'm working out where email addresses currently reach other people. The admin user endpoints are the awkward case, so I'm checking what the existing tests and frontend rely on.


**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -nE "\[.email.\]|\.email\b|\"email\" in" tests/api/routes/test_users.py tests/api/routes/test_login.py tests/api/routes/test_private.py tests/api/routes/test_items*.py; sed -n 40,200p tests/api/routes/test_users.py; grep -n "email" tests/api/routes/test_item_shares.py | sed -n 1,60p
````
<details><summary>result, 9433 chars</summary>

````
tests/api/routes/test_users.py:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
tests/api/routes/test_users.py:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
tests/api/routes/test_users.py:57:        assert user.email == created_user["email"]
tests/api/routes/test_users.py:76:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:114:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:198:        assert "email" in item
tests/api/routes/test_users.py:214:    assert updated_user["email"] == email
tests/api/routes/test_users.py:217:    user_query = select(User).where(User.email == email)
tests/api/routes/test_users.py:220:    assert user_db.email == email
tests/api/routes/test_users.py:241:    user_query = select(User).where(User.email == settings.FIRST_SUPERUSER)
tests/api/routes/test_users.py:244:    assert user_db.email == settings.FIRST_SUPERUSER
tests/api/routes/test_users.py:290:    data = {"email": user.email}
tests/api/routes/test_users.py:330:    assert created_user["email"] == username
tests/api/routes/test_users.py:333:    user_query = select(User).where(User.email == username)
tests/api/routes/test_users.py:336:    assert user_db.email == username
tests/api/routes/test_users.py:377:    user_query = select(User).where(User.email == username)
tests/api/routes/test_users.py:410:    data = {"email": user2.email}
tests/api/routes/test_login.py:46:    assert "email" in result
tests/api/routes/test_private.py:25:    assert user.email == "pollo@listo.com"
tests/api/routes/test_items_sharing.py:30:    return authentication_token_from_email(client=client, email=user.email, db=db)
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
    client: TestClient, superuser_token_header
... [6933 more characters]
````
</details>

**9. Bash** 
````
cat /opt/ursus/docs/constraints.md /opt/ursus/docs/layers.md; sed -n 1,80p /opt/ursus/docs/node-types.md; ursus new --help
````
<details><summary>result, 11960 chars</summary>

````
# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N if and only if X `constrains` M for some M in {N} together with all `contains`-ancestors of N.

- Propagation is **downward only**: a constraint on a behavior never affects its feature.
- It is transitive over any number of `contains` levels.
- It is a **union** over several parents: a node contained by two features inherits constraints from both.
- `constrains` itself **never flows over `depends_on`**: a dependency does not pick up its dependents' constraints, nor the reverse.
- The constraint is borne by the constraining node (its `statement` and its `constraints[]`; `ursus context` prints the whole node), with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
- The constraint is marked **inherited** when the attach point is not N itself.

```text
POL-PRIV-01 --constrains--> NOTES --contains--> NOTES-02
```

## Layer rule: through dependencies on layers

Layers carry shared guidance. From a node N the tooling does a breadth-first search (hop distance) over:

- the node's `depends_on` targets, and
- the node's `contains` **parents that are grouping nodes** (`feature` or `layer`).

Every reached node of type `layer` (other than N) is a **layer dependency** at distance d, the hop count of the nearest route.

For each such layer L, take L and everything in the `contains` closure of L. Every constrainer that applies to any of those nodes under the direct rule becomes effective on N, with:

- `via_layers` including L (all layers it came through, nearest first),
- `precedence_distance` = the smallest d among them,
- origin `layer`; or `direct+layer` if it is also effective by t
... [9460 more characters]
````
</details>

Decisions are made; writing the code. One of them matters: superuser user endpoints will stop returning other people's email, because the rule allows only one exception.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1,(path,old)
    s=s.replace(old,new,count)
    open(path,'w').write(s)
m='app/models.py'
sub(m,'''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''','''# Properties to return via API, id is always required.
# email is only set when a user is returned to themselves.
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    display_name: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False
    created_at: datetime | None = None
''')
sub(m,'''# Generic message
''','''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# What happened to an item. No ORM relationships: the database removes the rows
# with the item, and forgets the actor when their account is deleted.
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(20))
    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to return via API, `by` is the actor's display name
class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemEventsPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Generic message
''')

c='app/crud.py'
sub(c,'from sqlmodel import Session, col, select, update\n','from sqlmodel import Session, col, delete, select, update\n')
sub(c,'''    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
''','''    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
''')
sub(c,'    UserCreate,\n    UserUpdate,\n','    UserCreate,\n    UserPublic,\n    UserUpdate,\n')
sub(c,'''    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
''','''    user_data = user_in.model_dump(exclude_unset=True)
    # Clients that send a user back as they got it have no address to send
    if user_data.get("email") is None:
        user_data.pop("email", None)
    extra_data = {}
''')
sub(c,'''# Dummy hash''','''def get_display_name(user: User | None) -> str:
    """
    How a person is named to others. Pass None for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rpartition("@")[0]


def to_user_public(user: User, *, viewer_id: uuid.UUID) -> UserPublic:
    return UserPublic.model_validate(
        user,
        update
... [14707 more characters]
````
<details><summary>result, 5432 chars</summary>

````
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:36.288253

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7da77eb8a43'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemshare',
    sa.Column('item_id', sa.Uuid(), nullable=False),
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
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> a3f1c9d27b54, Add itemevent table
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for sec
... [2932 more characters]
````
</details>

The six failures are expected: four assert the old email wording or signature, two assert that a superuser sees addresses. Updating those and adding the new tests.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 252,300p tests/api/routes/test_item_shares.py; sed -n 414,482p tests/api/routes/test_item_shares.py; sed -n 120,200p tests/api/routes/test_login.py;  grep -n "set_item_share" -B3 -A10 tests/api/routes/test_item_shares.py
````
<details><summary>result, 6801 chars</summary>

````
        status_code=404,
        detail="User not found",
    )


def test_read_shares(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    other_item, _ = make_item(db)
    viewer = make_user(db)
    inactive = make_user(db, is_active=False)
    add_share(db, item, viewer)
    add_share(db, item, inactive, SharePermission.edit)
    add_share(db, other_item, make_user(db))

    expected = [
        {
            "item_id": str(item.id),
            "user_id": str(user.id),
            "email": user.email,
            "permission": permission,
        }
        for user, permission in ((inactive, "edit"), (viewer, "view"))
    ]
    for headers in (headers_for(client, db, owner), superuser_token_headers):
        response = client.get(shares_url(item), headers=headers)
        assert response.status_code == 200
        assert response.json() == {"data": expected, "count": 2}


def test_read_shares_paging(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    now = get_datetime_utc()
    older, tied_a, tied_b = make_user(db), make_user(db), make_user(db)
    for user, created_at in (
        (older, now - timedelta(days=1)),
        (tied_a, now),
        (tied_b, now),
    ):
        db.add(
            ItemShare(
                item_id=item.id,
                user_id=user.id,
                permission=SharePermission.view,
                created_at=created_at,
            )
        )
    db.commit()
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
    for 
... [4301 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit2.py <<'EOF'
def sub(path, old, new, count=1):
    s=open(path).read()
    assert old in s,(path,old)
    open(path,'w').write(s.replace(old,new,count))
t='tests/api/routes/test_item_shares.py'
sub(t,'    user_id = make_user(db).id\n    item_id = item.id\n','    user_id = make_user(db).id\n    item_id, owner_id = item.id, item.owner_id\n') if False else None
s=open(t).read()
start=s.index('def test_concurrent_first_shares_insert_once'); end=s.index('return crud.set_item_share(',start)
sub(t,'                permission=SharePermission.edit,\n            )\n\n    with ThreadPoolExecutor','                permission=SharePermission.edit,\n                actor_id=actor_id,\n            )\n\n    with ThreadPoolExecutor')
sub(t,'    def share(_: int) -> bool:\n','    actor_id = item.owner_id\n\n    def share(_: int) -> bool:\n')
sub(t,'''    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
''','''    shared_by = full_name or caller.email.split("@")[0]
''')
sub(t,'''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
''','''    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
        assert text in kwargs["html_content"]
    assert caller.email not in kwargs["subject"] + kwargs["html_content"]
''')
sub(t,'f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "','f"{settings.PROJECT_NAME} - <b>Bo</b> & Co "')
u='tests/api/routes/test_users.py'
sub(u,'''        assert user
        assert user.email == created_user["email"]''','''        assert user
        assert created_user["email"] is None''')
sub(u,'''    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_get_non_existing_user_as_superuser''','''    existing_user = crud.get_user_by_email(session=db, email=username)
    assert existing_user
    assert str(existing_user.id) == api_user["id"]
    assert api_user["email"] is None


def test_get_non_existing_user_as_superuser''')
EOF
python /tmp/edit2.py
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
from sqlmodel import Session, col, func, select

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
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS
... [17165 more characters]
````
<details><summary>result, 3199 chars</summary>

````
40 files left unchanged
F401 [*] `tests.utils.user.authentication_token_from_email` imported but unused
  --> tests/api/routes/test_names.py:11:30
   |
 9 | from app.core.config import settings
10 | from app.models import User, UserCreate
11 | from tests.utils.user import authentication_token_from_email
   |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
12 | from tests.utils.utils import random_email, random_lower_string
   |
help: Remove unused import: `tests.utils.user.authentication_token_from_email`
   |
10 | from app.models import User, UserCreate
   - from tests.utils.user import authentication_token_from_email
11 | from tests.utils.utils import random_email, random_lower_string
   |

Found 1 error.
[*] 1 fixable with `--fix`.
Success: no issues found in 21 source files
All checks passed!
FAILED tests/api/routes/test_users.py::test_register_user - sqlalchemy.exc.Pe...
FAILED tests/api/routes/test_users.py::test_update_user - sqlalchemy.exc.Pend...
FAILED tests/api/routes/test_users.py::test_update_user_email_exists - sqlalc...
FAILED tests/api/routes/test_users.py::test_delete_user_me - sqlalchemy.exc.P...
FAILED tests/api/routes/test_users.py::test_delete_user_super_user - sqlalche...
FAILED tests/api/routes/test_users.py::test_delete_user_current_super_user_error
FAILED tests/crud/test_user.py::test_create_user - sqlalchemy.exc.PendingRoll...
FAILED tests/crud/test_user.py::test_authenticate_user - sqlalchemy.exc.Pendi...
FAILED tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.P...
FAILED tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc...
FAILED tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlal...
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy....
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user
FAILED tests/crud/test_user.py::test_get_user - sqlalchemy.exc.PendingRollbac...
FAILED tests/crud/test_user.py::test_update_user - sqlalchemy.exc.PendingRoll...
FAILED tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
ERROR tests/api/routes/test_items.py::test_read_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_update_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_delete_item_not_enough_permissions
ERROR tests/api/routes/test_login.py::test_recovery_password - sqlalchemy.exc...
ERROR tests/api/routes/test_login.py::test_recovery_password_user_not_
... [699 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i '/^from tests.utils.user import authentication_token_from_email$/d' tests/api/routes/test_names.py; pytest -q -p no:warnings -x 2>&1 | grep -E "Error|passed|failed|^E|test_" | head -40
````
<details><summary>result, 2838 chars</summary>

````
____________ ERROR at teardown of test_history_of_deactivated_actor ____________
>               raise sa_exc.PendingRollbackError(
E               sqlalchemy.exc.PendingRollbackError: This Session's transaction has been rolled back due to a previous exception during flush. To begin a new transaction with this Session, first issue Session.rollback(). Original exception was: (psycopg.errors.NotNullViolation) null value in column "owner_id" of relation "item" violates not-null constraint
E               DETAIL:  Failing row contains (null, Tea, c8866cbf-bc39-40e1-b343-597f49deb861, null, 2026-12-23 03:08:57.33608+00).
E               [SQL: INSERT INTO item (title, description, id, created_at, owner_id) VALUES (%(title)s::VARCHAR, %(description)s::VARCHAR, %(id)s::UUID, %(created_at)s::TIMESTAMP WITH TIME ZONE, %(owner_id)s::UUID)]
E               [parameters: {'title': 'Tea', 'description': None, 'id': UUID('c8866cbf-bc39-40e1-b343-597f49deb861'), 'created_at': datetime.datetime(2026, 12, 23, 3, 8, 57, 336080, tzinfo=datetime.timezone.utc), 'owner_id': None}]
E               (Background on this error at: https://sqlalche.me/e/20/gkpj) (Background on this error at: https://sqlalche.me/e/20/7s2a)
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/session.py:975: PendingRollbackError
______________________ test_history_of_deactivated_actor _______________________
E           psycopg.errors.NotNullViolation: null value in column "owner_id" of relation "item" violates not-null constraint
E           DETAIL:  Failing row contains (null, Tea, c8866cbf-bc39-40e1-b343-597f49deb861, null, 2026-12-23 03:08:57.33608+00).
    def test_history_of_deactivated_actor(client: TestClient, db: Session) -> None:
tests/api/routes/test_item_history.py:221: 
E           sqlalchemy.exc.IntegrityError: (psycopg.errors.NotNullViolation) null value in column "owner_id" of relation "item" violates not-null constraint
E           DETAIL:  Failing row contains (null, Tea, c8866cbf-bc39-40e1-b343-597f49deb861, null, 2026-12-23 03:08:57.33608+00).
E           [SQL: INSERT INTO item (title, description, id, created_at, owner_id) VALUES (%(title)s::VARCHAR, %(description)s::VARCHAR, %(id)s::UUID, %(created_at)s::TIMESTAMP WITH TIME ZONE, %(owner_id)s::UUID)]
E           [parameters: {'title': 'Tea', 'description': None, 'id': UUID('c8866cbf-bc39-40e1-b343-597f49deb861'), 'created_at': datetime.datetime(2026, 12, 23, 3, 8, 57, 336080, tzinfo=datetime.timezone.utc), 'owner_id': None}]
E      
... [338 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/item_in=Item(title="Tea", owner_id=owner.id),/item_in=ItemCreate(title="Tea"),/; s/^    Item,\n    ItemAction,/&/' tests/api/routes/test_item_history.py; sed -i 's/^    ItemAction,$/    ItemAction,\n    ItemCreate,/' tests/api/routes/test_item_history.py; ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -15; git status --short
````
<details><summary>result, 1677 chars</summary>

````
19 files left unchanged
All checks passed!
ERROR tests/api/routes/test_users.py::test_get_existing_user_as_superuser - K...
ERROR tests/api/routes/test_users.py::test_get_non_existing_user_as_superuser
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - Ke...
ERROR tests/api/routes/test_users.py::test_retrieve_users - KeyError: 'access...
ERROR tests/api/routes/test_users.py::test_update_password_me - KeyError: 'ac...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_password_me_same_password_error
ERROR tests/api/routes/test_users.py::test_update_user - KeyError: 'access_to...
ERROR tests/api/routes/test_users.py::test_update_user_not_exists - KeyError:...
ERROR tests/api/routes/test_users.py::test_update_user_email_exists - KeyErro...
ERROR tests/api/routes/test_users.py::test_delete_user_me_as_superuser - KeyE...
ERROR tests/api/routes/test_users.py::test_delete_user_super_user - KeyError:...
ERROR tests/api/routes/test_users.py::test_delete_user_not_found - KeyError: ...
ERROR tests/api/routes/test_users.py::test_delete_user_current_super_user_error
2 failed, 83 passed, 39 errors in 71.60s (0:01:11)
 M app/api/main.py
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
?? app/alembic/versions/a3f1c9d27b54_add_itemevent_table.py
?? app/api/routes/item_history.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings 2>&1 | grep -E "^FAILED|^E " | head -30; psql "${DATABASE_URL/+psycopg/}" -c "select email,is_superuser from \"user\" limit 10; select count(*) from \"user\""
````
<details><summary>result, 814 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bzjh8hx2e). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/0674d01d-1995-4f99-a259-ec467364ca8e/tasks/bzjh8hx2e.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**16. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/0674d01d-1995-4f99-a259-ec467364ca8e/tasks/bzjh8hx2e.output | head -60
````
<details><summary>result, 109 chars</summary>

````
 email | is_superuser 
-------+--------------
(0 rows)

 count 
-------
     0
(1 row)


[exited with code 0]
````
</details>

Re-running the full suite. The earlier cascade of errors came from leftover rows after one bad test of mine had aborted the session.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; time (pytest -q -p no:warnings 2>&1 | tail -8)
````
<details><summary>result, 235 chars</summary>

````
........................................................................ [ 58%]
....................................................                     [100%]
124 passed in 107.66s (0:01:47)

real	1m52.573s
user	0m54.562s
sys	0m9.534s
````
</details>

Code is done: 124 tests pass. Now the graph.


**18. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/graph.py <<'EOF'
import json, subprocess, glob
def ursus(*a):
    r=subprocess.run(['ursus',*a],capture_output=True,text=True)
    if r.returncode: raise SystemExit(f"{a}: {r.stdout}{r.stderr}")
def path(i): return glob.glob(f'specgraph/nodes/*/{i}.json')[0]
def edit(i,fn):
    p=path(i); d=json.load(open(p)); fn(d); json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
def pt(*t): return "cd backend && pytest "+" ".join(t)
H="tests/api/routes/test_item_history.py"; N="tests/api/routes/test_names.py"; S="tests/api/routes/test_item_shares.py"
def new(type_,id_,title,parent=None,constraints=None,links=(),**kw):
    a=['new',type_,id_,'--title',title]
    for k in ('description','expectation','statement','category','severity','rationale'):
        if k in kw: a+=['--'+k,kw[k]]
    if 'cmd' in kw:
        a+=['--verification',kw['cmd']]
        for x in kw.get('asserts',[]): a+=['--assert',x]
    if parent: a+=['--parent',parent]
    ursus(*a)
    if constraints: edit(id_,lambda d:d.update(constraints=constraints))
    for e,t in links: ursus('link',id_,e,t)

new('feature','APP','The backend API',description="Everything backend/ offers below /api/v1: items, sharing them, their history, and how people are named.")
ursus('link','APP','contains','SHARE')
new('feature','HISTORY','What happened to an item',parent='APP',description="The record of everything people did to an item and to who can reach it.")
new('feature','NAMES','How people are named to others',parent='APP',description="Endpoints that show or mention another person do so without giving away their email address.")

new('policy','POL-NAMES',"Nobody is shown another person's email address",severity='hard',
 statement="No API response and no mail shows a person somebody else's email address. The single exception is the shares of an item (the `email` of ItemSharePublic, in the list and in the answer to sharing), where the owner typed the address in. Everywhere else a person is named by their display name: the full name without surrounding whitespace; if there is none, the part of the address before the last `@`; `Former member` if the account is deactivated or deleted. Superusers get no further exception. A person sees their own address, and mail sent to a person may contain it.",
 cmd=pt(N, S+"::test_share_email_sent_on_first_share_only", H+"::test_history_names", H+"::test_history_of_deactivated_actor", H+"::test_history_records_account_deletion"),
 asserts=["no other user's address in user responses, the recovery preview or the share mail","full name, local part and Former member for deactivated and for deleted accounts"],
 constraints=["The display name is computed only by crud.get_display_name; API users are built with crud.to_user_public, never returned as ORM objects.",
  "A full name is shown as its owner wrote it."])
ursus('link','POL-NAMES','constrains','APP')

new('policy','POL-NEWAPI','Limits and status codes of added endpoints',severi
... [8608 more characters]
````
<details><summary>result, 2156 chars</summary>

````
formatted nodes/behaviors/MAIL-01.json
formatted nodes/data-models/DM-HISTORY.json
formatted nodes/behaviors/NAME-01.json
formatted nodes/behaviors/NAME-02.json
4 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DOM-ACCESS, DEC-ACCESS, MAIL-01, APP, HISTORY, NAMES, POL-NAMES, POL-NEWAPI, POL-HISTORY, DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07
POL-NAMES	Nobody is shown another person's email address	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
POL-NEWAPI	Limits and status codes of added endpoints	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
POL-HISTORY	Item history is complete	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-02
````
</details>

**19. Bash** 
````
sed -i 's/Items and shares are written only through the helpers in app\/crud.py that record the event (create_item, update_item, set_item_share, delete_item_share, delete_user)./Items are created and changed, and shares written, only through the helpers in app\/crud.py that record the event (create_item, update_item, set_item_share, delete_item_share, delete_user)./' specgraph/nodes/policies/POL-HISTORY.json && cd backend
echo "== base source, new tests"; git stash push -q -- app && mv app/api/routes/item_history.py /tmp/ih.py && pytest -q -p no:warnings tests/api/routes/test_names.py "tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only" 2>&1 | tail -8; git stash pop -q; mv /tmp/ih.py app/api/routes/item_history.py; git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess
H="tests/api/routes/test_item_history.py"; N="tests/api/routes/test_names.py"
C="app/crud.py"; R="app/api/routes/item_history.py"
M=[
(R,".created_at).desc()",".created_at).asc()",H),
(R,"le=100)] = 100","le=1000)] = 100",H),
(R,"le=100)] = 100","le=100)] = 50",H),
(R,"skip: Annotated[int, Query(ge=0)]","skip: int",H),
(R,"select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)","select(func.count()).select_from(ItemEvent)",H),
(R,".where(ItemEvent.item_id == id)\n        .order_by",".order_by",H),
(R,".offset(skip)",".offset(0)",H),
(R,"if not crud.get_item_access(session=session, user=current_user, item=item):","if False:",H),
(C,"session.refresh(db_item, with_for_update=True)","session.refresh(db_item)",H+"::test_concurrent_identical_saves_record_once"),
(C,"if any(getattr(db_item, name) != value for name, value in update_dict.items()):","if True:",H),
(C,", col(ItemShare.permission) != permission)",")",H),
(C,"            action=ItemAction.unshared,\n        )\n    # Write","            action=ItemAction.changed,\n        )\n    # Write",H),
(C,"    session.flush()\n    session.exec(delete(Item)","    session.exec(delete(Item)",H),
(C,".where(col(ItemShare.user_id) == user.id)\n",".where(col(ItemShare.user_id) != user.id)\n",H),
(C,"if user is None or not user.is_active:","if user is None:",H+" "+N),
(C,'(user.full_name or "").strip()','(user.full_name or "")',H),
(C,'"email": user.email if user.id == viewer_id else None','"email": user.email',N),
(C,'    if user_data.get("email") is None:\n        user_data.pop("email", None)\n','',N),
("app/api/routes/login.py","    if user.id != current_user.id:\n","    if False:\n",N),
("app/utils.py",'"username": html.escape(email),','"username": email,',N),
]
for f,a,b,t in M:
    s=open(f).read(); assert a in s,(f,a)
    open(f,'w').write(s.replace(a,b,1))
    try:
        r=subprocess.run("pytest -x -q -p no:warnings "+t,shell=True,capture_output=True,text=True,timeout=300)
        print("caught" if r.returncode else "SURVIVED", f, repr(a[:60]), flush=True)
    finally:
        open(f,'w').write(s)
EOF
timeout 560 python /tmp/mut.py; git diff --stat
````
<details><summary>result, 4373 chars</summary>

````
== base source, new tests
=========================== short test summary info ============================
FAILED tests/api/routes/test_names.py::test_superuser_sees_no_addresses - Ass...
FAILED tests/api/routes/test_names.py::test_superuser_creates_and_updates_users_without_echo
FAILED tests/api/routes/test_names.py::test_own_address_is_returned - KeyErro...
FAILED tests/api/routes/test_names.py::test_password_recovery_preview_hides_address
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
6 failed, 1 passed in 4.41s
 M app/api/main.py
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
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/a3f1c9d27b54_add_itemevent_table.py
?? app/api/routes/item_history.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? ../specgraph/nodes/behaviors/HIST-01.json
?? ../specgraph/nodes/behaviors/HIST-02.json
?? ../specgraph/nodes/behaviors/HIST-03.json
?? ../specgraph/nodes/behaviors/HIST-04.json
?? ../specgraph/nodes/behaviors/HIST-05.json
?? ../specgraph/nodes/behaviors/NAME-01.json
?? ../specgraph/nodes/behaviors/NAME-02.json
?? ../specgraph/nodes/data-models/DM-HISTORY.json
?? ../specgraph/nodes/features/APP.json
?? ../specgraph/nodes/features/HISTORY.json
?? ../specgraph/nodes/features/NAMES.json
?? ../specgraph/nodes/policies/POL-HISTORY.json
?? ../specgraph/nodes/policies/POL-NAMES.json
?? ../specgraph/nodes/policies/POL-NEWAPI.json
caught app/api/routes/item_history.py '.created_at).desc()'
caught app/api/routes/item_history.py 'le=100)] = 100'
caught app/api/routes/item_history.py 'le=100)] = 100'
caught app/api/routes/item_history.py 'skip: Annotated[int, Query(ge=0)]'
caught app/api/routes/item_history.py 'select(func.count()).select_from(ItemEvent).where(ItemEvent.'
caught app/api/routes/item_history.py '.where(ItemEvent.item_id == id)\n        .order_by'
caught app/api/routes/item_history.py '.offset(skip)'
caught app/api/routes/item_history.py 'if no
... [1873 more characters]
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major, spec conflict:** the request allows one exception to "nobody sees another person's address", but existing tests (`test_users.py`: create and read-by-id as superuser) assert that superusers get addresses, POL-BACKEND said "existing tests keep passing unchanged", and the frontend admin screens show and require `email`. Decided for the request's wording: `email` is null for others, two assertions changed, POL-BACKEND reworded. The frontend was not touched (backend only).
- **major, guess:** the display-name rule applied to `full_name` in user responses would let the admin edit form save "Former member" as somebody's name. Added `display_name` and left `full_name` as stored.
- **minor, guess:** "everything we add from now on" has no natural place in a graph whose rules attach to features. Added an umbrella feature APP and a policy that names the existing endpoint groups as exempt.
- **minor, tests:** the `db` fixture is one session for the whole run, so one bad insert in a new test of mine made later tests and the teardown fail with PendingRollbackError. Fixed the test and re-ran.
EOF
ruff check app tests; ruff format app tests --check; mypy app; ty check app; alembic upgrade head >/dev/null 2>&1; alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1; alembic downgrade c7da77eb8a43 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1
python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']" 2>/dev/null && echo dm-share ok
pytest -q -p no:warnings 2>&1 | tail -4; cd ..; ursus check --strict; ursus fmt --check && echo fmt ok; git status --short | grep frontend
````
<details><summary>result, 384 chars</summary>

````
All checks passed!
40 files already formatted
Success: no issues found in 21 source files
All checks passed!
No new upgrade operations detected.
dm-share ok
........................................................................ [ 58%]
....................................................                     [100%]
124 passed in 110.84s (0:01:50)
ok: 0 error(s), 0 warning(s)
fmt ok
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template && git add -A backend specgraph && git commit -q -F - <<'EOF'
Add item history and stop showing other people's email addresses

GET /api/v1/items/{id}/history lists who created, changed, shared,
re-permissioned and unshared an item. Events are written in the same
transaction as the change, including shares that end with an account.

Other people are named by full name, address local part or "Former
member". User endpoints return `email: null` for anyone but the caller
and gain `display_name`; the frontend admin screens are not adapted.

Open decisions:
- Superuser user endpoints hide addresses too; alternative: exempt user administration (POL-NAMES, NAME-01)
- email null plus new display_name, full_name stays as stored; alternative: overwrite full_name (NAME-01)
- PATCH /users/{id} ignores `email: null`; alternative: 422 (NAME-01)
- The answer to POST shares keeps `email`, as part of the share list; alternative: drop it (POL-NAMES)
- The password recovery preview shows the name; its token still encodes the address (NAME-02)
- A full name containing an address is shown as written; alternative: filter it (POL-NAMES)
- Deleting an account records `unshared`; deactivating or changing superuser status records nothing (POL-HISTORY, HIST-04)
- History names are looked up at reading time, not frozen at the event (HIST-01)
- History limit is 0..100, default 100; negative skip or limit is 422 (HIST-01)
- The new-API rules exempt the existing endpoint groups (POL-NEWAPI)
EOF
ursus sync --code backend/app backend/tests 2>&1 | tail -5; git status --short
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

I built the item history and stopped other people's email addresses from being shown. It is all in one commit, and the spec graph describes the new state.

**What you get**
- `GET /api/v1/items/{id}/history` returns `action`, `by` and `at`, newest first. Anyone who can open the item can see it, and `limit` above 100 gives 422.
- History is recorded for creating, changing, sharing, changing a permission and unsharing. It also covers a share that ends because the person's account is deleted.
- Other people are now named by full name, the part before `@`, or `Former member`, including in the share mail and the password recovery preview.
- There is one new migration. You asked for 201 on new things, but this work adds no endpoint that creates anything.

**Check before releasing: the admin screens**
You allowed only one exception for addresses, so superusers no longer see them either. `GET`, `POST` and `PATCH` on `/users` now return `email: null` for anyone but yourself, plus a new `display_name`.

The frontend, which I didn't touch, will show a blank email column. Its "Edit user" form requires an email, so an admin can't save without typing one, and whatever they type replaces the user's address. If admins should keep seeing addresses, that is a small change; otherwise the frontend needs updating first.

**Other decisions I made for you**
- **Stored names:** `full_name` in user responses is left as stored, so saving the edit form can't turn someone's name into "Former member".
- **Share response:** the answer to sharing an item still includes the email that was typed in.
- **Not recorded:** deactivating an account or changing superuser status adds no history entry, because no item or share changes.
- **Names in history:** they are looked up when the history is read, so a later rename or deactivation shows on old entries.
- **Addresses as names:** if someone put an email address in their full name, it is shown as written.
- **Recovery preview:** it shows the name, but the reset link in it still encodes the address the superuser typed.

The commit message lists these and the smaller choices under `Open decisions`.

**Checks**
- `pytest`: 124 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check` and downgrade/upgrade: fine.
- `ursus check --strict`, `fmt --check` and `sync`: ok.
- I broke 20 key lines on purpose and the tests caught 19. The other was a redundant `flush()` that the database library already performs on its own.

I changed some existing tests: two no longer expect a superuser to see addresses, the share mail tests expect names only, and one passes the new `actor_id` argument. The work log is in `/work/handoff/worklog.md`.
