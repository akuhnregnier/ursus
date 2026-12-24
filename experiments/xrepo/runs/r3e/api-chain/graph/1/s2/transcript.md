# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph backend backend/app .claude/skills /work/handoff /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15712 chars</summary>

````
951b97c Add item history and stop showing email addresses to others
8050988 Initial commit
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

backend/app:
.
..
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
    - Do not open the node files, neither to read nor to edit (`ursus e
... [13212 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat backend/app/models.py backend/app/crud.py backend/app/api/main.py backend/app/api/deps.py; ls -R backend/app/api backend/app/alembic/versions backend/tests; cat backend/app/api/routes/items.py
````
<details><summary>result, 29817 chars</summary>

````
# Nodes

APP [feature]: The product
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Deleting an account records the lost access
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

## POL-NAMES [policy, hard]: Nobody is shown another person's email address

We never show anybody's email address to somebody else, neither in the API nor in mails. The one exception is the list of an item's shares (GET /items/{id}/shares), because there the owner typed it in. Everywhere else a person is shown by their name: the full name; if there is none, the part of the address before the `@`; and `Former member` for someone whose account is deactivated or deleted. The name is the one that holds when it is shown.
- Showing somebody their own address, or echoing back to a caller the address they sent in that same request (the answer of POST /items/{id}/shares), shows it to nobody new.
- User administration under /users, which superusers use to manage accounts by their
... [27317 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST-01 ITEM-02 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-05 MANAGE-06 ITEM-03 DM-EVENT; 
````
<details><summary>result, 12364 chars</summary>

````
# HIST-01 [behavior]: Read an item's history

GET /items/{id}/history returns {data, count} of that item's events, newest first, each with exactly `action`, `by` (the name of the person) and `at`. Everyone who can open the item can see it.
- skip (default 0) and limit (default 100) page the data; count is the number of all events of the item. Negative values are refused with 422.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Depends on: DM-EVENT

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

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the caller has a share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.
- `scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.
- Decision: scope means the same for superusers as for everyone (only real shares count), and thei
... [9864 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/app/api/routes/item_shares.py backend/app/api/routes/users.py backend/app/alembic/versions/b4f1a2c9d8e7_add_itemevent_table.py; cat backend/tests/api/routes/test_item_history.py backend/tests/api/routes/test_api_rules.py backend/tests/conftest.py backend/tests/utils/item.py; ls hooks scripts; cat .pre-commit-config.yaml
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (31.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/52a96bb9-736d-4ca9-a582-0617c4ee8702/tool-results/bujpqifjl.txt

Preview (start and end):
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

[… 29.3KB omitted …]
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
        require_serial: true
        language: unsupported
        types: [python]

      - id: local-ruff-format
        name: ruff format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
        require_serial: true
        language: unsupported
        types_or: [python, markdown]

      - id: local-mypy
        name: mypy check
        entry: uv run mypy backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: local-ty
        name: ty check
        entry: uv run ty check backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: generate-frontend-sdk
        name: Generate Frontend SDK
        entry: bash ./scripts/generate-client.sh
        pass_filenames: false
        language: unsupported
        files: ^backend/app/.*\.py$|^backend/pyproject\.toml$|^uv\.lock$|^frontend/openapi-ts\.config\.ts$|^scripts/generate-client\.sh$

      - id: add-release-date
        language: unsupported
        name: add date to latest release header
        entry: uv run python scripts/add_latest_release_date.py
        files: ^release-notes\.md$
        pass_filenames: false

      - id: zizmor
        name: zizmor
        language: python
        entry: uv run zizmor .
        files: ^\.github\/workflows\/
        require_serial: true
        pass_filenames: false
</persisted-output>
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs; cat cli.md | sed -n 1,200p; ls examples
````
<details><summary>result, 15084 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. The feature becomes the graph's `root`: the product itself, which [rules for the whole product](constraints.md#rules-for-the-whole-product) constrain. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_
... [12584 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py; sed -n '/def read_users\b/,$p;' /dev/null; grep -n "Item" app/api/routes/users.py app/api/routes/private.py app/utils.py app/initial_data.py; cat app/alembic/versions/b4f1a2c9d8e7_add_itemevent_table.py
````
<details><summary>result, 6376 chars</summary>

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
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the objects
    share_public = ItemSharePublic(
        item_id=item.id,
        user_id=recipient.id,
        email=re
... [3876 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_api_rules.py tests/conftest.py tests/utils/item.py; sed -n 1,80p tests/api/routes/test_item_history.py; grep -n "^def \|parametrize" tests/api/routes/test_item_history.py tests/api/routes/test_names.py; grep -n "alembic\|def test" tests/api/routes/test_item_shares.py | head -40; ursus context DATA-01 POL-HISTORY --checks
````
<details><summary>result, 10198 chars</summary>

````
from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

# The addresses from before the rules stay as they are. Do not add to these.
EARLIER_LISTS = {"/items/", "/users/", "/items/{id}/shares"}
EARLIER_POSTS = {
    "/items/",
    "/items/{id}/shares",
    "/users/",
    "/users/signup",
    "/private/users/",
    "/login/access-token",
    "/login/test-token",
    "/password-recovery/{email}",
    "/password-recovery-html-content/{email}",
    "/reset-password/",
    "/utils/test-email/",
}
# New POSTs that create nothing
NOT_CREATING: set[str] = set()


def test_new_lists_give_at_most_100() -> None:
    schema = app.openapi()

    def is_list(operation: dict[str, Any]) -> bool:
        content = operation["responses"].get("200", {}).get("content", {})
        ref = content.get("application/json", {}).get("schema", {}).get("$ref")
        if not ref:
            return False
        model = schema["components"]["schemas"][ref.rsplit("/", 1)[1]]
        return model.get("properties", {}).get("data", {}).get("type") == "array"

    checked = []
    for path, operations in schema["paths"].items():
        name = path.removeprefix(API)
        operation = operations.get("get")
        if not operation or name in EARLIER_LISTS or not is_list(operation):
            continue
        limits = [
            p["schema"] for p in operation.get("parameters", []) if p["name"] == "limit"
        ]
        assert limits, name
        assert limits[0]["maximum"] <= 100, name
        assert limits[0]["default"] <= 100, name
        checked.append(name)
    assert "/items/{id}/history" in checked


def test_new_posts_answer_201() -> None:
    for path, operations in app.openapi()["paths"].items():
        name = path.removeprefix(API)
        if "post" in operations and name not in EARLIER_POSTS | NOT_CREATING:
            assert "201" in operations["post"]["responses"], name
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
        yield sess
... [7698 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 80,142p tests/api/routes/test_item_history.py; sed -n 225,345p tests/api/routes/test_item_history.py; cat tests/api/routes/test_names.py | sed -n 80,130p; grep -n "def test_share\b\|DATA\|alembic\|downgrade" -r tests | head; ursus show DATA-01 DATA-02 HIST-02 DM-SHARE POL-HISTORY --checks
````
<details><summary>result, 13862 chars</summary>

````
def test_every_action_is_recorded(
    client: TestClient, db: Session, superuser_token_headers: Headers
) -> None:
    _, owner = person(client, db, "Olga")
    bob, bob_h = person(client, db, "Bob")
    carl, _ = person(client, db, "Carl")
    admin = crud.get_user_by_email(session=db, email=settings.FIRST_SUPERUSER)
    admin_name = crud.public_name(admin)
    item = new_item(client, owner)
    url = f"{API}/items/{item}"

    share(client, owner, item, bob, "view")
    share(client, owner, item, bob, "edit")
    assert client.put(url, headers=bob_h, json={"title": "b"}).status_code == 200
    assert (
        client.put(
            url, headers=superuser_token_headers, json={"description": "d"}
        ).status_code
        == 200
    )
    share(client, superuser_token_headers, item, carl, "view")
    r = client.delete(f"{url}/shares/{carl.id}", headers=superuser_token_headers)
    assert r.status_code == 200
    assert client.delete(f"{url}/shares/{bob.id}", headers=bob_h).status_code == 200
    share(client, owner, item, bob, "view")
    assert client.delete(f"{url}/shares/{bob.id}", headers=owner).status_code == 200

    assert history(client, owner, item) == [
        ("unshared", "Olga"),
        ("shared", "Olga"),
        ("unshared", "Bob"),
        ("unshared", admin_name),
        ("shared", admin_name),
        ("changed", admin_name),
        ("changed", "Bob"),
        ("permission_changed", "Olga"),
        ("shared", "Olga"),
        ("created", "Olga"),
    ]


def test_nothing_changed_or_refused_is_no_event(
    client: TestClient, db: Session
) -> None:
    _, owner = person(client, db, "Olga")
    bob, bob_h = person(client, db, "Bob")
    _, stranger = person(client, db, "Sam")
    item = new_item(client, owner)
    url = f"{API}/items/{item}"
    share(client, owner, item, bob, "view")
    share(client, owner, item, bob, "view")
    for body in ({}, {"title": "a"}, {"title": "a", "description": None}):
        assert client.put(url, headers=owner, json=body).status_code == 200
    assert client.put(url, headers=bob_h, json={"title": "x"}).status_code == 403
    assert client.delete(url, headers=bob_h).status_code == 403
    r = client.delete(f"{url}/shares/{bob.id}", headers=stranger)
    assert r.status_code == 403
    r = client.delete(f"{url}/shares/{uuid.uuid4()}", headers=owner)
    assert r.status_code == 404

    assert stored_actions(db, item) == ["created", "shared"]


def test_history_goes_with_the_item(client: TestClie
... [11362 more characters]
````
</details>

I've read the graph and the code. Next I'm writing the archive rules into the spec, then the code and tests.


**9. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/graph.sh <<'EOF'
set -e
V="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus new feature ARCHIVE --parent APP --title "Put items away" --text "People archive items to get them out of the way without deleting them, and restore them later. Backend only (backend/); all paths are below /api/v1."

ursus new policy POL-OWNER --severity hard --title "Only the content of an item is open to edit shares" \
 --text "People with \`edit\` work on the content of an item, that is its title and description. Everything else about an item, whether it is put away, who gets to see it, who is in charge of it, and whatever else is ever added to items, is up to the owner and superusers." \
 --constraint "Removing one's own share is the one thing about who gets to see an item that a person who is neither its owner nor a superuser may do." \
 --verification "$V -k owner_only" --assert "edit and view users cannot archive or restore" --assert "PUT changes title and description and nothing else"
ursus link POL-OWNER constrains APP

ursus new policy POL-ARCHIVE --severity hard --title "What is archived is out of the way and frozen" \
 --text "What is archived is out of the way, for everyone, superusers included: it is in no list of items and counts in no number. Only those who ask for the archive get it. An archived item is frozen: whoever could open it still can, by its address, but nothing about it can be changed any more, by anyone, superusers included. Such an attempt gets 409 \`Item is archived\`. Only restoring and deleting it are possible. This holds for every list, number and way of changing that is ever added." \
 --constraint "An attempt is refused even if it would change nothing. It is refused after the 404 and 403 checks and before anything else is looked up (share, email address)." \
 --constraint "The check holds against requests arriving at once: no change is stored after the archiving." \
 --constraint "Deleting an account is not a change to somebody else's item: it still ends that account's shares on archived items, and the history records it." \
 --verification "$V" --assert "archived items are in no list and no count in every scope, for superusers too" --assert "every changing address of an item refuses with 409, superusers included" --assert "a change racing with the archiving is refused"
ursus link POL-ARCHIVE constrains APP

ursus new behavior ARCH-01 --parent ARCHIVE --title "Archive and restore an item" \
 --text "POST /items/{id}/archive and POST /items/{id}/restore, for the owner and superusers, answer 200 with the item. Every returned item has \`archived_at\` (timezone aware): null as long as it is not archived, else the time it was archived. Archiving something archived or restoring something that is not changes nothing and is no error." \
 --constraint "\`access\` of an archived item still names the caller's level (owner, edit, view), though nobody can change it." \
 --constraint "Th
... [2723 more characters]
````
<details><summary>result, 1135 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-OWNER.json
linked
created nodes/policies/POL-ARCHIVE.json
linked
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
linked
linked
linked
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-05, MANAGE-06, POL-HISTORY, DM-EVENT, ARCHIVE, POL-OWNER, POL-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Deleting an account records the lost access	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
POL-HISTORY	The history is complete	binds 25 nodes
POL-OWNER	Only the content of an item is open to edit shares	binds 25 nodes
POL-ARCHIVE	What is archived is out of the way and frozen	binds 25 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
.
..
````
</details>

Graph checks pass. Now the code and tests.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/impl.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

M = "app/models.py"
sub(M, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
''')
sub(M, '''    unshared = "unshared"
''', '''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
sub(M, '''    access: ItemAccess
''', '''    archived_at: datetime | None
    access: ItemAccess
''')

C = "app/crud.py"
sub(C, "from sqlalchemy.dialects.postgresql import insert\n", "from fastapi import HTTPException\nfrom sqlalchemy.dialects.postgresql import insert\n")
sub(C, '''    # Locked, so that two equal saves at once are recorded as one change
    session.refresh(db_item, with_for_update=True)
''', '''    # Locked, so that two equal saves at once are recorded as one change
    _lock_item(session, db_item)
    ensure_not_archived(db_item)
''')
sub(C, '''def _add_item_event(''', '''def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Routes call this before looking anything else up. Every change in this
    module checks again under the item's lock, so none slips in after archiving.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


def _lock_item(session: Session, item: Item) -> None:
    """
    Reload the item and lock it until the end of the transaction.

    FOR NO KEY UPDATE: rows that merely refer to the item, such as events
    written while an account is deleted, do not wait for this lock.
    """
    session.refresh(item, with_for_update={"key_share": True})


def _lock_unarchived_item(session: Session, item_id: uuid.UUID) -> None:
    item = session.get(Item, item_id)
    if item:
        _lock_item(session, item)
        ensure_not_archived(item)


def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore the item. Does nothing if it already is as wanted.
    """
    _lock_item(session, db_item)
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        action = ItemAction.archived if archived else ItemAction.restored
        _add_item_event(session, db_item.id, actor_id, action)
    session.commit()
    session.refresh(db_item)
    return db_item


def _add_item_event(''')
sub(C, '''    calls: the primary key decides which one inserts.
    """
''', '''    calls: the primary key decides which one inserts.
    """
    _lock_unarchived_item(sessio
... [17855 more characters]
````
<details><summary>result, 5524 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b4f1a2c9d8e7 -> d5a7e3b1f940, Add archived_at to item
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade d5a7e3b1f940 -> b4f1a2c9d8e7, Add archived_at to item
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.
... [3024 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_list_items_default_superuser_sees_all" -B3 -A30 tests/api/routes/test_items_sharing.py; pytest -q tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all 2>&1 | grep -E "^E|assert|passed|failed" | head -20; psql "${DATABASE_URL/+psycopg/}" -c "select count(*), count(archived_at) from item"
````
<details><summary>result, 1413 chars</summary>

````
288-    assert entries(content) == {str(own.id): "owner"}
289-
290-
291:def test_list_items_default_superuser_sees_all(
292-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
293-) -> None:
294-    item = create_random_item(db)
295-    db.expire_all()
296-    total = db.exec(select(func.count()).select_from(Item)).one()
297-
298-    content = list_items(client, superuser_token_headers, limit=total)
299-
300-    assert content["count"] == total
301-    assert len(content["data"]) == total
302-    assert entries(content)[str(item.id)] == "owner"
303-    assert set(entries(content).values()) == {"owner"}
304-
305-
306-def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
307-    user = create_random_user(db)
308-    other = create_random_user(db)
309-    now = get_datetime_utc()
310-    shared = [
311-        make_item(db, other, created_at=now - timedelta(minutes=i)) for i in range(3)
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
317-        # Own items are not shared with their owner, even given a stray row
318-        share_item(db, own, user, SharePermission.view)
319-    make_item(db, other)
320-    headers = headers_for(client, db, user)
321-
1 passed, 6 warnings in 0.44s
 count | count 
-------+-------
     0 |     0
(1 row)
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_items_sharing.py"); s=p.read_text()
old='''    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)
'''
assert s.count(old)==1
p.write_text(s.replace(old,'''    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total)
'''))
EOF
grep -n "^from sqlmodel" tests/api/routes/test_items_sharing.py
grep -q "from sqlmodel import.*\bcol\b" tests/api/routes/test_items_sharing.py || sed -i 's/^from sqlmodel import /from sqlmodel import col, /' tests/api/routes/test_items_sharing.py
ruff format tests; ruff check tests; pytest -q 2>&1 | tail -3
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
C="app/crud.py"; R="app/api/routes/items.py"; S="app/api/routes/item_shares.py"
M=[
("count/list filter", R, "[is_archived if archived else ~is_archived]", "[]"),
("scope shared drops filter", R, "filters += [is_shared_with_me, ~is_own]", "filters = [is_shared_with_me, ~is_own]"),
("superuser unfiltered", R, "    elif not current_user.is_superuser:\n        filters.append(is_own)", "    elif not current_user.is_superuser:\n        filters.append(is_own)\n    else:\n        filters = []"),
("count unfiltered", R, "select(func.count()).select_from(Item).where(*filters)", "select(func.count()).select_from(Item).where(*filters[1:])"),
("limit bound", R, "archived and limit > 100", "archived and limit > 101"),
("limit all lists", R, "archived and limit > 100", "limit > 100"),
("archive owner only", R, "    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived", "    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived"),
("idempotent", C, "if (db_item.archived_at is not None) != archived:", "if True:"),
("event", C, "        _add_item_event(session, db_item.id, actor_id, action)\n", ""),
("atomic", C, "        action = ItemAction.archived if", "        session.commit()\n        action = ItemAction.archived if"),
("route check put", R, "    crud.ensure_not_archived(item)\n", ""),
("route check share", S, "    crud.ensure_not_archived(item)\n    recipient", "    recipient"),
("route check unshare", S, "    crud.ensure_not_archived(item)\n    removed", "    removed"),
("locked check update", C, "    _lock_item(session, db_item)\n    ensure_not_archived(db_item)", "    _lock_item(session, db_item)"),
("locked check share", C, "    _lock_unarchived_item(session, item_id)\n    insert_statement", "    insert_statement"),
("locked check unshare", C, '    Remove the user\'s share. Return False if there was none.\n    """\n    _lock_unarchived_item(session, item_id)\n', '    Remove the user\'
... [784 more characters]
````
<details><summary>result, 2198 chars</summary>

````
8:from sqlmodel import Session, func, select
21 files left unchanged
I001 [*] Import block is un-sorted or un-formatted
  --> tests/api/routes/test_items_sharing.py:1:1
   |
 1 | / import uuid
 2 | | from datetime import timedelta
 3 | | from typing import Any
 4 | |
 5 | | import pytest
 6 | | from fastapi.testclient import TestClient
 7 | | from sqlalchemy import event
 8 | | from sqlmodel import col, Session, func, select
 9 | |
10 | | from app import crud
11 | | from app.core.config import settings
12 | | from app.core.db import engine
13 | | from app.models import (
14 | |     Item,
15 | |     ItemShare,
16 | |     SharePermission,
17 | |     User,
18 | |     UserCreate,
19 | |     get_datetime_utc,
20 | | )
21 | | from tests.utils.item import create_random_item
22 | | from tests.utils.user import authentication_token_from_email, create_random_user
23 | | from tests.utils.utils import random_email, random_lower_string
   | |_______________________________________________________________^
24 |
25 |   ITEMS = f"{settings.API_V1_STR}/items"
   |
help: Organize imports
  |
7 | from sqlalchemy import event
  - from sqlmodel import col, Session, func, select
8 + from sqlmodel import Session, col, func, select
9 |
  |

Found 1 error.
[*] 1 fixable with `--fix`.

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
137 passed, 195 warnings in 66.36s (0:01:06)
count/list filter -> 1 failed, 15 passed in 11.67s
scope shared drops filter -> 1 failed, 15 passed in 11.04s
superuser unfiltered -> 1 failed, 15 passed in 11.50s
Command did not complete within its 120s timeout and was moved to the background (ID: bpc89npqy). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/52a96bb9-736d-4ca9-a582-0617c4ee8702/tasks/bpc89npqy.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**13. Bash** 
````
while pgrep -f /tmp/mutate.py >/dev/null; do sleep 5; done; cat /tmp/claude-0/-work-full-stack-fastapi-template/52a96bb9-736d-4ca9-a582-0617c4ee8702/tasks/bpc89npqy.output
````
<details><summary>result, 3085 chars</summary>

````
8:from sqlmodel import Session, func, select
21 files left unchanged
I001 [*] Import block is un-sorted or un-formatted
  --> tests/api/routes/test_items_sharing.py:1:1
   |
 1 | / import uuid
 2 | | from datetime import timedelta
 3 | | from typing import Any
 4 | |
 5 | | import pytest
 6 | | from fastapi.testclient import TestClient
 7 | | from sqlalchemy import event
 8 | | from sqlmodel import col, Session, func, select
 9 | |
10 | | from app import crud
11 | | from app.core.config import settings
12 | | from app.core.db import engine
13 | | from app.models import (
14 | |     Item,
15 | |     ItemShare,
16 | |     SharePermission,
17 | |     User,
18 | |     UserCreate,
19 | |     get_datetime_utc,
20 | | )
21 | | from tests.utils.item import create_random_item
22 | | from tests.utils.user import authentication_token_from_email, create_random_user
23 | | from tests.utils.utils import random_email, random_lower_string
   | |_______________________________________________________________^
24 |
25 |   ITEMS = f"{settings.API_V1_STR}/items"
   |
help: Organize imports
  |
7 | from sqlalchemy import event
  - from sqlmodel import col, Session, func, select
8 + from sqlmodel import Session, col, func, select
9 |
  |

Found 1 error.
[*] 1 fixable with `--fix`.

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
137 passed, 195 warnings in 66.36s (0:01:06)
count/list filter -> 1 failed, 15 passed in 11.67s
scope shared drops filter -> 1 failed, 15 passed in 11.04s
superuser unfiltered -> 1 failed, 15 passed in 11.50s
count unfiltered -> 1 failed, 15 passed in 11.71s
limit bound -> 1 failed, 15 passed in 10.76s
limit all lists -> 1 failed, 15 passed in 11.56s
archive owner only -> 2 failed, 14 passed in 10.41s
idempotent -> 2 failed, 14 passed in 10.07s
event -> 8 failed, 8 passed in 10.09s
atomic -> 2 failed, 14 passed in 9.81s
route check put -> 16 passed in 5.37s
route check share -> 1 failed, 15 passed in 6.10s
route check unshare -> 16 passed in 5.53s
locked check update -> 1 failed, 15 passed in 5.81s
locked check share -> 1 failed, 15 passed in 5.14s
locked check unshare -> 1 failed, 15 passed in 9.46s
 backend/app/api/routes/item_shares.py          |  4 +-
 backend/app/api/routes/items.py                | 49 +++++++++++++++++++++++--
 backend/app/crud.py                            | 51 +++++++++++++++++++++++++-
 backend/app/models.py                          |  5 +++
 backend/tests/api/routes/test_api_rules.py     |  2 +-
 backen
... [585 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(a)==1,(f,a); p.write_text(s.replace(a,b))
sub("app/api/routes/items.py","    crud.ensure_not_archived(item)\n","")
sub("app/api/routes/item_shares.py","    crud.ensure_not_archived(item)\n    removed","    removed")
sub("app/api/routes/item_shares.py","    item, access = get_item_and_access(session, current_user, id)\n    # Without","    _, access = get_item_and_access(session, current_user, id)\n    # Without")
sub("app/crud.py",'''    Routes call this before looking anything else up. Every change in this
    module checks again under the item's lock, so none slips in after archiving.''','''    Every change in this module checks under the item's lock, so none slips in
    after archiving. A route that looks something else up first calls this too.''')
sub("tests/api/routes/test_item_archive.py",'''    archive(client, owner, item)

    for method, url, body in changes(item, editor, other):''','''    viewer, viewer_h = person(client, db, "Vera")
    _, stranger = person(client, db, "Sam")
    share(client, owner, item, viewer, "view")
    archive(client, owner, item)

    # Who may not make the change hears that first, as does an unknown item
    for method, url, body in changes(item, editor, other):
        for headers in (viewer_h, stranger):
            r = client.request(method, url, headers=headers, json=body)
            assert r.status_code == 403, (method, url)
    for method, url, body in changes(str(uuid.uuid4()), editor, other):
        r = client.request(method, url, headers=owner, json=body)
        assert r.status_code == 404, (method, url)

    for method, url, body in changes(item, editor, other):''')
sub("tests/api/routes/test_item_archive.py",'["created", "shared", "archived"]\n\n    assert client.delete','["created", "shared", "shared", "archived"]\n\n    assert client.delete')
EOF
ruff check --fix tests; ruff format app tests
sed -i 's/M=\[/M=[/' /tmp/mutate.py
python - <<'EOF'
import pathlib,re
s=pathlib.Path('/tmp/mutate.py').read_text()
s='\n'.join(l for l in s.split('\n') if not l.startswith(('("route check put"','("route check unshare"')))
pathlib.Path('/tmp/mutate.py').write_text(s)
EOF
timeout 500 python /tmp/mutate.py; git status --short
````
<details><summary>result, 1635 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
41 files left unchanged
count/list filter -> 1 failed, 15 passed in 10.25s
scope shared drops filter -> 1 failed, 15 passed in 13.69s
superuser unfiltered -> 1 failed, 15 passed in 12.33s
count unfiltered -> 1 failed, 15 passed in 15.28s
limit bound -> 1 failed, 15 passed in 10.93s
limit all lists -> 1 failed, 15 passed in 6.70s
archive owner only -> 2 failed, 14 passed in 6.76s
idempotent -> 2 failed, 14 passed in 10.92s
event -> 8 failed, 8 passed in 8.41s
atomic -> 2 failed, 14 passed in 8.61s
route check share -> 1 failed, 15 passed in 10.97s
locked check update -> 2 failed, 14 passed in 12.01s
locked check share -> 1 failed, 15 passed in 7.02s
locked check unshare -> 2 failed, 14 passed in 7.86s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_api_rules.py
 M tests/api/routes/test_item_history.py
 M tests/api/routes/test_items_sharing.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
?? app/alembic/versions/d5a7e3b1f940_add_item_archived_at.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/behaviors/ARCH-03.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE.json
?? ../specgraph/nodes/policies/POL-OWNER.json
````
</details>

Every deliberate break now makes a test fail. Next, the final run of all checks, a review of the new nodes against the rules that bind them, and the commit.


**15. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ARCH-01 ARCH-02 ARCH-03 --rule-titles | head -80; V=$(cd . && ursus context ARCH-01 ARCH-02 ARCH-03 --checks); echo "$V"
cd backend && pytest -q -p no:warnings 2>&1 | tail -2; mypy app; ty check app; ruff check app tests; ruff format app tests --check
pytest -q -p no:warnings tests/api/routes/test_item_archive.py -k owner_only 2>&1 | tail -1; pytest -q -p no:warnings tests/api/routes/test_item_archive.py -k 'listing or limit' 2>&1 | tail -1
alembic upgrade head >/dev/null 2>&1 && alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic downgrade b4f1a2c9d8e7 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
cd ..; ursus check --strict; ursus fmt --check && echo fmt-ok
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, guess) "Nothing about an archived item can be changed" meets DOM-ACCESS/MANAGE-06 "recipients can always remove themselves". No way to keep both; followed the request (409) and changed the older rule.
- (minor, guess) POL-NEW-API exempts the address GET /items/, but `archived=true` is a new list on it. Capped `limit` at 100 for the archive only, so both readings' old behaviour holds.
- (minor, guess) Account deletion removes shares, also on archived items. Kept it working and recorded it, rather than blocking deletion.
- (minor, repo) An existing test (superuser sees all) counts every row in the shared test database, so it failed once other tests left archived items behind. Updated it to count unarchived items.
EOF
git add -A && git commit -q -F - <<'EOF'
Add archiving of items

Owners and superusers can archive and restore items. Archived items are
left out of every listing and count unless asked for with archived=true,
and are frozen: changes answer 409 until the item is restored. Adds
item.archived_at (migration) and the history actions archived/restored.

Open decisions:
- Removing one's own share of an archived item is refused with 409; alternative: still allow leaving (DOM-ACCESS, MANAGE-06, POL-ARCHIVE)
- Attempts that would change nothing also get 409; alternative: answer as before (POL-ARCHIVE)
- Deleting an account still ends its shares on archived items; alternative: keep them until restore (POL-ARCHIVE)
- archived=true refuses limit above 100; alternative: no cap, as on the rest of GET /items/ (ARCH-02)
- Archive and restore are recorded in the history; `access` of an archived item still names the caller's level (ARCH-01)
EOF
git status --short; ursus sync --code backend/app; ursus affected --since HEAD~1 | head -20
````
<details><summary>result, 5007 chars</summary>

````
# ARCH-01 [behavior]: Archive and restore an item

POST /items/{id}/archive and POST /items/{id}/restore, for the owner and superusers, answer 200 with the item. Every returned item has `archived_at` (timezone aware): null as long as it is not archived, else the time it was archived. Archiving something archived or restoring something that is not changes nothing and is no error.
- `access` of an archived item still names the caller's level (owner, edit, view), though nobody can change it.
- The history records `archived` and `restored`.

Rules: the shared ones
In: ARCHIVE
Depends on: ARCH-03, DM-EVENT

# ARCH-02 [behavior]: Listing the archive

GET /items/?archived=true returns the archived items instead of the others, with every `scope` and without one; `count` counts the same set. `archived` defaults to false.
- The archive is a list added to the API: with archived=true a `limit` above 100 is refused with 422. Without it GET /items/ takes any limit, as before.

Rules: the shared ones
In: ARCHIVE
Depends on: ARCH-01

# ARCH-03 [behavior]: Migration adds archived_at and is reversible

Upgrading adds the nullable column item.archived_at, so existing items are not archived; downgrading removes it and a second upgrade succeeds.

Rules: the shared ones
In: ARCHIVE

# Binding: rules, by title (`ursus show ID` has the text)

- POL-NAMES [policy]: Nobody is shown another person's email address
- POL-NEW-API [policy]: What new parts of the API do
- POL-HISTORY [policy]: The history is complete
- POL-OWNER [policy]: Only the content of an item is open to edit shares
- POL-ARCHIVE [policy]: What is archived is out of the way and frozen

Shared rules, which bind every node above: POL-NAMES, POL-NEW-API, POL-HISTORY, POL-OWNER, POL-ARCHIVE

# Built on: dependencies and their contracts. The graph does not say whether the code has them (if not: --basis)

## DM-EVENT [data_model]: ItemEvent table

Table `itemevent`, model `ItemEvent`: id UUID; item_id (the item, required, rows go with it); actor_id (the person who did it, empty once their account is deleted, the event stays); action, one of `ItemAction` created, changed, shared, permission_changed, unshared, archived, restored; at (timezone aware). Items that existed before the table start with no events.

# Groups these nodes are in

## ARCHIVE [feature]: Put items away

People archive items to get them out of the way without deleting them, and restore them later. Backend only (backend/); all paths are below /api/v1.

#
... [2507 more characters]
````
</details>

Archiving is built, and code and spec graph are committed together in one commit.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Both return the item, and repeating either changes nothing.
- A new `archived_at` field on items, with a reversible migration.
- `GET /items/` leaves archived items out of the list and the count in every scope. `?archived=true` returns only the archived ones.
- Archived items are frozen: editing them or changing their shares gives 409 `Item is archived`, including when the change arrives at the same moment as the archiving. Opening, restoring and deleting still work.
- Your two general rules are now policies for the whole product: `POL-ARCHIVE` (archived items are hidden and frozen) and `POL-OWNER` (`edit` covers only title and description).

**What I decided for you (please check)**
- **Leaving a share:** people can normally remove themselves from a shared item, but not while it is archived (409). This changes an earlier rule, because you said only restoring and deleting are possible.
- **No-op changes:** a change to an archived item gets 409 even if it would alter nothing. People without the right to make it still get 403 first.
- **Deleting an account:** this still works and removes that person's shares on other people's archived items.
- **Archive page size:** `?archived=true` refuses a `limit` above 100, following the rule for new lists. The normal list behaves as before.
- **History:** archiving and restoring are recorded there, because the existing rule requires the history to be complete.
- **`access` field:** on an archived item it still says `owner`, `edit` or `view`.

**Checks**
- `pytest`: 137 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check` (on `app` and `tests`): clean.
- The migration downgrades and upgrades again, and `alembic check` finds no differences.
- `ursus check --strict`: 0 errors, 0 warnings. `ursus fmt --check` and `ursus sync` pass.
- I broke the key behaviours one at a time, and the archive tests caught each break in the final run.

I changed three existing tests: the two lists of known API addresses now include archive and restore, and "superuser sees all items" no longer counts archived ones. The frontend client was not regenerated, as the backend-only convention requires. The work log is in `/work/handoff/worklog.md`.
