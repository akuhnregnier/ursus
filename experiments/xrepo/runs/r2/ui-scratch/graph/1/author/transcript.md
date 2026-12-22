# 1 / author


**1. Bash** 
````
cd /work/tripboard; ls -la; git log --oneline | head; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs; ls /work /work/handoff; which ursus
````
<details><summary>result, 7928 chars</summary>

````
total 12
drwxr-xr-x 4 root root 4096 Dec 22 15:38 .
drwxrwxrwt 4 root root   80 Dec 22 15:38 ..
drwxr-xr-x 3 root root 4096 Dec 22 15:38 .claude
drwxr-xr-x 8 root root 4096 Dec 22 15:38 .git
3055e52 Initial commit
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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus conte
... [5428 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat concepts.md node-types.md edge-types.md
````
<details><summary>result, 16543 chars</summary>

````
# Concepts

## The pieces

| Term | Meaning |
|---|---|
| **Spec graph** | A directory with a `graph.json` index and one JSON file per node. |
| **Node** | One atomic specification unit with an `id`, a `type` and a `title`. |
| **Edge** | A typed, directed link from one node to another, stored in the source node under `links`. |
| **Grouping node** | A `feature` or `layer`. Carries a `description`, no normative content. |
| **Contract-shaped node** | A node with a `statement` and a list of `verification` checks (decision, domain, policy, foundation and the extension types). |
| **Behavior** | A node with an `expectation` (one trigger, one behavior, one outcome) and a list of `verification` checks: what to run and what it must prove. |
| **Constraint** | A requirement that applies to a node: either an own `constraints[]` string, or the content of a node that `constrains` it, possibly through ancestors or layers. |
| **Pin** | A `{id, sha256}` record in a node's `pins`, fixing the version of a source it was `derived_from`. |

## File layout

```text
specgraph/
  graph.json              # index, required
  graph.index.json        # optional, derived flat edge list
  manifest.lock.json      # optional lockfile of one manifestation
  nodes/
    features/AUTH.json
    behaviors/AUTH-01.json
    decisions/DEC-AUTH-01.json
    ...
```

- `graph.json` is canonical for where each node lives. Each entry is `{id, path}` with optional `sha256` and `expectedType`. Paths are relative POSIX paths ending in `.json` with no leading slash and no `..`.
- The directory names under `nodes/` are convention. The checker follows the paths in `graph.json`, so subdirectories (for example one per feature) are fine.
- One file per node; the node's own `id` must equal the id in `graph.json` (`id_mismatch` otherwise).
- Optional top-level `graph.json` fields: `root` (must name an existing node, else `root_missing`), `nodeSearchPaths`, `defaults`. The checker does not otherwise use them.

## Identifiers

An id matches `^[A-Z][A-Z0-9-]{0,79}$`: upper case, digits and hyphens, starting with a letter, at most 80 characters. `feature` and `layer` ids are limited to 20 characters (`^[A-Z][A-Z0-9-]{0,19}$`).

Common conventions (not enforced): `AUTH` for a feature, `AUTH-01` for a behavior in it, `DEC-AUTH-01` decision, `DOM-USER-01` domain, `POL-PERF-01` policy, `FND-...` foundation.

## Structure: three relations

- **Containment** (`contains`) builds the hierarchy: features contain behavior
... [14043 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md layers.md validation.md constraints.md
````
<details><summary>result, 19214 chars</summary>

````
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
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [16714 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat cli.md workflow.md; ursus new --help; ls -R examples | head -30
````
<details><summary>result, 22899 chars</summary>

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
... [20399 more characters]
````
</details>

**5. Bash** 
````
mkdir /tmp/g && cd /tmp/g && ursus init APP --title "x app" --description "desc" && cat specgraph/graph.json specgraph/nodes/*/*.json; npm ls -g --depth=0 2>/dev/null | grep -i playwright
````
<details><summary>result, 493 chars</summary>

````
started ./specgraph
{
  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    }
  ]
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "APP",
  "type": "feature",
  "title": "x app",
  "description": "desc"
}
├── playwright@1.63.0 -> ./../../node-tools/node_modules/playwright
Shell cwd was reset to /work/tripboard
````
</details>

**6. Bash** 
````
mkdir -p /tmp/gen && cat > /tmp/gen/gen.py <<'EOF'
import json, os, collections
root='/work/tripboard/specgraph'
nodes=collections.OrderedDict()
dirs={'feature':'features','behavior':'behaviors','decision':'decisions','domain':'domains','policy':'policies','foundation':'foundations','api_contract':'api_contracts'}
def add(id,type,title,**kw):
    n={"$schema":"https://ursus.invalid/schemas/node.schema.json","id":id,"type":type,"title":title}
    links=kw.pop('links',None)
    n.update(kw)
    if links: n['links']=links
    nodes[id]=n
def feature(id,title,desc,members):
    add(id,'feature',title,description=desc,links={"contains":members})
def e2e(i): return 'npm run test:e2e -- --grep "%s:"'%i
def beh(id,title,exp,asserts,constraints=None,dep=None,impl=None,command=None,extra=None,meta=None):
    kw={"expectation":exp}
    if constraints: kw["constraints"]=constraints
    v=[{"command":command or e2e(id),"asserts":asserts}]
    if extra: v+=extra
    kw["verification"]=v
    if meta: kw['metadata']=meta
    l={}
    if dep: l['depends_on']=dep
    if impl: l['implements']=impl
    add(id,'behavior',title,links=l or None,**kw)

ALL=["TRIP","ENTRY","SAVE","MOVE","UNDO","SEARCH","COST","PACK","FILE","PRINT","PHONE","FND-APP"]

# ---------- foundation and decisions
add("FND-APP","foundation","Project scaffolding: Vite, React, TypeScript, test runners",
 statement="The repository root is an npm project (Vite, React, TypeScript in strict mode, compile target ES2020 or later). `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm run test:unit` runs Vitest (files tests/unit/**), `npm run test:e2e` builds and runs Playwright (files tests/e2e/**) against dist/, `npm test` runs both and fails if either fails. There is an index page titled Tripboard with <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.",
 constraints=["The Playwright web server serves dist/ from a sub-folder URL (for example http://localhost:PORT/some/folder/), never from the server root, so every e2e test also proves that the site works from any folder",
  "Playwright config: use launchOptions.executablePath '/opt/pw-browsers/chromium' only if that file exists, else the default browser; do not download browsers on a machine that has it",
  "Extra arguments reach the runner: `npm run test:e2e -- --grep X` and `npm run test:unit -- <file>` work",
  "Every Playwright test title starts with the id of the node it verifies followed by a colon, e.g. \"MOVE-02: up at the top of a day goes to the day before\"",
  ".gitignore covers node_modules, dist and test output"],
 verification=[{"command":"npm install && npm run build && npm test","asserts":["install, build and both test runners succeed","dist/ holds a static site that loads with all assets from a sub-folder"]}],
 links={"depends_on":["DEC-STACK"]})

add("DEC-STACK","decision","Static client-only React app that needs no server and no secure context",category="stack",
 statement="Vite
... [32411 more characters]
````
<details><summary>result, 387 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
[redundant_edge] SEARCH-01: SEARCH-01 depends_on ENTRY-01 is implied via MOVE-02
1 finding(s)
components: 1 (largest 46 node(s))
nodes 46  edges 124  dangling 0
node types:
  api_contract	1
  behavior	26
  decision	3
  domain	2
  feature	11
  foundation	1
  policy	2
edge types:
  constrains	44
  contains	26
  depends_on	32
  implements	22
````
</details>

**7. Bash** 
````
cd /tmp/gen && python3 - <<'EOF'
p='gen.py';s=open(p).read()
s=s.replace('dep=["ENTRY-01","MOVE-02"],impl','dep=["MOVE-02"],impl')
s=s.replace('verification=[{"command":"npm run test:unit -- tests/unit/file.test.ts","asserts":["a trip that breaks any of these invariants is rejected when read from a file"]}])','verification=["Reading a trip file rejects every break of these invariants: tested with the file format (API-FILE), when export and import are built"])')
open(p,'w').write(s)
EOF
rm -rf /work/tripboard/specgraph; python3 -I gen.py && cd /work/tripboard && ursus fmt && ursus check --strict; ursus lint; ursus context FND-APP TRIP-01 TRIP-02 ENTRY-01 ENTRY-02 ENTRY-03 SAVE-01 SAVE-02 SAVE-03 SAVE-04
````
<details><summary>result, 20228 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 46 node(s))
# FND-APP [foundation]: Project scaffolding: Vite, React, TypeScript, test runners

{
  "statement": "The repository root is an npm project (Vite, React, TypeScript in strict mode, compile target ES2020 or later). `npm install` then `npm run build` type-checks and writes a static site to dist/. `npm run test:unit` runs Vitest (files tests/unit/**), `npm run test:e2e` builds and runs Playwright (files tests/e2e/**) against dist/, `npm test` runs both and fails if either fails. There is an index page titled Tripboard with <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.",
  "constraints": [
    "The Playwright web server serves dist/ from a sub-folder URL (for example http://localhost:PORT/some/folder/), never from the server root, so every e2e test also proves that the site works from any folder",
    "Playwright config: use launchOptions.executablePath '/opt/pw-browsers/chromium' only if that file exists, else the default browser; do not download browsers on a machine that has it",
    "Extra arguments reach the runner: `npm run test:e2e -- --grep X` and `npm run test:unit -- <file>` work",
    "Every Playwright test title starts with the id of the node it verifies followed by a colon, e.g. \"MOVE-02: up at the top of a day goes to the day before\"",
    ".gitignore covers node_modules, dist and test output"
  ],
  "verification": [
    {
      "command": "npm install && npm run build && npm test",
      "asserts": [
        "install, build and both test runners succeed",
        "dist/ holds a static site that loads with all assets from a sub-folder"
      ]
    }
  ]
}

Rules: DEC-STACK [direct], POL-PHONE [direct]
Depends on: DEC-STACK

# TRIP-01 [behavior]: Create a trip

{
  "expectation": "With no trip stored, the page shows the heading \"Tripboard\", a form with \"Trip name\", \"First day\" (date input), \"Number of days\" (number input, empty at first) and the button \"Create trip\", plus the \"Import trip\" file field once FILE-02 is built; submitting valid values stores a trip with that many empty days.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"TRIP-01:\"",
      "asserts": [
        "the form is shown when nothing is stored",
        "a blank name, a missing date, and 0, 61, 2.5 or an empty number of days are refused with an alert",
        "1 and 60 days are accepted",
        "after creating, 
... [17728 more characters]
````
</details>

I've generated the graph (46 nodes) and it passes `check --strict`. Now I'm reading the unit briefs as the developers will see them and fixing gaps.


**8. Bash** 
````
cd /tmp/gen && python3 - <<'EOF'
p='gen.py';s=open(p).read()
s=s.replace('["the form is shown when nothing is stored",','["the form is shown when nothing is stored","submitting the form in a tab when another tab has already created a trip does not replace that trip",')
s=s.replace('impl=["DOM-TRIP"],dep=["FND-APP"])','impl=["DOM-TRIP"],dep=["FND-APP"],constraints=["Creating is a commit whose change returns the existing trip unchanged if one is already stored"])')
s=s.replace('(history oldest first, at most 50)','(history oldest first, at most 50; fewer than 20 only if the storage quota forces it, see SAVE-04)')
open(p,'w').write(s)
EOF
rm -rf /work/tripboard/specgraph; python3 -I gen.py && cd /work/tripboard && ursus fmt && ursus check --strict; ursus lint
for u in "MOVE-01 MOVE-02 UNDO-01 UNDO-02 SEARCH-01" "COST-01 COST-02 COST-03 COST-04 COST-05" "PACK-01 PACK-02 FILE-01 FILE-02 FILE-03" "PRINT-01 PHONE-01"; do echo "== $u"; ursus context $u | grep -E '^(## |Named|Rules|Implements)' ; done
````
<details><summary>result, 6636 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 46 node(s))
== MOVE-01 MOVE-02 UNDO-01 UNDO-02 SEARCH-01
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
## DEC-STORE [decision]: One stored document holds trip and undo history; every change goes through one commit function
## DEC-SCOPE [decision]: What version 1 deliberately does not do
## POL-UI [policy]: Controls, names, messages and input rules are the same everywhere
## POL-PHONE [policy]: Everything is usable on a phone
## DOM-TRIP [domain]: Trip data: days, entries, costs, travellers, rates, packing items
## ENTRY-01 [behavior]: Add an entry
## TRIP-02 [behavior]: Show the trip with one region per day
## TRIP-01 [behavior]: Create a trip
## FND-APP [foundation]: Project scaffolding: Vite, React, TypeScript, test runners
## DEC-STACK [decision]: Static client-only React app that needs no server and no secure context
## MOVE [feature]: Moving entries
## UNDO [feature]: Undo
## SEARCH [feature]: Search
Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored), SAVE-02 (Other tabs follow changes at once), PHONE-01 (The whole app works on a 360px touch screen), API-FILE (The trip file format), FILE-02 (Import a trip after asking)
== COST-01 COST-02 COST-03 COST-04 COST-05
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-TRIP
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY, DOM-TRIP
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Implements: DOM-MONEY
## DEC-STORE [decision]: One stored document holds trip and undo history; every change goes thro
... [4136 more characters]
````
</details>

**9. Bash** 
````
ursus fmt --check && git status --short --untracked-files=all | grep -v '^?? specgraph/'; git add specgraph && git commit -q -F - <<'EOF'
Add the Tripboard spec graph

Spec only, no code yet: every node's verification names tests that the
implementers still have to write.

Open decisions:
- DEC-STORE: undo history is persisted, capped at 50 and shared by tabs; a second tab follows the stored trip
- FILE-02: import empties the undo history; import is also offered before a trip exists
- DEC-SCOPE: no new/delete trip, no editing the trip, no removing travellers or packing items, no sync
- POL-PHONE: dragging is mouse only, phones use the Move buttons
- DOM-MONEY: cents rounded half up; leftover cents go to sharers in traveller order
- MOVE-01, MOVE-02: moving is off while a search is active
- PACK-02: the template contents
EOF
git status --short; git log --stat --oneline | tail -5; cat /work/handoff/units.json | head -c 300; printf '# Work log\n\n- (minor) `ursus new` takes one `--assert` list per call and no `constraints`, `links` other than `--parent`, or `metadata`. With about 45 nodes I wrote the node JSON and `graph.json` from a generator script (kept outside the repo), then ran `ursus fmt`, `check --strict`, `lint` and `context`. Wanted: a bulk or full-JSON input for `new`.\n' > /work/handoff/worklog.md
````
<details><summary>result, 531 chars</summary>

````
 specgraph/nodes/foundations/FND-APP.json    |  28 ++++
 specgraph/nodes/policies/POL-PHONE.json     |  36 +++++
 specgraph/nodes/policies/POL-UI.json        |  38 +++++
 47 files changed, 1408 insertions(+)
3055e52 Initial commit
{
  "units": [
    {
      "id": "U1",
      "title": "Scaffolding, store, trip, entries, saving and two tabs",
      "nodes": [
        "FND-APP",
        "TRIP-01",
        "TRIP-02",
        "ENTRY-01",
        "ENTRY-02",
        "ENTRY-03",
        "SAVE-01",
        "SAVE-02",
        "SAVE-03
````
</details>

I've written and committed the spec graph for Tripboard: 46 nodes covering the whole product, with `ursus check --strict` and `lint` both clean. There's no code yet, so every verification names a test the developers still have to write.

**Added** (nothing changed or removed, since the graph is new)
- **Behaviors:** 26, covering trips, entries, saving, moving, undo, search, travellers and costs, packing, files, printing and phone use.
- **Shared rules:** the project setup, how data is stored, rules for controls and messages, phone use, the data model, the balance arithmetic and the trip file format.
- **Units:** five, in `/work/handoff/units.json`. The work log is in `/work/handoff/worklog.md`.

**Decisions I took for you**
- **Open twice:** other tabs update at once, and a change is always applied to the latest saved trip. If two tabs edit the same entry, the last save wins.
- **Undo:** it keeps up to 50 steps, survives a reload and is shared between tabs. If browser storage fills up, the oldest steps are dropped, even below your twenty.
- **Undo and import:** you asked for both "Undo takes back every change" and "importing can't be undone". Import wins and clears the undo history.
- **Phones:** dragging is mouse only; phones use the Move buttons. A trip gets to a phone only as an exported file, so there is no syncing. You can also import before creating a trip.
- **Balance:** amounts are rounded to whole cents, and leftover cents go to the travellers added first.
- **Search:** moving entries is switched off while a search is active. Printing still shows everything.
- **Packing templates:** I made up the contents of "City", "Beach" and "Hiking".

**Gaps you may want to overrule**
I added nothing you didn't ask for here, so after version 1:
- There is **no way to start a new trip**, short of Undo or importing a file.
- You **can't edit** the trip's name, first day or number of days.
- You **can't remove or rename** travellers or packing items.

I'd add "New trip" and removing packing items first.

**What I couldn't express well**
- **Checks by reading:** "no server calls" and "no extra features" can only be checked by reading the code.
- **Rules between units:** each developer's brief names some behaviors from other units without including them. From what I checked, the rules they need are there or the code will already be in the working tree.
- **Data model check:** its invariants are only tested once import is built in unit 4, so units 1–3 have no dedicated test for it.
