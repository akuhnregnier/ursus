# 3 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; cat /work/handoff/worklog.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
ae63c70 Add item history and stop showing other people's addresses
c2d03d0 Initial commit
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
    - You have just read the rules in full in the outline? `--rule-tit
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md | sed -n 25,50p
````
<details><summary>result, 2209 chars</summary>

````
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or what something applies to (drop the filter that limits it to this user or item, and check that somebody else's data stays). A property whose change no test notices gets a test, or is named in your report.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `constraints`, or a new decision; skill `ursus-author`). List it under `Open decisions:` in the commit body too (one line each: choice, alternative, node), so that the person can overrule it; `Open decisions: none` if there were none.
    - A task that takes a behavior away also takes away its code, its tests and its node (`ursus remove`, skill `ursus-author`).
    - What you write into a node must still be true when your work is done and forgotten: no instructions, no "today", no "not yet". Remove such sentences from the nodes you implemented, too.
    - After editing nodes: `ursus affected --since HEAD` lists what your edits reach and you did not edit. Read each node it names, check the code against each changed rule, and act on it (docs `workflow.md#after-changing-any-node-run-affected`). Then run `ursus context` once more on the nodes of the task, whole, and go through it rule by rule: where does the code keep it?
    - If the commit edits no node, it needs a trailer: `Spec: ID[, ID...]` names the nodes it implements as written; `Spec: none (<reason>)` says that no behaviour changes.
    - The graph holds no status; the outcome lives in code and git.
6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories, relative to the root of the repository) must be ok as well.
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 8313 chars</summary>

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
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --expectation "When somebody orders with an empty cart, the answer is 400 and no order exists." \
      --constraint "A cart with only sold out goods counts as empty." --link depends_on:CART-01 \
      --verification "pytest tests/test_cart.py -k empty" --assert "400 and no order" --assert "sold out goods do not count"
    ```

    Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `
