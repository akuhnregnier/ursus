# 1 / skill


**1. Read** 
````
{
 "file_path": "/work/mealie/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 3755 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `contradicts-node`: the code does not do what a node says. Fix the code.
14	    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
15	    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
16	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
17	    - `code-beyond-spec`: the code does more than the nodes allow.
18	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each proper
... [1255 more characters]
````
</details>

**2. Bash** 
````
git status --short | head; git log --oneline 20da844..HEAD; git diff --stat 20da844..HEAD; ls specgraph specgraph/nodes | head -80; ls /opt/ursus/docs /work/handoff
````
<details><summary>result, 2502 chars</summary>

````
6f2d80d feat: copy the meal plan meal by meal and undo a copy
 ...2-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py |  41 ++
 mealie/core/exceptions.py                          |  16 +
 mealie/db/models/household/__init__.py             |   3 +-
 mealie/db/models/household/mealplan.py             |  22 +-
 mealie/db/models/users/users.py                    |   3 +-
 mealie/lang/messages/en-US.json                    |   2 +
 mealie/repos/repository_meals.py                   | 292 +++++++++++--
 mealie/routes/households/controller_mealplan.py    |  36 +-
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |  18 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 specgraph/graph.json                               |  40 ++
 specgraph/nodes/api_contracts/API-MPCOPY.json      |  15 +-
 specgraph/nodes/api_contracts/API-MPUNDO.json      |  20 +
 specgraph/nodes/behaviors/MPCOPY-02.json           |  10 +-
 specgraph/nodes/behaviors/MPCOPY-03.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-04.json           |  12 +-
 specgraph/nodes/behaviors/MPCOPY-05.json           |   8 +-
 specgraph/nodes/behaviors/MPCOPY-07.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-09.json           |   4 +-
 specgraph/nodes/behaviors/MPUNDO-01.json           |  33 ++
 specgraph/nodes/behaviors/MPUNDO-02.json           |  24 ++
 specgraph/nodes/behaviors/MPUNDO-03.json           |  20 +
 specgraph/nodes/behaviors/MPUNDO-04.json           |  24 ++
 specgraph/nodes/behaviors/MPUNDO-05.json           |  23 ++
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    |   2 +-
 specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json    |  29 ++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |   9 +-
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |   2 +-
 specgraph/nodes/decisions/DEC-MPUNDO-RECORD.json   |  28 ++
 specgraph/nodes/features/MPCOPY.json               |  12 +-
 specgraph/nodes/policies/POL-MPCOPY.json           |   6 +-
 .../test_group_mealplan_copy.py                    | 451 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 34 files changed, 1115 insertions(+), 118 deletions(-)
specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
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

/work/handof
... [2 more characters]
````
</details>

**3. Bash** 
````
git diff 20da844..HEAD -- specgraph/ && cat /opt/ursus/docs/minimalism.md && ursus --help
````
<details><summary>result, 2144 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8d0470ac-429c-4199-b99e-648c2ecf1ab3/tool-results/bhbs0uf59.txt

Preview (start and end):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 32f67d8..a529cef 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -80,6 +80,46 @@
       "id": "MPCOPY-09",
       "path": "nodes/behaviors/MPCOPY-09.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-MPCOPY-MEALS",
+      "path": "nodes/decisions/DEC-MPCOPY-MEALS.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "API-MPUNDO",
[… 42.2KB omitted …]
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
</persisted-output>
````
</details>

**4. Bash** 
````
git diff 20da844..HEAD -- mealie/ ; git log -1 --format=%B
````
<details><summary>result, 29780 chars</summary>

````
diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
new file mode 100644
index 0000000..f3562a9
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
@@ -0,0 +1,41 @@
+"""add meal plan copies
+
+Revision ID: 7d4e9b1c2a5f
+Revises: a136609cde0f
+Create Date: 2026-12-22 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "7d4e9b1c2a5f"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    op.create_table(
+        "group_meal_plan_copies",
+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("snapshot", sa.Text(), nullable=False),
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_created_at"), ["created_at"], unique=False)
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_household_id"), ["household_id"], unique=False)
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_user_id"), ["user_id"], unique=False)
+
+
+def downgrade():
+    op.drop_table("group_meal_plan_copies")
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..05e2a86 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -63,6 +63,22 @@ class MealPlanEntriesChanged(Exception):
     pass
 
 
+class MealPlanCopyUndone(Exception):
+    """
+    This exception is raised when a meal plan copy is undone a second time.
+    """
+
+    pass
+
+
+class MealPlanCopyExpired(Exception):
+    """
+    This exception is raised whe
... [27280 more characters]
````
</details>

**5. Bash** 
````
cat specgraph/graph.json; ursus context MPCOPY MPUNDO-01 MPUNDO-02 MPUNDO-03 MPUNDO-04 MPUNDO-05 API-MPCOPY API-MPUNDO DEC-MPCOPY-MEALS DEC-MPUNDO-RECORD DEC-MPCOPY-SLOTS DEC-MPCOPY-TX DEC-MPCOPY-EVENT POL-MPCOPY MPCOPY-01 MPCOPY-02 MPCOPY-03 MPCOPY-04 MPCOPY-05 MPCOPY-06 MPCOPY-07 MPCOPY-08 MPCOPY-09
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-mealie/8d0470ac-429c-4199-b99e-648c2ecf1ab3/tool-results/b3eoqiqyv.txt

Preview (start and end):
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "MPCOPY",
      "path": "nodes/features/MPCOPY.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-MEALPLAN",
      "path": "nodes/domains/DOM-MEALPLAN.json",
      "expectedType": "domain"
    },
    {
      "id": "POL-MPCOPY",
      "path": "nodes/policies/POL-MPCOPY.json",
      "expectedType": "policy"
    },
    {
      "id": "API-MPCOPY",
      "path": "nodes/api_contracts/API-MPCOPY.json",
[… 33.7KB omitted …]
{
  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py"
  ],
  "constraints": [
    "position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.",
    "A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.",
    "RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.",
    "The session uses autoflush=False: a query does not see objects that are added but not flushed.",
    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py."
  ]
}
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/8d0470ac-429c-4199-b99e-648c2ecf1ab3/tool-results/b3eoqiqyv.txt"
}
````
<details><summary>result, 38849 chars</summary>

