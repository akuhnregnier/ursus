# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git status -sb; git log --oneline | head; ls -a . backend docs /work/ursus/template /work/ursus/template/*; cat AGENTS.md CLAUDE.md
````
<details><summary>result (error), 914 chars</summary>

````
Exit code 1
## main
3d5fc62 Start
ls: cannot access 'docs': No such file or directory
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
uv.lock

/work/ursus/template:
.
..
ci
docs
skills

/work/ursus/template/ci:
.
..
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
.
..
spec

/work/ursus/template/skills:
.
..
ursus-adopt
ursus-audit
ursus-sync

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
cat: AGENTS.md: No such file or directory
cat: CLAUDE.md: No such file or directory
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/*.md ci/*; ls -R docs; cd /work/full-stack-fastapi-template; ls .agents .claude .claude/skills .github/workflows; cat .pre-commit-config.yaml
````
<details><summary>result, 13720 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [11220 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | xargs wc -l; cd app; cat main.py core/*.py api/main.py api/deps.py api/routes/*.py
````
<details><summary>result, 25735 chars</summary>

````
     8 .dockerignore
     8 .gitignore
    65 Dockerfile
   145 README.md
    71 alembic.ini
     0 app/__init__.py
     1 app/alembic/README
    86 app/alembic/env.py
    25 app/alembic/script.py.mako
     0 app/alembic/versions/.keep
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
     0 app/api/__init__.py
    57 app/api/deps.py
    14 app/api/main.py
     0 app/api/routes/__init__.py
   107 app/api/routes/items.py
   123 app/api/routes/login.py
    38 app/api/routes/private.py
   232 app/api/routes/users.py
    31 app/api/routes/utils.py
     0 app/core/__init__.py
    91 app/core/config.py
    33 app/core/db.py
    36 app/core/security.py
    68 app/crud.py
     0 app/email-templates/new_account.html
     0 app/email-templates/reset_password.html
     0 app/email-templates/test_email.html
    23 app/initial_data.py
    36 app/main.py
   126 app/models.py
   125 app/utils.py
    82 pyproject.toml
     5 scripts/format.sh
     9 scripts/lint.sh
    10 scripts/prestart.sh
     8 scripts/test.sh
     5 scripts/tests-start.sh
     0 tests/__init__.py
     0 tests/api/__init__.py
     0 tests/api/routes/__init__.py
   164 tests/api/routes/test_items.py
   191 tests/api/routes/test_login.py
    26 tests/api/routes/test_private.py
   521 tests/api/routes/test_users.py
    42 tests/conftest.py
     0 tests/crud/__init__.py
   130 tests/crud/test_user.py
     0 tests/scripts/__init__.py
     0 tests/utils/__init__.py
    16 tests/utils/item.py
    49 tests/utils/user.py
    26 tests/utils/utils.py
  3114 total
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
    gener
... [23235 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py app/initial_data.py app/alembic/env.py app/alembic/versions/*.py scripts/prestart.sh Dockerfile pyproject.toml README.md
````
<details><summary>result, 2230 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b6584a01-d3ae-4c21-9201-8eb5616f8169/tool-results/b2niu6c72.txt

Preview (first 2KB):
import uuid
from datetime import UTC, datetime

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel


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
    password: str | None = Field(default=None, max_length=128)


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


...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/api/routes/*.py backend/tests/crud/*.py backend/tests/conftest.py
````
<details><summary>result, 2247 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b6584a01-d3ae-4c21-9201-8eb5616f8169/tool-results/bn6m05wkf.txt

Preview (start and end):
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from tests.utils.item import create_random_item


def test_create_item(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    data = {"title": "Foo", "description": "Fighters"}
    response = client.post(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
[… 32KB omitted …]
    assert authenticated_user.hashed_password.startswith("$argon2")

    verified, updated_hash = verify_password(
        password, authenticated_user.hashed_password
    )
    assert verified
    # Should not need another update since it's already argon2
    assert updated_hash is None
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
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat compose*.yml .env deployment.md development.md README.md; cat deployment-docker-compose.md | head -150; cat .github/workflows/deploy*.yml; ls packages backend/app/email-templates; ls -R packages | head -30
````
<details><summary>result, 29299 chars</summary>

````
services:

  proxy:
    restart: always
    ports:
      # Listen on port 80, default for HTTP, necessary to redirect to HTTPS
      - "80:80"
      # Listen on port 443, default for HTTPS
      - "443:443"
    volumes:
      # Mount the volume to store the certificates
      - traefik-certificates:/certificates
    command:
      # Enable Docker in Traefik, so that it reads labels from Docker services
      - --providers.docker
      # Do not expose all Docker services, only the ones explicitly exposed
      - --providers.docker.exposedbydefault=false
      # Create an entrypoint "http" listening on port 80
      - --entrypoints.http.address=:80
      # Redirect all HTTP traffic to HTTPS
      - --entrypoints.http.http.redirections.entrypoint.to=https
      - --entrypoints.http.http.redirections.entrypoint.scheme=https
      # Create an entrypoint "https" listening on port 443
      - --entrypoints.https.address=:443
      # Store the Let's Encrypt certificates in the mounted volume
      - --certificatesresolvers.le.acme.storage=/certificates/acme.json
      # Use the TLS Challenge for Let's Encrypt
      - --certificatesresolvers.le.acme.tlschallenge=true
      # Enable the access log, with HTTP requests
      - --accesslog
      # Enable the Traefik log, for configurations and errors
      - --log

  db:
    restart: always

  adminer:
    restart: always
    labels:
      # Route HTTPS traffic for the Adminer subdomain
      - traefik.http.routers.adminer-https.rule=Host(`adminer.${DOMAIN:?Variable not set}`)
      - traefik.http.routers.adminer-https.entrypoints=https
      - traefik.http.routers.adminer-https.tls=true
      # Use the Let's Encrypt resolver
      - traefik.http.routers.adminer-https.tls.certresolver=le

  backend:
    restart: always
    environment:
      FRONTEND_HOST: https://${DOMAIN:?Variable not set}
    labels:
      # Route HTTPS traffic for this domain
      - traefik.http.routers.backend-https.rule=Host(`${DOMAIN:?Variable not set}`)
      - traefik.http.routers.backend-https.entrypoints=https
      - traefik.http.routers.backend-https.tls=true
      # Use the Let's Encrypt resolver
      - traefik.http.routers.backend-https.tls.certresolver=le

volumes:
  # Create a volume to store the certificates, even if the container is recreated
  traefik-certificates:
services:

  proxy:
    image: traefik:v3.7
    ports:
      - "80:80"
      - "8090:8080"
    # Duplicate the command from compose.yml to add --api.insecure=true
    c
... [26799 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/b6584a01-d3ae-4c21-9201-8eb5616f8169/tool-results/b2niu6c72.txt"
}
````
<details><summary>result, 35073 chars</summary>

````
1	import uuid
2	from datetime import UTC, datetime
3	
4	from pydantic import EmailStr
5	from sqlmodel import Field, Relationship, SQLModel
6	
7	
8	def get_datetime_utc() -> datetime:
9	    return datetime.now(UTC)
10	
11	
12	# Shared properties
13	class UserBase(SQLModel):
14	    email: EmailStr = Field(unique=True, index=True, max_length=255)
15	    is_active: bool = True
16	    is_superuser: bool = False
17	    full_name: str | None = Field(default=None, max_length=255)
18	
19	
20	# Properties to receive via API on creation
21	class UserCreate(UserBase):
22	    password: str = Field(min_length=8, max_length=128)
23	
24	
25	class UserRegister(SQLModel):
26	    email: EmailStr = Field(max_length=255)
27	    password: str = Field(min_length=8, max_length=128)
28	    full_name: str | None = Field(default=None, max_length=255)
29	
30	
31	# Properties to receive via API on update, all are optional
32	class UserUpdate(SQLModel):
33	    email: EmailStr | None = Field(default=None, max_length=255)
34	    is_active: bool | None = None
35	    is_superuser: bool | None = None
36	    full_name: str | None = Field(default=None, max_length=255)
37	    password: str | None = Field(default=None, max_length=128)
38	
39	
40	class UserUpdateMe(SQLModel):
41	    full_name: str | None = Field(default=None, max_length=255)
42	    email: EmailStr | None = Field(default=None, max_length=255)
43	
44	
45	class UpdatePassword(SQLModel):
46	    current_password: str = Field(min_length=8, max_length=128)
47	    new_password: str = Field(min_length=8, max_length=128)
48	
49	
50	# Database model, database table inferred from class name
51	class User(UserBase, table=True):
52	    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
53	    hashed_password: str
54	    created_at: datetime | None = Field(default_factory=get_datetime_utc)
55	    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
56	
57	
58	# Properties to return via API, id is always required
59	class UserPublic(UserBase):
60	    id: uuid.UUID
61	    created_at: datetime | None = None
62	
63	
64	class UsersPublic(SQLModel):
65	    data: list[UserPublic]
66	    count: int
67	
68	
69	# Shared properties
70	class ItemBase(SQLModel):
71	    title: str = Field(min_length=1, max_length=255)
72	    description: str | None = Field(default=None, max_length=255)
73	
74	
75	# Properties to receive on item creation
76	class ItemCreate(ItemBase):
77	    pass
78	
79	
80	# Properties to receive on
... [32573 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/b6584a01-d3ae-4c21-9201-8eb5616f8169/tool-results/bn6m05wkf.txt"
}
````
<details><summary>result, 39073 chars</summary>

````
1	import uuid
2	
3	from fastapi.testclient import TestClient
4	from sqlmodel import Session
5	
6	from app.core.config import settings
7	from tests.utils.item import create_random_item
8	
9	
10	def test_create_item(
11	    client: TestClient, superuser_token_headers: dict[str, str]
12	) -> None:
13	    data = {"title": "Foo", "description": "Fighters"}
14	    response = client.post(
15	        f"{settings.API_V1_STR}/items/",
16	        headers=superuser_token_headers,
17	        json=data,
18	    )
19	    assert response.status_code == 200
20	    content = response.json()
21	    assert content["title"] == data["title"]
22	    assert content["description"] == data["description"]
23	    assert "id" in content
24	    assert "owner_id" in content
25	
26	
27	def test_read_item(
28	    client: TestClient, superuser_token_headers: dict[str, str], db: Session
29	) -> None:
30	    item = create_random_item(db)
31	    response = client.get(
32	        f"{settings.API_V1_STR}/items/{item.id}",
33	        headers=superuser_token_headers,
34	    )
35	    assert response.status_code == 200
36	    content = response.json()
37	    assert content["title"] == item.title
38	    assert content["description"] == item.description
39	    assert content["id"] == str(item.id)
40	    assert content["owner_id"] == str(item.owner_id)
41	
42	
43	def test_read_item_not_found(
44	    client: TestClient, superuser_token_headers: dict[str, str]
45	) -> None:
46	    response = client.get(
47	        f"{settings.API_V1_STR}/items/{uuid.uuid4()}",
48	        headers=superuser_token_headers,
49	    )
50	    assert response.status_code == 404
51	    content = response.json()
52	    assert content["detail"] == "Item not found"
53	
54	
55	def test_read_item_not_enough_permissions(
56	    client: TestClient, normal_user_token_headers: dict[str, str], db: Session
57	) -> None:
58	    item = create_random_item(db)
59	    response = client.get(
60	        f"{settings.API_V1_STR}/items/{item.id}",
61	        headers=normal_user_token_headers,
62	    )
63	    assert response.status_code == 403
64	    content = response.json()
65	    assert content["detail"] == "Not enough permissions"
66	
67	
68	def test_read_items(
69	    client: TestClient, superuser_token_headers: dict[str, str], db: Session
70	) -> None:
71	    create_random_item(db)
72	    create_random_item(db)
73	    response = client.get(
74	        f"{settings.API_V1_STR}/items/",
75	        headers=superuser_token_headers,
76	    )
77	    as
... [36573 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/*.tsx packages/react-email/package.json backend/scripts/test*.sh .github/workflows/test-backend.yml .github/workflows/pre-commit.yml CONTRIBUTING.md; cat frontend/src/routes/reset-password.tsx; git log -3 --format=%B; command -v lychee markdownlint-cli2
````
<details><summary>result, 19633 chars</summary>

````
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type NewAccountProps = {
  project_name: string
  username: string
  password: string
  link: string
}

export default function NewAccount({
  project_name = "{{ project_name }}",
  username = "{{ username }}",
  password = "{{ password }}",
  link = "{{ link }}",
}: NewAccountProps) {
  return (
    <Layout
      title={`${project_name} - New account`}
      preview={`Your ${project_name} account is ready`}
      project_name={project_name}
    >
      <Heading>Welcome to {project_name}!</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Your account has been successfully created and is ready to use. These
        are your credentials:
      </Text>
      <Callout>
        <Detail label="Username" value={username} />
        <Detail label="Password" value={password} />
      </Callout>
      <Text style={bodyTextStyle}>
        Get started by signing in to your dashboard:
      </Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
      <Text style={supportingTextStyle}>
        For security reasons, change your password after your first sign in.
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
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ResetPasswordProps = {
  project_name: string
  username: string
  link: string
  valid_hours: string
}

export default function ResetPassword({
  project_name = "{{ project_name }}",
  username = "{{ username }}",
  link = "{{ link }}",
  valid_hours = "{{ valid_hours }}",
}: ResetPasswordProps) {
  return (
    <Layout
      title={`${project_name} - Password recovery`}
      preview={`Reset your ${project_name} password`}
      project_name={project_name}
    >
      <Heading>Reset yo
... [17133 more characters]
````
</details>

I've read the server code, tests, email templates and deployment docs. Next I'm setting up the `spec` branch and writing the spec.


**11. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && cp ci/github-workflow.yml .github/workflows/spec.yml && python3 -I - <<'E'
p='.github/workflows/spec.yml'
s=open(p).read()
s=s.replace("on: pull_request\n","on: pull_request\npermissions:\n  contents: read\n")
s=s.replace("fetch-depth: 0 # the check looks at every commit of the pull request\n","fetch-depth: 0 # the check looks at every commit of the pull request\n          persist-credentials: false\n")
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          # Only the parts that docs/spec describes. Add frontend when the web app has its spec.\n          CODE: "backend packages/react-email :!*.md"')
open(p,'w').write(s)
E
printf '# Instructions for agents\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n' > AGENTS.md
git add AGENTS.md ci docs/spec/README.md .github/workflows/spec.yml && git commit -qm "Set up the spec and its check

Spec: none (setup)
mkdir -p docs/spec/product/{accounts,items,operation} docs/spec/technical
cat > docs/spec/product/general.md <<'E'
# The product as a whole

## Goals

People keep their own list of items behind their own account.

## Rules

### There are users and superusers

A superuser is an administrator: they manage all accounts and can list, change and delete everybody's items.
Every other user manages their own account and their own items.

### Accounts and items need a sign-in

Without signing in, somebody can only sign up, sign in, ask for a password reset, set a new password with a reset link and ask whether the server is up.
A server in development mode also lets them create accounts in a second way.
Looking up the description of the programming interface needs no sign-in either.

### Long lists come in pages

A list of accounts or items returns at most 100 entries unless the caller asks for another number.
The caller can skip entries to get the following ones.
Among entries whose creation time is known, the newest comes first.

### Other programs use the same interface as the web app

Everything the server does with accounts and items is offered under the address path `/api/v1`.
The server publishes a machine-readable description of this interface and a page to try it out.
E
cat > docs/spec/product/accounts/general.md <<'E'
# Accounts

## Goals

People get an account of their own without waiting for anybody, and administrators keep control over who has one.

## Rules

### An account is known by its e-mail address

No two accounts have exactly the same address.
An address and a full name have at most 255 characters each, and the full name may be left out.

### Passwords have 8 to 128 characters

This holds when somebod
... [10058 more characters]
````
<details><summary>result (error), 240 chars</summary>

````
Exit code 1
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat .fastapicloudignore .dockerignore backend/.dockerignore .gitignore; grep -rn "FASTAPI_ENV" --exclude-dir=node_modules --exclude-dir=.claude --exclude-dir=.agents . | grep -v '^./docs'; head -20 .github/workflows/actions.lock
````
<details><summary>result, 2054 chars</summary>

````
.env
!backend/app/frontend/
.git
**/__pycache__
**/.venv
backend/htmlcov
frontend/blob-report
frontend/dist
frontend/node_modules
frontend/playwright-report
frontend/test-results
node_modules
# Python
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.venv
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
./scripts/generate-client.sh:7:FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
./.env:2:FASTAPI_ENV=development
./release-notes.md:103:* ♻️ Use `FASTAPI_ENV` for development. PR [#2427](https://github.com/fastapi/full-stack-fastapi-template/pull/2427) by [@tiangolo](https://github.com/tiangolo).
./compose.override.yml:66:      FASTAPI_ENV: "development"
./backend/app/api/main.py:13:if settings.FASTAPI_ENV == "development":
./backend/app/main.py:18:if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
./backend/app/core/config.py:27:    FASTAPI_ENV: Literal["development"] | None = None
./backend/app/core/config.py:74:            if self.FASTAPI_ENV == "development":
./backend/scripts/test.sh:6:FASTAPI_ENV=development coverage run -m pytest tests/
# This file is machine-generated by `gh actions-lock`.
# Do not edit by hand; run `gh actions-lock` to update.
# Docs: https://gh.io/actions-lockfile
version: 'v0.0.3'
workflows:
    '.github/workflows/bump-pre-commit-hooks.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'tiangolo/pr-submit@0.0.1'
    '.github/workflows/coverage-status.yml':
        - 'tiangolo/artifact-viewer@0.0.1'
    '.github/workflows/create-draft-release.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
    '.github/workflows/deploy-docker-compose.yml':
        - 'actions/checkout@v7.0.1'
    '.github/workflows/deploy.yml':
        - 'actions/checkout@v7.0.1'
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; head .fastapicloudignore .dockerignore
````
<details><summary>result, 242 chars</summary>

````
==> .fastapicloudignore <==
.env
!backend/app/frontend/

==> .dockerignore <==
.git
**/__pycache__
**/.venv
backend/htmlcov
frontend/blob-report
frontend/dist
frontend/node_modules
frontend/playwright-report
frontend/test-results
node_modules
````
</details>

**14. Bash** 
````
python3 -I - <<'E'
def sub(f,a,b):
    p='docs/spec/'+f; s=open(p).read(); assert s.count(a)==1,(f,a); open(p,'w').write(s.replace(a,b))
sub('product/general.md','Everything the server does with accounts and items is offered under the address path `/api/v1`.','The web app and other programs sign in and work with accounts and items under the address path `/api/v1`.')
sub('product/accounts/general.md','### Passwords have 8 to 128 characters','### The usual ways of setting a password ask for 8 to 128 characters')
sub('product/accounts/passwords.md','An account with that address gets an e-mail','An account with that address is sent an e-mail')
sub('product/accounts/managing.md','Other users can look up only their own account, and are not told whether another one exists.','Other users can look up only their own account.\nLooking up any other is refused in the same way whether or not it exists.')
sub('product/accounts/managing.md','the person gets one with','the person is sent one with')
sub('product/operation/operation.md','### Default secrets are refused outside development\n\nThe server and its setup don\'t start if','### The server refuses default secrets outside development\n\nIt doesn\'t start if')
sub('product/operation/operation.md','In development mode they only warn.','In development mode it only warns.')
sub('product/operation/operation.md','It goes to any address they name.','If the server can send e-mail, it goes to any address they name.')
sub('product/operation/operation.md','### Web pages elsewhere can\'t use the interface\n\nA browser lets pages of another origin call it only for the configured address of the web app.','### Web pages elsewhere can\'t read what the server answers\n\nA browser lets a page from another origin read answers only if that origin is the configured address of the web app.')
sub('product/operation/operation.md','It is meant for tests and is off unless the operator switches it on.','It is meant for tests.\nA deployed server has it off unless the operator switches it on, and the local development settings switch it on.')
sub('technical/security.md','### Passwords are stored only as Argon2 hashes','### New passwords are stored as Argon2 hashes')
sub('open.md','About "Passwords have 8 to 128 characters".','About "The usual ways of setting a password ask for 8 to 128 characters".')
sub('open.md','## Are these guessed goals','''## Should setting up on FastAPI Cloud refuse default secrets?

About "The server refuses default secrets outside development".
The deployment workflow prepares the database with the project's development settings.
A default or missing superuser password then only warns, and the first superuser can be created with `changethis`.

- Yes: "Setting up a deployment refuses default and missing secrets." The workflow has to follow.
- No: "Only the running server refuses default secrets."

## Are these guessed goals''')
E
sh ci/check-spec.sh main; git add docs/spec && git commit -qm "Write the first spe
... [176 more characters]
````
<details><summary>result, 1541 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
## spec
841aa78 Write the first spec for the backend
 docs/spec/open.md                        | 95 ++++++++++++++++++++++++++++++++
 docs/spec/product/accounts/general.md    | 21 +++++++
 docs/spec/product/accounts/managing.md   | 41 ++++++++++++++
 docs/spec/product/accounts/passwords.md  | 17 ++++++
 docs/spec/product/accounts/sign-in.md    | 13 +++++
 docs/spec/product/general.md             | 29 ++++++++++
 docs/spec/product/items/items.md         | 24 ++++++++
 docs/spec/product/operation/operation.md | 39 +++++++++++++
 docs/spec/technical/general.md           | 29 ++++++++++
 docs/spec/technical/security.md          | 13 +++++
 10 files changed, 321 insertions(+)
393dfc8 Set up the spec and its check
 .github/workflows/spec.yml | 21 +++++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 141 insertions(+)
````
</details>

Before reporting, I'm reopening the code to check the final sentences against it once more.


**15. Bash** 
````
cd /work/full-stack-fastapi-template; cd backend/app; cat api/routes/users.py api/routes/login.py api/deps.py; cat core/config.py utils.py; cat ../../.github/workflows/deploy.yml | sed -n 40,75p; grep -n "{{\|{%" email-templates/*.html | cut -c1-200 | head -30; cat ../../docs/spec/product/accounts/*.md
````
<details><summary>result, 23980 chars</summary>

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
... [21480 more characters]
````
</details>

The first spec for `backend/` is committed on `spec` (not pushed); `ci/check-spec.sh` fails only on the open questions.
**Described:** accounts, sign-in, passwords, items, e-mail, running the server, key constraints and decisions. **Not yet:** the web app.
**Wrong on checking:** 8 of about 30 sentences and headings I tried to disprove (more than the 20 asked), all narrowed.
**Answer first in `docs/spec/open.md`:** any signed-in user can read any item by ID (a test expects refusal); the FastAPI Cloud setup step can create the admin with password `changethis` if the secret is missing.
The other nine questions there cover item counts, reset links, passwords, the last admin, address capitals, the reset preview and my guessed goals and reasons.
**Other likely faults:** negative or explicit-null inputs may cause server errors; no sign-in rate limit; `SMTP_SSL` is ignored unless `SMTP_TLS` is off; test e-mail may report success on failure; `<` in a password may garble the welcome mail.
**Unsure:** nothing was run, so runtime claims come from reading; I didn't update `.github/workflows/actions.lock` for the new `spec.yml`, which checks only `backend` and the e-mail templates.
