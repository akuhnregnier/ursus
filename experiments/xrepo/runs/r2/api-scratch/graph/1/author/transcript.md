# 1 / author


**1. Read** 
````
{
 "file_path": "/work/shiftbook/.claude/skills/ursus-author/SKILL.md"
}
````
<details><summary>result, 4777 chars</summary>

````
1	---
2	name: ursus-author
3	description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
4	---
5	
6	# Author a spec graph
7	
8	The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.
9	
10	0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
11	1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
12	2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
13	3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
14	4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
15	5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fm
... [2277 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/shiftbook/.claude/skills/ursus-review/SKILL.md"
}
````
<details><summary>result, 2832 chars</summary>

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
13	4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; docs `minimalism.md#2-executable-verification`), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), `command` runnable as it stands and an entry in `asserts` for every property the node states, decisions with rationale, no two active decisions that compete for the same nodes without `supersedes` (`check` does not report them; unrelated decisions of one category are fine). Then read `ursus context ID...` for nodes that will be built together: do rules reach every node that needs them, does anything contradict, does `depends_on` follow the order in which things can be built, are the nodes it names but does not include needed? A node marked obsolete in its text should be removed (docs `workflow.md#remove-or-rename-a-node`); a superseded decision stays.
14	5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation. **Spec ahead of the code:** the tests do not exist yet, so judge the `verification` text: a property the node states that no entry of `asserts` covers is a gap.
15	6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as
... [332 more characters]
````
</details>

**3. Bash** 
````
cd /work/shiftbook; ls -la . specgraph /opt/ursus/docs /work/handoff; git log --oneline | head; ursus --help
````
<details><summary>result, 3098 chars</summary>

````
ls: cannot access 'specgraph': No such file or directory
.:
total 12
drwxr-xr-x 4 root root 4096 Dec 22 14:44 .
drwxrwxrwt 4 root root   80 Dec 22 14:44 ..
drwxr-xr-x 3 root root 4096 Dec 22 14:44 .claude
drwxr-xr-x 8 root root 4096 Dec 22 14:44 .git