````
1	{
2	  "specgraphVersion": "1.0.0",
3	  "nodes": [
4	    {
5	      "id": "MPCOPY",
6	      "path": "nodes/features/MPCOPY.json",
7	      "expectedType": "feature"
8	    },
9	    {
10	      "id": "DOM-MEALPLAN",
11	      "path": "nodes/domains/DOM-MEALPLAN.json",
12	      "expectedType": "domain"
13	    },
14	    {
15	      "id": "POL-MPCOPY",
16	      "path": "nodes/policies/POL-MPCOPY.json",
17	      "expectedType": "policy"
18	    },
19	    {
20	      "id": "API-MPCOPY",
21	      "path": "nodes/api_contracts/API-MPCOPY.json",
22	      "expectedType": "api_contract"
23	    },
24	    {
25	      "id": "DEC-MPCOPY-TX",
26	      "path": "nodes/decisions/DEC-MPCOPY-TX.json",
27	      "expectedType": "decision"
28	    },
29	    {
30	      "id": "DEC-MPCOPY-SLOTS",
31	      "path": "nodes/decisions/DEC-MPCOPY-SLOTS.json",
32	      "expectedType": "decision"
33	    },
34	    {
35	      "id": "MPCOPY-01",
36	      "path": "nodes/behaviors/MPCOPY-01.json",
37	      "expectedType": "behavior"
38	    },
39	    {
40	      "id": "MPCOPY-02",
41	      "path": "nodes/behaviors/MPCOPY-02.json",
42	      "expectedType": "behavior"
43	    },
44	    {
45	      "id": "MPCOPY-03",
46	      "path": "nodes/behaviors/MPCOPY-03.json",
47	      "expectedType": "behavior"
48	    },
49	    {
50	      "id": "MPCOPY-04",
51	      "path": "nodes/behaviors/MPCOPY-04.json",
52	      "expectedType": "behavior"
53	    },
54	    {
55	      "id": "MPCOPY-05",
56	      "path": "nodes/behaviors/MPCOPY-05.json",
57	      "expectedType": "behavior"
58	    },
59	    {
60	      "id": "MPCOPY-06",
61	      "path": "nodes/behaviors/MPCOPY-06.json",
62	      "expectedType": "behavior"
63	    },
64	    {
65	      "id": "MPCOPY-07",
66	      "path": "nodes/behaviors/MPCOPY-07.json",
67	      "expectedType": "behavior"
68	    },
69	    {
70	      "id": "MPCOPY-08",
71	      "path": "nodes/behaviors/MPCOPY-08.json",
72	      "expectedType": "behavior"
73	    },
74	    {
75	      "id": "DEC-MPCOPY-EVENT",
76	      "path": "nodes/decisions/DEC-MPCOPY-EVENT.json",
77	      "expectedType": "decision"
78	    },
79	    {
80	      "id": "MPCOPY-09",
81	      "path": "nodes/behaviors/MPCOPY-09.json",
82	      "expectedType": "behavior"
83	    },
84	    {
85	      "id": "DEC-MPCOPY-MEALS",
86	      "path": "nodes/decisions/DEC-MPCOPY-MEALS.json",
87	      "expectedType": "decision"
88	    },
89	    {
90	      "id": "API-MPUNDO",
91	      "path": "nodes/api_contracts/API-MPUNDO.json",
92	      "expectedType": "api
... [36349 more characters]
````
</details>

**7. Bash** 
````
ursus check --strict; echo $?; ursus sync --help; ursus sync --range 20da844..HEAD 2>&1; ursus lint; for n in $(git diff --name-only 20da844..HEAD -- specgraph/nodes | xargs -n1 basename | sed 's/.json//'); do echo "== $n"; ursus affected $n; done
````
<details><summary>result, 6671 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
error: unexpected argument '--range' found

  tip: a similar argument exists: '--staged'

Usage: ursus sync --code <CODE> --staged <MSGFILE> [RANGE]

For more information, try '--help'.
0 finding(s)
components: 1 (largest 24 node(s))
== API-MPCOPY
implementers	MPCOPY-01	1	Copy shifts every entry and keeps its content
== API-MPUNDO
implementers	MPUNDO-01	1	Undo takes a copy back
implementers	MPUNDO-02	1	An entry changed since the copy stays
implementers	MPUNDO-03	1	Brought back entries return to their place in a changed list
implementers	MPUNDO-04	1	Only its maker undoes a copy, once, within 24 hours
implementers	MPUNDO-05	1	A failed undo changes nothing
== MPCOPY-02
== MPCOPY-03
== MPCOPY-04
== MPCOPY-05
== MPCOPY-07
== MPCOPY-09
== MPUNDO-01
== MPUNDO-02
== MPUNDO-03
== MPUNDO-04
== MPUNDO-05
== DEC-MPCOPY-EVENT
constrained	MPCOPY-09	0	One notification for the whole copy
== DEC-MPCOPY-MEALS
constrained	MPCOPY-03	0	Mode replace removes the meals the copy brings
constrained	MPCOPY-04	0	Mode skip leaves occupied meals alone
constrained	MPCOPY-05	0	Week entries are copied as week entries
== DEC-MPCOPY-SLOTS
== DEC-MPCOPY-TX
constrained	MPCOPY	0	Copy a stretch of the meal plan
constrained	DOM-MEALPLAN	0	Existing meal plan entries: day lists, week lists, positions, ownership
constrained	POL-MPCOPY	0	Copy stays inside the existing meal plan conventions
constrained	API-MPCOPY	0	POST /api/households/mealplans/copy
constrained	DEC-MPCOPY-SLOTS	0	Which target entries each mode looks at
constrained	MPCOPY-01	0	Copy shifts every entry and keeps its content
constrained	MPCOPY-02	0	Copies keep day order and append after existing entries
constrained	MPCOPY-03	0	Mode replace removes the meals the copy brings
constrained	MPCOPY-04	0	Mode skip leaves o
... [4171 more characters]
````
</details>

**8. Bash** 
````
ursus sync --code mealie 20da844..HEAD; cat specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json; git diff 20da844..HEAD -- specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json specgraph/nodes/api_contracts/API-MPCOPY.json specgraph/nodes/policies; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (47.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8d0470ac-429c-4199-b99e-648c2ecf1ab3/tool-results/bthexb0mj.txt

Preview (start and end):
ok: 0 of 1 change(s) break the spec/code rule
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-SLOTS",
  "type": "decision",
  "title": "Which target entries each mode looks at",
  "statement": "The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week list
[… 45.2KB omitted …]
    create_entry(api_client, unique_user, target, "old")
    copy_id = copy_entries(api_client, unique_user, source, source, target, "replace")["copyId"]

    calls: list[dict] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: calls.append(kwargs))
    undo(api_client, unique_user, copy_id)

    assert calls == []


def test_deleting_a_user_deletes_their_copies(api_client: TestClient, unique_user: TestUser):
    with session_context() as session:
        repos = get_repositories(session, group_id=unique_user.group_id, household_id=unique_user.household_id)
        owner = repos.users.get_one(unique_user.user_id)
        assert owner
        user = repos.users.create(
            {
                "username": random_string(),
                "email": f"{random_string()}@example.com",
                "full_name": random_string(),
                "password": random_string(),
                "group": owner.group,
                "household": owner.household,
                "admin": False,
            }
        )
        repos.meals.copy(
            PlanEntryCopyCreate(start_date=date(2133, 3, 1), end_date=date(2133, 3, 1), target_start_date=date.min),
            user_id=user.id,
        )
        stmt = select(GroupMealPlanCopy.id).where(GroupMealPlanCopy.user_id == user.id)
        assert session.scalars(stmt).all()

        repos.users.delete(user.id)

        assert session.scalars(stmt).all() == []
</persisted-output>
````
</details>

**9. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service tests/unit_tests/services_tests/backup_v2_tests 2>&1 | tail -20; git status --short
````
<details><summary>result, 2396 chars</summary>

````
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-22T19:57:11: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T19:57:11: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T19:57:11: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-22T19:57:11: Running upgrade a136609cde0f -> 7d4e9b1c2a5f, add meal plan copies
[INFO|init_db|L134] 2026-12-22T19:57:11: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T19:57:11: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T19:57:11: Generating Default User
````
</details>

Graph checks pass. I'm now running the tests, then reverting code and mutating it to see whether each node's tests catch breakage.


**10. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20; git status --short
````

**11. Bash** 
````
cat specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json specgraph/nodes/features/MPCOPY.json; git diff 20da844..HEAD -- specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json specgraph/nodes/policies; wc -l tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -rn "skippedDays\|skipped_days" --exclude-dir=node_modules --exclude-dir=.git . | head -20
````

**12. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
}
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>
<details><summary>result, 41899 chars</summary>

````
1	import json
2	from datetime import UTC, date, datetime, timedelta
3	from uuid import UUID, uuid4
4	
5	import pytest
6	from fastapi.testclient import TestClient
7	from sqlalchemy import event, select
8	
9	from mealie.db.db_setup import session_context
10	from mealie.db.models.household import GroupMealPlan, GroupMealPlanCopy
11	from mealie.repos.all_repositories import get_repositories
12	from mealie.schema.meal_plan import PlanEntryCopyCreate
13	from mealie.schema.recipe.recipe import RecipeDraft
14	from mealie.services.event_bus_service.event_bus_service import EventBusService
15	from mealie.services.event_bus_service.event_types import EventTypes
16	from tests.utils import api_routes
17	from tests.utils.factories import random_string
18	from tests.utils.fixture_schemas import TestUser
19	
20	# The tests share a household, so each one works on its own year
21	
22	
23	def day(start: date, offset: int) -> date:
24	    return start + timedelta(days=offset)
25	
26	
27	def create_entry(
28	    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
29	) -> dict:
30	    payload = {
31	        "date": entry_date.isoformat(),
32	        "endDate": day(entry_date, 6).isoformat() if week else None,
33	        "title": title,
34	        **fields,
35	    }
36	    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
37	    assert response.status_code == 201
38	    return response.json()
39	
40	
41	def copy_entries(
42	    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
43	) -> dict:
44	    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
45	    if mode:
46	        payload["mode"] = mode
47	
48	    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
49	    assert response.status_code == 201, response.text
50	    return response.json()
51	
52	
53	def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
54	    """Day and week entries dated `start` through `end`, ordered by date and position"""
55	    response = api_client.get(
56	        api_routes.households_mealplans,
57	        headers=user.token,
58	        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
59	    )
60	    assert response.status_code == 200
61	    # the date filter 
... [39399 more characters]
````
</details>
<details><summary>result, 7929 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-SLOTS",
  "type": "decision",
  "title": "Which target entries each mode looks at",
  "statement": "The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.",
  "category": "interface",
  "verification": [
    "Superseded by DEC-MPCOPY-MEALS. What still holds, that week entries starting before targetStartDate are never touched, is covered by test_copy_mealplan_replace."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. A week entry is not planned for a day, so it does not make a day occupied. Selection by start date is the same for source and target, so a repeated replace or skip does not pile up week entries.",
    "rejected_alternatives": [
      {
        "title": "A week entry makes its start day occupied",
        "reason": "One weekly note would block the day meals of that date in skip mode."
      },
      {
        "title": "replace clears only days that receive copies",
        "reason": "The request says that what is on the target days is removed first."
      }
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY",
  "type": "feature",
  "title": "Copy a stretch of the meal plan",
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, and the person who did it can take the copy back for 24 hours. Backend only: POST /api/households/mealplans/copy and .../copy/{copyId}/undo. No frontend UI.",
  "links": {
    "contains": [
      "DOM-MEALPLAN",
      "POL-MPCOPY",
      "API-MPCOPY",
      "DEC-MPCOPY-TX",
      "DEC-MPCOPY-SLOTS",
      "MPCOPY-01",
      "MPCOPY-02",
      "MPCOPY-03",
      "MPCOPY-04",
      "MPCOPY-05",
      "MPCOPY-06",
      "MPCOPY-07",
      "MPCOPY-08",
      "DEC-MPCOPY-EVENT",
      "MPCOPY-09",
      "DEC-MPCOPY-MEALS",
      "API-MPUNDO",
      "DEC
... [5429 more characters]
````
</details>

**13. Bash** 
````
sed -n 78,200p mealie/repos/repository_meals.py; sed -n 60,135p mealie/schema/meal_plan/new_meal.py; grep -n "supersede" -ri /opt/ursus/docs | head; git diff 20da844..HEAD -- specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json specgraph/nodes/decisions/DEC-MPCOPY-TX.json specgraph/nodes/behaviors/MPCOPY-09.json specgraph/nodes/behaviors/MPCOPY-07.json; grep -rn "DEC-MPCOPY\|MPCOPY\|MPUNDO" --include=*.py --include=*.md . | grep -v node_modules | head
````
<details><summary>result, 15824 chars</summary>

````
class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed:
            previous_date = current_entry.date
            previous_is_week = current_entry.end_date is not None
            new_data["position"] = self._insert_position(
                new_date,
                new_end_date,
                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            # select the destination list: day entries when end_date_value is None, or week entries otherwise
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPlan.end_date.is_(None),
                GroupMealPlan.household_id == self.household_id,
            )
            .order_by(GroupMealPlan.position, GroupMealPlan.id)
        ).all()
        type_order = {plan_type.value: rank for rank, plan_type in enumerate(PlanEntryType)}
        # Preserve manual order: join the last matching type, otherwise precede a later type.
        matching = [i for i, entry in enumerate(entries) if entry.entry_type == entry_type]
        if matching:
            pos
... [13324 more characters]
````
</details>

The tests pass (exit 0). Next I'll check the graph links, then probe one suspected bug in how undo hands out ids, using a temporary test that I'll delete afterwards.


**14. Bash** 
````
cat specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json; grep -rn supersedes specgraph/; rm -f /tmp/t.log
T=tests/integration_tests/user_household_tests
cat > $T/test_tmp_review.py <<'EOF'
from datetime import date

from .test_group_mealplan_copy import copy_entries, create_entry, get_entries, undo
from tests.utils import api_routes


def test_tmp_reuse(api_client, unique_user):
    source, target, other = date(2140, 3, 1), date(2140, 4, 1), date(2140, 6, 1)
    create_entry(api_client, unique_user, source, "new")
    a = create_entry(api_client, unique_user, target, "old a")
    b = create_entry(api_client, unique_user, target, "old b")
    body = copy_entries(api_client, unique_user, source, source, target, "replace")
    copy = body["created"][0]
    url = api_routes.households_mealplans_item_id(copy["id"])
    assert api_client.delete(url, headers=unique_user.token).status_code == 200
    n = create_entry(api_client, unique_user, other, "unrelated")
    print("ids", a["id"], b["id"], copy["id"], "new", n["id"])
    r = api_client.post(api_routes.households_mealplans_copy_copy_id_undo(body["copyId"]), headers=unique_user.token)
    print("undo", r.status_code, r.text)
    print([e["title"] for e in get_entries(api_client, unique_user, target, target)])
EOF
uv run --frozen pytest -q -s $T/test_tmp_review.py 2>&1 | grep -E "^ids|^undo|^\[|passed|failed|IntegrityError|UNIQUE" | head -20; rm $T/test_tmp_review.py; git status --short
````
<details><summary>result, 3534 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-MEALS",
  "type": "decision",
  "title": "The meal type decides which target entries a mode looks at",
  "statement": "A meal is one entryType in one list: the day entries of a date, or the week entries that start on a date. replace and skip compare each copied entry with the target entries of the same meal only. replace removes the target entries of the meals that receive a copy and nothing else; a day or a meal that receives nothing stays. skip leaves out the copies of a meal that already has an entry. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.",
  "category": "interface",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries'",
      "asserts": [
        "replace and skip act per meal type, separately for day entries and week entries of the same start date"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request: on a target day it is now the meal type that decides, not the whole day; whole-week entries only compare with those starting on the same day."
  },
  "links": {
    "constrains": [
      "MPCOPY-03",
      "MPCOPY-04",
      "MPCOPY-05"
    ],
    "supersedes": [
      "DEC-MPCOPY-SLOTS"
    ]
  }
}
specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json:25:    "supersedes": [
[WARNING|settings|L110] 2026-12-22T19:59:57: Secrets directory '/run/secrets' does not exist
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.schemas
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.tables
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.types
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.constraints
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.defaults
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.autogenerate.comments
[INFO|plugins|L37] 2026-12-22T20:00:02: setup plugin alembic.ext.checkconstraint_byname
[INFO|init_db|L97] 2026-12-22T20:00:02: Database connection established.
[INFO|migration|L205] 2026-12-22T20:00:02: Context impl SQLiteImpl
... [1034 more characters]
````
</details>

**15. Bash** 
````
T=tests/integration_tests/user_household_tests
cat > $T/test_tmp_review.py <<'EOF'
from datetime import date

from .test_group_mealplan_copy import copy_entries, create_entry, get_entries
from tests.utils import api_routes


def test_tmp_reuse(api_client, unique_user):
    source, target, other = date(2140, 3, 1), date(2140, 4, 1), date(2140, 6, 1)
    create_entry(api_client, unique_user, source, "new")
    a = create_entry(api_client, unique_user, target, "old a")
    b = create_entry(api_client, unique_user, target, "old b")
    body = copy_entries(api_client, unique_user, source, source, target, "replace")
    copy = body["created"][0]
    url = api_routes.households_mealplans_item_id(copy["id"])
    assert api_client.delete(url, headers=unique_user.token).status_code == 200
    n = create_entry(api_client, unique_user, other, "unrelated")
    r = api_client.post(api_routes.households_mealplans_copy_copy_id_undo(body["copyId"]), headers=unique_user.token)
    with open("tmp_review.out", "w") as f:
        print("ids a b copy new", a["id"], b["id"], copy["id"], n["id"], file=f)
        print("undo", r.status_code, r.text, file=f)
        print([e["title"] for e in get_entries(api_client, unique_user, target, target)], file=f)
EOF
uv run --frozen pytest -q $T/test_tmp_review.py > tmp_review.log 2>&1; echo $?; cat tmp_review.out; grep -m3 -E "UNIQUE|IntegrityError" tmp_review.log; rm $T/test_tmp_review.py tmp_review.*; git status --short
````
<details><summary>result, 48 chars</summary>

````
2
cat: tmp_review.out: No such file or directory
````
</details>

**16. Bash** 
````
T=tests/integration_tests/user_household_tests
cat > $T/test_tmp_review.py <<'EOF'
from datetime import date

from tests.integration_tests.user_household_tests.test_group_mealplan_copy import copy_entries, create_entry, get_entries
from tests.utils import api_routes


def test_tmp_reuse(api_client, unique_user):
    source, target, other = date(2140, 3, 1), date(2140, 4, 1), date(2140, 6, 1)
    create_entry(api_client, unique_user, source, "new")
    a = create_entry(api_client, unique_user, target, "old a")
    b = create_entry(api_client, unique_user, target, "old b")
    body = copy_entries(api_client, unique_user, source, source, target, "replace")
    copy = body["created"][0]
    url = api_routes.households_mealplans_item_id(copy["id"])
    assert api_client.delete(url, headers=unique_user.token).status_code == 200
    n = create_entry(api_client, unique_user, other, "unrelated")
    r = api_client.post(api_routes.households_mealplans_copy_copy_id_undo(body["copyId"]), headers=unique_user.token)
    with open("tmp_review.out", "w") as f:
        print("ids a b copy new", a["id"], b["id"], copy["id"], n["id"], file=f)
        print("undo", r.status_code, r.text, file=f)
        print([e["title"] for e in get_entries(api_client, unique_user, target, target)], file=f)
EOF
uv run --frozen pytest -q $T/test_tmp_review.py > tmp_review.log 2>&1; echo $?; cat tmp_review.out; grep -m3 -E "UNIQUE|IntegrityError|^E " tmp_review.log; rm $T/test_tmp_review.py tmp_review.*; git status --short
````
<details><summary>result, 666 chars</summary>

````
0
ids a b copy new 2 3 4 2
undo 409 {"detail":{"message":"Database integrity error","error":true,"exception":"(sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id\n[SQL: INSERT INTO group_meal_plans (date, end_date, position, entry_type, title, text, group_id, user_id, recipe_id, recipe_scale, id, created_at, update_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)]\n[parameters: ('2140-04-01', None, 1, 'breakfast', 'old b', '', '21441ae85c7049f0b22eb14d6c4882a9', 'a4a35decc677441dbcde6bd89079011a', None, 1.0, 3, '2026-12-22 20:00:33.277406', '2026-12-22 20:00:33.277409')]\n(Background on this error at: https://sqlalche.me/e/21/gkpj)"}}
[]
````
</details>

Confirmed: undo can fail permanently with a `UNIQUE constraint` error. Now the mutation checks, one line at a time, restoring the file after each run.


**17. Bash** 
````
cat > /work/handoff/mutate.py <<'EOF'
import subprocess, pathlib, re
R="mealie/repos/repository_meals.py"
C="mealie/routes/households/controller_mealplan.py"
T="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def t(*n): return [f"{T}::test_{x}" for x in n]
U="undo_mealplan_copy_"
M=[
("02 positions start after removed entries too", R, "if entry.id not in removed_ids:", "if True:", t("copy_mealplan_keeps_manual_order","copy_mealplan_appends_after_position_gap","copy_mealplan_replace")),
("MEALS skip ignores week/day", R, "meal = (new_date, source.end_date is not None, source.entry_type)", "meal = (new_date, False, source.entry_type)\n                meals = {(d, False, e) for d, _, e in meals}", t("copy_mealplan_replace","copy_mealplan_skip","copy_mealplan_week_entries")),
("03 replace ignores meal type", R, "if (*_list_key(entry), entry.entry_type) in replaced]", "if _list_key(entry) in {k[:2] for k in replaced}]", t("copy_mealplan_replace")),
("04 skipped order by name", R, "type_order.index(meal[1])))", "str(meal[1])))", t("copy_mealplan_skip","copy_mealplan_week_entries")),
("02 recipe_id change ignored", R, "== snapshot:\n", "== snapshot.model_copy(update={'recipe_id': entry.recipe_id}):\n", t(U+"keeps_changed_entries",U+"with_reused_ids")),
("02 title change ignored", R, "== snapshot:\n", "== snapshot.model_copy(update={'title': entry.title}):\n", t(U+"keeps_changed_entries",U+"with_reused_ids")),
("02 created_at ignored", R, "== snapshot:\n", "== snapshot.model_copy(update={'created_at': entry.created_at}):\n", t(U+"keeps_changed_entries",U+"with_reused_ids")),
("01 update_at not restored", R, 'del values["id"]', 'del values["id"], values["update_at"]', t(U+"restores_the_plan",U+"of_overlapping_ranges")),
("01 created_at not restored", R, 'del values["id"]', 'del values["id"], values["created_at"]', t(U+"restores_the_plan")),
("01 recipe gone not filtered", R, "(snapshot.recipe_id is None or snapshot.recipe_id in recipe_ids)", "True", t(U+"with_reused_ids",U+"leaves_out_what_is_gone")),
("01 moved owner not filtered", R, "if snapshot.user_id in user_ids and", "if", t(U+"with_reused_ids",U+"leaves_out_what_is_gone")),
("03 first preceding instead of last", R, "preceding[-1] + 1", "preceding[0] + 1", t(U+"restores_the_order_in_a_changed_day")),
("03 last following instead of first", R, "following[0] if", "following[-1] if", t(U+"restores_the_order_in_a_changed_day")),
("03 neither: last instead of first", R, "following[0] if following else 0", "following[0] if following else len(merged)", t(U+"restores_the_order_in_a_changed_day")),
("03 positions renumbered more than needed", R, "position = max(entry.position, position + 1)", "position = position + 1", t(U+"restores_the_order_in_a_changed_day")),
("04 410 checked before 409", R, "        if record.undone_at is not None:\n            raise MealPlanCopyUndone\n        now = datetime.now(UTC)\n        if now - record.created_at > COPY_UNDO_PERIOD:\n            raise Me
... [1621 more characters]
````
<details><summary>result, 2476 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
SURVIVED 02 positions start after removed entries too []
caught(1) MEALS skip ignores week/day ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries']
caught(1) 03 replace ignores meal type ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace']
caught(1) 04 skipped order by name ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries']
SURVIVED 02 recipe_id change ignored []
caught(1) 02 title change ignored ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_keeps_changed_entries']
caught(1) 02 created_at ignored ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_with_reused_ids']
caught(1) 01 update_at not restored ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_of_overlapping_ranges[replace-2122]', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan']
caught(1) 01 created_at not restored ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan']
caught(1) 01 recipe gone not filtered ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_leaves_out_what_is_gone']
caught(1) 01 moved owner not filtered ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_leaves_out_what_is_gone']
SURVIVED 03 first preceding instead of last []
SURVIVED 03 last following instead of first []
SURVIVED 03 neither: last instead of first []
SURVIVED 03 positions renumbered more than needed []
SURVIVED 04 410 checked before 409 []
SURVIVED 05 claim not conditional []
SURVIVED POL restore reads all households' lists []
SURVIVED API non-UUID copyId accepted []
caught(1) RECORD undone_at not restored as datetime ['FAILED tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py::test_every_datetime_column_survives_a_backup']
````
</details>

Last check: put the behaviour source files back to the base commit, keep the new tests, and see which tests still pass.


**18. Bash** 
````
F="mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/schema/meal_plan/__init__.py"
git checkout -q 20da844 -- $F; timeout 500 uv run --frozen pytest -n 3 -p no:cacheprovider -rpf tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "^PASSED|passed|failed in" | cut -c1-150 | tail -30; git checkout -q HEAD -- $F; rm /work/handoff/mutate.py; git status --short; echo clean
````
<details><summary>result, 2012 chars</summary>

````
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start0-end0-target0-422]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start1-end1-target1-422]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start2-end2-target2-422]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start3-end3-target3-422]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start4-end4-target4-422]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start5-end5-target5-201]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start6-end6-target6-201]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start7-end7-target7-201]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_atomic
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_onto_itself
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification
21 failed, 15 passed in 18.89s
clean
````
</details>

