# 2 / author


**1. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls -R /opt/ursus/docs; ls -a . specgraph /work/handoff; git log --oneline | head
````
<details><summary>result, 7866 chars</summary>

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
... [5366 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat concepts.md node-types.md edge-types.md minimalism.md
````
<details><summary>result, 21931 chars</summary>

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
... [19431 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat cli.md validation.md layers.md workflow.md constraints.md; ursus new --help; ursus context --help
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-shiftbook/51681b28-4d99-4ded-b096-1dc1b6095bba/tool-results/bnei6r0ny.txt

Preview (start and end):
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
[… 34.4KB omitted …]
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
      --category <CATEGORY>          
      --severity <SEVERITY>          
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
</persisted-output>
Shell cwd was reset to /work/shiftbook
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shiftbook/51681b28-4d99-4ded-b096-1dc1b6095bba/tool-results/bnei6r0ny.txt"
}
````
<details><summary>result, 39444 chars</summary>

````
1	# CLI reference
2	
3	`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.
4	
5	```text
6	ursus [-g PATH] <command> [args]
7	```
8	
9	- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.
10	
11	## Install and run
12	
13	```bash
14	cargo install --path crates/ursus-cli     # installs the `ursus` binary
15	cargo run -q -p ursus-cli -- check --strict -g specgraph
16	just ursus show NAV-03 -g specgraph         # the same, through the justfile
17	```
18	
19	## Exit codes
20	
21	| code | meaning |
22	|---|---|
23	| `0` | ok |
24	| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
25	| `2` | unreadable graph, bad usage, unknown id, or a refused write |
26	
27	Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.
28	
29	!!! tip "Use `check` in scripts"
30	    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.
31	
32	## Commands
33	
34	### `init`
35	
36	```text
37	ursus init ID --title T --description D [-g DIR]
38	```
39	
40	Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.
41	
42	### `check`
43	
44	```text
45	ursus check [--strict] [-g PATH]
46	```
47	
48	Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.
49	
50	- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.
51	
52	Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mism
... [36944 more characters]
````
</details>

**5. MarkChapter** 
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

**6. Bash** 
````
mkdir -p /tmp/gen && cat > /tmp/gen/build.py <<'EOF'
import json, subprocess, pathlib
def u(*a):
    r=subprocess.run(["ursus",*a],capture_output=True,text=True)
    if r.returncode: raise SystemExit(f"{a[:3]}: {r.stderr}{r.stdout}")
def patch(i, **kw):
    idx=json.load(open("specgraph/graph.json"))
    p=pathlib.Path("specgraph")/next(n["path"] for n in idx["nodes"] if n["id"]==i)
    d=json.loads(p.read_text())
    for k,v in kw.items():
        if k in("rejected","notes"):
            m=d.setdefault("metadata",{})
            if k=="notes": m["notes"]=v
            else: m["rejected_alternatives"]=[{"title":t,"reason":r} for t,r in v]
        else: d[k]=v
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def link(a,e,*bs):
    for b in bs: u("link",a,e,b)
def test(f): return f"uv run pytest tests/{f}.py"
def node(ty,i,title,text,f,asserts,extra=(),parent=None):
    flag="--expectation" if ty=="behavior" else "--statement"
    a=["new",ty,i,"--title",title,flag,text,"--verification",test(f)]
    for x in asserts: a+=["--assert",x]
    a+=list(extra)
    if parent: a+=["--parent",parent]
    u(*a)
def beh(i,parent,title,text,asserts,implements=(),constraints=None,notes=None):
    node("behavior",i,title,text,"test_"+i.lower().replace("-","_"),asserts,parent=parent)
    link(i,"implements",*implements)
    if constraints: patch(i,constraints=constraints)
    if notes: patch(i,notes=notes)
def dec(i,title,cat,statement,rationale,asserts,constrains=(),parent=None,rejected=None):
    node("decision",i,title,statement,"test_"+i.lower().replace("-","_"),asserts,
         ["--category",cat,"--rationale",rationale],parent)
    link(i,"constrains",*constrains)
    if rejected: patch(i,rejected=rejected)

u("init","PEOPLE","--title","People and access","--description","Personal tokens, roles, adding, listing and deactivating people.")
for i,t,d in [("SHIFTS","Shifts","Coordinators plan shifts; everyone signed in sees them."),
 ("SIGNUP","Signing up and waiting list","Taking and giving up places, the waiting list and automatic promotion."),
 ("SWAPS","Swapping shifts","Two people exchange confirmed places by proposal and answer."),
 ("HOURS","Worked hours","Monthly report of hours worked."),
 ("CALENDAR","Calendar feed","Personal iCalendar subscription of one's confirmed shifts."),
 ("DIGEST","Hallway digest","Plain-text list of shifts in the coming week that still need people.")]:
    u("new","feature",i,"--title",t,"--description",d)
u("new","layer","PLATFORM","--title","Service platform","--description","Scaffolding and conventions shared by every feature: app, storage, clock, errors, authentication, wire format.")
for f in ["PEOPLE","SHIFTS","SIGNUP","SWAPS","HOURS","CALENDAR","DIGEST"]: link(f,"depends_on","PLATFORM")

# PLATFORM
node("foundation","FND-APP","Project scaffolding and test harness",
 "The repository is a uv project (pyproject.toml, uv.lock committed) for Python with FastAPI; pytest and httpx are development dependencies. 
... [28825 more characters]
````
<details><summary>result, 297 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 40 node(s))
nodes 40  edges 87  dangling 0
node types:
  behavior	18
  decision	8
  domain	4
  feature	7
  foundation	1
  layer	1
  policy	1
edge types:
  constrains	16
  contains	30
  depends_on	26
  implements	15
````
</details>

**7. Bash** 
````
python3 - <<'EOF'
import json
p="specgraph/nodes/behaviors/PEOPLE-DEACT.json"; d=json.load(open(p))
a=d["verification"][0]["asserts"]
a[:]=[x for x in a if "calendar" not in x]
a[[i for i,x in enumerate(a) if x.startswith("places in started")][0]]="places in started or past shifts remain (still listed by GET /shifts/{id}/people)"
json.dump(d,open(p,"w"),indent=2,ensure_ascii=False); open(p,"a").write("\n")
EOF
ursus fmt; ursus context SWAPS-PROPOSE SWAPS-INBOX SWAPS-ACCEPT SWAPS-DECLINE
````
<details><summary>result, 19282 chars</summary>

````
0 file(s) changed
# SWAPS-PROPOSE [behavior]: Propose a swap

{
  "expectation": "When a person sends POST /swaps with shift_id (their own), person_id and their_shift_id, an open proposal is created and answered 201, changing no places.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_propose.py",
      "asserts": [
        "201 with id, proposer_id the caller and status open; places unchanged",
        "the same shift twice or oneself as person_id is 422 invalid",
        "an unknown shift or person is 404",
        "either of the two lacking a confirmed place (waiting does not count) is 409 swap_void",
        "a started shift is 409 started",
        "a swap that would put one of them into a shift twice is 409 already_signed_up",
        "a swap that would leave either with overlapping shifts is 409 overlap",
        "shifts that overlap only each other can be swapped",
        "the environment token is 403"
      ]
    }
  ],
  "constraints": [
    "When several refusals apply, the first of swap_void, started, already_signed_up, overlap is answered."
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SWAP
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: SWAPS

# SWAPS-INBOX [behavior]: See proposals made to me

{
  "expectation": "When a person requests GET /swaps, the open proposals addressed to them that are not void and whose two shifts have not started are listed, oldest first.",
  "verification": [
    {
      "command": "uv run pytest tests/test_swaps_inbox.py",
      "asserts": [
        "the addressee sees the proposal, the proposer and third parties do not",
        "accepted, declined, void and started proposals are not listed",
        "the environment token is 403"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Implements: DOM-SWAP
Depends on: SWAPS-PROPOSE, SIGNUP-TAKE (2 hops), PEOPLE-ADD (3 hops), SHIFTS-PLAN (3 hops), FND-APP (4 hops)
Within: SWAPS

# SWAPS-ACCEPT [behavior]: Accept a swap

{
  "expectation": "When the a
... [16782 more characters]
````
</details>

**8. Bash** 
````
ursus context HOURS-MONTH CALENDAR-URL CALENDAR-FEED DIGEST-WEEK; for s in "FND-APP PEOPLE-ADD PEOPLE-LIST SHIFTS-PLAN SHIFTS-LIST" "SIGNUP-TAKE SIGNUP-WHO SIGNUP-DROP SIGNUP-REMOVE PEOPLE-DEACT SHIFTS-CHANGE"; do echo "=== $s"; ursus context $s | grep -nE '^#|Rules|Named|^- [A-Z]+-' | head -90; done
````
<details><summary>result, 25456 chars</summary>

````
# HOURS-MONTH [behavior]: Monthly worked hours

{
  "expectation": "When a signed-in person requests GET /hours?month=YYYY-MM, the answer is a list of {person_id, name, hours}: hours is the total duration of the shifts in which the person is confirmed, that started in that UTC month and are over, as a number of hours rounded to two decimals. Coordinators get every active person (also with 0) and every deactivated person with more than 0; a volunteer gets only their own entry, also with 0.",
  "verification": [
    {
      "command": "uv run pytest tests/test_hours_month.py",
      "asserts": [
        "a 90-minute shift counts 1.5",
        "a shift that started in the month and ends in the next counts in full in the start month",
        "an unfinished shift and waiting entries do not count",
        "a deactivated person with worked hours is listed, one without is not",
        "a volunteer sees only themself",
        "a missing or malformed month (e.g. 2026-13, 2026-1) is 422 invalid",
        "a removed no-show no longer counts"
      ]
    }
  ]
}

Rules: DOM-PERSON [direct], DOM-SHIFT [direct], DOM-SIGNUP [direct], DEC-RELIABLE [direct], DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: SIGNUP-TAKE, PEOPLE-ADD (2 hops), SHIFTS-PLAN (2 hops), FND-APP (3 hops)
Within: HOURS

# CALENDAR-URL [behavior]: Get my calendar address

{
  "expectation": "When a person requests GET /me/calendar, the answer is {url}: the path of their personal feed, the same on every call, containing a random secret of its own.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar_url.py",
      "asserts": [
        "url is a path starting with /, not a full URL",
        "the same person gets the same url again, also after a restart",
        "two people get different urls",
        "the url contains at least 32 characters from a cryptographic random source and neither the person id nor the API token",
        "the environment token is 403"
      ]
    }
  ]
}

Rules: DEC-CLOCK [layer-decision via PLATFORM], DEC-STORE [layer-decision via PLATFORM], DEC-ERRORS [layer-decision via PLATFORM], DEC-API [layer-decision via PLATFORM], DEC-AUTH [layer-decision via PLATFORM], DEC-NEWCOMERS [layer-decision via PLATFORM]
Depends on: SIGNUP-TAKE, PEOPLE-ADD (
... [22956 more characters]
````
</details>

Graph is built and passes `check --strict`; I'm now reading each unit's brief and fixing gaps before committing.


**9. Bash** 
````
python3 - <<'EOF'
import json
def ed(p,f):
    p="specgraph/nodes/"+p; d=json.load(open(p)); f(d)
    open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def swap(d): d["statement"]=d["statement"].replace("neither of the two is in a shift twice or has overlapping confirmed shifts.","neither of the two has overlapping confirmed shifts or already holds a confirmed place in the shift they receive (a waiting entry there does not count; it is removed by the swap).")
ed("domains/DOM-SWAP.json",swap)
ed("decisions/DEC-STORE.json",lambda d:d["metadata"].update(notes="The last-place race is proven by the signup behavior's own test, once signups exist."))
def drop(d):
    d["statement"]+=" The too_late message says that a coordinator can take them off."
    d["verification"][0]["asserts"].append("the too_late message mentions a coordinator")
ed("decisions/DEC-DROPOUT.json",drop)
EOF
cat > /work/handoff/units.json <<'EOF'
{"units": [
 {"id": "U1", "title": "Scaffolding, platform conventions, people and shift planning", "nodes": ["FND-APP", "PEOPLE-ADD", "PEOPLE-LIST", "SHIFTS-PLAN", "SHIFTS-LIST"]},
 {"id": "U2", "title": "Signing up, dropping out, waiting list, changing shifts, deactivation", "nodes": ["SIGNUP-TAKE", "SIGNUP-WHO", "SIGNUP-DROP", "SIGNUP-REMOVE", "SHIFTS-CHANGE", "PEOPLE-DEACT"]},
 {"id": "U3", "title": "Swapping shifts", "nodes": ["SWAPS-PROPOSE", "SWAPS-INBOX", "SWAPS-ACCEPT", "SWAPS-DECLINE"]},
 {"id": "U4", "title": "Hours, calendar feed and hallway digest", "nodes": ["HOURS-MONTH", "CALENDAR-URL", "CALENDAR-FEED", "DIGEST-WEEK"]}
]}
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **`ursus new` cannot set every field** (minor). Tried to create nodes with their own `constraints`, `metadata.notes` and `rejected_alternatives` from the CLI; there are no flags for them. Wanted flags. Wrote a script that calls `ursus new` and then patches the JSON files, followed by `ursus fmt` and `check`.
EOF
ursus fmt; ursus check --strict && ursus fmt --check && ursus lint; git status --short | head; git add specgraph && git commit -q -F - <<'EOF'
Add Shiftbook spec graph

Spec only; no code or tests exist yet. Every node's verification names the
test file the implementer must add.

Open decisions:
- DEC-AUTH: the environment token is a coordinator but not a person.
- DEC-DROPOUT: 24h lock covers confirmed places only; waiting entries can always be left.
- POL-PROMOTE: no promotion after a shift starts; blocked waiters are promoted once unblocked.
- DOM-SIGNUP, SIGNUP-TAKE: only confirmed places block by overlap.
- SIGNUP-REMOVE: coordinators may remove after the start (no-show correction).
- DOM-SWAP: swaps allowed in the last 24h; void is permanent.
- DEC-NEWCOMERS: interactive docs and helpful error messages; no onboarding feature.
- DEC-RELIABLE: hours report ordered by most hours; no reliability score.
- DEC-ERRORS: code `internal` for 500; unsupported method is 404.
- DEC-API, DOM-SHIFT, DOM-PERSON: formats and limits.
- PEOPL
... [180 more characters]
````
<details><summary>result, 392 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 40 node(s))
?? specgraph/
fecc3d4 Add Shiftbook spec graph
 specgraph/graph.json                         | 206 +++++++++++++++++++++++++++
 specgraph/nodes/behaviors/CALENDAR-FEED.json |  30 ++++
 specgraph/nodes/behaviors/CALENDAR-URL.json  |  24 ++++
 specgraph/nodes/behaviors/DIGEST-WEEK.json   |  24 ++++
````
</details>

I've written the spec graph for the whole Shiftbook product and committed it as one commit (graph only). `ursus check --strict`, `fmt --check` and `lint` are all clean. There's no code yet, so every verification names a test file the developers still have to write.

**Added:** 40 nodes, covering 7 features, a shared platform layer, 18 behaviors and the rules behind them. There was no graph before, so nothing was changed or removed.

`/work/handoff/units.json` splits the work into four units:
1. Setup, people and shift planning
2. Signup, drop-out, waiting list, shift changes and deactivation
3. Swaps
4. Hours, calendar feed and digest

**Decisions I took for you** (please overrule any you disagree with):
- **Drop-out contradiction:** in the last 24 hours, people can't give up a confirmed place themselves and need a coordinator. They can always leave a waiting list.
- **Waiting list:**
  - Nobody is promoted once a shift has started.
  - Someone passed over for an overlap gets the free place as soon as the overlap ends.
  - Only confirmed places stop you signing up for an overlapping shift.
- **Coordinators:** they can remove people even after a shift has started, so a no-show doesn't count towards hours.
- **First coordinator token:** it has coordinator rights but isn't a person, so it can't take shifts. That coordinator has to add themselves to do so.
- **Swaps:** they're allowed in the last 24 hours, and a voided proposal stays void.
- **"New people shouldn't feel lost":** interactive API docs at `/docs` and helpful error messages, with no onboarding feature.
- **"Whom the kitchen can count on":** the hours report lists the most hours first, with no reliability score.
- **Errors:** I added an `internal` code for server errors, and an unsupported method returns `not_found`.
- **Other details:** the commit message and the nodes also record formats, limits, no account reactivation, and a dead calendar link after deactivation.

**What I couldn't express well:**
- The last two vague wishes have no real acceptance test. The checks only prove my narrow reading of them.
- The graph can't say which unit writes the tests for shared rules, or that later units should extend them. The first unit will get them first.
- Some behavior spans units, such as a deactivated person's calendar link stopping. I put that check on the calendar node, which is built later.

The one tool problem, in `/work/handoff/worklog.md`, was minor: `ursus new` has no options for constraints, notes or rejected alternatives, so I patched those into the node files with a script.
