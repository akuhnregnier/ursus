# ui-small / sk-review


**1. Bash** 
````
cat .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs; git log --stat | head -60; ls -R specgraph | head -80; git status
````
<details><summary>result, 5358 chars</summary>

````
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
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
commit 6dab50b2f059034a2d818dc94ddaa21ae31678fb
Author: Dev <dev@localhost>
Date:   Tue Dec 22 11:58:34 2026 +0000

    spec: reading queue graph
    
    Spec only; no code yet. Verifications name tests the implementers must add.
    
    Open decisions: reco
... [2858 more characters]
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md validation.md; cat node-types.md edge-types.md concepts.md layers.md
````
<details><summary>result, 29408 chars</summary>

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
... [26908 more characters]
````
</details>

**3. Bash** 
````
ursus check --strict; echo "exit $?"; ursus lint; echo "exit $?"; ursus stats; ursus --help; git status; ls -a
````
<details><summary>result, 1828 chars</summary>

````
ok: 0 error(s), 0 warning(s)
exit 0
0 finding(s)
components: 1 (largest 30 node(s))
exit 0
nodes 30  edges 57  dangling 0
node types:
  behavior	15
  decision	7
  domain	1
  feature	5
  foundation	1
  policy	1
edge types:
  constrains	18
  contains	20
  depends_on	19
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
On branch main
nothing to commit, working tree clean
.
..
.claude
.git
specgraph
````
</details>