... [5813 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 6760 chars</summary>

````
# Nodes

APP [feature]: Items application
  HISTORY [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to an item's shares are recorded
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User endpoints do not give away addresses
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

## POL-API [policy, hard]: Rules for new parts of the API

Every part of the API added from now on: a list gives at most 100 entries at a time and refuses a limit above 100 with 422; where something new is created, the answer is 201. The addresses that existed before the item history stay as they are (their limits and status codes included), because the frontend depends on them.

Binds: all of them

## POL-PRIVACY [policy, hard]: Nobody sees another person's email address

Nobody is ever shown somebody else's email address, by the API or by a mail, whoever is looking (superusers included). The one exception is 
... [4260 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST-01 HIST-02 HIST-03 DM-EVENT ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 > /tmp/c1.txt; wc -c /tmp/c1.txt; cat /tmp/c1.txt
````
<details><summary>result, 11221 chars</summary>

````
11204 /tmp/c1.txt
# HIST-01 [behavior]: Read an item's history

When somebody who can open the item calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item, newest first; count is the number of all its events regardless of skip and limit.
- skip defaults to 0, limit to 100; a negative value or a limit above 100 is refused with 422.
- by is the person's name as it is now (not as it was at the time), Former member once the account is deactivated or deleted.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created, the history gets created by its creator; when an update changes the title or description, it gets changed by the caller. An update that leaves both as they were adds nothing.
- Items that existed before the history start with an empty history; nothing is made up for them.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# HIST-03 [behavior]: Changes to an item's shares are recorded

A new share adds shared, another permission for an existing share adds permission_changed, and the end of a share adds unshared, each by the person who did it. Sharing again with the same permission and refused requests add nothing.
- Deleting an account (DELETE /users/me or /users/{user_id}) records unshared for each share that account held, by whoever deleted it; for self-deletion that reads Former member.
- Decision: deactivating or reactivating an account and granting or removing superuser rights act on the account, not on an item, and are not recorded; the shares stay as they are.

Rules: the shared ones
In: HISTORY
Depends on: DM-EVENT

# DM-EVENT [data_model]: ItemEvent table

Table model ItemEvent (table itemevent): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ondelete SET NULL, nullable, indexed); action ItemEventAction (created, changed, shared, permission_changed, unshared); at (timezone aware, not null). No ORM relationships: the database removes the history with the item. An entry is written in the same transaction as what it records, by the helper in app/crud.py that makes the change.
- A new kind of thing that can be done to an item gets its own action.

Rules: the shared ones
In: HISTORY

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 
... [8721 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py; ls app/api/routes app/api/routes/../../alembic/versions tests tests/*/ tests/api/routes; cat app/api/main.py
````
<details><summary>result, 26448 chars</summary>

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

    @property
    def name(self) -> str:
        return person_name(self)


# The only way to name a person to somebody else: never by their address
def person_name(user: User | None) -> str:
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.partition("@")[0]


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    # Empty when the caller may not see it (somebody else's address)
    email: str
    name: str
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    da
... [23948 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 MAIL-01 DATA-02 --rule-titles; ursus context HIST-01 ITEM-02 --checks; git status --short; cat backend/tests/utils/item.py; sed -n 1,80p backend/tests/api/routes/test_item_history.py; cat backend/alembic/versions/575*.py; cat backend/pyproject.toml; ls hooks; cat .pre-commit-config.yaml
````
<details><summary>result, 16898 chars</summary>

````
# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
- Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.
- Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-04 [behavior]: List an item's shares

When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
- Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAG
... [14398 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; ursus edit --help; ursus show DOM-ACCESS DM-EVENT; ursus context POL-API --checks | head -5; grep -rn "Item\b" backend/app --include=*.py | grep -v "models.py\|crud.py\|routes/item"; ls backend/app/alembic/versions; cat backend/app/alembic/versions/*itemevent*; grep -rn "alembic\|downgrade\|head" backend/tests --include=*.py | head -20
````
<details><summary>result, 10092 chars</summary>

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
Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>             Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or 
... [7592 more characters]
````
</details>

I'm writing the archive rules into the spec graph first (frozen items, hidden from lists, owner-only), then the code and tests.


**9. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "command\.\|revision\|def test_migration" -A0 backend/tests/api/routes/test_item_*.py; ursus show ITEM-05 ITEM-06 ITEM-07 DATA-01
````
<details><summary>result, 2870 chars</summary>

````
backend/tests/api/routes/test_item_history.py:328:def test_migration_leaves_existing_items_without_history(
--
backend/tests/api/routes/test_item_history.py:337:    command.downgrade(config, "c7da77eb8a43")
--
backend/tests/api/routes/test_item_history.py:345:        command.upgrade(config, "head")
# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the caller has a share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.
- `scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.
- Decision: scope means the same for superusers as for everyone (only real shares count), and their access on these items is still `owner`.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# ITEM-07 [behavior]: scope=all lists own and shared items together

When GET /items/?scope=all is called, `data` holds the caller's own items and those shared with them, each once, in one newest-first order across both, and `count` is the number of all of them regardless of skip and limit.
- `scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).
- Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users

# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is cre
... [370 more characters]
````
</details>

**10. Bash** 
````
set -e
ursus new feature ARCHIVE --parent APP --title "Putting items away" --description "Items can be archived and restored instead of deleted. Backend only (backend/); all paths are below /api/v1."
ursus new policy POL-FROZEN --severity hard --title "An archived item is frozen" --statement "Nothing about an archived item can be changed any more, by anyone, superusers included: every request that would change it, or anything that belongs to it (who gets to see it and ending one's own share included), gets 409 with \`Item is archived\`. This binds everything added later. The only things possible are restoring it and deleting it. Whoever could open it still can, by its address, reading everything they could read before. Archiving what is archived changes nothing and is no error.
- The 409 comes after 404 and 403, so it tells nothing to somebody without the right, and before anything else is looked up.
- Deleting an account is not changing an item: it still goes through and ends the account's shares, on archived items too." --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k frozen" --assert "every writing route below /items/{id} except delete, restore and archive answers 409 Item is archived, for owner and superuser, and changes nothing" --assert "a recipient cannot end their own share; a view recipient changing the title still gets 403" --assert "reading by address still works for those who could open it"
ursus new policy POL-SHELVED --severity hard --title "What is archived is out of the way" --statement "For everyone, superusers included, an archived item is in no list and counts in no number. Only whoever asks for the archive gets it. This binds everything added later. What is read below an item's own address (its history, its shares) is not affected." --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k list" --assert "data and count of every scope leave archived items out, for owner, recipient and superuser"
ursus new policy POL-OWNER --severity hard --title "Only the content of an item is open to editors" --statement "People with \`edit\` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, whatever else is added to items. The one exception that exists: any user may remove their own share (while the item is not archived)." --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner or content'" --assert "edit and view recipients and strangers cannot archive or restore" --assert "an update through PUT can set title and description and nothing else"
for p in POL-FROZEN POL-SHELVED POL-OWNER; do ursus link $p constrains APP; done
ursus link DEC-ACCESS constrains ARCHIVE
ursus link DOM-ACCESS constrains ARCHIVE
ursus edit DOM-ACCESS --replace "edit may read and change. view may only read." "edit may read and change the title and 
... [2597 more characters]
````
<details><summary>result, 4215 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-FROZEN.json
created nodes/policies/POL-SHELVED.json
created nodes/policies/POL-OWNER.json
linked
linked
linked
linked
linked
edited
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
edited
edited
# ARCH-01 [behavior]: Archive and restore an item

When the owner or a superuser calls POST /items/{id}/archive, the item's `archived_at` becomes the time of that moment; POST /items/{id}/restore sets it back to null. Both answer 200 with the item. Anyone else gets 403 (unknown item: 404) and nothing changes.
- Every item the API returns has `archived_at`, null as long as it is not archived.
- Archiving something archived or restoring something that is not changes nothing (archived_at keeps its first value) and adds no history event.
- Each actual change is recorded in the item's history, as archived or restored, by the person who did it.
- The database migration that adds the column leaves existing items unarchived and is reversible; downgrading removes the archived and restored history events, which the earlier code cannot read.

Rules: the shared ones
In: ARCHIVE
Depends on: DM-EVENT

# ARCH-02 [behavior]: The archive is listed on request

When GET /items/?archived=true is called, `data` and `count` cover the archived items instead of the others, within the same `scope` as without the parameter (none, shared or all); without it, or with archived=false, they cover only items that are not archived.

Rules: the shared ones
In: ARCHIVE
Depends on: ARCH-01

# Binding: rules, by title (`ursus show ID` has the text)

- DOM-ACCESS [domain]: Item access levels
- DEC-ACCESS [decision]: One function decides item access
- POL-API [policy]: Rules for new parts of the API
- POL-PRIVACY [policy]: Nobody sees another person's email address
- POL-HISTORY [policy]: An item's history is complete
- POL-FROZEN [policy]: An archived item is frozen
- POL-SHELVED [policy]: What is archived is out of the way
- POL-OWNER [policy]: Only the content of an item is open to editors

Shared rules, which bind every node above: DOM-ACCESS, DEC-ACCESS, POL-API, POL-PRIVACY, POL-HISTORY, POL-FROZEN, POL-SHELVED, POL-OWNER

# Built on: dependencies and their contracts. The graph does not say whether the code has them (if not: --basis)

## DM-EVENT [data_model]: ItemEvent table

Table model ItemEvent (table itemevent): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ond
... [1715 more characters]
````
</details>

Graph checks clean. Now the code and migration.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/p.py <<'EOF'
import re
def sub(f, old, new, n=1):
    s = open(f).read()
    assert s.count(old) == n, (f, old, s.count(old))
    open(f, "w").write(s.replace(old, new))
m = "app/models.py"
sub(m, '    owner: User | None = Relationship(back_populates="items")\n', '''    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
    owner: User | None = Relationship(back_populates="items")
''')
sub(m, '    created_at: datetime | None = None\n    access: ItemAccess\n', '    created_at: datetime | None = None\n    archived_at: datetime | None\n    access: ItemAccess\n')
sub(m, '    unshared = "unshared"\n', '    unshared = "unshared"\n    archived = "archived"\n    restored = "restored"\n')
c = "app/crud.py"
sub(c, '''def _item_access(''', '''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore. The item should be locked, so that the comparison holds.
    """
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=db_item.id,
            actor_id=actor_id,
            action=ItemEventAction.archived if archived else ItemEventAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')
r = "app/api/routes/items.py"
sub(r, '''@router.get("/", response_model=ItemsPublic)''', '''def lock_item(session: SessionDep, id: uuid.UUID) -> Item | None:
    """
    Load an item for a change. Holding the lock until the commit keeps it from
    being archived in between. It does not block rows that only refer to it.
    """
    return session.get(Item, id, with_for_update={"key_share": True})


def ensure_not_archived(item: Item) -> None:
    """
    Every route that changes an item, or what belongs to it, calls this once the
    caller's right is established. Only restoring and deleting do without.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


@router.get("/", response_model=ItemsPublic)''')
sub(r, '''    scope: Literal["shared", "all"] | None = None,
) -> Any:''', '''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(r, '''    with you. `all`: own items and items shared with you.
''', '''    with you. `all`: own items and items shared with you. Archived items are
    left out; `archived=true` returns them instead of the others.
''')
sub(r, '''        filters = [is_own]

    count_statement''', '''        filters = [is_own]
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

    count_statement''')
sub(r, '''    item = session.get(It
... [3146 more characters]
````
<details><summary>result, 199 chars</summary>

````
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/0ade25599850_add_archived_at_to_item.py ...  done
0ade25599850_add_archived_at_to_item.py
575ac9058169_add_itemevent_table.py
````
</details>

**12. Bash** 
````
python - <<'EOF'
f="app/alembic/versions/0ade25599850_add_archived_at_to_item.py"
s=open(f).read()
a=s.index("def upgrade():")
s=s[:a]+'''def upgrade():
    op.add_column('item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True))


def downgrade():
    # The earlier code does not know these actions and could not read the history
    op.execute("DELETE FROM itemevent WHERE action IN ('archived', 'restored')")
    op.drop_column('item', 'archived_at')
'''
open(f,"w").write(s)
EOF
cat app/alembic/versions/0ade*.py; sed -n 320,360p tests/api/routes/test_item_history.py
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.main import app
from app.models import Item, ItemShare, User, get_datetime_utc
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
ITEMS = f"{API}/items"
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


class World:
    """An owner's item, shared with an editor and a viewer."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.users: dict[str, User] = {}
        self.headers: dict[str, Headers] = {}
        for role in ("owner", "edit", "view", "stranger"):
            user = create_random_user(db)
            self.users[role] = user
            self.headers[role] = authentication_token_from_email(
                client=client, email=user.email, db=db
            )
        self.item_id = self.create_item("Tea")
        for permission in ("edit", "view"):
            response = client.post(
                f"{self.url}/shares",
                headers=self.headers["owner"],
                json={
                    "email": self.users[permission].email,
                    "permission": permission,
                },
            )
            assert response.status_code == 200

    def create_item(self, title: str) -> str:
        response = self.client.post(
            f"{ITEMS}/", headers=self.headers["owner"], json={"title": title}
        )
        assert response.status_code == 200
        assert response.json()["archived_at"] is None
        return str(response.json()["id"])

    @property
    def url(self) -> str:
        return f"{ITEMS}/{self.item_id}"

    def archive(self, role: str = "owner") -> dict[str, Any]:
        response = self.client.post(f"{self.url}/archive", headers=self.headers[role])
        assert response.status_code == 200
        return dict(response.
... [11863 more characters]
````
<details><summary>result, 4813 chars</summary>

````
"""Add archived_at to item

Revision ID: 0ade25599850
Revises: 575ac9058169
Create Date: 2026-12-24 17:22:52.559217

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '0ade25599850'
down_revision = '575ac9058169'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True))


def downgrade():
    # The earlier code does not know these actions and could not read the history
    op.execute("DELETE FROM itemevent WHERE action IN ('archived', 'restored')")
    op.drop_column('item', 'archived_at')
    headers = headers_for(client, db, owner)
    item_id = create_item(client, headers)
    assert events_of(db, item_id) == 1
    url = f"{API}/users/me" if delete_account else f"{ITEMS}/{item_id}"
    assert client.delete(url, headers=headers).status_code == 200
    assert events_of(db, item_id) == 0


def test_migration_leaves_existing_items_without_history(
    client: TestClient, db: Session
) -> None:
    owner = make_user(db)
    headers = headers_for(client, db, owner)
    backend = Path(__file__).parents[3]
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "app" / "alembic"))
    db.commit()  # the migration must not wait for this session's locks
    command.downgrade(config, "c7da77eb8a43")
    try:
        item = Item(title="Old", owner_id=owner.id)
        db.add(item)
        db.commit()
        item_id = str(item.id)
    finally:
        db.rollback()
        command.upgrade(config, "head")
    assert history(client, headers, item_id) == []


def test_concurrent_share_changes_record_one_event(
    client: TestClient, db: Session
) -> None:
    owner, recipient = make_user(db), make_user(db)
    headers = headers_for(client, db, owner)
    item_id = create_item(client, headers)
    share(client, headers, item_id, recipient)
    ids = uuid.UUID(item_id), recipient.id

    def change() -> None:
        with Session(engine) as session:
            crud.set_item_share(
alembic.ini
ERROR tests/api/routes/test_item_archive.py::test_archive_and_restore_are_recorded_by_the_caller
ERROR tests/api/routes/test_item_archive.py::test_only_owner_archives_and_restores[archive-edit]
ERROR tests/api/routes/test_item_archive.py::test_only_owner_archives_and_restores[archive-view]
ERROR tests/api/routes/test_item_archive.py::test_only_owner_arc
... [2313 more characters]
````
</details>

**13. Bash** 
````
alembic current 2>&1 | tail -2; alembic upgrade head 2>&1 | tail -2; pytest -q -p no:warnings 2>&1 | tail -30
````
<details><summary>result, 2529 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
0ade25599850 (head)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
        """
        Execute a query or command to the database.
        """
        try:
            with self._conn.lock:
                self._conn.wait(
                    self._execute_gen(query, params, prepare=prepare, binary=binary)
                )
        except e._NO_TRACEBACK as ex:
>           raise ex.with_traceback(None)
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column "archived_at" of relation "item" does not exist
E           LINE 1: ...em (title, description, id, created_at, owner_id, archived_a...
E                                                                        ^
E           [SQL: INSERT INTO item (title, description, id, created_at, owner_id, archived_at) VALUES (%(title)s::VARCHAR, %(description)s::VARCHAR, %(id)s::UUID, %(created_at)s::TIMESTAMP WITH TIME ZONE, %(owner_id)s::UUID, %(archived_at)s::TIMESTAMP WITH TIME ZONE)]
E           [parameters: {'title': 'Old', 'description': None, 'id': UUID('d83353cd-dd96-4b1a-a16d-a9983adb27ae'), 'created_at': datetime.datetime(2026, 12, 24, 17, 25, 54, 464378, tzinfo=datetime.timezone.utc), 'owner_id': UUID('0a588fb1-a39f-44e3-b432-7f8ee2e7a3ac'), 'archived_at': None}]
E           (Background on this error at: https://sqlalche.me/e/20/f405)

../.venv/lib/python3.14/site-packages/psycopg/cursor.py:117: ProgrammingError
----------------------------- Captured stderr call -----------------------------
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 0ade25599850 -> 575ac9058169, Add archived_at to item
INFO  [alembic.runtime.migration] Running downgrade 575ac9058169 -> c7da77eb8a43, Add itemevent table
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 575ac9058169, Add itemevent table
INFO  [alembic.runtime.migration] Running upgrade 575ac9058169 -> 0ade25599850, Add archived_at to item
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_history.py::test_migration_leaves_existing_items_without_history
1 failed, 1
... [29 more characters]
````
</details>

**14. Bash** 
````
python - <<'EOF'
f="tests/api/routes/test_item_history.py"
s=open(f).read()
old='''        item = Item(title="Old", owner_id=owner.id)
        db.add(item)
        db.commit()
        item_id = str(item.id)
'''
new='''        # Only columns of that revision: the model knows later ones too
        item_id = str(uuid.uuid4())
        db.exec(
            insert(Item).values(
                id=item_id,
                title="Old",
                owner_id=owner.id,
                created_at=get_datetime_utc(),
            )
        )
        db.commit()
'''
assert s.count(old)==1
s=s.replace(old,new).replace("from fastapi.testclient import TestClient\n","from fastapi.testclient import TestClient\nfrom sqlalchemy import insert\n")
open(f,"w").write(s)
EOF
cd ..; ursus edit POL-BACKEND --replace "except where they assert behaviour that a later request changed." "except where they assert behaviour that a later request changed, or set up rows in an older schema in a way that a later column breaks (then only the setup changes)."
ursus edit POL-FROZEN --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k frozen" --assert "deleting a frozen item and deleting a recipient's account still work"
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log
- (minor) `test_migration_leaves_existing_items_without_history` inserts through the current `Item` model into an older schema, so any new item column breaks it. POL-BACKEND wants existing tests unchanged. Changed only its setup (core insert of old columns) and added that exception to POL-BACKEND.
- (minor) First full pytest run had 31 errors because my new migration was not yet applied to the workstation database when my tests ran (the history migration test upgraded it midway). Wanted: nothing from the tool; ran `alembic upgrade head`.
EOF
cd backend; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -2
````
<details><summary>result, 442 chars</summary>

````
edited
edited
........................................................................ [ 93%]
..........                                                               [100%]
154 passed in 89.50s (0:01:29)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
````
</details>

Everything passes. Next I'll add a race test (a change arriving while the item is being archived), then break each rule in the code to confirm a test catches it.


**15. Bash** 
````
python - <<'EOF'
f="tests/api/routes/test_item_archive.py"
s=open(f).read()
s=s.replace('''def test_frozen_item_can_be_read_by_address''','''@pytest.mark.parametrize("method", ["put", "post", "delete"])
def test_frozen_holds_against_a_change_under_way(world: World, method: str) -> None:
    viewer = world.users["view"]
    path, body = {
        "put": ("", {"title": "Coffee"}),
        "post": ("/shares", {"email": viewer.email, "permission": "edit"}),
        "delete": (f"/shares/{viewer.id}", None),
    }[method]

    with Session(engine) as archiving, ThreadPoolExecutor() as pool:
        item = archiving.get(
            Item, uuid.UUID(world.item_id), with_for_update={"key_share": True}
        )
        assert item is not None
        item.archived_at = get_datetime_utc()
        archiving.add(item)
        archiving.flush()
        request = pool.submit(
            world.client.request,
            method,
            f"{world.url}{path}",
            headers=world.headers["owner"],
            json=body,
        )
        sleep(0.5)  # the request now waits for the lock, or has slipped past
        archiving.commit()
        response = request.result(timeout=10)

    assert response.status_code == 409


def test_frozen_item_can_be_read_by_address''')
s=s.replace("from collections.abc import Generator\n","from collections.abc import Generator\nfrom concurrent.futures import ThreadPoolExecutor\n").replace("from pathlib import Path\n","from pathlib import Path\nfrom time import sleep\n").replace("from app.core.config import settings\n","from app.core.config import settings\nfrom app.core.db import engine\n")
open(f,"w").write(s)
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess
R="app/api/routes/items.py"; S="app/api/routes/item_shares.py"; C="app/crud.py"
muts=[
 ("put frozen",R,"    ensure_not_archived(item)\n    item = crud.update_item","    item = crud.update_item",1),
 ("share post frozen",S,"    ensure_not_archived(item)\n    recipient","    recipient",1),
 ("share delete frozen",S,"    ensure_not_archived(item)\n    removed","    removed",1),
 ("list filter",R,"    filters.append(is_archived if archived else ~is_archived)\n","",1),
 ("archive access",R,"""    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.set_item_archived(""","""    if not access:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.set_item_archived(""",1),
 ("idempotent",C,"if (db_item.archived_at is not None) != archived:","if True:",1),
 ("event",C,"""            action=ItemEventAction.archived if archived""","""            action=ItemEventAction.changed if archived""",1),
 ("actor",C,"""            actor_id=actor_id,
            action=ItemEventAction.archived""","""            actor_id=db_item.owner_id,
            action=ItemEventAction.archived""",1),
 ("lock",R,'return session.get(Item, id, with_for_update={"key_share": True})','return sessi
... [661 more characters]
````
<details><summary>result, 633 chars</summary>

````
put frozen -> 4 failed, 31 passed in 47.01s
share post frozen -> 3 failed, 32 passed in 29.36s
share delete frozen -> 5 failed, 30 passed in 29.41s
Command did not complete within its 120s timeout and was moved to the background (ID: bz9r7zkle). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/95770125-ac19-4701-af9e-e329a56c7f1d/tasks/bz9r7zkle.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**16. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-full-stack-fastapi-template/95770125-ac19-4701-af9e-e329a56c7f1d/tasks/bz9r7zkle.output
````
<details><summary>result, 284 chars</summary>

````
put frozen -> 4 failed, 31 passed in 47.01s
share post frozen -> 3 failed, 32 passed in 29.36s
share delete frozen -> 5 failed, 30 passed in 29.41s
list filter -> 7 failed, 28 passed in 31.02s
archive access -> 4 failed, 31 passed in 30.01s
idempotent -> 2 failed, 33 passed in 33.84s
````
</details>

**17. Bash** 
````
sleep 118; cat /tmp/claude-0/-work-full-stack-fastapi-template/95770125-ac19-4701-af9e-e329a56c7f1d/tasks/bz9r7zkle.output
````
<details><summary>result, 362 chars</summary>

````
put frozen -> 4 failed, 31 passed in 47.01s
share post frozen -> 3 failed, 32 passed in 29.36s
share delete frozen -> 5 failed, 30 passed in 29.41s
list filter -> 7 failed, 28 passed in 31.02s
archive access -> 4 failed, 31 passed in 30.01s
idempotent -> 2 failed, 33 passed in 33.84s
event -> 3 failed, 32 passed in 38.23s
actor -> 1 failed, 34 passed in 45.01s
````
</details>

**18. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/95770125-ac19-4701-af9e-e329a56c7f1d/tasks/bz9r7zkle.output; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 1284 chars</summary>

````
put frozen -> 4 failed, 31 passed in 47.01s
share post frozen -> 3 failed, 32 passed in 29.36s
share delete frozen -> 5 failed, 30 passed in 29.41s
list filter -> 7 failed, 28 passed in 31.02s
archive access -> 4 failed, 31 passed in 30.01s
idempotent -> 2 failed, 33 passed in 33.84s
event -> 3 failed, 32 passed in 38.23s
actor -> 1 failed, 34 passed in 45.01s
lock -> 3 failed, 32 passed in 47.48s
downgrade -> 1 failed, 34 passed in 62.08s (0:01:02)
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_item_history.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ITEM-05.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/0ade25599850_add_archived_at_to_item.py
?? backend/tests/api/routes/test_item_archive.py
?? specgraph/nodes/behaviors/ARCH-01.json
?? specgraph/nodes/behaviors/ARCH-02.json
?? specgraph/nodes/features/ARCHIVE.json
?? specgraph/nodes/policies/POL-FROZEN.json
?? specgraph/nodes/policies/POL-OWNER.json
?? specgraph/nodes/policies/POL-SHELVED.json
````
</details>

Every deliberately broken rule was caught by a test, and the source is restored. Now the final checks and the commit.


**19. Bash** 
````
ursus edit POL-FROZEN --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k frozen" --assert "a change that arrives while the item is being archived is refused" && ursus context ARCH-01 ARCH-02 --checks; ursus fmt --check; ursus check --strict
cd backend && alembic upgrade head >/dev/null 2>&1; pytest -q -p no:warnings 2>&1 | tail -2; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; cd ..; git diff --stat; which typos
````
<details><summary>result (error), 2506 chars</summary>

````
Exit code 1
edited
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or owner or migration'
  for ARCH-01
  - owner and superuser get 200 with the item and archived_at set, then null
  - repeating changes nothing and records nothing
  - edit, view and stranger get 403, unknown item 404
  - history gets archived and restored by the caller
  - downgrade and upgrade keep items, unarchived
cd backend && pytest tests/api/routes/test_item_archive.py -k list
  for ARCH-02, POL-SHELVED
  - archived=true returns exactly the archived items of each scope with their count
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
  for DEC-ACCESS
cd backend && pytest tests/api/routes/test_item_history.py -k paging
  for POL-API
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py
  for POL-PRIVACY
cd backend && pytest tests/api/routes/test_item_history.py
  for POL-HISTORY
cd backend && pytest tests/api/routes/test_item_archive.py -k frozen
  for POL-FROZEN
cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner or content'
  for POL-OWNER
ok: 0 error(s), 0 warning(s)
ERROR tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
71 failed, 18 passed, 69 errors in 41.08s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
 backend/app/api/routes/item_shares.py         | 11 ++++--
 backend/app/api/routes/items.py               | 57 ++++++++++++++++++++++++++-
 backend/app/crud.py                           | 20 ++++++++++
 backend/app/models.py                         |  5 +++
 backend/tests/api/routes/test_item_history.py | 14 +++++--
 specgraph/graph.json                          | 30 ++++++++++++++
 specgraph/nodes/behaviors/ITEM-05.json        |  2 +-
 specgraph/nodes/data-models/DM-EVENT.json     |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json     |  3 +-
 specgraph/nodes/domain/DOM-ACCESS.json        |  5 ++-
 specgraph/nodes/features/APP.json             |  3 +-
 specgraph/nodes/policies/POL-BACKEND.json     |  2 +-
 12 files changed, 138 insertions(+), 16 deleti
... [6 more characters]
````
</details>

The full suite now fails, although it passed a few minutes ago. I'm checking why before committing.


**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings -x 2>&1 | grep -E "^E |Error|passed|failed" | head -20; alembic current 2>&1 | tail -1; git status --short
````
<details><summary>result, 900 chars</summary>

````
E       KeyError: 'access_token'
tests/utils/utils.py:24: KeyError
0ade25599850 (head)
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_history.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/0ade25599850_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-FROZEN.json
?? ../specgraph/nodes/policies/POL-OWNER.json
?? ../specgraph/nodes/policies/POL-SHELVED.json
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pgrep -af pytest; pytest -q -p no:warnings 2>&1 | tail -15
````
<details><summary>result, 270 chars</summary>

````
........................................................................ [ 45%]
........................................................................ [ 91%]
.............                                                            [100%]
157 passed in 77.88s (0:01:17)
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) A full pytest run failed (71 failed, 69 errors, superuser login) because it overlapped with a test run still going in a background task: each session deletes all users on teardown and both share one database. Rerun alone: all passed. Wanted: per-run test database.
EOF
git add -A backend specgraph && git commit -q -F - <<'EOF'
Add archiving of items

POST /items/{id}/archive and /restore (owner and superusers), new field
Item.archived_at with migration, GET /items/?archived=true. Archived items
are left out of the lists and counts and refuse every change with 409.
Item writes now lock the row FOR NO KEY UPDATE, so that a change cannot
slip past a concurrent archiving.

One existing migration test inserted through the current model into an older
schema; only its setup changed.

Open decisions:
- A recipient cannot end their own share while the item is archived (alternative: allow it). DOM-ACCESS, POL-FROZEN. Old: "any user may remove their own share." New: same, plus "An archived item takes no changes, whatever the access".
- Deleting an account still ends its shares on archived items (alternative: refuse the deletion). POL-FROZEN
- A request that would change nothing (same permission, empty update) is also 409 on an archived item (alternative: 200). POL-FROZEN
- 409 comes after 404/403 and before share or user lookup (alternative: later). POL-FROZEN
- History and shares of an archived item stay readable and are counted below its own address. POL-SHELVED
- Archiving and restoring are recorded in the history. ARCH-01
- Downgrading the migration deletes the archived/restored history events (alternative: keep them, older code then fails reading that history). ARCH-01
- POL-BACKEND old: "Existing tests keep passing unchanged, except where they assert behaviour that a later request changed." New: also "or set up rows in an older schema in a way that a later column breaks (then only the setup changes)".
EOF
git status --short; ursus sync --code backend/app backend/tests; ursus check --strict
````
<details><summary>result, 74 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
````
</details>

I've added archiving to the backend and committed it as one commit, with the spec graph updated to match.

**What you get**
- `POST /items/{id}/archive` and `/restore` for the owner and superusers, and the new `archived_at` field, with a migration.
- Archived items drop out of `GET /items/` and its counts. `?archived=true` returns only the archived ones, with any `scope`.
- Any change to an archived item, including its shares, gets 409 `Item is archived`. This also holds if the change arrives while the item is being archived.
- "Archived is hidden", "archived is frozen" and "editors only work on title and description" are written into the graph as rules for the whole app, so future features are bound by them.

**What I decided for you** (also listed in the commit message)
- **Leaving a share:** a recipient can't remove themselves while the item is archived. This changes the older rule that anyone may always remove their own share. I read "only restoring and deleting are possible" as covering it.
- **Account deletion:** deleting an account still works, and ends its shares on archived items too.
- **No-op requests:** an empty update, or re-sharing with the same permission, also gets 409 on an archived item.
- **Reading:** an archived item's history and share list stay readable at its address.
- **History:** archiving and restoring are recorded in the item's history.
- **Rolling back the migration:** it deletes the "archived" and "restored" history entries, because the older code can't read them.
- **One existing test:** a migration test broke because it inserted an item through the new model into the old database schema. I changed only its setup, and added that exception to the rule that existing tests stay unchanged.

**Checks**
- `pytest`: 157 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check` (on `app` and `tests`), and `alembic check`: all clean.
- `ursus check --strict` and `ursus sync`: ok.
- I deliberately broke the new rules in the code one at a time (the 409s, list filter, permissions, history, locking and rollback cleanup), and a test failed each time.

One full test run failed partway through because it overlapped with another run on the same database; run on its own, everything passed. That and the other snags are in `/work/handoff/worklog.md`.
