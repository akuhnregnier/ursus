# api-small / sk-review


**1. Read** 
````
{
 "file_path": "/work/kitpool/.claude/skills/ursus-review/SKILL.md"
}
````
<details><summary>result, 2133 chars</summary>

````
1	---
2	name: ursus-review
3	description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
4	---
5	
6	# Vet a graph
7	
8	Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.
9	
10	1. `ursus check --strict`: every finding is an error to fix first.
11	2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
12	3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
13	4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
14	5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
15	6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
16	7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
17	
````
</details>

**2. Bash** 
````
git status && git log --oneline | head && ls -R . /opt/ursus/docs | grep -v '^./.git/' | head -80; ls /work/handoff
````
<details><summary>result, 1110 chars</summary>

````
On branch main
nothing to commit, working tree clean
55be98c Add spec graph for Kitpool
09e6e2f Initial commit
.:
specgraph

./specgraph:
graph.json
nodes

./specgraph/nodes:
behaviors
data_models
decisions
domains
features
foundations
layers
policies

./specgraph/nodes/behaviors:
EQUIP-01.json
EQUIP-02.json
EQUIP-03.json
LOAN-01.json
LOAN-02.json
LOAN-03.json
LOAN-04.json
LOAN-05.json
LOAN-06.json
LOAN-07.json
LOAN-08.json
LOAN-09.json
LOAN-10.json
MEM-01.json

./specgraph/nodes/data_models:
DATA-SCHEMA.json

./specgraph/nodes/decisions:
DEC-API.json
DEC-INPUT.json
DEC-STACK.json
DEC-STORAGE.json

./specgraph/nodes/domains:
DOM-CHARGE.json
DOM-MEMBER.json
DOM-OCCUPANCY.json

./specgraph/nodes/features:
EQUIP.json
LOANS.json
MEMBERS.json

./specgraph/nodes/foundations:
FND-SCAFFOLD.json

./specgraph/nodes/layers:
PLATFORM.json

./specgraph/nodes/policies:
POL-AUTH.json
POL-ERRORS.json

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

/opt/ursus/docs/examples:
index.md
layers.md
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs && cat minimalism.md validation.md
````
<details><summary>result, 11343 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [8843 more characters]
````
</details>