**4. Bash** 
````
cd specgraph; cat graph.json; for f in nodes/*/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (32.9KB). Full output saved to: /root/.claude/projects/-work-reading-queue/4bdbe097-b9ce-4411-a9b0-7142f6b88fcf/tool-results/bt8upxu2h.txt

Preview (first 2KB):
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
  "nodes": [
    {
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "ADD",
      "path": "nodes/features/ADD.json",
      "expectedType": "feature"
    },
    {
      "id": "QUEUE",
      "path": "nodes/features/QUEUE.json",
      "expectedType": "feature"
    },
    {
      "id": "REMOVE",
      "path": "nodes/features/REMOVE.json",
      "expectedType": "feature"
    },
    {
      "id": "ACCESS",
      "path": "nodes/features/ACCESS.json",
      "expectedType": "feature"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-LAYOUT",
      "path": "nodes/decisions/DEC-LAYOUT.json",
      "expectedType": "decision"
    },
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json",
      "expectedType": "foundation"
    },
    {
      "id": "DOM-QUEUE",
      "path": "nodes/domains/DOM-QUEUE.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-IDENT",
      "path": "nodes/decisions/DEC-IDENT.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-FIELDS",
      "path": "nodes/decisions/DEC-FIELDS.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-UI",
      "path": "nodes/decisions/DEC-UI.json",
      "expectedType": "decision"
    },
    {
      "id": "POL-A11Y",
      "path": "nodes/policies/POL-A11Y.json",
      "expectedType": "policy"
    },
    {
      "id": "ADD-01",
      "path": "nodes/behaviors/ADD-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ADD-02",
      "path": "nodes/behaviors/ADD-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ADD-03",
      "path": "nodes/behaviors/ADD-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "QUEUE-01",
      "path": "nodes/behaviors/QUEUE-01.json",
      "expectedType": "behavior"
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/reading-queue/specgraph; for f in nodes/{features,foundations,domains,policies,decisions}/*.json; do echo "== $f"; jq -c . $f; done
````
<details><summary>result, 14147 chars</summary>

````
== nodes/features/ACCESS.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ACCESS","type":"feature","title":"Keyboard and appearance","description":"Keyboard shortcut and light/dark appearance.","links":{"contains":["KEY-01","LOOK-01"]}}
== nodes/features/ADD.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ADD","type":"feature","title":"Adding articles","description":"The form that puts an article in the queue.","links":{"contains":["ADD-01","ADD-02","ADD-03"]}}
== nodes/features/APP.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"APP","type":"feature","title":"Reading queue","description":"Single-page app that holds a queue of articles to read. No backend: all data stays in the browser.","links":{"contains":["ADD","QUEUE","REMOVE","ACCESS","FND-APP"]}}
== nodes/features/QUEUE.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"QUEUE","type":"feature","title":"The queue","description":"Listing, read state, summary, filter and persistence.","links":{"contains":["QUEUE-01","QUEUE-02","QUEUE-03","QUEUE-04","QUEUE-05","QUEUE-06","QUEUE-07"]}}
== nodes/features/REMOVE.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"REMOVE","type":"feature","title":"Removing and undo","description":"Removing an entry and taking it back.","links":{"contains":["REMOVE-01","REMOVE-02","REMOVE-03"]}}
== nodes/foundations/FND-APP.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"FND-APP","type":"foundation","title":"Project scaffold, scripts and test harness","statement":"The repository is a Vite React-TypeScript app at its root (index.html, src/, package.json). package.json scripts: \"preview\" = \"vite preview\"; \"build\" = type-check then \"vite build\" into dist/ (a type error fails the build); \"test\" = \"vitest run\"; \"test:e2e\" = \"playwright test\". vite.config sets base: \"./\" so dist/ works from any path. Vitest only collects src/**/*.test.ts(x). Playwright tests live in e2e/*.spec.ts; playwright.config.ts has a webServer that runs \"npm run build && npm run preview -- --port 4173 --strictPort\" with reuseExistingServer: false, so tests always exercise a fresh dist/. The Chromium project sets launchOptions.executablePath to \"/opt/pw-browsers/chromium\" when that file exists (never run \"playwright install\"). Every Playwright test title starts with the id of the behavior it verifies followed by a colon, e.g. \"ADD-01: adds an entry\"; each 
... [11647 more characters]
````
</details>

**6. Bash** 
````
cd /work/reading-queue/specgraph; for f in nodes/behaviors/*.json; do echo "== $f"; jq -c . $f; done
````
<details><summary>result, 14156 chars</summary>

````
== nodes/behaviors/ADD-01.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ADD-01","type":"behavior","title":"Adding a valid article","expectation":"When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).","verification":"npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused","links":{"depends_on":["FND-APP"]}}
== nodes/behaviors/ADD-02.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ADD-02","type":"behavior","title":"Invalid fields are reported next to the field and nothing is added","expectation":"When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.","verification":"npx playwright test -g 'ADD-02:'  # the tests titled 'ADD-02: ...' must assert: submitting an empty form shows all three messages, each referenced by its own input's aria-describedby and in a role=alert element, with aria-invalid and Title focused; a ftp: link and minutes \"0\" and \"1.5\" are rejected; list and summary are unchanged; a corrected resubmit clears the messages and adds","links":{"depends_on":["FND-APP"]}}
== nodes/behaviors/ADD-03.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ADD-03","type":"behavior","title":"An article already queued is refused","expectation":"When the form is submitted with a link that is the same article as an entry in the queue (read or unread, shown by the current filter or not), \"Already in your queue\" is shown at the Link field like any other field error and nothing is added. The check runs whenever the link itself is valid, together with the other field checks. A removed entry is not in the queue, so it
... [11656 more characters]
````
</details>

**7. Bash** 
````
cd /work/reading-queue; for n in ADD-01 QUEUE-02 QUEUE-03 REMOVE-01 REMOVE-02; do echo "=== $n"; ursus context $n | cut -c1-110; done; echo; ursus affected DEC-STORE; for p in 320 noreferrer trim tabindex 'color-scheme' Ctrl reload; do echo "--- $p: $(grep -rliE -- "$p" specgraph/nodes | xargs -n1 basename | tr '\n' ' ')"; done; git status --short
````
<details><summary>result, 8875 chars</summary>

````
=== ADD-01
# ADD-01 [behavior]: Adding a valid article

{
  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields
  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with
}

## Effective constraints (7)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React wit
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with E
- DEC-IDENT (When two links are the same article) [direct]: Two links are the same article when their keys are
- DEC-FIELDS (Field rules and error messages of the add form) [direct]: Title: trimmed; must not be empty; sto
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboa

## Contained in (2)
- ADD (Adding articles) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (2)
- FND-APP (Project scaffold, scripts and test harness) [1 hop(s)]: The repository is a Vite React-TypeScript a
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [2 hop(s)]: The app is React with
=== QUEUE-02
# QUEUE-02 [behavior]: Marking an entry read or unread

{
  "expectation": "When an entry's checkbox is toggled, its read state changes, it moves to its place in the di
  "verification": "npx playwright test -g 'QUEUE-02:'  # the tests titled 'QUEUE-02: ...' must assert: with th
}

## Effective constraints (5)
- DEC-STACK (React, TypeScript, Vite and npm; no other runtime dependencies) [inherited]: The app is React wit
- DEC-LAYOUT (Queue rules are pure functions outside the React components) [inherited]: src/domain/ holds pure
- DOM-QUEUE (Queue model and display order) [inherited]: State is { nextSeq: number, entries: Entry[] } with E
- DEC-UI (Page structure, control types and exact accessible names) [inherited]: One page, top to bottom: h1 "
- POL-A11Y (Keyboard operable, named controls, focus never lost) [inherited]: Everything works with the keyboa

## Contained in (2)
- QUEUE (The queue) [1 hop(s)]
- APP (Reading queue) [2 hop(s)]

## Depends on, transitive (5)
- QUEUE-06 (Choosing All, Unread or Read) [1 hop(s)]: When a filter butto
... [6375 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# ursus-review work log

- **minor**: Tried to apply the weak-verification checks (minimalism.md §2: mutation check, stash check, listing selected tests) to a spec-only graph. There is no code or test to run, and neither the skill nor the docs say how to judge `verification` text that names future tests. Wanted a rule for spec-only reviews (e.g. "every stated property must be named in the assertion list"). Applied that rule myself and said so in the report.
- **minor**: `ursus check --strict`, `lint` and `stats` were all clean, and the skill's checklist has no item for `depends_on` order or for whether a `constrains` edge reaches every node that needs the rule. Wanted both listed. Found them by reading the nodes and running `ursus context` per node.
EOF
cd /work/reading-queue && git status --short && ursus check --strict
````
<details><summary>result, 28 chars</summary>

````
ok: 0 error(s), 0 warning(s)
````
</details>

The work log is written, the repository is unchanged and `check --strict` is still clean. Here is the report.

## Verdict: findings

`ursus check --strict` reports 0 errors, `lint` 0 findings, and the graph is one component. The problems are in content those tools don't check. As there is no code or tests yet, I couldn't run any verification or mutation check. "Not asserted" below means the node's verification text doesn't require it, so a test suite could follow that text and still pass with the rule broken.

### Blocking: the graph would mislead the implementer

| Node | Finding (evidence) | Proposed fix |
|---|---|---|
| **QUEUE-03** | **Persistence is ordered backwards.** It depends on QUEUE-02, but QUEUE-02 must already keep read state across a reload, and QUEUE-04 and REMOVE-01 also require saved data. None of the three depends on QUEUE-03 (`ursus context`). | Narrow QUEUE-03 to "added entries survive a reload" and make it depend on ADD-01. Make QUEUE-02, QUEUE-04 and REMOVE-01 depend on it. |
| **QUEUE-03** | **Persistence is stated repeatedly and checked unevenly.** Its expectation covers read, unread and removal, but its verification only adds and reloads. QUEUE-02, REMOVE-01 and REMOVE-02 restate the saving. | The narrowing above fixes this. Leave the read-state and removal reload checks in the other nodes. |
| **DEC-STORE** | **The storage format doesn't reach the code that changes the queue.** It constrains only QUEUE-03, QUEUE-04 and QUEUE-06. `ursus context` for QUEUE-02, REMOVE-01 and REMOVE-02 doesn't show it. | Also constrain QUEUE-02, REMOVE-01 and REMOVE-02. |

### Blocking: a check would pass with the behavior broken

| Node | Not pinned | Proposed fix |
|---|---|---|
| **POL-A11Y** | The check is the whole Playwright suite. It assumes keyboard-driven flows that most behaviors don't require, and nothing asserts tab order or positive `tabindex`. | Add titled tests for a keyboard-only pass, tab order and visible focus on each control type, and name them in the verification. |
| **DEC-UI** | Also the whole suite. No node asserts no horizontal scrolling at 320px or `rel="noreferrer"`. | Add assertions for both, plus page order. |
| **FND-APP** | `npm ci && npm run build && test -f dist/index.html` passes without the type check, the `test` and `test:e2e` scripts, or `base: "./"`. | Check those explicitly, including that a type error fails the build. |
| **DEC-STACK** | The verification is prose mixed with a command. Strict mode and the committed lockfile aren't checked. | Use a command that checks the dependency list, `strict: true` and the lockfile. |
| **DEC-LAYOUT** | The grep covers only `src/domain`, so a component using `localStorage` passes, against "`src/storage.ts` is the only module". | Also search all of `src/` except `storage.ts` and tests. |
| **DOM-QUEUE** | Keeping the `#fragment` in the stored url and refusing duplicate articles aren't among the listed test assertions. | Add both. |
| **DEC-FIELDS** | "Each accepted and rejected example" gives examples only for minutes. Title trimming isn't asserted anywhere. | Add title and link examples, and an unsafe-integer minutes case. |
| **DEC-IDENT** | No example for differing `user:password@`, `www.` versus none, or several trailing slashes. | Add them to the test list. |
| **DEC-UNDO** | A reload ending the offer, and other adds or toggles leaving it, aren't asserted. | Add them to the REMOVE tests. |
| **ADD-03** | A duplicate being reported together with other field errors isn't asserted. | Submit a duplicate link with an empty title. |
| **KEY-01** | Ctrl, Meta and Alt being excluded isn't asserted. | Assert that each modifier with `/` leaves focus where it was. |
| **LOOK-01** | `color-scheme: light dark` isn't asserted. | Assert the computed `color-scheme` on `:root`. |
| **QUEUE-02** | The "else the last shown entry" focus fallback isn't asserted. | Under Unread, check the last of several entries. |
| **QUEUE-05** | Read entries being left out isn't asserted by its own e2e or unit cases. QUEUE-02 only says the summary is lowered. | Add a unit case with a read entry. |
| **QUEUE-06** | The pressed button keeping focus, and no page reload, aren't asserted. | Assert both. |
| **QUEUE-07** | "The address is left as it is" isn't asserted. | Assert the URL still has `?show=bogus`. |

### Nits
- **ADD-03, ADD-02, QUEUE-01:** they repeat messages or control names from DEC-FIELDS and DEC-UI. This helps testing, but the copies can drift.
- **DOM-QUEUE:** no behavior `implements` it; it applies through `constrains` on APP.
- **APP constraints:** they also reach FND-APP, so the scaffold inherits UI and queue rules.
- **DEC-UNDO:** the title says "where focus goes", but the focus targets are in the REMOVE behaviors.
- **DEC-UNDO:** adding the same article again drops the offer, but ADD-01 doesn't inherit this rule. REMOVE-02 does test it.
- **QUEUE-01:** "`<n> min`" would be better tested with 90, to pin "always in minutes".

The decisions all have real rationales, and I found no decision conflicts. I applied no fixes; the `ursus-author` skill can apply them if you want.

The work log is at `/work/handoff/worklog.md`, with two minor entries about reviewing a spec-only graph.