/opt/ursus/docs:
total 100
drwxr-xr-x 3 root root  4096 Dec 22 14:32 .
drwxr-xr-x 6 root root  4096 Dec 22 14:32 ..
-rw-r--r-- 1 root root 12746 Dec 22 14:32 cli.md
-rw-r--r-- 1 root root  3131 Dec 22 14:32 concepts.md
-rw-r--r-- 1 root root  4554 Dec 22 14:32 constraints.md
-rw-r--r-- 1 root root  6545 Dec 22 14:32 edge-types.md
-rw-r--r-- 1 root root  2271 Dec 22 14:32 ethos.md
drwxr-xr-x 2 root root  4096 Dec 22 14:32 examples
-rw-r--r-- 1 root root  1798 Dec 22 14:32 index.md
-rw-r--r-- 1 root root  2879 Dec 22 14:32 layers.md
-rw-r--r-- 1 root root  5388 Dec 22 14:32 minimalism.md
-rw-r--r-- 1 root root  6829 Dec 22 14:32 node-types.md
-rw-r--r-- 1 root root  1162 Dec 22 14:32 skills.md
-rw-r--r-- 1 root root  6355 Dec 22 14:32 validation.md
-rw-r--r-- 1 root root  9088 Dec 22 14:32 workflow.md

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 22 14:44 .
drwxrwxrwt 4 root root   80 Dec 22 14:44 ..
99d7c51 Initial commit
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sh
... [598 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat index.md concepts.md node-types.md edge-types.md
````
<details><summary>result, 18341 chars</summary>

````
# ursus

ursus is tooling and documentation for **spec graphs**: a directed, typed graph of small specification nodes, stored as one JSON file per node, from which a system can be built and checked, mostly by AI agents.

The format is the one defined by [oco-adam/specgraph](https://github.com/oco-adam/specgraph) (`specgraphVersion` `1.0.0`). It departs from it deliberately, above all in two points: a behavior's `verification` is a [list of checks](node-types.md#verification-entries), and [several decisions of one category](layers.md#several-decisions) may reach a node. ursus formalises it: its own JSON Schemas, a stand-alone integrity checker, and tooling to validate, vet and work with a graph. No MCP server is involved; agents use the command line and plain files.

!!! note "Where the facts in these pages come from"
    Every rule here is taken from the schemas and the checker/propagation code that ursus implements (`node.schema.json`, `graph.schema.json`, `check.rs`, `constraints.rs`) and from the golden test data recorded against upstream specgraph at commit `b93833d`. Where documentation of the format says more than the code enforces, the page says so.

## Start here

| If you want to... | Read |
|---|---|
| understand why a graph and not a document | [Ethos](ethos.md) |
| learn the vocabulary and the file layout | [Concepts](concepts.md) |
| know which fields each node type needs | [Node types](node-types.md) |
| know what each link means | [Edge types](edge-types.md) |
| know which constraints apply to a node | [Constraints and propagation](constraints.md) |
| decode a failing check | [Validation and error codes](validation.md) |
| see complete small graphs | [Examples](examples/index.md) |
| drive an agent from the graph | [Workflow with agents](workflow.md) |
# Concepts

## The pieces

| Term | Meaning |
|---|---|
| **Spec graph** | A directory with a `graph.json` index and one JSON file per node. |
| **Node** | One atomic specification unit with an `id`, a `type` and a `title`. |
| **Edge** | A typed, directed link from one node to another, stored in the source node under `links`. |
| **Grouping node** | A `feature` or `layer`. Carries a `description`, no normative content. |
| **Contract-shaped node** | A node with a `statement` and a list of `verification` checks (decision, domain, policy, foundation and the extension types). |
| **Behavior** | A node with an `expectation` (one trigger, one behavior, one outcome) and a list of `verification` che
... [15841 more characters]
````
</details>

**5. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md layers.md constraints.md validation.md; cat cli.md; cat workflow.md; ls examples; ursus new --help; ursus context --help; ursus init --help
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (42KB). Full output saved to: /root/.claude/projects/-work-shiftbook/665f9012-580b-4b97-aabd-30e9d388bbef/tool-results/bkorjiaod.txt

Preview (first 2KB):
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
...
</persisted-output>
Shell cwd was reset to /work/shiftbook
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/665f9012-580b-4b97-aabd-30e9d388bbef/tool-results/bkorjiaod.txt",
 "allow_large": true
}
````
<details><summary>result, 45699 chars</summary>

````
1	# Minimalism properties
2	
3	A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
4	
5	!!! warning "Status of this page"
6	    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).
7	
8	## 1. Atomic
9	
10	One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".
11	
12	## 2. Executable verification
13	
14	Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).
15	
16	**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
17	
18	- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
19	- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
20	- it has `asserts` that no test it runs covers;
21	- it exercises something nearby (a build, a different case) instead of the stated outcome;
22	- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
23	- it does not pin a pr
... [43199 more characters]
````
</details>