**4. Bash** 
````
cd /work/kitpool/specgraph && cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 29938 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "PLATFORM",
      "path": "nodes/layers/PLATFORM.json",
      "expectedType": "layer"
    },
    {
      "id": "EQUIP",
      "path": "nodes/features/EQUIP.json",
      "expectedType": "feature"
    },
    {
      "id": "LOANS",
      "path": "nodes/features/LOANS.json",
      "expectedType": "feature"
    },
    {
      "id": "MEMBERS",
      "path": "nodes/features/MEMBERS.json",
      "expectedType": "feature"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "FND-SCAFFOLD",
      "path": "nodes/foundations/FND-SCAFFOLD.json",
      "expectedType": "foundation"
    },
    {
      "id": "DATA-SCHEMA",
      "path": "nodes/data_models/DATA-SCHEMA.json",
      "expectedType": "data_model"
    },
    {
      "id": "DEC-STORAGE",
      "path": "nodes/decisions/DEC-STORAGE.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-API",
      "path": "nodes/decisions/DEC-API.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-INPUT",
      "path": "nodes/decisions/DEC-INPUT.json",
      "expectedType": "decision"
    },
    {
      "id": "POL-ERRORS",
      "path": "nodes/policies/POL-ERRORS.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-AUTH",
      "path": "nodes/policies/POL-AUTH.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-MEMBER",
      "path": "nodes/domains/DOM-MEMBER.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-OCCUPANCY",
      "path": "nodes/domains/DOM-OCCUPANCY.json",
      "expectedType": "domain"
    },
    {
      "id": "DOM-CHARGE",
      "path": "nodes/domains/DOM-CHARGE.json",
      "expectedType": "domain"
    },
    {
      "id": "EQUIP-01",
      "path": "nodes/behaviors/EQUIP-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "EQUIP-02",
      "path": "nodes/behaviors/EQUIP-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "EQUIP-03",
      "path": "nodes/behaviors/EQUIP-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-01",
      "path": "nodes/behaviors/LOAN-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-02",
      "path": "nodes/behaviors/LOAN-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "LOAN-09",
      "path": "nodes/behaviors/LOAN-09.json",
      "expectedType": "behavior"
  
... [27438 more characters]
````
</details>

**5. Bash** 
````
cd /work/kitpool && ursus check --strict; echo "rc=$?"; ursus lint; echo "rc=$?"; ursus stats; git status --short
````
<details><summary>result, 303 chars</summary>

````
ok: 0 error(s), 0 warning(s)
rc=0
0 finding(s)
components: 1 (largest 29 node(s))
rc=0
nodes 29  edges 64  dangling 0
node types:
  behavior	14
  data_model	1
  decision	4
  domain	3
  feature	3
  foundation	1
  layer	1
  policy	2
edge types:
  constrains	18
  contains	22
  depends_on	19
  implements	5
````
</details>

**6. Bash** 
````
cd /opt/ursus/docs && cat constraints.md edge-types.md node-types.md cli.md layers.md
````
<details><summary>result, 29588 chars</summary>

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
- The constraint is borne by the constraining node (its `statement`, `constraints[]`, and so on), shown with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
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
- origin `layer`; or `direct+layer` if it is also effective by the direct rule (distance 0).

... [27088 more characters]
````
</details>

**7. Bash** 
````
git show --stat HEAD~1 HEAD | head -60; for i in LOAN-01 LOAN-08 LOAN-05 LOAN-07 MEM-01 EQUIP-02 DATA-SCHEMA; do echo "=== $i"; ursus context $i | grep -vE '^\s{6,}' | head -60; done; ursus context LOAN-07 --json | head -c 1500; echo; ursus affected DOM-CHARGE; ursus affected DOM-OCCUPANCY;  ursus affected DOM-MEMBER
````
<details><summary>result, 2076 chars</summary>

````
<persisted-output>
Output too large (76.3KB). Full output saved to: /root/.claude/projects/-work-kitpool/a8b85c3d-fb78-4bbd-93b2-63bd3dd33c54/tool-results/bpkucv8xz.txt

Preview (start and end):
commit 09e6e2f484c0ea360442ad9d8dca4dd502273e11
Author: Dev <dev@localhost>
Date:   Tue Dec 22 11:55:52 2026 +0000

    Initial commit

commit 55be98c569c0ff802bcc1f17f487e551c4b56216
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:00:29 2026 +0000

    Add spec graph for Kitpool
    
    Spec only: no code or tests exist yet, so every verification names a test
    the implementer must add.
    
    Open decisions:
[… 74.5KB omitted …]
    "constraints": [
      "Path GET /loans/overdue and its shape are decided by the spec author; the request only says staff want to see what is overdue",
      "Ordered by due ascending, then id (longest overdue first)",
      "No query parameters"
    ],
    "links": {
      "depends_on": [
        "LOAN-01"
      ]
    }
  },
  "constraints": [
    {
      "source": "LOAN-07",
      "text": "Path GET /loans/overdue and its shape are decided by the spec author; the request only says staff want to see what is overdue",
      "origin": "own",
      "inherited": false,
      "distance": 0,
      "via_layers": [],
      "layer": null,
      "path": [
        "LOAN-07"
      ],
      "body": null
    },
    {
      "source": "LOAN-07",
      "text": "Ordered by due ascending, then id (longest overdue first)",
      "origin": "own",
      "inherited": false,
      "distance": 0,
      "via_layers": [],
      "layer": null,
      "path": [
    
constrained	LOAN-05	0	Return a loan
constrained	MEM-01	0	Member statement
constrained	LOAN-01	0	Record a loan
constrained	LOAN-02	0	Refuse an overlapping loan
constrained	LOAN-09	0	Block an item that is overdue
constrained	LOAN-10	0	Free equipment from the return date
constrained	LOAN-08	0	Keep the rules under simultaneous requests
constrained	LOAN-01	0	Record a loan
constrained	LOAN-03	0	Limit a member to three open loans
constrained	MEM-01	0	Member statement
</persisted-output>
````
</details>

**8. Bash** 
````
git log -2 --format='%H%n%B'; git show --stat --format= HEAD~1
````
<details><summary>result, 871 chars</summary>

````
55be98c569c0ff802bcc1f17f487e551c4b56216
Add spec graph for Kitpool

Spec only: no code or tests exist yet, so every verification names a test
the implementer must add.

Open decisions:
- Not yet implemented: every node under PLATFORM, EQUIP, LOANS and MEMBERS.
- An overdue, unreturned loan blocks its item until returned.
- returned_on may be any date from start on, including future dates.
- Retired equipment stays listed; retiring twice succeeds.
- Wrong method answers 404 not_found; unexpected failures 500 "internal".
- Overdue list is GET /loans/overdue.
- Member emails: trimmed and lowercased, loosely validated.
- Strict input types; daily_fee_cents capped at 1000000000.

09e6e2f484c0ea360442ad9d8dca4dd502273e11
Initial commit
````
</details>

**9. Bash** 
````
ursus context LOAN-07 | cut -c1-220; echo; ursus context MEM-01 | cut -c1-160
````
<details><summary>result, 7654 chars</summary>

````
# LOAN-07 [behavior]: List overdue loans

{
  "expectation": "When anyone sends GET /loans/overdue, the open loans whose due date is before today are returned as an array of loan objects.",
  "verification": "uv run pytest tests/test_returns.py::test_overdue_list -- the test must assert: without key: includes an open loan due yesterday; excludes one due today, a future one and a returned late one; ordered b
  "constraints": [
    "Path GET /loans/overdue and its shape are decided by the spec author; the request only says staff want to see what is overdue",
    "Ordered by due ascending, then id (longest overdue first)",
    "No query parameters"
  ]
}

## Effective constraints (11)
- own: Path GET /loans/overdue and its shape are decided by the spec author; the request only says staff want to see what is overdue
- own: Ordered by due ascending, then id (longest overdue first)
- own: No query parameters
- DEC-STACK (Stack and project layout) [layer, via PLATFORM]: Python 3.13, FastAPI, dependencies managed with uv (pyproject.toml and committed uv.lock), stdlib sqlite3 with no ORM, data in one SQLite file. Flat layout: p
- FND-SCAFFOLD (Project scaffold, startup configuration and test setup) [layer, via PLATFORM]: pyproject.toml (requires-python >=3.13; [tool.pytest.ini_options] pythonpath = ["."]) and the kitpool package exist. KITPOOL_
- DATA-SCHEMA (SQLite tables) [layer, via PLATFORM]: Table equipment(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, category TEXT NOT NULL, daily_fee_cents INTEGER NOT NULL, retired INTEGER NOT NULL DEFAULT 0)
- DEC-STORAGE (Writes are serialised by SQLite write transactions) [layer, via PLATFORM]: Each request opens its own sqlite3 connection (inside the endpoint function or a context manager it calls, so it is used on one th
- DEC-API (HTTP and JSON conventions) [layer, via PLATFORM]: JSON in and out. Creation (POST /equipment, POST /loans) answers 201 with the whole object; every other success answers 200. Lists are bare JSON arrays ordered
- DEC-INPUT (Strict input validation) [layer, via PLATFORM]: Anything outside these rules answers 422 `invalid`. Integers in bodies are JSON integers only (pydantic strict: true, "5", 1.0 are rejected). daily_fee_cents i
- POL-ERRORS (One error shape for every error) [layer, via PLATFORM]: Every error response of the service, whatever its cause, has the body {"error": {"code": <string>, "message": <non-empty string>}} and nothing else. C
- POL-AUTH (Changing data needs the s
... [5154 more characters]
````
</details>

I've run `check`, `lint` and `stats` (all clean) and read all 29 nodes. Now I'm testing a few of the graph's claims about FastAPI and SQLite with throwaway scripts that leave nothing in the repo.


**10. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 timeout 110 uv run -q --no-project --python 3.13 --with fastapi --with httpx --with httpx2 python - <<'EOF'
from datetime import date
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
import sqlite3
app=FastAPI()
class A(BaseModel): d: date
class B(BaseModel): d: date = Field(strict=True)
@app.post("/a")
def a(x:A): return str(x.d)
@app.post("/b")
def b(x:B): return str(x.d)
@app.get("/members/{email}/statement")
def s(email:str): return email
c=TestClient(app)
for p,v in [("/a",0),("/a","2030-01-01T00:00:00"),("/b","2030-01-01")]: print(p,repr(v),c.post(p,json={"d":v}).status_code)
print("slash", c.get("/members/a%2Fb@x.org/statement").status_code)
print("badutf8", c.post("/a",content=b'{"d":"\xff"}',headers={"content-type":"application/json"}).status_code)
print("utc-vs-local: SQLite", sqlite3.connect(":memory:").execute("select date('now'), date('now','localtime')").fetchone())
EOF
TZ=Pacific/Kiritimati python3 -I -c "import sqlite3,datetime;print('TZ+14 local', datetime.date.today(), 'sqlite now', sqlite3.connect(':memory:').execute(\"select date('now')\").fetchone()[0])"; git status --short
````
<details><summary>result, 174 chars</summary>

````
/a 0 200
/a '2030-01-01T00:00:00' 200
/b '2030-01-01' 422
slash 404
badutf8 400
utc-vs-local: SQLite ('2026-12-22', '2026-12-22')
TZ+14 local 2026-12-23 sqlite now 2026-12-22
````
</details>

**11. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# ursus-review work log

- **The original request is not in the repo** (major). Nodes cite "the request" (LOAN-07, DEC-STACK, POL-ERRORS, DEC-API). Wanted it in the repo or linked from the graph, to check for missing or misread requirements. Did: reviewed the graph's internal consistency only.
- **Skill step 4 on a spec-only graph** (minor). "List what it selects" and the mutation checks in minimalism.md need code and tests; neither the skill nor the docs say what to do instead. Did: judged the prose "the test must assert" lists against each node's stated properties.
- **Test-gap rule is ambiguous** (minor). Skill step 5 counts a gap only when `verification` "claims to cover it"; minimalism.md counts any stated property the verification does not pin. Did: treated a node's own stated properties as claimed.
- **minimalism.md contradicts cli.md** (minor). minimalism.md says the lint heuristics are "not yet specified here; see the CLI reference"; cli.md does specify them.
- **`ursus context` is very long for this graph** (minor). Every PLATFORM rule is printed in full (and decisions twice), so seven nodes came to 76 KB and were truncated. Wanted a mode listing constraint sources only. Did: cut lines.
- **`ursus stats` step added nothing** (minor). Counts only; it does not show the "behaviors without a feature" that the skill says to look for.
EOF
cd /work/kitpool && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**Verdict: findings.** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus lint` reports 0 findings and one connected component. The problems are ones those tools don't check: rules that don't reach a node, and verifications that would pass with the behaviour broken.

No code or tests exist yet, so I judged the test gaps by reading each "the test must assert" list, not by running mutations. The original request isn't in the repo, so I couldn't check the graph against it.

## Blocking

| # | Node | Problem | Proposed fix |
|---|---|---|---|
| 1 | LOAN-07, DOM-OCCUPANCY | "today" is defined only in DOM-OCCUPANCY, which doesn't constrain LOAN-07 (`ursus context LOAN-07` doesn't list it). An implementer could use SQLite `date('now')`, which is UTC. At UTC+14 it gave 2026-12-22 while `date.today()` gave 2026-12-23; a test run in UTC would not catch this. | `DOM-OCCUPANCY constrains LOAN-07`. |
| 2 | DEC-STORAGE, LOAN-08, LOAN-05 | The only concurrency test covers overlap on `POST /loans`. Unlocked loan-limit, return or retired checks would pass, although DEC-STORAGE requires every state check to be inside the write transaction. LOAN-05 repeats that rule and doesn't test it. | Add concurrency behaviours for the loan limit and double return, and one for retiring during a loan request. Drop LOAN-05's repeated constraint. |
| 3 | DEC-API | Its verification is only `test_add_equipment`. Nothing described there or in any behaviour checks that unknown fields are ignored or that no extra endpoints exist. | Add a conventions test asserting both, plus the list and object shapes. |
| 4 | POL-AUTH, DEC-INPUT | Both rely on "whoever adds a POST/input extends the test". A new unguarded POST passes if nobody does. POL-AUTH also says rejection "changes nothing", which the described test doesn't assert. | Have the auth test find every POST in `app.routes`, and assert that no rows change. List the required inputs and limits for the input test. |
| 5 | DOM-MEMBER | The named test covers only case and spaces. No described test rejects `abc` or `a@@b.org` when recording a loan, or checks the 254-character limit or `lower` versus `casefold`. | Add a member-email validation test covering these. |
| 6 | LOAN-01 | The stated check order isn't fully tested: swapping overlap and loan limit, or retired and loan limit, would pass. | Add cases where two rules fail at once. |
| 7 | LOAN-05 | "already returned (409)" comes before "`returned_on` before start (422)", but LOAN-06 only requires "a different date". | In LOAN-06, use a second return dated before `start` and expect 409. |
| 8 | LOAN-09 | The expectation blocks only loans "ending after the old start". An implementation where an overdue item blocks all dates would pass. | Assert that a loan ending on or before the old start gets 201. |
| 9 | LOAN-03 | "Overdue loans count" isn't tested. | Make one of the three loans overdue. |
| 10 | EQUIP-03 | "An open loan stays and can still be returned" after retiring isn't tested here or in LOAN-05. | Retire an item with an open loan, then return it and expect 200. |
| 11 | LOAN-02, LOAN-03, LOAN-04 | All say "nothing is stored", but none of their tests asserts it. LOAN-04 only checks that the earlier row survives. | Assert that the loan row count is unchanged after each 409. |
| 12 | DEC-STACK | The verification only imports the app and prints its title. It doesn't check Python 3.13, a committed `uv.lock` or the dependency list. | Add a test that checks `pyproject.toml`, and run `uv lock --check`. |

## Nits

- **DOM-MEMBER / MEM-01:** an email containing `/` passes validation, but `/members/a%2Fb@x.org/statement` returned 404 in a FastAPI probe. Use `{email:path}` or reject `/`. This is the one I'd fix first among the nits.
- **PLATFORM policies and decisions:** several verifications need endpoints that only exist once features are built, and features depend on PLATFORM. DEC-API and DEC-STORAGE name feature test files. Say that these are checked again after the features are built.
- **Missing `depends_on` links:**
  - LOAN-04 needs LOAN-02 for its "also overlaps" case.
  - EQUIP-02 (retired items listed) needs EQUIP-03 unless the test sets the flag directly.
  - EQUIP-03 ("still listed") needs EQUIP-02.
- **FND-SCAFFOLD and DATA-SCHEMA:** the shared startup test has no listed assertions, so say it checks the column names.
- **DEC-INPUT, DEC-API, FND-SCAFFOLD:** each bundles several rules; they could be split.

The probes also confirmed three claims in the graph: pydantic's default date type accepts `0` and datetime strings, `Field(strict=True)` rejects date strings, and invalid UTF-8 gives a 400.

I applied no fixes, and `git status` is clean. The work log is at `/work/handoff/worklog.md`.