**19. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. (minor) Skill step 3, before/after check. Tried: revert the source files to the base and keep the new tests. The test
   module imports the new model, so a full revert only gives an import error, which the skill says shows nothing.
   Wanted: guidance for this case. Did: reverted only repository, controller and schema files and kept the model.
2. (minor) `ursus context` prints a superseded decision (DEC-MPCOPY-SLOTS) like an active one, with no mark. It reads as
   contradicting DEC-MPCOPY-MEALS until you open the successor's JSON and find the `supersedes` link. Wanted: a
   "superseded by" line. Did: checked the JSON.
EOF
grep -nE "entry.id = snapshot.id|if snapshot.id not in taken_ids|self.session.add_all\(restored\)|if entry.id not in removed_ids|== snapshot:|preceding\[-1\] \+ 1|position = max|if record.undone_at is not None|undone_at.is_\(None\)|GroupMealPlan.household_id == self.household_id,$|type_order.index" mealie/repos/repository_meals.py; grep -n "def undo_copy" mealie/routes/households/controller_mealplan.py; git status --short
````
<details><summary>result, 1326 chars</summary>

````
118:                GroupMealPlan.household_id == self.household_id,
146:                GroupMealPlan.household_id == self.household_id,
175:                    GroupMealPlan.household_id == self.household_id,
234:                if entry.id not in removed_ids:
291:                    for day, entry_type in sorted(left_out, key=lambda meal: (meal[0], type_order.index(meal[1])))
319:        if record.undone_at is not None:
329:                .where(GroupMealPlanCopy.id == record.id, GroupMealPlanCopy.undone_at.is_(None))
367:            GroupMealPlan.household_id == self.household_id,
374:            if entry is not None and _CreatedEntry(**_values(entry, _CreatedEntry)) == snapshot:
413:                        GroupMealPlan.household_id == self.household_id,
425:                if snapshot.id not in taken_ids:
426:                    entry.id = snapshot.id
431:                index = preceding[-1] + 1 if preceding else following[0] if following else 0
439:                position = max(entry.position, position + 1)
442:        self.session.add_all(restored)
460:                GroupMealPlan.household_id == self.household_id,
476:                GroupMealPlan.household_id == self.household_id,
493:                GroupMealPlan.household_id == self.household_id,
285:    def undo_copy(self, copy_id: UUID):
````
</details>

