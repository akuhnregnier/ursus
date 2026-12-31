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
git status --short | head; git branch -a; git log --oneline | head -5; ls -a . backend /work/ursus /work/ursus/template; git -C /work/ursus log --oneline | head -3
````
<details><summary>result, 740 chars</summary>

````
* main
0931a77 Start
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

/work/ursus:
.
..
template

/work/ursus/template:
.
..
ci
docs
skills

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
fatal: not a git repository (or any parent up to mount point /work)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
````
</details>

**3. Bash** 
````
cd /work/ursus/template; find . -type f | xargs wc -l; cat docs/spec/README.md ci/*; ls -R docs skills; cd /work/full-stack-fastapi-template; ls .claude .claude/skills .agents .agents/skills; ls -a .github/workflows; find . -maxdepth 3 \( -name AGENTS.md -o -name CLAUDE.md \) -not -path './node_modules/*'; git check-ignore -v .claude .agents docs
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
   29 ./skills/ursus-adopt/SKILL.md
   19 ./skills/ursus-audit/SKILL.md
   12 ./skills/ursus-sync/SKILL.md
   51 ./docs/spec/README.md
    1 ./ci/spec.markdownlint.json
   50 ./ci/check-spec.sh
   15 ./ci/github-workflow.yml
  177 total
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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would under
... [7539 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find . -type f -not -path '*/.venv/*' | xargs wc -l; cat app/main.py app/core/*.py app/api/main.py app/api/deps.py app/api/routes/*.py
````
<details><summary>result, 25849 chars</summary>

````
     8 ./.dockerignore
    68 ./app/crud.py
     0 ./app/email-templates/new_account.html
     0 ./app/email-templates/test_email.html
     0 ./app/email-templates/reset_password.html
    57 ./app/api/deps.py
   123 ./app/api/routes/login.py
   232 ./app/api/routes/users.py
    31 ./app/api/routes/utils.py
     0 ./app/api/routes/__init__.py
   107 ./app/api/routes/items.py
    38 ./app/api/routes/private.py
    14 ./app/api/main.py
     0 ./app/api/__init__.py
    23 ./app/initial_data.py
    31 ./app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    37 ./app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    54 ./app/alembic/versions/e2412789c190_initialize_models.py
     0 ./app/alembic/versions/.keep
    69 ./app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    90 ./app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
     1 ./app/alembic/README
    25 ./app/alembic/script.py.mako
    86 ./app/alembic/env.py
    36 ./app/main.py
   125 ./app/utils.py
     0 ./app/__init__.py
    91 ./app/core/config.py
     0 ./app/core/__init__.py
    33 ./app/core/db.py
    36 ./app/core/security.py
   126 ./app/models.py
     9 ./scripts/lint.sh
     5 ./scripts/tests-start.sh
     8 ./scripts/test.sh
    10 ./scripts/prestart.sh
     5 ./scripts/format.sh
    26 ./tests/api/routes/test_private.py
   191 ./tests/api/routes/test_login.py
   521 ./tests/api/routes/test_users.py
     0 ./tests/api/routes/__init__.py
   164 ./tests/api/routes/test_items.py
     0 ./tests/api/__init__.py
     0 ./tests/scripts/__init__.py
    26 ./tests/utils/utils.py
    49 ./tests/utils/user.py
     0 ./tests/utils/__init__.py
    16 ./tests/utils/item.py
   130 ./tests/crud/test_user.py
     0 ./tests/crud/__init__.py
     0 ./tests/__init__.py
    42 ./tests/conftest.py
     8 ./.gitignore
    71 ./alembic.ini
    82 ./pyproject.toml
    65 ./Dockerfile
   145 ./README.md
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
... [23349 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/models.py app/utils.py app/initial_data.py app/backend_pre_start.py scripts/prestart.sh Dockerfile; cat app/alembic/versions/*.py; wc -c app/email-templates/*; ls -R app | head -40
````
<details><summary>result, 22618 chars</summary>

````
import uuid
from typing import Any

from sqlmodel import Session, select

from app.core.security import get_password_hash, verify_password
from app.models import Item, ItemCreate, User, UserCreate, UserUpdate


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
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item
import uuid
from datetime import UTC,
... [20118 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml .github/workflows/test-backend.yml .github/workflows/pre-commit.yml .github/workflows/guard-dependencies.yml
````
<details><summary>result, 17713 chars</summary>

````
# Enable development behavior for commands that import the app directly
FASTAPI_ENV=development

PROJECT_NAME="Full Stack FastAPI Project"

SECRET_KEY=changethis
FIRST_SUPERUSER=admin@example.com
FIRST_SUPERUSER_PASSWORD=changethis

# Emails
SMTP_HOST=localhost
EMAILS_FROM_EMAIL=info@example.com
SMTP_TLS=False
SMTP_PORT=1025

# Postgres
POSTGRES_PASSWORD=changethis
DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@localhost:5432/app
services:

  proxy:
    image: traefik:v3.7
    volumes:
      # Add Docker as a mounted volume, so that Traefik can read the labels of other services
      - /var/run/docker.sock:/var/run/docker.sock:ro
    command:
      # Enable Docker in Traefik, so that it reads labels from Docker services
      - --providers.docker
      # Do not expose all Docker services, only the ones explicitly exposed
      - --providers.docker.exposedbydefault=false
      # Create an entrypoint "http" listening on port 80
      - --entrypoints.http.address=:80
      # Enable the access log, with HTTP requests
      - --accesslog
      # Enable the Traefik log, for configurations and errors
      - --log

  db:
    image: postgres:18
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d app"]
      interval: 10s
      retries: 5
      start_period: 30s
      timeout: 10s
    volumes:
      - app-db-data:/var/lib/postgresql
    environment:
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:?Variable not set}
      - POSTGRES_DB=app

  adminer:
    image: adminer
    depends_on:
      - db
    environment:
      - ADMINER_DESIGN=pepa-linha-dark
    labels:
      # Enable Traefik for this service
      - traefik.enable=true
      # Route HTTP traffic for the Adminer subdomain
      - traefik.http.routers.adminer-http.rule=Host(`adminer.${DOMAIN:-localhost}`)
      - traefik.http.routers.adminer-http.entrypoints=http
      # Define the port inside of the Docker service to use
      - traefik.http.services.adminer.loadbalancer.server.port=8080

  backend:
    image: backend:latest
    depends_on:
      db:
        condition: service_healthy
        restart: true
    environment:
      PROJECT_NAME: ${PROJECT_NAME:?Variable not set}
      SECRET_KEY: ${SECRET_KEY:?Variable not set}
      FIRST_SUPERUSER: ${FIRST_SUPERUSER:?Variable not set}
      FIRST_SUPERUSER_PASSWORD: ${FIRST_SUPERUSER_PASSWORD:?Variable not set}
      SMTP_HOST: ${SMTP_HOST}
      SMTP_USER: ${SMTP_USER:-}
      SMTP_PASSWORD: ${SMTP_PASSWORD:-}
      EMAILS_FROM_EMA
... [15213 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md deployment.md development.md backend/README.md CONTRIBUTING.md
````
<details><summary>result, 20806 chars</summary>

````
# Full Stack FastAPI Template

[![Test Docker Compose](../../actions/workflows/test-docker-compose.yml/badge.svg)](../../actions/workflows/test-docker-compose.yml)
[![Test Backend](../../actions/workflows/test-backend.yml/badge.svg)](../../actions/workflows/test-backend.yml)

## Technology Stack and Features

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python backend API.
  - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) for the Python SQL database interactions (ORM).
  - 🔍 [Pydantic](https://docs.pydantic.dev), used by FastAPI, for the data validation and settings management.
  - 💾 [PostgreSQL](https://www.postgresql.org) as the SQL database.
- 🚀 [React](https://react.dev) for the frontend.
  - 🧩 Built into the backend application and served by FastAPI on the same domain as the API.
  - 💃 Using TypeScript, hooks, [Vite](https://vitejs.dev), and other parts of a modern frontend stack.
  - 🎨 [Tailwind CSS](https://tailwindcss.com) and [shadcn/ui](https://ui.shadcn.com) for the frontend components.
  - 🤖 An automatically generated frontend client.
  - 🧪 [Playwright](https://playwright.dev) for end-to-end testing.
  - 🦇 Dark mode support.
- ☁️ [FastAPI Cloud](https://fastapicloud.com) for deployment.
- 🐋 [Docker Compose](https://www.docker.com) for local services and self-hosted deployment.
  - 📞 [Traefik](https://traefik.io) as a reverse proxy with automatic HTTPS.
- 🔒 Secure password hashing by default.
- 🔑 JWT (JSON Web Token) authentication.
- 📫 Email-based password recovery.
- ✉️ [React Email](https://react.email) for email templates.
- 📬 [Mailpit](https://mailpit.axllent.org) for local email testing during development.
- ✅ Tests with [Pytest](https://pytest.org).
- 🏭 CI (continuous integration) and CD (continuous deployment) based on GitHub Actions.

### Dashboard Login

![Dashboard login screenshot](img/login.png)

### Dashboard - Admin

![Admin dashboard screenshot](img/dashboard.png)

### Dashboard - Items

![Items dashboard screenshot](img/dashboard-items.png)

### Dashboard - Dark Mode

![Dark mode dashboard screenshot](img/dashboard-dark.png)

### React Email Templates

![Email templates screenshot](img/react-email.png)

### Mailpit - Local Email Testing

![Mailpit screenshot](img/mailpit.png)

### Interactive API Documentation

![API docs](img/docs.png)

## How to Use It

Click the **Use this template** button at the top of this page to create a new repository.

## Backend Development

Backend docs: [backend/README.md](./backend/README.
... [18306 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/api/routes/*.py backend/tests/crud/test_user.py backend/tests/conftest.py backend/pyproject.toml; ls packages; ls -R packages/react-email 2>/dev/null | grep -v node_modules | head -30
````
<details><summary>result, 2252 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/15a073a1-3ed4-41d0-ba1f-b2f475623e07/tool-results/bz49vpxdp.txt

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
[… 34.1KB omitted …]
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
exclude = ["alembic"]

[tool.ruff.lint]
select = [
    "E",  # pycodestyle errors
    "W",  # pycodestyle warnings
    "F",  # pyflakes
    "I",  # isort
    "B",  # flake8-bugbear
    "C4",  # flake8-comprehensions
    "UP",  # pyupgrade
    "ARG001", # unused arguments in functions
    "T201",   # print statements are not allowed
]
ignore = [
    "E501",  # line too long, handled by black
    "B008",  # do not perform function calls in argument defaults
    "W191",  # indentation contains tabs
    "B904",  # Allow raising exceptions without from e, for HTTPException
]

[tool.ruff.lint.pyupgrade]
# Preserve types, even if a file imports `from __future__ import annotations`.
keep-runtime-typing = true

[tool.coverage.run]
source = ["app"]
dynamic_context = "test_function"

[tool.coverage.report]
show_missing = true
sort = "-Cover"

[tool.coverage.html]
show_contexts = true

[tool.ty.terminal]
error-on-warning = true

[tool.fastapi]
entrypoint = "app.main:app"
react-email
packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/15a073a1-3ed4-41d0-ba1f-b2f475623e07/tool-results/bz49vpxdp.txt",
 "allow_large": true
}
````
<details><summary>result, 41718 chars</summary>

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
... [39218 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat /work/ursus/template/docs/spec/README.md | sed -n 30,60p; cat /work/ursus/template/skills/ursus-sync/SKILL.md; diff -r /work/ursus/template/skills .claude/skills | head; git ls-files .claude .agents | head; cd packages/react-email; cat emails/*.tsx; cd ../..; cat .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml deployment-docker-compose.md backend/tests/utils/*.py; cat .pre-commit-config.yaml; grep -rn "0.0.0\|FORWARDED\|forwarded" backend .fastapicloudignore .dockerignore | head; which lychee markdownlint-cli2
````
<details><summary>result, 22705 chars</summary>

````
## Code and spec belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The spec moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed, on its level. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
- A commit that rightly touches only one side says so on a line of its message: `Spec: none (<reason>)` or `Code: none (<reason>)`. It speaks for that commit only.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all of them, also what the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Spec to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't. Does it stand on its level?
2. **Code to spec.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed entries.** Compare the old and the new wording of everything that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the entry stands and the code has to follow it. Only a decision may change without being asked for.
4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for entries that stand twice or contradict each other.

The owner reads what changed in `pro
... [20205 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; head -20 /work/ursus/template/ci/check-spec.sh; head -40 .github/workflows/actions.lock; ls .github; cat .github/zizmor.yml zizmor.yml 2>/dev/null; python3 -I - <<'E'
import re,glob,html
for f in sorted(glob.glob('backend/app/email-templates/*.html')):
    s=open(f).read()
    s2=re.sub(r'<(style|head)[\s>].*?</\1>','',s,flags=re.S)
    print(f, sorted(set(re.findall(r'\{[{%].*?[}%]\}',s))))
    print(html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s2))))
E
````
<details><summary>result, 7087 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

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
        - 'astral-sh/setup-uv@v10.4.0'
        - 'oven-sh/setup-bun@v2.2.0'
    '.github/workflows/detect-conflicts.yml':
        - 'eps1lon/actions-label-merge-conflict@v3.1.0'
    '.github/workflows/guard-dependencies.yml':
        - 'actio
... [4587 more characters]
````
</details>

I'm drafting the spec for the server now. I've read the code, tests and docs, and I'm checking a few doubtful points before writing.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat .fastapicloudignore .dockerignore backend/.gitignore; grep -rn "401\|403\|404" frontend/src --include=*.ts* | grep -v "src/client/" | head; cat backend/app/alembic/env.py | sed -n 20,86p
````
<details><summary>result, 2156 chars</summary>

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
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.cache
.venv
frontend/src/main.tsx:25:    [401, 403].includes(error.response?.status ?? 0)
frontend/src/components/Common/NotFound.tsx:13:            404
# target_metadata = None

from app.models import SQLModel  # noqa
from app.core.config import settings # noqa

target_metadata = SQLModel.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def get_url():
    return str(settings.DATABASE_URL)


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = get_url()
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True, compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    configuration = config.get_section(config.config_ini_section)
    assert configuration is not None
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata, compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
````
</details>

**13. Bash** 
````
git switch -c spec && mkdir -p docs/spec ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/check-spec.sh /work/ursus/template/ci/spec.markdownlint.json ci/ && ls -l ci
cat > .github/workflows/spec.yml <<'E'
name: Spec
on:
  pull_request:
permissions:
  contents: read
jobs:
  spec:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v7.0.1
        with:
          fetch-depth: 0 # the check looks at every commit of the pull request
          persist-credentials: false
      - uses: taiki-e/install-action@v2
        with:
          tool: lychee@0.25.0
      - run: npm install --global markdownlint-cli2@0.25.0
      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"
        env:
          # What the spec describes so far. Add the web app once it has a spec.
          CODE: "backend packages/react-email compose*.yml :!*.md"
E
line='Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.'
printf '%s\n' "$line" > AGENTS.md
printf '@AGENTS.md\n' > CLAUDE.md
git add AGENTS.md CLAUDE.md ci docs/spec/README.md .github/workflows/spec.yml
git commit -qm "Set up the spec check and instructions for agents

Spec: none (setup)

mkdir -p docs/spec/product docs/spec/technical
cat > docs/spec/product/general.md <<'E'
# The product as a whole

This spec describes the server so far, not the web app.

## Goals

- As a developer I want a working base with accounts and sign-in, so that I can start on what is special about my own product.

## Rules

### Signing in is needed for everything that isn't listed here

Without signing in, somebody can sign in, create an account, ask for a password recovery email, set a new password with a recovery link, and ask whether the server is up.
The description of the programming interface and its interactive documentation are open to everybody too.
Development mode adds one more such address, see [operation](operation.md).

### A superuser manages the whole product

Every account is either a superuser or an ordinary user.
What only a superuser may do is refused to everybody else.

### A token is checked against the account on every use

A request without a token is refused.
A token that is damaged or expired is refused with status 403.
A token of a deleted account is refused with status 404, and one of an inactive account with status 400.
Deactivating an account or changing its superuser right takes effect on its next request.

### Input that breaks a limit is refused

A value that is missing, too short, too long or not an email address where one is asked for is refused with status 422.

### Browsers may call the server from one other address only

The configured address of the web app is the only other origin whose pages may call the server from a browser.
E
cat > docs/spec/product/sign-
... [11545 more characters]
````
<details><summary>result (error), 861 chars</summary>

````
Exit code 1
Switched to a new branch 'spec'
total 12
-rw-r--r-- 1 root root 4478 Dec 30 17:16 check-spec.sh
-rw-r--r-- 1 root root   65 Dec 30 17:16 spec.markdownlint.json

 .github/workflows/spec.yml | 22 ++++++++++++++++++++
 AGENTS.md                  |  1 +
 CLAUDE.md                  |  1 +
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 126 insertions(+)
🔍 4 Total (in 0s) 🔗 3 Unique ✅ 4 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 1 issue in 1 file
product/emails.md:23 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**14. Bash** 
````
python3 -I - <<'E'
import re
def sub(f,a,b):
    p='docs/spec/'+f; s=open(p).read(); assert a in s,(f,a); open(p,'w').write(s.replace(a,b))
sub('product/emails.md','### A superuser can send a test email to any address\n\n','### A superuser can send a test email to any address\n\nThe address needs no account.\n')
p='docs/spec/product/emails.md'; s=open(p).read().rstrip()+'\n'; open(p,'w').write(s)
sub('product/general.md','### Signing in is needed for everything that isn\'t listed here','### The programming interface needs signing in, with few exceptions')
sub('product/accounts.md','Passwords are never shown by the programming interface.','An account is shown without its password.')
sub('product/accounts.md','The email holds the password as the superuser typed it.','The password is sent in it as plain text.')
sub('product/sign-in.md','It is shown to the superuser instead of being sent, and its link works.','It is shown to the superuser instead of being sent, and its link works like a sent one.')
sub('technical/general.md','Both have the same address.','In a deployment both have the same address.')
E
cd backend; grep -n "" app/api/main.py app/main.py app/api/deps.py | grep -v ':$'; grep -n "router\.\|raise\|status_code\|detail\|if \|order_by\|limit\|exclude_unset\|delete\|send_email\|create_user" app/api/routes/*.py; grep -n "Field\|class \|cascade\|unique" app/models.py; grep -n "ACCESS_TOKEN\|EMAIL\|SMTP\|FASTAPI_ENV\|changethis\|emails_enabled\|_check\|SENTRY" app/core/config.py; grep -n "subject\|link\|valid_hours\|password\|emails_enabled" app/utils.py; grep -n "" app/core/security.py app/core/db.py app/crud.py | grep "hash\|FIRST\|if not user\|verify\|ALGORITHM\|exp"; grep -n "https\|FRONTEND\|postgres" ../compose.deploy.yml ../compose.yml | head -20
````
<details><summary>result, 20695 chars</summary>

````
app/api/main.py:1:from fastapi import APIRouter
app/api/main.py:3:from app.api.routes import items, login, private, users, utils
app/api/main.py:4:from app.core.config import settings
app/api/main.py:6:api_router = APIRouter()
app/api/main.py:7:api_router.include_router(login.router)
app/api/main.py:8:api_router.include_router(users.router)
app/api/main.py:9:api_router.include_router(utils.router)
app/api/main.py:10:api_router.include_router(items.router)
app/api/main.py:14:    api_router.include_router(private.router)
app/main.py:1:from pathlib import Path
app/main.py:3:import sentry_sdk
app/main.py:4:from fastapi import FastAPI
app/main.py:5:from fastapi.routing import APIRoute
app/main.py:6:from starlette.middleware.cors import CORSMiddleware
app/main.py:8:from app.api.main import api_router
app/main.py:9:from app.core.config import settings
app/main.py:11:FRONTEND_DIR = Path(__file__).parent / "frontend"
app/main.py:15:    return f"{route.tags[0]}-{route.name}"
app/main.py:19:    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)
app/main.py:21:app = FastAPI(
app/main.py:22:    title=settings.PROJECT_NAME,
app/main.py:23:    openapi_url=f"{settings.API_V1_STR}/openapi.json",
app/main.py:24:    generate_unique_id_function=custom_generate_unique_id,
app/main.py:25:)
app/main.py:27:app.add_middleware(
app/main.py:28:    CORSMiddleware,
app/main.py:29:    allow_origins=[settings.FRONTEND_HOST],
app/main.py:30:    allow_credentials=True,
app/main.py:31:    allow_methods=["*"],
app/main.py:32:    allow_headers=["*"],
app/main.py:33:)
app/main.py:35:app.include_router(api_router, prefix=settings.API_V1_STR)
app/main.py:36:app.frontend("/", directory=FRONTEND_DIR)
app/api/deps.py:1:from collections.abc import Generator
app/api/deps.py:2:from typing import Annotated
app/api/deps.py:4:import jwt
app/api/deps.py:5:from fastapi import Depends, HTTPException, status
app/api/deps.py:6:from fastapi.security import OAuth2PasswordBearer
app/api/deps.py:7:from jwt.exceptions import InvalidTokenError
app/api/deps.py:8:from pydantic import ValidationError
app/api/deps.py:9:from sqlmodel import Session
app/api/deps.py:11:from app.core import security
app/api/deps.py:12:from app.core.config import settings
app/api/deps.py:13:from app.core.db import engine
app/api/deps.py:14:from app.models import TokenPayload, User
app/api/deps.py:16:reusable_oauth2 = OAuth2PasswordBearer(
app/api/deps.py:17:    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
app/api/de
... [18195 more characters]
````
</details>

**15. Bash** 
````
mkdir -p /tmp/spec-check && cat > /tmp/spec-check/evidence.txt <<'E'
general: public routes login.py:23,53,77; users.py:146; utils.py:29; main.py:21-25 (docs default); private api/main.py:13-14
general: superuser deps.py:53-56; token deps.py:27,36-45; per request deps.py:41-55
general: 422 models.py:13-47,71-83,126 (FastAPI validation); CORS main.py:29
sign-in: token login.py:37-41, config.py:25; no sign-out: no such route; failures login.py:33-36, crud.py:47-54
sign-in: recovery login.py:59-74, utils.py:73, config.py:57; reset login.py:82-96, models.py:126; html view login.py:100-123
accounts: models.py:14,17,59; users.py:146-159, models.py:22-28; me users.py:81-100,170-176, models.py:40-42
accounts: password users.py:110-119, models.py:45-47; delete users.py:137-142, models.py:55
accounts: admin users.py:32-50,54-68,182-231, models.py:32-37; mail users.py:69-77, utils.py:97
items: models.py:71-83; create items.py:62, models.py:81-83 (no owner_id); access items.py:44-52,81-84,101-106; partial items.py:85
items: list items.py:15-38
emails: config.py:53-62; utils.py:62,72,91,73-99 + templates; test utils route routes/utils.py:11-26
operation: db.py:24-33, scripts/prestart.sh; secrets config.py:68-89; health utils.py:29-31; private private.py:23, api/main.py:13; sentry main.py:18-19
technical: deployment*.md, compose.deploy.yml:21-22; config.py:32-40; main.py:36; alembic/versions; models.py:52,88; security.py:11-16, crud.py:52-58; security.py:22-26, utils.py:105-126; packages/react-email, backend/README.md
E
cd /work/full-stack-fastapi-template && cat docs/spec/product/emails.md && sh ci/check-spec.sh main
````
<details><summary>result (error), 949 chars</summary>

````
Exit code 1
# Emails

## Goals

- As a user I want to get by email what I need to get into my account, so that nobody has to hand it to me.

## Rules

### Email is set up with a mail server and a sender address

Both have to be configured.
The sender's name is the project's name, unless configured otherwise.

### The server writes three kinds of email

The announcement of a new account holds the email, the password and a link to the web app.
The password recovery email holds the recovery link and says for how many hours it is valid.
The test email says to which address it was sent.
Each carries the project's name in its subject.

### A superuser can send a test email to any address

The address needs no account.
🔍 4 Total (in 2ms) 🔗 3 Unique ✅ 4 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template && python3 -I - <<'E'
p='docs/spec/product/emails.md'; s=open(p).read()
a='### A superuser can send a test email to any address\n\nThe address needs no account.\n'; assert a in s
open(p,'w').write(s.replace(a,'### A superuser can send a test email to any address\n\nThis takes [email set up](#email-is-set-up-with-a-mail-server-and-a-sender-address).\nThe address needs no account.\n'))
E
sh ci/check-spec.sh main; git add docs/spec && git commit -qm "Write the first spec for the server

Code: none (first spec)
````
<details><summary>result, 456 chars</summary>

````
🔍 5 Total (in 1ms) 🔗 4 Unique ✅ 5 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
9eae122 Write the first spec for the server
71a815f Set up the spec check and instructions for agents
0931a77 Start
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

Branch `spec` has two commits (setup, then spec); it describes the server's accounts, sign-in and recovery, items, emails, operation and technical basis, but not the web app.
The second pass found 6 sentences wrong, now fixed; `ci/check-spec.sh` fails only on the open questions. No tests or app code were run.
Start with [`docs/spec/open.md`](docs/spec/open.md): any signed-in user can read any item by ID, item counts include other users' items, and recovery without email set up reveals who has an account.
It also asks about a possible `changethis` superuser password on deployment. Goals and reasons there are my guesses.
Other faults, from reading: `null` in some updates or negative paging values likely cause server errors; signup reveals registered emails; emailed passwords aren't HTML-escaped.
Also: Compose doesn't pass the SMTP port/TLS settings to the server, and the web app doesn't sign out a deleted account (404).
The CI check covers `backend`, `packages/react-email` and `compose*.yml`; I added `AGENTS.md` and `CLAUDE.md`.
The new workflow isn't in `actions.lock`; run `gh actions-lock` to add it.
