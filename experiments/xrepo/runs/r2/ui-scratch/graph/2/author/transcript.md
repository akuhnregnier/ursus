# 2 / author


**1. Bash** 
````
cd /work/tripboard; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls -a . /opt/ursus/docs /work/handoff; git log --oneline | head
````
<details><summary>result, 7740 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5240 more characters]
````
</details>

**2. Bash** 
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

**3. Bash** 
````
cd /opt/ursus/docs; cat cli.md minimalism.md constraints.md layers.md
````
<details><summary>result, 25605 chars</summary>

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

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [23105 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat validation.md workflow.md; ls -R examples | head -30; ursus new --help
````
<details><summary>result, 16508 chars</summary>

````
# Validation and error codes

Validation has two levels, both run by a full check:

1. **Schema validation** of `graph.json`, every node file, and (if present) `graph.index.json` and `manifest.lock.json`, against ursus' own JSON Schemas (JSON Schema 2020-12; `$id` URLs are identifiers and are never fetched). A violation is reported with code `schema`, the file and the JSON pointer.
2. **Integrity checks** on the graph as a whole. Each finding has a stable `code`, the `node` it is about (empty for the index as a whole) and sometimes a `target`.

Findings are errors, except missing pins (see below). The golden test data pins both levels: integrity cases (including the orphan, `contains` cycle, `implements` and `verified_by` rules) in both modes and 409 schema verdicts.

## Modes and exit status

| | Default | `--strict` |
|---|---|---|
| `pin_missing` | warning | error |
| all other findings | error | error |

`ursus check` exits `0` when there are no errors, `1` when there are findings, `2` when the input cannot be read. The ursus CLI follows this; see the [CLI reference](cli.md).

## Integrity codes

| Code | Raised when | Node | Target |
|---|---|---|---|
| `invalid_ref` | a `graph.json` entry is not an object or has no valid id | none | |
| `duplicate_id` | an id appears twice in `graph.json` | the id | |
| `missing_path` | an entry has no valid `path` | the id | |
| `root_missing` | `root` names a node that is not listed | the root id | |
| `missing_file` | the node file does not exist, or its index `path` is absolute or contains `..` (never read) | the id | |
| `parse_error` | the file is not valid JSON | the id | |
| `not_object` | the file holds JSON that is not an object (a JSON array counts as `not_object` here) | the id | |
| `id_mismatch` | the id in `graph.json` differs from the `id` inside the file | the index id | the file's id |
| `expected_type_mismatch` | `expectedType` in the index differs from the node's `type` | the id | |
| `sha256_mismatch` | `sha256` in the index differs from the sha256 of the file's bytes (hex compared case-insensitively) | the id | |
| `links_not_object` | `links` is not an object | the node | |
| `links_not_array` | `links.<edge>` is not an array | the node | |
| `invalid_target` | an entry in a link list is not a non-empty string | the node | |
| `self_link` | a node links to itself | the node | itself |
| `missing_target` | a link points at an id that is not in the graph | the node | the missing id |
| `layer_dep
... [14008 more characters]
````
</details>

**5. Bash** 
````
mkdir -p /tmp/gen && cat > /tmp/gen/gen.py <<'EOF'
import json,os
root='/work/tripboard/specgraph'
N=[]
def add(id,type,title,**kw):
    links=kw.pop('links',{}); md=kw.pop('md',None)
    n={"$schema":"https://ursus.invalid/schemas/node.schema.json","id":id,"type":type,"title":title,**kw}
    if md:n["metadata"]=md
    if links:n["links"]=links
    N.append(n)
def beh(id,title,exp,asserts,cons=None,**kw):
    kw2={"expectation":exp,"verification":[{"command":f'npx playwright test -g "{id}:"',"asserts":asserts}]}
    if cons:kw2["constraints"]=cons
    add(id,"behavior",title,**kw2,**kw)
def V(cmd,*a):return [{"command":cmd,"asserts":list(a)}]
def R(r,*rej):
    d={"rationale":r}
    if rej:d["rejected_alternatives"]=[{"title":t,"reason":w} for t,w in rej]
    return d
def feat(id,title,desc,members,deps=()):
    add(id,"feature",title,description=desc,links={"contains":members,"depends_on":["PLATFORM",*deps]})

# ---------- platform layer
add("PLATFORM","layer","App platform",description="Scaffolding, stack, state handling and the rules every screen follows.",
    links={"contains":["FND-APP","DEC-STACK","DEC-STORE","DEC-SCOPE","POL-UI","POL-PHONE"]})

add("FND-APP","foundation","Project scaffolding, build and test setup",
 statement="The repository root is a Vite + React + TypeScript (strict) project. `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm test` runs all unit tests (Vitest, tests/unit/**/*.test.ts) and then all browser tests (Playwright Test, tests/e2e/**/*.spec.ts) once, without watch mode, and exits non-zero if any fails.",
 constraints=["Vite `base` is './', so dist/ works when served from any folder, at any depth; no absolute asset URLs and no URL routing.",
  "playwright.config.ts builds the app and serves dist/ itself (webServer) from a sub-folder URL such as http://localhost:PORT/some/folder/, never from the server root, and every browser test runs against that URL.",
  "Chromium: set use.launchOptions.executablePath to '/opt/pw-browsers/chromium' when that file exists, otherwise leave it unset. Never download browsers on this workstation.",
  "Each browser test title starts with the id of the behavior or policy it verifies followed by a colon (for example `ENTRY-01: ...`), because the verification commands select tests with -g \"ID:\".",
  "Vitest only picks up tests/unit/, Playwright only tests/e2e/."],
 verification=V("npm install && npm run build && npm test","the build succeeds and dist/index.html exists and refers to its assets with relative URLs","npm test runs both Vitest and Playwright and terminates","the browser tests load the app from a sub-folder URL"),
 links={"depends_on":["DEC-STACK"]})

add("DEC-STACK","decision","React + TypeScript, plain CSS, no runtime libraries beyond React",category="stack",
 statement="Runtime dependencies are only react and react-dom. State, drag and drop (native HTML5 drag-and-drop events), dates and money are written in the project; styling is plain
... [31062 more characters]
````
<details><summary>result, 4950 chars</summary>

````
ok: 0 error(s), 0 warning(s)
[redundant_edge] ENTRY: ENTRY depends_on PLATFORM is implied via TRIP
[redundant_edge] MOVE: MOVE depends_on PLATFORM is implied via ENTRY
[redundant_edge] MOVE-02: MOVE-02 depends_on ENTRY-01 is implied via UNDO-01
[redundant_edge] UNDO: UNDO depends_on PLATFORM is implied via ENTRY
[redundant_edge] UNDO-01: UNDO-01 depends_on ENTRY-01 is implied via ENTRY-02
[redundant_edge] COST: COST depends_on PLATFORM is implied via ENTRY
[redundant_edge] COST: COST depends_on ENTRY is implied via UNDO
[redundant_edge] PACK: PACK depends_on PLATFORM is implied via TRIP
[redundant_edge] PACK: PACK depends_on TRIP is implied via UNDO
[redundant_edge] SEARCH: SEARCH depends_on PLATFORM is implied via ENTRY
[redundant_edge] SEARCH: SEARCH depends_on ENTRY is implied via MOVE
[redundant_edge] SEARCH-02: SEARCH-02 depends_on MOVE-01 is implied via MOVE-02
[redundant_edge] FILE: FILE depends_on PLATFORM is implied via TRIP
[redundant_edge] FILE: FILE depends_on TRIP is implied via UNDO
[redundant_edge] PRINT: PRINT depends_on PLATFORM is implied via COST
[redundant_edge] PRINT: PRINT depends_on ENTRY is implied via COST
16 finding(s)
components: 1 (largest 45 node(s))
# TRIP-01 [behavior]: Create a trip

{
  "expectation": "While there is no trip, the app shows only a form with \"Trip name\", \"First day\" (date field), \"Number of days\" and the button \"Create trip\" (plus \"Import trip\" once files are built); submitting valid values creates the trip and shows it.",
  "verification": [
    {
      "command": "npx playwright test -g \"TRIP-01:\"",
      "asserts": [
        "the form is shown on first visit",
        "after submitting, the trip name is the only level-1 heading and the form is gone",
        "the trip is still there after a reload",
        "empty or blank name, missing date, and 0, 61, 1.5 or empty days are each refused with a message and nothing is stored",
        "1 and 60 days are accepted",
        "submitting in a second tab that still shows the form does not replace a trip created meanwhile"
      ]
    }
  ],
  "constraints": [
    "The form does its own validation (noValidate) so that the messages are the app's.",
    "Creating the trip is not an undo step: history starts empty.",
    "Undo, the regions and the other controls appear only once there is a trip."
  ]
}

Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC
... [2450 more characters]
````
</details>

The graph passes `check --strict`. Next I'll remove the redundant links, make a few rules reach the units that need them, and replace two weak verifications.


**6. Bash** 
````
cd /tmp/gen && python3 -I - <<'EOF'
import re
s=open('gen.py').read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub('links={"contains":members,"depends_on":["PLATFORM",*deps]})','links={"contains":members,"depends_on":["PLATFORM"]})')
sub('links={"depends_on":["ENTRY-01","UNDO-01"]})','links={"depends_on":["UNDO-01"]})')
sub('["ENTRY-01","ENTRY-02","ENTRY-03","MOVE-01"]','["ENTRY-02","ENTRY-03","MOVE-01"]')
sub('["SEARCH-01","MOVE-01","MOVE-02"]','["SEARCH-01","MOVE-02"]')
sub('links={"constrains":["UNDO"]})','links={"constrains":["UNDO","COST","FILE"]})')
sub('links={"constrains":["ENTRY"]})','links={"constrains":["ENTRY","COST"]})')
sub('"Undo is disabled right after creating a trip and after an import","25 changes','"Undo is disabled right after creating a trip","25 changes')
sub('"it still works after a reload",','"it still works after a reload","in a second tab, Undo takes back the change made in the first",')
sub('"after accepting, Undo is disabled and the new trip survives reload"','"after accepting, the undo history is empty, Undo is disabled and the new trip survives reload"')
sub('verification=V("npm run build && npm test","package.json lists','verification=V("npx vitest run tests/unit/architecture.test.ts","package.json lists')
sub('verification=V("npm test","no control for any listed feature exists"))','verification=[{"kind":"manual","steps":["Open the app with a trip and look through every control"],"expected":"There is no control for any of the listed features"}])')
sub('verification=V("npx playwright test -g \\"PRINT-01:\\"","with a search active, page.emulateMedia({media:\'print\'}) shows every entry")',
    'verification=V("npx playwright test -g \\"SEARCH-01:\\"","with a search active, a non-matching entry is not visible on screen but is visible after page.emulateMedia({media:\'print\'})")')
sub('"Hidden entries keep their order among themselves."','"Hidden entries keep their order among themselves.","A move button is aria-disabled when the rule above gives no place to go."')
open('gen.py','w').write(s)
EOF
cd /work/tripboard && rm -rf specgraph && python3 -I /tmp/gen/gen.py && ursus fmt >/dev/null; ursus check --strict; ursus fmt --check; ursus lint
mkdir -p /work/handoff; cat > /work/handoff/units.json <<'EOF'
{"units": [
 {"id":"U1","title":"Scaffolding, trip, entries, saving and two tabs","nodes":["FND-APP","TRIP-01","TRIP-02","ENTRY-01","ENTRY-02","ENTRY-03","SYNC-01"]},
 {"id":"U2","title":"Moving entries and undo","nodes":["MOVE-01","UNDO-01","UNDO-02","MOVE-02"]},
 {"id":"U3","title":"Travellers, costs, rates and balance","nodes":["COST-01","COST-02","COST-03","COST-04"]},
 {"id":"U4","title":"Packing list and search","nodes":["PACK-01","PACK-02","PACK-03","SEARCH-01","SEARCH-02"]},
 {"id":"U5","title":"Export, import and printing","nodes":["FILE-01","FILE-02","FILE-03","PRINT-01"]}
]}
EOF
for u in "FND-APP TRIP-01 TRIP-02 ENTRY-01 ENTRY-02 ENTRY-03 SYNC-01" "MOVE-01 UNDO-01 UNDO-02 MOVE-
... [281 more characters]
````
<details><summary>result, 11738 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 45 node(s))
== FND-APP TRIP-01 TRIP-02 ENTRY-01 ENTRY-02 ENTRY-03 SYNC-01
18777
# FND-APP [foundation]: Project scaffolding, build and test setup
Rules: POL-UI [direct+layer via PLATFORM], POL-PHONE [direct+layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# TRIP-01 [behavior]: Create a trip
Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# TRIP-02 [behavior]: One region per day with its date
Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# ENTRY-01 [behavior]: Add an entry
Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# ENTRY-02 [behavior]: Edit an entry
Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# ENTRY-03 [behavior]: Remove an entry
Rules: DEC-FORMS [inherited], POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# SYNC-01 [behavior]: A second tab never loses work
Rules: POL-UI [layer via PLATFORM], POL-PHONE [layer via PLATFORM], DEC-STACK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-SCOPE [layer-decision via PLATFORM]
# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
## POL-UI [policy]: Control names, messages and keyboard use
## POL-PHONE [policy]: Usable on a phone
## DEC-STACK [decision]: React + TypeScript, plain CSS, no runtime libraries beyond React
## DEC-STORE [decision]: One stored document is the truth; every change is a command applied to it
## DEC-SCOPE [decision]: Deliberately not built
## DOM-TRIP [domain]: Trip data model
## DEC-FORMS [decision]: Entry form behaviour, also while the trip changes elsewhere
# Groups these nodes are in
## PLATFORM [layer]: App platform
## TRI
... [9238 more characters]
````
</details>

U5's brief doesn't include the trip data model, although its import validation depends on it. I'll fix that and two loose spots I found rereading the briefs, then commit.


**7. Bash** 
````
cd /tmp/gen && python3 -I - <<'EOF'
s=open('gen.py').read()
def sub(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
sub('"implements":["DOM-FILE"]','"implements":["DOM-FILE","DOM-TRIP"]',3)
sub('"submitting in a second tab that still shows the form does not replace a trip created meanwhile"','"if a trip has been stored meanwhile (written to localStorage without a storage event), submitting the form does not replace it"')
sub('pushes the previous trip onto history if the result differs,','pushes the previous trip onto history if the result differs (except where a node says several changes form one step),')
sub('All stores made during one focus of the field form a single undo step.','All stores made during one focus of the field form a single undo step; if any other change happened in between (in any tab), a new step starts.')
open('gen.py','w').write(s)
EOF
cd /work/tripboard && rm -rf specgraph && python3 -I /tmp/gen/gen.py && ursus fmt >/dev/null && ursus check --strict && ursus fmt --check && ursus lint && ursus stats | head -30
ursus context FILE-01 FILE-02 FILE-03 PRINT-01 | grep '^## D'; git status --short | head; git add specgraph && git commit -qm "Add the Tripboard spec graph

Spec ahead of code: no behavior is implemented yet, so every verification
names tests the implementers must add.

Open decisions:
- DEC-UNDO: import is not undoable and empties the history; creating the trip is not a step; 50 steps.
- DEC-STORE, SYNC-01: two tabs share one stored trip and one undo history.
- DEC-FORMS: a save applies only the changed fields; a removed entry is added again.
- DOM-MONEY: each cost is rounded to cents, odd cents go to the first sharers.
- SEARCH-02: moving during a search is relative to the shown entries.
- DEC-SCOPE: no trip rename or delete, no removal of travellers or items, no redo, offline or touch drag.
- PACK-03: contents of the three templates.
- All behaviors: tests named in their verification are still to be written.
````
<details><summary>result, 904 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 45 node(s))
nodes 45  edges 97  dangling 0
node types:
  behavior	23
  decision	6
  domain	3
  feature	9
  foundation	1
  layer	1
  policy	2
edge types:
  constrains	9
  contains	29
  depends_on	42
  implements	17
## DEC-UNDO [decision]: What counts as an undo step
## DEC-STACK [decision]: React + TypeScript, plain CSS, no runtime libraries beyond React
## DEC-STORE [decision]: One stored document is the truth; every change is a command applied to it
## DEC-SCOPE [decision]: Deliberately not built
## DOM-FILE [domain]: Tripboard file format
## DOM-TRIP [domain]: Trip data model
## DEC-PRINT-DOM [decision]: Search hides on screen only; print-only differences are CSS
?? specgraph/
 specgraph/nodes/policies/POL-PHONE.json      |  25 ++++
 specgraph/nodes/policies/POL-UI.json         |  26 ++++
 46 files changed, 1342 insertions(+)
````
</details>

**8. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. (minor) Creating nodes with the CLI. Tried: planned to use `ursus new` for about 45 nodes. `new` has no option for `constraints`, metadata beyond `--rationale`, or links other than `--parent` (per `ursus new --help`). Wanted: one command or a batch input per full node. Did: wrote the JSON files and graph.json from my own script, then ran `ursus fmt` and `ursus check --strict`.
2. (major) Briefs do not follow a contract's own dependencies. Tried: DOM-FILE `depends_on` DOM-TRIP, FILE nodes `implements` DOM-FILE. `ursus context` for the FILE/PRINT unit left DOM-TRIP out, although the file format is defined as "Trip exactly as in the data model", and it was not listed as "named but not included" either (the text says "the data model", not the id). `check` and `lint` were clean. Wanted: the dependencies of an implemented contract to be included or at least listed. Did: added `implements` DOM-TRIP to each FILE behavior, found only by reading the briefs.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I wrote the spec graph for the whole of Tripboard in `specgraph/` and committed it as one commit. `ursus check --strict` and `ursus fmt --check` pass, and `ursus lint` reports nothing. There is no code yet, so none of the verifications can run; they name the tests the developers have to write.

**Added** (45 nodes; nothing changed or removed, since there was no graph before):
- 23 behaviors in 9 features.
- A shared platform layer with the build setup, stack, storage, scope, naming and keyboard rules, and phone rules.
- The data model, money calculation and file format.

**Units** (`/work/handoff/units.json`):
1. Setup, trip, entries, saving and two open tabs.
2. Moving entries and undo.
3. Travellers, costs and balance.
4. Packing list and search.
5. Export, import and printing.

**Decisions I took for you** (please overrule any you don't want):
- **Undo and import:** "takes back every change" clashes with "importing can't be undone". Import wins and also empties the undo history. Creating the trip can't be undone either. Undo keeps 50 steps.
- **Trip open twice:** both tabs show the same trip and share one undo history, so Undo takes back the latest change from either tab.
- **Entry form:** saving applies only the fields you changed. If the entry was removed in the meantime, saving adds it again.
- **Balance:** each cost is rounded to euro cents, and leftover cents go to the travellers listed first. Balances still add up to exactly zero.
- **Exchange rates:** the balance updates while you type a rate.
- **Search:** moving entries still works, relative to the entries you can see.
- **Phones:** everything works at 360 px wide. Entries move with the up and down buttons; dragging is mouse only.
- **Templates:** I made up the contents of City, Beach and Hiking.
- **Left out:**
  - Renaming, re-dating or deleting a trip. Once created, the only way to start over is to import another file.
  - Removing or renaming travellers and packing items, so unwanted template items stay on the list unless you undo the whole template.
  - Redo, offline use and more than one trip.

**What was hard to express:**
- A brief didn't pull in the data model that the file format depends on. I added direct links so the export and import developer gets it.
- Choices made inside a single behavior, such as the template lists, sit in its constraints. They are listed as open decisions in the commit message, but the graph doesn't mark them as decisions.

Both tooling problems I hit are in `/work/handoff/worklog.md`.