**Verdict: `incoherent`.** Undo can fail permanently and bring nothing back, which contradicts MPUNDO-01. Several stated properties can also break without any test noticing.

## The bug

I reproduced this through the HTTP API on SQLite:

1. A `replace` copy removes entries with ids 2 and 3 and creates id 4.
2. The user deletes the copied entry, then adds an unrelated entry. SQLite gives it id 2.
3. Undo returns **409** `UNIQUE constraint failed: group_meal_plans.id`, and the target day stays empty.

"old a" can't have id 2 back, so it gets the next automatic id, which is 3. "old b" then tries to take back its own id, 3, and collides (`mealie/repos/repository_meals.py:425-442`). Retrying fails the same way while the new entry exists, and after 24 hours the copy expires.

A likely fix, which I haven't tried, is to flush the entries that keep their old id before adding those that need a new one. `test_undo_mealplan_copy_with_reused_ids` misses this because it removes only one entry.

## Findings

All line numbers are in `mealie/repos/repository_meals.py` unless another file is named. "Survived" means I broke that line and the node's tests still passed.

| Node | Kind | Where | Evidence |
|---|---|---|---|
| MPUNDO-01 | `contradicts-node` | :425-442 | The reproduction above. The node says an entry whose old id is taken gets a new one, and that undo brings removed entries back. |
| MPUNDO-02 | `weak-verification` | :374 | Ignoring a changed `recipe_id` survived, so undo could delete an entry whose recipe the user had changed. The node claims "each kind of content change keeps the entry". |
| MPUNDO-03 | `weak-verification` | :431, :439 | Four changes survived: first instead of last preceding entry, last instead of first following entry, end of list instead of start when neither exists, and renumbering more positions than needed. |
| MPCOPY-02 | `weak-verification` | :234 | Counting removed entries when choosing new positions survived. The node says positions start after the highest one that stays. |
| MPUNDO-04 | `weak-verification` | :319 | Checking 410 before 409 survived, although the node fixes the order. |
| MPUNDO-05 | `weak-verification` | :329 | Removing the `undone_at IS NULL` condition survived. Nothing tests that only one of two concurrent undos succeeds. |
| POL-MPCOPY | `weak-verification` | :413 | Removing the household filter when undo reads the target lists survived. Undo could then renumber another household's entries. |
| API-MPUNDO | `weak-verification` (minor) | `controller_mealplan.py:285` | Accepting a non-UUID `copyId` survived. The statement promises 422, though the `asserts` list doesn't claim it. |

For the `weak-verification` rows, I found no fault in the current code itself; the gap is in the tests.

## What else I checked
- **Graph checks:** `ursus check --strict`, `ursus sync --code mealie` and `ursus lint` reported no findings.
- **Tests:** the copy, meal plan, event bus and backup tests passed on the unchanged code.
- **Before/after:** with the repository, controller and schema files put back to 20da844, 21 of the new copy tests failed and 15 passed. I kept the new model, because without it the test file can't be imported.
- **Mutations:** 10 of 20 were caught; the other 10 are covered in the table (the four MPUNDO-03 changes share a row).
- **Decisions:** the commit message's "Open decisions" are all recorded in nodes. DEC-MPCOPY-SLOTS is properly superseded.
- **Not run:** PostgreSQL, the full test suite, ruff, mypy, the code generators and anything in the frontend.

The repository is as I found it: temporary tests and code edits are removed or restored. The work log is in `/work/handoff/worklog.md`.