**7. MarkChapter** 
````
{
 "title": "Writing the spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**8. Bash** 
````
mkdir -p /tmp/gen && cat > /tmp/gen/build.py <<'EOF'
import json, subprocess, pathlib
ROOT = pathlib.Path('/work/shiftbook')
def u(*a):
    r = subprocess.run(['ursus', *a], cwd=ROOT, capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'{a[:3]}: {r.stderr}')
def path(i):
    g = json.loads((ROOT/'specgraph/graph.json').read_text())
    return ROOT/'specgraph'/next(n['path'] for n in g['nodes'] if n['id']==i)
def edit(i, **kw):
    p = path(i); n = json.loads(p.read_text())
    meta = kw.pop('metadata', None)
    n.update(kw)
    if meta: n.setdefault('metadata', {}).update(meta)
    p.write_text(json.dumps(n, indent=2, ensure_ascii=False)+'\n')
def link(a, e, *bs):
    for b in bs: u('link', a, e, b)

def group(ty, i, title, desc):
    u('new', ty, i, '--title', title, '--description', desc)

def node(ty, i, title, text, test, asserts, parent=None, constraints=None, rationale=None, extra=(), notes=None):
    a = ['new', ty, i, '--title', title, '--expectation' if ty=='behavior' else '--statement', text, '--verification', test]
    for x in asserts: a += ['--assert', x]
    a += list(extra)
    if rationale and ty=='decision': a += ['--rationale', rationale]
    if parent: a += ['--parent', parent]
    u(*a)
    kw = {}
    if constraints: kw['constraints'] = constraints
    md = {}
    if rationale and ty!='decision': md['rationale'] = rationale
    if notes: md['notes'] = notes
    if md: kw['metadata'] = md
    if kw: edit(i, **kw)

def t(f, n=None): return f'uv run pytest tests/{f}.py' + (f'::{n}' if n else '')

u('init', 'PEOPLE', '--title', 'People and sign-in', '--description', 'Who may use Shiftbook: adding, listing and deactivating people, and a person seeing who they are.')
group('layer', 'PLATFORM', 'Shared platform', 'Rules and scaffolding every endpoint relies on: stack, errors, sign-in, time, storage.')
group('feature', 'SHIFTS', 'Shift planning', 'Coordinators plan and change shifts; everyone signed in sees them.')
group('feature', 'SIGNUP', 'Signing up and dropping out', 'Taking a place, the waiting list, giving a place up, and who is on a shift.')
group('feature', 'SWAPS', 'Swapping shifts', 'Two people exchange their confirmed places, by proposal and answer.')
group('feature', 'HOURS', 'Hours worked', 'Monthly hours per person; this is how the kitchen sees whom it can count on.')
group('feature', 'CALENDAR', 'Calendar feed', 'A personal iCalendar feed that a phone can subscribe to.')
group('feature', 'DIGEST', 'Hallway digest', 'Plain-text list of free places in the coming week, for the board.')
for f in ['PEOPLE','SHIFTS','SIGNUP','SWAPS','HOURS','CALENDAR','DIGEST']:
    link(f, 'depends_on', 'PLATFORM')

# ---------------- platform
node('decision','DEC-STACK','Stack and code layout',
 'Python (>=3.12), FastAPI, dependencies managed with uv (pyproject.toml and uv.lock committed). Runtime dependencies: fastapi, uvicorn, icalendar. Dev dependencies: pytest, httpx. Storage is the standard library sqlite3 in one 
... [29608 more characters]
````
<details><summary>result, 310 chars</summary>

````
('link', 'PEOPLE-03', 'depends_on'): error: no node SIGNUP-01

0 finding(s)
components: 1 (largest 23 node(s))
nodes 23  edges 29  dangling 0
node types:
  behavior	3
  decision	2
  domain	4
  feature	7
  foundation	1
  layer	1
  policy	5
edge types:
  constrains	5
  contains	10
  depends_on	11
  implements	3
````
</details>

**9. Bash** 
````
rm -rf specgraph && python3 - <<'EOF'
p='/tmp/gen/build.py'; s=open(p).read()
s=s.replace("""    link(i, 'depends_on', *deps)
""","""    DEPS.append((i, deps))
""").replace("def beh(","DEPS=[]\ndef beh(").replace("u('fmt'); u('pin')","""for i, deps in DEPS:
    link(i, 'depends_on', *deps)
u('fmt'); u('pin')""")
open(p,'w').write(s)
EOF
python3 /tmp/gen/build.py && ursus check --strict && ursus fmt --check; ursus lint; ursus stats
````
<details><summary>result, 951 chars</summary>

````
ok: 0 error(s), 0 warning(s)
[redundant_edge] PEOPLE-03: PEOPLE-03 depends_on PEOPLE-01 is implied via SIGNUP-01
[redundant_edge] PEOPLE-04: PEOPLE-04 depends_on SIGNUP-01 is implied via SIGNUP-02
[redundant_edge] SHIFTS-03: SHIFTS-03 depends_on SHIFTS-01 is implied via SIGNUP-01
[redundant_edge] SHIFTS-03: SHIFTS-03 depends_on SIGNUP-01 is implied via SIGNUP-02
[redundant_edge] SIGNUP-03: SIGNUP-03 depends_on SIGNUP-01 is implied via SIGNUP-02
[redundant_edge] SIGNUP-04: SIGNUP-04 depends_on SIGNUP-01 is implied via SIGNUP-02
[redundant_edge] SIGNUP-05: SIGNUP-05 depends_on SIGNUP-01 is implied via SIGNUP-02
[redundant_edge] SIGNUP-06: SIGNUP-06 depends_on SIGNUP-01 is implied via SIGNUP-02
8 finding(s)
components: 1 (largest 41 node(s))
nodes 41  edges 100  dangling 0
node types:
  behavior	21
  decision	2
  domain	4
  feature	7
  foundation	1
  layer	1
  policy	5
edge types:
  constrains	8
  contains	28
  depends_on	39
  implements	25
````
</details>

The graph is written and passes `check`. Next I'm removing the redundant dependencies and reading the unit briefs the way each developer will see them.


**10. Bash** 
````
for p in "PEOPLE-03 PEOPLE-01" "PEOPLE-04 SIGNUP-01" "SHIFTS-03 SHIFTS-01" "SHIFTS-03 SIGNUP-01" "SIGNUP-03 SIGNUP-01" "SIGNUP-04 SIGNUP-01" "SIGNUP-05 SIGNUP-01" "SIGNUP-06 SIGNUP-01"; do ursus unlink ${p% *} depends_on ${p#* } >/dev/null; done; ursus lint | head -3; ursus check --strict
cat > /work/handoff/units.json <<'EOF'
{"units": [
 {"id": "U1", "title": "Skeleton, sign-in, people and shift planning", "nodes": ["FND-APP", "PEOPLE-01", "PEOPLE-02", "SHIFTS-01", "SHIFTS-02"]},
 {"id": "U2", "title": "Signing up, waiting list, dropping out, changing shifts", "nodes": ["SIGNUP-01", "SIGNUP-02", "SIGNUP-03", "SIGNUP-04", "SIGNUP-05", "SIGNUP-06", "SHIFTS-03"]},
 {"id": "U3", "title": "Deactivating people and swapping shifts", "nodes": ["PEOPLE-03", "SWAP-01", "SWAP-02", "SWAP-03", "SWAP-04"]},
 {"id": "U4", "title": "Hours, calendar feed, digest and own overview", "nodes": ["HOURS-01", "CAL-01", "CAL-02", "DIGEST-01", "PEOPLE-04"]}
]}
EOF
ursus context FND-APP PEOPLE-01 PEOPLE-02 SHIFTS-01 SHIFTS-02
````
<details><summary>result, 15453 chars</summary>

````
0 finding(s)
components: 1 (largest 41 node(s))
ok: 0 error(s), 0 warning(s)
# FND-APP [foundation]: Project skeleton, startup and test fixtures

{
  "statement": "The uv project exists with shiftbook/main.py (app and lifespan), shiftbook/clock.py, shiftbook/errors.py, sign-in as a FastAPI dependency, database access, and tests/conftest.py. SHIFTBOOK_DB (path of the SQLite file) and SHIFTBOOK_TOKEN are read when the app starts up (lifespan), never at import; startup fails with a clear message if either is missing or empty. Startup creates any missing tables (CREATE TABLE IF NOT EXISTS) and keeps existing data.",
  "verification": [
    {
      "command": "uv run pytest tests/test_platform.py",
      "asserts": [
        "variables set after import but before startup are honoured",
        "startup without SHIFTBOOK_TOKEN fails",
        "data written before a restart on the same file is still there"
      ]
    }
  ],
  "constraints": [
    "pytest is configured in pyproject.toml so that \"uv run pytest\" works from the repository root (pythonpath [\".\"]).",
    "tests/conftest.py offers these fixtures, which all tests reuse: client (a TestClient entered as context manager so the lifespan runs, on a fresh database in tmp_path), admin (headers dict for the SHIFTBOOK_TOKEN), and set_now (a function taking a datetime that replaces shiftbook.clock.now for the rest of the test)."
  ]
}

Rules: POL-ERRORS [direct+layer via PLATFORM], POL-AUTH [direct+layer via PLATFORM], POL-TIME [direct+layer via PLATFORM], POL-ATOMIC [direct+layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Depends on: DEC-STACK
Within: PLATFORM

# PEOPLE-01 [behavior]: Add a person

{
  "expectation": "When a coordinator sends POST /people with name, email and role, the person is stored as active and the answer is 201 with {id, name, email, role, active, token}, where token signs in as that person.",
  "verification": [
    {
      "command": "uv run pytest tests/test_people.py::test_add_person",
      "asserts": [
        "201 with all fields and a token that works as Bearer token with the given role",
        "an email already used, in other capitals too, answers 409 email_taken and adds nobody",
        "a role other than volunteer or coordinator, a bad email or an empty name answers 422",
        "a volunteer gets 403"
      ]
    }
  ]
}

Rules: POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFO
... [12953 more characters]
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
import json,pathlib
g=pathlib.Path('specgraph')
idx={n['id']:g/n['path'] for n in json.loads((g/'graph.json').read_text())['nodes']}
def ed(i,f):
    n=json.loads(idx[i].read_text()); f(n); idx[i].write_text(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
ed('SHIFTS-02',lambda n:n.update(constraints=['Signups do not exist yet when this endpoint is first built: report taken and waiting as 0 then. Whoever adds signups makes both count the stored signups, here and everywhere a shift is returned.']))
ed('POL-ATOMIC',lambda n:n.update(constraints=['The named test needs signing up to exist: it is written together with the signup endpoints, not before.']))
ed('POL-TIME',lambda n:n['verification'][0].update(asserts=['a time with +01:00 and a time without zone answer 422','a time sent with seconds and a fraction comes back as YYYY-MM-DDTHH:MM:SSZ','replacing shiftbook.clock.now changes what the app considers started (added to this test once signing up exists)']))
ed('DEC-SHAPES',lambda n:n['verification'][0].update(asserts=['an arbitrary string such as abc or 999999 as a shift id in a path answers 404 not_found, not 422 (written together with the first endpoint that has a shift id in its path)']))
EOF
ursus fmt >/dev/null; ursus check --strict; ursus context SIGNUP-01 SIGNUP-02 SIGNUP-03 SIGNUP-04 SIGNUP-05 SIGNUP-06 SHIFTS-03 | grep -E '^(#|Rules|Impl|Depends|Within|Nodes|- )'; for u in "PEOPLE-03 SWAP-01 SWAP-02 SWAP-03 SWAP-04" "HOURS-01 CAL-01 CAL-02 DIGEST-01 PEOPLE-04"; do echo "=== $u"; ursus context $u | grep -E '^(#|Rules|Impl|Depends|Within|Nodes|- )|not included|Named'; done
````
<details><summary>result, 10114 chars</summary>

````
ok: 0 error(s), 0 warning(s)
# SIGNUP-01 [behavior]: Take a free place
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: PEOPLE-01, SHIFTS-01, FND-APP (2 hops), DEC-STACK (3 hops)
Within: SIGNUP
# SIGNUP-02 [behavior]: Join the waiting list of a full shift
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Within: SIGNUP
# SIGNUP-03 [behavior]: Refuse a signup that is not allowed
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP
# SIGNUP-04 [behavior]: Give up your own place or waiting spot
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP
# SIGNUP-05 [behavior]: Coordinator takes someone off a shift
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-SHAPES [layer-decision via PLATFORM]
Implements: DOM-SIGNUP
Depends on: SIGNUP-02, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Within: SIGNUP
# SIGNUP-06 [behavior]: See who is on a shift
Rules: POL-PROMOTE [inherited], POL-ERRORS [layer via PLATFORM], POL-AUTH [layer via PLATFORM], POL-TIME [layer via PLATFORM], POL-ATOMIC [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-
... [7614 more characters]
````
</details>

**12. Bash** 
````
ursus link PEOPLE-03 implements DOM-SIGNUP && ursus link PEOPLE-03 depends_on SWAP-01 && ursus unlink PEOPLE-03 depends_on SIGNUP-01 && ursus link HOURS-01 implements DOM-PERSON && python3 - <<'EOF'
import json,pathlib
g=pathlib.Path('specgraph')
idx={n['id']:g/n['path'] for n in json.loads((g/'graph.json').read_text())['nodes']}
def ed(i,f):
    n=json.loads(idx[i].read_text()); f(n); idx[i].write_text(json.dumps(n,indent=2,ensure_ascii=False)+'\n')
def a(n):
    v=n['verification'][0]['asserts']
    v[v.index('signups in shifts already started stay and still count in hours')]='signups in shifts that have already started stay'
ed('PEOPLE-03',a)
ed('DOM-SWAP',lambda n:n.update(statement=n['statement'].replace('It is void as soon as either record no longer exists, for whatever reason, and stays void','A proposal not yet answered is void as soon as either record no longer exists, for whatever reason, and stays void').replace('Only a proposed one can be answered.','Only a proposed one can be answered. An accepted or declined one keeps that status.')))
EOF
ursus fmt >/dev/null; ursus check --strict; ursus fmt --check; ursus lint; ursus context PEOPLE-03 SWAP-01 SWAP-03 | grep -E '^(## DOM|Depends)'
git add specgraph && git commit -q -m "Add the Shiftbook spec graph

Specification only; no code exists yet, so every verification names a
test the implementer must write.

Open decisions:
- All behaviors, rules and decisions: spec ahead of code (tests missing).
- SIGNUP-04: volunteers cannot give up a confirmed place in the last 24 h
  (409 too_late); waiting spots are never locked.
- POL-PROMOTE: no promotion after a shift starts; eligibility regained
  later counts; the 24 h lock also binds promoted places.
- SIGNUP-05: coordinators may remove people after the start.
- DOM-SIGNUP: waiting spots do not count for overlap.
- POL-AUTH: the environment token is a stored person, first-coordinator.
- PEOPLE-04: \"new people\" met by GET /me and plain error messages.
- HOURS-01: \"count on\" met by ordering hours; no reliability score.
- POL-ERRORS: 405 maps to not_found; 500 uses the added code internal.
- DOM-SWAP: a void proposal never revives.
python3 -c "
import json;u=json.load(open('/work/handoff/units.json'))
g={n['id']:n for n in json.load(open('specgraph/graph.json'))['nodes']}
s=[x for y in u['units'] for x in y['nodes']]
print(len(s),len(set(s)),[x for x in s if x not in g],[i for i,n in g.items() if ('behaviors' in n['path'] or 'foundations' in n['path']) and i not in s])"
````
<details><summary>result, 738 chars</summary>

````
linked
linked
unlinked
linked
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 41 node(s))
Depends on: SWAP-01, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Depends on: SIGNUP-01, PEOPLE-01 (2 hops), SHIFTS-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Depends on: SWAP-01, SIGNUP-01 (2 hops), PEOPLE-01 (3 hops), SHIFTS-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
## DOM-PERSON [domain]: Person
## DOM-SIGNUP [domain]: Signup: a place or a spot on the waiting list
## DOM-SWAP [domain]: Swap proposal
 specgraph/nodes/policies/POL-PROMOTE.json |  35 +++++
 specgraph/nodes/policies/POL-TIME.json    |  26 ++++
 42 files changed, 1247 insertions(+)
22 22 [] []
````
</details>

**13. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log (written at the end of the session, from what happened during it)

1. **No flag for `constraints` or `metadata.notes` on `ursus new`.** Most nodes needed constraints, so I created them with the CLI and then edited the JSON, followed by `ursus fmt`. Wanted a repeatable `--constraint`. Minor.
2. **No batch or transactional create.** My generator script linked `depends_on` to a node it had not created yet. `ursus link` refused (correctly, with a clear message), leaving a half-built graph. I deleted `specgraph/`, moved the dependency links to the end and reran. Wanted a way to apply many nodes and links at once, all or nothing. Minor.
3. **A shared rule's tests can depend on a later unit.** Policies such as POL-ATOMIC and POL-TIME reach every unit, the first included, but some of their asserted tests need signing up, which comes in the second. A check has no way to say "once node X exists", so I wrote that in prose in the assert or constraint. Minor.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I wrote the spec graph for all of Shiftbook and committed it: 41 nodes, with `check --strict`, `fmt --check` and `lint` all clean. There is no code yet, so every check names a test the developers still have to write.

**Added** (nothing existed before, so nothing was changed or removed):
- **Features:** people, shifts, signing up, swaps, hours, calendar and digest, with 21 behaviors between them.
- **Shared rules:** error format, sign-in, time and clock, safe concurrent writes, stack, response shapes, and automatic waiting-list filling.
- **Work plan:** four units in `/work/handoff/units.json`, with a short work log in `worklog.md` next to it.

**Decisions I took for you.** Please check these, especially the first five:

1. **Dropping out.** "People can always drop out" clashes with the 24-hour rule. Volunteers can't give up a confirmed place in the last 24 hours and need a coordinator. They can leave a waiting list at any time.
2. **Promotion within 24 hours.** Someone promoted from the waiting list that late is also locked in, even though they did nothing to take the place.
3. **After a shift starts,** nobody is promoted. Coordinators can still remove a no-show so the hours stay correct.
4. **"Whom the kitchen can count on"** is just the hours list, ordered by most hours. There is no reliability score or no-show count.
5. **"New people shouldn't feel lost"** is a `GET /me` overview (not in your request) and error messages in plain language.
6. **Your coordinator token** belongs to a real "Coordinator" person who can't be deactivated.
7. **Waiting lists and overlaps.** Waiting for a shift doesn't stop you taking another one that overlaps it.
8. **Swaps.** A proposal that becomes void stays void. Swapping is allowed within the last 24 hours.
9. **Errors.** An unsupported method answers `not_found`. A server crash answers 500 with an extra code, `internal`.

I also fixed details you didn't mention, such as field length limits, ids being text, and response codes for delete and accept. They are written in the graph.

**What the format couldn't express well:** some shared rules reach the first unit, but their tests need signing up, which arrives in the second. I could only note that in the text, so the first developer has to read it and leave those tests for later.
