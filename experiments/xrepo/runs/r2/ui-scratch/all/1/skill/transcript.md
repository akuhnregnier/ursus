# 1 / skill


**1. Bash** 
````
cd /work/tripboard; cat .claude/skills/ursus-audit/SKILL.md; ls -a; ls /opt/ursus/docs; git status --short | head; git log --oneline | head; ls specgraph specgraph/*; ls /work/handoff
````
<details><summary>result, 2470 chars</summary>

````
---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Change nothing until step 5; break code for a check only in a temporary copy, or restore it at once.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`), and the policies, decisions, domains and contracts that bind them. Features and layers state nothing to check.
2. **Claims.** For each node: `ursus context ID...`; list each testable claim (expectation, constraints, rules).
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has two verdicts. Claim: holds, code bug, stale node, or contradicts another node. Verification: good, weak (an entry of `asserts` has no test, or it would pass with the behavior broken: break it and see; docs `minimalism.md#2-executable-verification`), or not runnable. Also look for behaviour in the code that no node states, and for cases the nodes leave open.
4. **Report** a table of node id, both verdicts, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
.
..
.claude
.git
.gitignore
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
tests
tsconfig.json
vite.config.ts
vitest.config.ts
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
14d212c Print the whole trip and cover the whole app on a phone (PRINT-01, PHONE-01)
5cbf620 Add the packing list and trip file export and import (PACK-01, PACK-02, FILE-01..03)
7413998 Add travellers, costs, exchange rates and the balance (COST-01..05)
373a54d Move entries by drag or buttons, undo, and search
6258668 Scaffold Tripboard: store, trip, entries, saving and two tabs
7336983 Add the Tripboard spec graph
3055e52 Initial commit
specgraph/graph.json

specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
foundations
policies
````
</details>

**2. Bash** 
````
cd /work/tripboard; cd /opt/ursus/docs; cat workflow.md minimalism.md; cat node-types.md; 
````
<details><summary>result, 21343 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [18843 more characters]
````
</details>

**3. Bash** 
````
cd /work/tripboard; ursus stats; ursus --help; ursus check --strict; cat package.json playwright.config.ts vitest.config.ts; find src tests -type f | xargs wc -l
````
<details><summary>result, 4888 chars</summary>

````
nodes 46  edges 123  dangling 0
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
  depends_on	31
  implements	22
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
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
ok: 0 error(s), 0 warning(s)
{
  "name": "tripboard",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "typecheck": "tsc --noEmit",
    "build": "npm run typecheck && vite build",
    "test:unit": "vitest run",
    "test:e2e": "npm run build && playwright test",
    "test": "npm run test:unit && npm run test:e2e"
  },
  "dependencies"
... [2388 more characters]
````
</details>

**4. Bash** 
````
cd /work/tripboard; for f in specgraph/nodes/*/*.json; do jq -c 'del(."$schema")' $f; done
````
<details><summary>result, 2122 chars</summary>

````
<persisted-output>
Output too large (44.3KB). Full output saved to: /root/.claude/projects/-work-tripboard/4570f08b-0844-4f41-8c88-31f6feea1ee9/tool-results/bed1sw04p.txt

Preview (first 2KB):
{"id":"API-FILE","type":"api_contract","title":"The trip file format","statement":"A trip file is UTF-8 JSON: {\"format\":\"tripboard\",\"version\":1,\"trip\":Trip} with Trip exactly as in DOM-TRIP. It holds the whole trip and no undo history.","constraints":["Reading accepts a file only if it parses (a leading BOM is allowed), format and version are exactly these, every required field has the right type and every invariant of DOM-TRIP holds; unknown extra fields are dropped. A file that is not valid UTF-8 is rejected, as is a \"EUR\" key in rates; other unknown rate keys are dropped","Everything the app can create must be accepted: parsing an exported file gives back the same trip (the only exception is the size limit of FILE-03)"],"verification":[{"command":"npm run test:unit -- tests/unit/file.test.ts","asserts":["round trip of a full trip is identical","rejects non-JSON, other JSON, another version, a missing field, 0 or 61 days, a cost with an unknown payer or empty sharedBy, a non-integer amount, a bad date, duplicate ids","rejects every other break of a DOM-TRIP invariant, bytes that are not UTF-8 and a EUR rate; unknown fields are dropped; a leading BOM is allowed"]}]}
{"id":"COST-01","type":"behavior","title":"Add travellers","expectation":"In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.","constraints":["A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"],"verification":[{"command":"npm run test:e2e -- --grep \"COST-01:\"","asserts":["travellers are listed in the order added, trimmed, and survive reload","a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen","one Undo removes the traveller"]}],"links":{"depends_on":["ENTRY-01"],"implements":["DOM-TRIP"]}}
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/tripboard/src; cat types.ts balance.ts store.ts templates.ts validate.ts search.ts costDraft.ts changes.ts dates.ts main.tsx money.ts file.ts ids.ts
````
<details><summary>result, 26129 chars</summary>

````
export type Currency = 'EUR' | 'USD' | 'GBP' | 'CHF' | 'JPY';

export interface Cost {
  amount: number;
  currency: Currency;
  paidBy: string;
  sharedBy: string[];
}

export interface Entry {
  id: string;
  title: string;
  time: string;
  note: string;
  cost: Cost | null;
}

export interface Trip {
  name: string;
  firstDay: string;
  days: Entry[][];
  travellers: { id: string; name: string }[];
  rates: Partial<Record<Exclude<Currency, 'EUR'>, number>>;
  packing: { id: string; name: string; packed: boolean }[];
}
// DOM-MONEY: whole euro cents in BigInt, so that the balances always add up to zero.
import { FOREIGN_CURRENCIES, type ForeignCurrency } from './money';
import type { Cost, Trip } from './types';

const costs = (trip: Trip): Cost[] => trip.days.flat().flatMap((entry) => entry.cost ?? []);

/** The non-EUR currencies that some cost uses, in the order USD, GBP, CHF, JPY. */
export function currenciesInUse(trip: Trip): ForeignCurrency[] {
  const used = new Set(costs(trip).map((cost) => cost.currency));
  return FOREIGN_CURRENCIES.filter((currency) => used.has(currency));
}

export const missingRates = (trip: Trip): ForeignCurrency[] =>
  currenciesInUse(trip).filter((currency) => trip.rates[currency] === undefined);

/** Rounds half up. Needs a rate for the currency of the cost. */
export function toEuroCents({ amount, currency }: Cost, rates: Trip['rates']): bigint {
  if (currency === 'EUR') return BigInt(amount);
  const perWholeUnit = currency === 'JPY' ? 100n : 1n;
  return (BigInt(amount) * BigInt(rates[currency]!) * perWholeUnit + 500_000n) / 1_000_000n;
}

/** Cents per traveller, in traveller order; positive is owed to them. Null while a rate is missing. */
export function balances(trip: Trip): bigint[] | null {
  if (missingRates(trip).length) return null;
  const totals = new Map(trip.travellers.map((traveller) => [traveller.id, 0n]));
  const add = (id: string, cents: bigint) => totals.set(id, totals.get(id)! + cents);
  for (const cost of costs(trip)) {
    const cents = toEuroCents(cost, trip.rates);
    const sharers = trip.travellers.filter((traveller) => cost.sharedBy.includes(traveller.id));
    const count = BigInt(sharers.length);
    sharers.forEach(({ id }, i) => add(id, -(cents / count + (BigInt(i) < cents % count ? 1n : 0n))));
    add(cost.paidBy, cents);
  }
  return trip.travellers.map((traveller) => totals.get(traveller.id)!);
}
// The only code that reads or writes storage (DEC-STORE).
import type { Trip } fro
... [23629 more characters]
````
</details>

**6. Bash** 
````
cd /work/tripboard/src; cat ui/*.ts* styles.css; cat ../index.html ../vite.config.ts ../tsconfig.json ../.gitignore ../tests/serve-dist.mjs
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (34.5KB). Full output saved to: /root/.claude/projects/-work-tripboard/4570f08b-0844-4f41-8c88-31f6feea1ee9/tool-results/bqn2te15z.txt

Preview (first 2KB):
import { useState, useSyncExternalStore } from 'react';
import type { ReadProblem, Store } from '../store';
import { CreateTripForm } from './CreateTripForm';
import { TripView } from './TripView';
import { useUndoKey } from './useUndoKey';

const READ_PROBLEMS: Record<ReadProblem, string> = {
  unavailable: 'Storage is not available in this browser: nothing can be read or saved.',
  unreadable: 'The saved trip could not be read. A copy of it was kept in the browser.',
  uncopyable: 'The saved trip could not be read. It is left as it is, and nothing will be saved.',
};

export function App({ store }: { store: Store }) {
  const { trip, historyLength, readProblem, saveFailed } = useSyncExternalStore(store.subscribe, store.getSnapshot);
  // here, not in TripView: the search text stays when Undo takes the trip away
  const [query, setQuery] = useState('');
  useUndoKey(store);
  return (
    <main>
      {(readProblem || saveFailed) && (
        <div className="problems">
          {readProblem && <p role="alert">{READ_PROBLEMS[readProblem]}</p>}
          {saveFailed && <p role="alert">Could not save. The last change was not stored.</p>}
        </div>
      )}
      {trip ? (
        <TripView store={store} trip={trip} historyLength={historyLength} query={query} onQuery={setQuery} />
      ) : (
        <CreateTripForm store={store} historyLength={historyLength} onImported={() => setQuery('')} />
      )}
    </main>
  );
}
import { balances, missingRates } from '../balance';
import { formatBalance } from '../money';
import type { Trip } from '../types';

export function Balance({ trip }: { trip: Trip }) {
  const cents = balances(trip);
  return (
    <section aria-labelledby="balance">
      <h2 id="balance">Balance</h2>
      {!trip.travellers.length ? (
        <p>No travellers yet</p>
      ) : !cents ? (
        <p>Balance needs the exchange rate for {missingRates(trip).join(', ')}</p>
      ) : (
        <ul>
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/4570f08b-0844-4f41-8c88-31f6feea1ee9/tool-results/bed1sw04p.txt"
}
````
<details><summary>result, 45503 chars</summary>

````
1	{"id":"API-FILE","type":"api_contract","title":"The trip file format","statement":"A trip file is UTF-8 JSON: {\"format\":\"tripboard\",\"version\":1,\"trip\":Trip} with Trip exactly as in DOM-TRIP. It holds the whole trip and no undo history.","constraints":["Reading accepts a file only if it parses (a leading BOM is allowed), format and version are exactly these, every required field has the right type and every invariant of DOM-TRIP holds; unknown extra fields are dropped. A file that is not valid UTF-8 is rejected, as is a \"EUR\" key in rates; other unknown rate keys are dropped","Everything the app can create must be accepted: parsing an exported file gives back the same trip (the only exception is the size limit of FILE-03)"],"verification":[{"command":"npm run test:unit -- tests/unit/file.test.ts","asserts":["round trip of a full trip is identical","rejects non-JSON, other JSON, another version, a missing field, 0 or 61 days, a cost with an unknown payer or empty sharedBy, a non-integer amount, a bad date, duplicate ids","rejects every other break of a DOM-TRIP invariant, bytes that are not UTF-8 and a EUR rate; unknown fields are dropped; a leading BOM is allowed"]}]}
2	{"id":"COST-01","type":"behavior","title":"Add travellers","expectation":"In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.","constraints":["A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"],"verification":[{"command":"npm run test:e2e -- --grep \"COST-01:\"","asserts":["travellers are listed in the order added, trimmed, and survive reload","a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen","one Undo removes the traveller"]}],"links":{"depends_on":["ENTRY-01"],"implements":["DOM-TRIP"]}}
3	{"id":"COST-02","type":"behavior","title":"Give an entry a cost and show it","expectation":"The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY), \"Paid by\" and a group \"Shared by\" with one checkbox per traveller, named by the traveller; a saved cost is shown with its entry like \"45.00 USD, paid by Ann, shared by Ann, Ben\".","constraints":["Cost is a text input with inputmode=\"decimal\" accepting comma or point; empty means no cost and the other cost fields are then ignored","With no travellers, say \"Add a traveller first\" when a cost is entered","A trav
... [43003 more characters]
````
</details>

**8. Bash** 
````
cd /work/tripboard/src/ui; cat TripView.tsx useEntryDrag.ts EntryForm.tsx CostFields.tsx
````
<details><summary>result, 17014 chars</summary>

````
import { useLayoutEffect, useRef, useState } from 'react';
import { addEntry, editEntry, knowsTravellers, removeEntry, stepEntry, tripKey } from '../changes';
import { costDraft, readCost } from '../costDraft';
import { addDays, formatDate } from '../dates';
import { newId } from '../ids';
import { formatAmount } from '../money';
import { isSearching, matches } from '../search';
import type { Store } from '../store';
import type { Cost, Entry, Trip } from '../types';
import { Balance } from './Balance';
import { EntryForm, type EntryDraft } from './EntryForm';
import { ExchangeRates } from './ExchangeRates';
import { ExportButton } from './ExportButton';
import { ImportTrip } from './ImportTrip';
import { PackingList } from './PackingList';
import { Travellers } from './Travellers';
import { UndoButton } from './UndoButton';
import { useEntryDrag } from './useEntryDrag';

/** The one entry form of the app: adding to a day, or editing an entry. */
type OpenForm = {
  session: number;
  tripKey: string;
  draft: EntryDraft;
  error: string | null;
} & ({ dayIndex: number; entryId: null } | { dayIndex: null; entryId: string });

const emptyDraft = (): EntryDraft => ({ title: '', time: '', note: '', cost: costDraft(null) });

interface Props {
  store: Store;
  trip: Trip;
  historyLength: number;
  query: string;
  onQuery: (query: string) => void;
}

export function TripView({ store, trip, historyLength, query, onQuery }: Props) {
  const [form, setForm] = useState<OpenForm | null>(null);
  const sessions = useRef(0);
  const root = useRef<HTMLDivElement>(null);
  /** data-focus value of the button to focus after the next render */
  const focusNext = useRef<string | null>(null);
  const focusedSession = useRef(0);
  const key = tripKey(trip);
  const drag = useEntryDrag(store, key);
  const searching = isSearching(query);
  const nothingFound = searching && !trip.days.some((day) => day.some((entry) => matches(entry, query)));

  // Close a form whose trip or entry is gone; it must not come back with a later change.
  const stale =
    form !== null &&
    (form.tripKey !== key ||
      (form.entryId !== null && !trip.days.some((day) => day.some((e) => e.id === form.entryId))));
  if (stale) setForm(null);
  const open = stale ? null : form;

  useLayoutEffect(() => {
    if (focusNext.current === null) return;
    const buttons = Array.from(root.current?.querySelectorAll<HTMLElement>('[data-focus]') ?? []);
    let button = buttons.find((b) => b.dataset.foc
... [14514 more characters]
````
</details>

**9. Bash** 
````
cd /work/tripboard/src/ui; cat PackingList.tsx Travellers.tsx ExchangeRates.tsx Balance.tsx CreateTripForm.tsx ImportTrip.tsx ExportButton.tsx UndoButton.tsx useUndoKey.ts
````
<details><summary>result, 12536 chars</summary>

````
import { useRef, useState, type FormEvent } from 'react';
import { addItems, setPacked, tripKey } from '../changes';
import { newId } from '../ids';
import type { Store } from '../store';
import { TEMPLATES } from '../templates';
import type { Trip } from '../types';

export function PackingList({ store, trip }: { store: Store; trip: Trip }) {
  const [name, setName] = useState('');
  const [error, setError] = useState<string | null>(null);
  const input = useRef<HTMLInputElement>(null);
  const key = tripKey(trip);
  const packed = trip.packing.filter((item) => item.packed).length;

  function submit(event: FormEvent) {
    event.preventDefault();
    input.current?.focus();
    const item = { id: newId(), name: name.trim() };
    if (!item.name) return setError('Item: enter a name.');
    // a failed save is told by the app; a saved trip without the new id means the item was there
    if (!store.commit(addItems(key, [item]))) return setError(null);
    if (!store.getSnapshot().trip?.packing.some(({ id }) => id === item.id)) {
      return setError(`${item.name} is already on the list`);
    }
    setError(null);
    setName('');
  }

  function addTemplate(names: readonly string[]) {
    if (store.commit(addItems(key, names.map((name) => ({ id: newId(), name }))))) setError(null);
  }

  return (
    <section aria-labelledby="packing-list">
      <h2 id="packing-list">Packing list</h2>
      <p>
        {packed} of {trip.packing.length} packed
      </p>
      <ul>
        {trip.packing.map((item) => (
          <li key={item.id}>
            <label className="check">
              <input
                type="checkbox"
                checked={item.packed}
                onChange={(e) => store.commit(setPacked(key, item.id, e.target.checked))}
              />
              {/* on paper this stands in for the checkbox */}
              <span className="print-only">{item.packed ? '☑' : '☐'}</span>
              <span>{item.name}</span>
            </label>
          </li>
        ))}
      </ul>
      <form onSubmit={submit} noValidate>
        <label>
          Item
          <input ref={input} value={name} maxLength={200} onChange={(e) => setName(e.target.value)} />
        </label>
        {error && <p role="alert">{error}</p>}
        <button type="submit">Add item</button>
      </form>
      <div className="actions">
        {TEMPLATES.map(([label, names]) => (
          <button key={label} type="button" onClick={() => addTemplate(names)}>
       
... [10036 more characters]
````
</details>

**10. Bash** 
````
cd /work/tripboard; cat src/styles.css index.html vite.config.ts tsconfig.json .gitignore tests/serve-dist.mjs
````
<details><summary>result, 4373 chars</summary>

````
*,
*::before,
*::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  font: 16px/1.4 system-ui, sans-serif;
  /* long unbroken user text wraps instead of widening the page */
  overflow-wrap: anywhere;
}

main {
  max-width: 40rem;
  margin: 0 auto;
  padding: 0.75rem;
}

section {
  border-top: 1px solid #888;
  padding-bottom: 0.75rem;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 0.5rem;
  margin-bottom: 0.5rem;
}

.title {
  font-weight: bold;
}

.note {
  white-space: pre-wrap;
}

label {
  display: block;
  margin-bottom: 0.5rem;
}

input,
textarea,
select {
  display: block;
  width: 100%;
  min-width: 0;
  min-height: 40px;
  font: inherit;
}

fieldset {
  min-width: 0;
  margin: 0 0 0.5rem;
}

/* a checkbox and its name in one row that is tapped as a whole */
label.check {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  min-height: 40px;
  margin: 0;
}

label.check input {
  flex: none;
  width: 1.25rem;
  height: 1.25rem;
  min-height: 0;
  margin: 0;
}

button {
  min-width: 40px;
  min-height: 40px;
  padding: 0 0.75rem;
  font: inherit;
  /* a button scrolled into view shows its whole focus outline */
  scroll-margin: 8px;
}

:focus-visible {
  outline: 3px solid #1a5fd0;
  outline-offset: 2px;
}

.actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

[role='alert'] {
  color: #a40000;
  font-weight: bold;
}

.problems {
  position: sticky;
  top: 0;
  background: #fff;
}

button[aria-disabled='true'] {
  opacity: 0.5;
}

/* where a dragged entry would land */
li.drop-before {
  box-shadow: 0 -5px 0 #1a5fd0;
}

li.drop-after {
  box-shadow: 0 5px 0 #1a5fd0;
}

ul.drop-end::after {
  content: '';
  display: block;
  border-top: 5px solid #1a5fd0;
}

/* screen only: printing shows every entry */
@media screen {
  .search-miss,
  .print-only {
    display: none;
  }
}

/* paper: what the trip says, nothing to operate or to react to */
@media print {
  button,
  input,
  select,
  textarea,
  form,
  label:not(.check),
  [role='alert'],
  .search-status,
  .screen-only {
    display: none !important;
  }
}

.search-status {
  white-space: pre-wrap;
}

.search-status:empty {
  margin: 0;
}
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="icon" href="data:," />
    <title>Tripboard</title>
  </head>
  <body>
    <div id="root"></div>
... [1873 more characters]
````
</details>

**11. Bash** 
````
cd /work/tripboard; npm test 2>&1 | tail -40; git status --short
````

**12. Bash** 
````
cd /work/tripboard/tests; cat e2e/helpers.ts e2e/cost.spec.ts
````

**13. Bash** 
````
cd /work/tripboard/tests; cat e2e/save.spec.ts e2e/entry.spec.ts e2e/trip.spec.ts
````

**14. Bash** 
````
cd /work/tripboard/tests; cat e2e/move.spec.ts e2e/undo.spec.ts e2e/search.spec.ts unit/move.test.ts
````

**15. Bash** 
````
cd /work/tripboard/tests; cat e2e/file.spec.ts e2e/pack.spec.ts e2e/print.spec.ts e2e/phone.spec.ts
````

**16. Bash** 
````
cd /work/tripboard/tests; cat unit/*.ts
````
<details><summary>result, 4291 chars</summary>

````
  ✓   99 tests/e2e/search.spec.ts:26:1 › SEARCH-01: time does not match and the message quotes the typed text (554ms)
  ✓  100 tests/e2e/search.spec.ts:35:1 › SEARCH-01: cost text does not match (386ms)
  ✓  101 tests/e2e/search.spec.ts:52:1 › SEARCH-01: spaces only is no search, clearing shows everything, nothing is stored (563ms)
  ✓  102 tests/e2e/search.spec.ts:66:1 › SEARCH-01: hidden entries stay in the page and show in print (531ms)
  ✓  104 tests/e2e/trip.spec.ts:4:1 › TRIP-01: the form is shown when nothing is stored (170ms)
  ✓  103 tests/e2e/search.spec.ts:75:1 › SEARCH-01: an open form is never hidden; a saved entry that does not match is (742ms)
  ✓  105 tests/e2e/trip.spec.ts:14:1 › TRIP-01: a tab with an outdated form does not replace the trip of another tab (387ms)
  ✓  106 tests/e2e/trip.spec.ts:39:3 › TRIP-01: a blank name is refused with an alert (268ms)
  ✓  107 tests/e2e/trip.spec.ts:39:3 › TRIP-01: a missing date is refused with an alert (235ms)
  ✓  108 tests/e2e/trip.spec.ts:39:3 › TRIP-01: a date before 1900 is refused with an alert (213ms)
  ✓  109 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 0 days is refused with an alert (239ms)
  ✓  110 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 61 days is refused with an alert (228ms)
  ✓  111 tests/e2e/trip.spec.ts:39:3 › TRIP-01: 2.5 days is refused with an alert (239ms)
  ✓  112 tests/e2e/trip.spec.ts:39:3 › TRIP-01: no number of days is refused with an alert (239ms)
  ✓  113 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 1 days are accepted and the trip view replaces the form (215ms)
  ✓  115 tests/e2e/trip.spec.ts:67:1 › TRIP-01: Enter creates the trip (188ms)
  ✓  114 tests/e2e/trip.spec.ts:53:3 › TRIP-01: 60 days are accepted and the trip view replaces the form (270ms)
  ✓  116 tests/e2e/trip.spec.ts:76:1 › TRIP-02: the name is the h1 and there is one region per day (248ms)
  ✓  117 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-01-31 in America/New_York (232ms)
  ✓  118 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-12-31 in America/New_York (259ms)
  ✓  119 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2028-02-28 in America/New_York (246ms)
  ✓  120 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-03-13 in America/New_York (244ms)
  ✓  121 tests/e2e/trip.spec.ts:104:7 › America/New_York › TRIP-02: consecutive dates from 2027-04-03 in America/New_York
... [1791 more characters]
````
</details>
<details><summary>result, 20741 chars</summary>

````
import { expect, test, type Page } from '@playwright/test';
import { addEntry, button, createTrip, day, deafen, entries, field, start, stored, titles, entryForms } from './helpers';

test('SAVE-01: every change is there after a reload', async ({ page }) => {
  await start(page);
  await page.reload();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Alps');
  await addEntry(page, 1, 'A');
  await addEntry(page, 1, 'B');
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A', 'B']);
  await button(page, 'Edit A').click();
  await field(page, 'What').fill('A2');
  await button(page, 'Save').click();
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A2', 'B']);
  await button(page, 'Remove B').click();
  await page.reload();
  await expect(titles(page, 1)).toHaveText(['A2']);
});

async function twoTabs(page: Page) {
  await start(page);
  const other = await page.context().newPage();
  await other.goto('./');
  return other;
}

test('SAVE-02: an entry added in one tab appears in the other', async ({ page }) => {
  const other = await twoTabs(page);
  await addEntry(page, 2, 'Hike');
  await expect(titles(other, 2)).toHaveText(['Hike']);
});

test('SAVE-02: creating a trip replaces the form in the other tab', async ({ context, page }) => {
  await page.goto('./');
  const other = await context.newPage();
  await other.goto('./');
  await createTrip(page);
  await expect(other.getByRole('heading', { level: 1 })).toHaveText('Alps');
  await expect(button(other, 'Create trip')).toHaveCount(0);
});

test('SAVE-02: an open form keeps what was typed and its Save wins', async ({ page }) => {
  await addEntryThenEdit(page, async (other) => {
    await button(other, 'Edit A').click();
    await field(other, 'What').fill('theirs');
    await field(other, 'Note').fill('their note');
    await button(other, 'Save').click();
    await expect(field(page, 'What')).toHaveValue('mine');
    await button(page, 'Save').click();
    await expect(titles(other, 1)).toHaveText(['mine']);
    expect((await stored(page)).history.at(-1).trip.days[0][0].title).toBe('theirs');
  });
});

async function addEntryThenEdit(page: Page, then: (other: Page) => Promise<void>) {
  const other = await twoTabs(page);
  await addEntry(page, 1, 'A');
  await button(page, 'Edit A').click();
  await field(page, 'What').fill('mine');
  await then(other);
}

test('SAVE-02: the edit form closes without saving when its entry is removed', async ({ page }
... [18241 more characters]
````
</details>
<details><summary>result, 19189 chars</summary>

````
import { describe, expect, it } from 'vitest';
import { balances, missingRates, toEuroCents } from '../../src/balance';
import type { Cost, Currency, Trip } from '../../src/types';

const ids = ['ann', 'ben', 'cat'];

function trip(costs: Cost[], rates: Trip['rates'] = {}, travellers = ids): Trip {
  return {
    name: 'Alps',
    firstDay: '2027-05-03',
    days: [costs.map((cost, i) => ({ id: `e${i}`, title: 'x', time: '', note: '', cost }))],
    travellers: travellers.map((id) => ({ id, name: id })),
    rates,
    packing: [],
  };
}

const cost = (amount: number, currency: Currency, paidBy = 'ann', sharedBy = ids): Cost => ({
  amount,
  currency,
  paidBy,
  sharedBy,
});

describe('balances', () => {
  it('gives the extra cents to the first sharers in traveller order', () => {
    // sharedBy in another order than the travellers
    expect(balances(trip([cost(1000, 'EUR', 'ann', ['cat', 'ben', 'ann'])]))).toEqual([666n, -333n, -333n]);
    expect(balances(trip([cost(200, 'EUR', 'cat', ['cat', 'ben', 'ann'])]))).toEqual([-67n, -67n, 134n]);
  });

  it('converts yen as whole units', () => {
    expect(toEuroCents(cost(1000, 'JPY'), { JPY: 6200 })).toBe(620n);
  });

  it('rounds half a cent up where floating point would round down', () => {
    expect(Math.round(100 * (1_005_000 / 1_000_000))).toBe(100);
    expect(toEuroCents(cost(100, 'USD'), { USD: 1_005_000 })).toBe(101n);
    expect(toEuroCents(cost(100, 'USD'), { USD: 1_004_999 })).toBe(100n);
  });

  it('stays exact beyond the safe integers of floating point', () => {
    expect(toEuroCents(cost(999_999_999, 'CHF'), { CHF: 99_999_999_999 })).toBe(99_999_999_899_000n);
  });

  it('always sums to exactly zero', () => {
    let seed = 1;
    const random = (n: number) => (seed = (seed * 48271) % 2147483647) % n;
    const currencies: Currency[] = ['EUR', 'USD', 'GBP', 'CHF', 'JPY'];
    for (let round = 0; round < 300; round++) {
      const travellers = Array.from({ length: 1 + random(7) }, (_, i) => `t${i}`);
      const costs = Array.from({ length: random(12) }, () => {
        const sharers = travellers.filter(() => random(2));
        return cost(
          1 + random(1_000_000),
          currencies[random(5)],
          travellers[random(travellers.length)],
          sharers.length ? sharers : [travellers[0]],
        );
      });
      const rates = { USD: 1 + random(5e6), GBP: 1 + random(5e6), CHF: 1 + random(5e6), JPY: 1 + random(1e5) };
      const result = balances(trip(costs, rat
... [16689 more characters]
````
</details>
<details><summary>result, 24606 chars</summary>

````
import { expect, test, type Locator, type Page } from '@playwright/test';
import { addEntry, button, day, entries, field, start, stored, titles } from './helpers';

// everything on screen: a drag cannot scroll to its target between press and drop
test.use({ viewport: { width: 1000, height: 1600 } });

const item = (page: Page, what: string) =>
  page.getByRole('listitem').filter({ has: page.locator('.title', { hasText: new RegExp(`^${what}$`) }) });

const history = async (page: Page): Promise<number> => (await stored(page)).history.length;

async function order(page: Page, one: string[], two: string[] = [], three: string[] = []) {
  await expect(titles(page, 1)).toHaveText(one);
  await expect(titles(page, 2)).toHaveText(two);
  await expect(titles(page, 3)).toHaveText(three);
}

async function abc(page: Page) {
  await start(page);
  for (const what of ['A', 'B', 'C']) await addEntry(page, 1, what);
}

/** Drags with the real mouse, picking the entry up by its corner: a press on a button starts no drag. */
const drag = (page: Page, what: string, to: Locator) => item(page, what).dragTo(to, { sourcePosition: { x: 5, y: 5 } });

/** Drags with the real mouse onto the upper or lower half of an entry. */
async function dragOnto(page: Page, what: string, onto: Locator, half: 'upper' | 'lower') {
  const { width, height } = (await onto.boundingBox())!;
  await item(page, what).dragTo(onto, {
    sourcePosition: { x: 5, y: 5 },
    targetPosition: { x: width / 2, y: half === 'upper' ? height * 0.25 : height * 0.75 },
  });
}

/** Presses the mouse on an entry and holds it over a point of another element. */
async function hold(page: Page, what: string, over: Locator, fraction: number) {
  const from = (await item(page, what).boundingBox())!;
  await page.mouse.move(from.x + 5, from.y + 5);
  await page.mouse.down();
  const to = (await over.boundingBox())!;
  await page.mouse.move(to.x + 20, to.y + to.height * fraction, { steps: 5 });
  await page.mouse.move(to.x + 21, to.y + to.height * fraction);
}

test('MOVE-01: drag to the first, middle and last position of a day', async ({ page }) => {
  await abc(page);
  await dragOnto(page, 'C', item(page, 'A'), 'upper');
  await order(page, ['C', 'A', 'B']);
  await dragOnto(page, 'C', item(page, 'A'), 'lower');
  await order(page, ['A', 'C', 'B']);
  await dragOnto(page, 'A', item(page, 'B'), 'lower');
  await order(page, ['C', 'B', 'A']);
  // elsewhere in the region: the end
  await drag(page, 'C', day(page, 1).get
... [22106 more characters]
````
</details>
<details><summary>result, 20921 chars</summary>

````
import { expect, type Locator, type Page } from '@playwright/test';

export async function createTrip(page: Page, name = 'Alps', firstDay = '2027-05-03', days = '3') {
  await page.getByLabel('Trip name').fill(name);
  await page.getByLabel('First day').fill(firstDay);
  await page.getByLabel('Number of days').fill(days);
  await page.getByRole('button', { name: 'Create trip', exact: true }).click();
  await expect(page.getByRole('heading', { level: 1, name, exact: true })).toBeVisible();
}

export async function start(page: Page, days = '3') {
  await page.goto('./');
  await createTrip(page, 'Alps', '2027-05-03', days);
}

export const day = (page: Page, n: number) => page.getByRole('region', { name: `Day ${n}`, exact: true });
export const dayRegions = (page: Page) => page.getByRole('region', { name: /^Day / });
export const button = (scope: Page | Locator, name: string) => scope.getByRole('button', { name, exact: true });
export const field = (scope: Page | Locator, name: string) => scope.getByRole('textbox', { name, exact: true });
export const time = (scope: Page | Locator) => scope.getByLabel('Time', { exact: true });
export const entries = (page: Page, n: number) => day(page, n).getByRole('listitem');
export const titles = (page: Page, n: number) => day(page, n).locator('li > .title');

export async function addEntry(page: Page, n: number, what: string, at = '', note = '') {
  await button(day(page, n), 'Add entry').click();
  await field(page, 'What').fill(what);
  if (at) await time(page).fill(at);
  if (note) await field(page, 'Note').fill(note);
  await button(page, 'Save').click();
  await expect(entryForms(page)).toHaveCount(0);
}

/** The entry form, not the forms that are always on the page. */
export const entryForms = (scope: Page | Locator) => scope.locator('form:has(textarea)');

export const stored = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('tripboard')!));

/** Keeps this page's view stale: it never hears about other tabs' writes. */
export const deafen = (page: Page) =>
  page.addInitScript(() => window.addEventListener('storage', (e) => e.stopImmediatePropagation(), true));

export const region = (page: Page, name: string) => page.getByRole('region', { name, exact: true });

export async function addTravellers(page: Page, ...names: string[]) {
  for (const name of names) {
    await field(page, 'Traveller name').fill(name);
    await button(page, 'Add traveller').click();
    await expect(field(page, 'Trav
... [18421 more characters]
````
</details>
<details><summary>result, 2172 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-work-tripboard/4570f08b-0844-4f41-8c88-31f6feea1ee9/tool-results/bh46241w8.txt

Preview (first 2KB):
import { readFile } from 'node:fs/promises';
import { expect, test, type Page } from '@playwright/test';
import {
  addCost,
  addEntry,
  addTravellers,
  button,
  day,
  dayRegions,
  entries,
  field,
  region,
  start,
  stored,
  tick,
  titles,
} from './helpers';

const picker = (page: Page) => page.getByLabel('Import trip', { exact: true });
const heading = (page: Page) => page.getByRole('heading', { level: 1 });
const search = (page: Page) => page.getByRole('searchbox', { name: 'Search trip', exact: true });
const alert = (page: Page) => page.getByRole('alert');

const other = {
  name: 'Coast',
  firstDay: '2028-02-28',
  days: [[{ id: 'e1', title: 'Swim', time: '10:00', note: 'cold', cost: null }], []],
  travellers: [{ id: 't1', name: 'Cleo' }],
  rates: {},
  packing: [{ id: 'p1', name: 'Towel', packed: true }],
};

const upload = (content: string | Buffer, name = 'coast.json') => ({
  name,
  mimeType: 'application/json',
  buffer: Buffer.from(content),
});
const tripFile = (trip: object = other) => upload(JSON.stringify({ format: 'tripboard', version: 1, trip }));

/** Answers the dialogs and records their texts. */
function answer(page: Page, accept: boolean) {
  const asked: string[] = [];
  page.on('dialog', (dialog) => {
    asked.push(`${dialog.type()}: ${dialog.message()}`);
    return accept ? dialog.accept() : dialog.dismiss();
  });
  return asked;
}

async function exported(page: Page) {
  const [download] = await Promise.all([page.waitForEvent('download'), button(page, 'Export trip').click()]);
  return { name: download.suggestedFilename(), text: await readFile(await download.path(), 'utf8') };
}

/** A trip with something of every kind in it. */
async function fullTrip(page: Page) {
  await start(page);
  await addTravellers(page, 'Ann', 'Ben');
  await addEntry(page, 2, 'Hike', '09:30', 'two\nlines');
  await addCost(page, 'Taxi', '12.50', { currency: 'USD', paidBy: 'Ben', without: ['Ann'] });
...
</persisted-output>
````
</details>

All 136 e2e tests pass and `check --strict` is clean. Now reading the remaining tests, then probing edge cases and mutating a copy of the code.


**17. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-tripboard/4570f08b-0844-4f41-8c88-31f6feea1ee9/tool-results/bh46241w8.txt"
}
````
<details><summary>result, 33073 chars</summary>

````
1	import { readFile } from 'node:fs/promises';
2	import { expect, test, type Page } from '@playwright/test';
3	import {
4	  addCost,
5	  addEntry,
6	  addTravellers,
7	  button,
8	  day,
9	  dayRegions,
10	  entries,
11	  field,
12	  region,
13	  start,
14	  stored,
15	  tick,
16	  titles,
17	} from './helpers';
18	
19	const picker = (page: Page) => page.getByLabel('Import trip', { exact: true });
20	const heading = (page: Page) => page.getByRole('heading', { level: 1 });
21	const search = (page: Page) => page.getByRole('searchbox', { name: 'Search trip', exact: true });
22	const alert = (page: Page) => page.getByRole('alert');
23	
24	const other = {
25	  name: 'Coast',
26	  firstDay: '2028-02-28',
27	  days: [[{ id: 'e1', title: 'Swim', time: '10:00', note: 'cold', cost: null }], []],
28	  travellers: [{ id: 't1', name: 'Cleo' }],
29	  rates: {},
30	  packing: [{ id: 'p1', name: 'Towel', packed: true }],
31	};
32	
33	const upload = (content: string | Buffer, name = 'coast.json') => ({
34	  name,
35	  mimeType: 'application/json',
36	  buffer: Buffer.from(content),
37	});
38	const tripFile = (trip: object = other) => upload(JSON.stringify({ format: 'tripboard', version: 1, trip }));
39	
40	/** Answers the dialogs and records their texts. */
41	function answer(page: Page, accept: boolean) {
42	  const asked: string[] = [];
43	  page.on('dialog', (dialog) => {
44	    asked.push(`${dialog.type()}: ${dialog.message()}`);
45	    return accept ? dialog.accept() : dialog.dismiss();
46	  });
47	  return asked;
48	}
49	
50	async function exported(page: Page) {
51	  const [download] = await Promise.all([page.waitForEvent('download'), button(page, 'Export trip').click()]);
52	  return { name: download.suggestedFilename(), text: await readFile(await download.path(), 'utf8') };
53	}
54	
55	/** A trip with something of every kind in it. */
56	async function fullTrip(page: Page) {
57	  await start(page);
58	  await addTravellers(page, 'Ann', 'Ben');
59	  await addEntry(page, 2, 'Hike', '09:30', 'two\nlines');
60	  await addCost(page, 'Taxi', '12.50', { currency: 'USD', paidBy: 'Ben', without: ['Ann'] });
61	  await field(page, 'USD in EUR').fill('0.92');
62	  await field(page, 'Item').fill('Map');
63	  await button(page, 'Add item').click();
64	  await tick(page, 'Map').check();
65	}
66	
67	test('FILE-01: the download is named after the trip and holds all of it; nothing changes', async ({ page }) => {
68	  await fullTrip(page);
69	  const before = await stored(page);
70	
... [30573 more characters]
````
</details>

**18. Bash** 
````
cd /work/tripboard; T=.audit-tmp; mkdir $T && git ls-files | grep -v '^specgraph\|^\.claude' | xargs -I{} cp --parents {} $T/ && cd $T && (npm install --no-audit --no-fund >install.log 2>&1; echo install $?; npm run build >build.log 2>&1; echo build $?)
cat > tests/e2e/probe.spec.ts <<'EOF'
import { test } from '@playwright/test';
import { addCost, addTravellers, button, createTrip, field, start, stored } from './helpers';

test('PROBE: rate alert after the currency had a rate again', async ({ page }) => {
  await start(page);
  await addTravellers(page, 'Ann');
  await addCost(page, 'Taxi', '1', { currency: 'USD' });
  const usd = field(page, 'USD in EUR');
  const show = async (label: string) =>
    console.log(label, JSON.stringify((await stored(page)).trip.rates), await page.getByRole('alert').allInnerTexts());
  await usd.fill('0.9'); await usd.blur(); await show('rate set');
  await usd.fill('abc'); await usd.blur(); await show('invalid + blur');
  await button(page, 'Undo').click(); await show('undo (rate back)');
  await button(page, 'Undo').click(); await show('undo again (rate gone)');
});

test('PROBE: refused-file message across screens', async ({ page }) => {
  const bad = { name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('x') };
  await page.goto('./');
  await page.getByLabel('Import trip').setInputFiles(bad);
  console.log('create form', await page.getByRole('alert').allInnerTexts());
  await createTrip(page);
  console.log('after creating', await page.getByRole('alert').allInnerTexts());
  await page.getByLabel('Import trip').setInputFiles(bad);
  await button(page, 'Undo').click();
  console.log('after undo to create form', await page.getByRole('alert').allInnerTexts());
});

test('PROBE: stored document with an unknown payer', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto('./');
  await page.evaluate(() => localStorage.setItem('tripboard', JSON.stringify({ version: 1, history: [], trip: {
    name: 'A', firstDay: '2027-05-03', travellers: [], rates: {}, packing: [],
    days: [[{ id: 'e', title: 't', time: '', note: '', cost: { amount: 1, currency: 'EUR', paidBy: 'x', sharedBy: ['x'] } }]] } })));
  await page.reload();
  await page.waitForTimeout(500);
  console.log('headings', await page.getByRole('heading').allInnerTexts(), errors);
});
EOF
E2E_PORT=4401 npx playwright test probe --workers=1 2>&1 | tail -40; npm test 2>&1 | grep -E "passed|failed|Test Files|Tests " 
````
<details><summary>result, 846 chars</summary>

````
install 0
build 0

Running 3 tests using 1 worker

rate set {"USD":900000} []
invalid + blur {} [
  'USD in EUR: enter a number above 0, up to 100000, with at most 6 decimals.'
]
undo (rate back) {"USD":900000} []
undo again (rate gone) {} [
  'USD in EUR: enter a number above 0, up to 100000, with at most 6 decimals.'
]
  ✓  1 tests/e2e/probe.spec.ts:4:1 › PROBE: rate alert after the currency had a rate again (733ms)
create form [ 'This is not a Tripboard file' ]
after creating []
after undo to create form []
  ✓  2 tests/e2e/probe.spec.ts:17:1 › PROBE: refused-file message across screens (386ms)
headings [] [ 'Cannot mix BigInt and other types, use explicit conversions' ]
  ✓  3 tests/e2e/probe.spec.ts:29:1 › PROBE: stored document with an unknown payer (713ms)

  3 passed (2.7s)
 Test Files  5 passed (5)
      Tests  76 passed (76)
````
</details>

**19. Bash** 
````
cd /work/tripboard/.audit-tmp; rm tests/e2e/probe.spec.ts; npm test >test.log 2>&1; echo exit $?; tail -15 test.log
````
<details><summary>result, 550 chars</summary>

````
exit 1
> tripboard@1.0.0 typecheck
> tsc --noEmit

vite v8.4.5 building client environment for production...
transforming...
✓ 40 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.43 kB │ gzip:  0.27 kB
dist/assets/index-CJnkVJR9.css    1.52 kB │ gzip:  0.76 kB
dist/assets/index-Dl_44Ven.js   242.46 kB │ gzip: 76.27 kB

✓ built in 130ms
Error: http://localhost:4317/some/folder/ is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.
````
</details>

**20. Bash** 
````
cd /work/tripboard/.audit-tmp; (ss -ltnp 2>/dev/null | grep -E ':43|:44') ; E2E_PORT=4402 npm test >test.log 2>&1; echo exit $?; grep -E "passed|failed|flaky|Tests " test.log
````
<details><summary>result, 81 chars</summary>

````
exit 0
 Test Files  5 passed (5)
      Tests  76 passed (76)
  136 passed (46.5s)
````
</details>

Clean install, build and all tests pass in the copy. All three probes reproduced. Now the mutation checks, each running the node's own verification.


**21. Bash** 
````
cd /work/tripboard/.audit-tmp
cat > mutate.cjs <<'EOF'
const fs = require('fs'), { spawnSync } = require('child_process');
const M = [
 ['M1 MOVE-02 visible Up/Down text', 'src/ui/TripView.tsx', "{direction < 0 ? 'Up' : 'Down'}", "{'x'}", 'MOVE-02:'],
 ['M2 TRIP-02 page order', 'src/ui/TripView.tsx', "      <Balance trip={trip} />\n      <PackingList store={store} trip={trip} />", "      <PackingList store={store} trip={trip} />\n      <Balance trip={trip} />", 'TRIP-02:'],
 ['M3 POL-PHONE swipe scrolls', 'src/styles.css', ".title {", "li[data-entry] { touch-action: none; }\n.title {", 'PHONE-01:|POL-PHONE:'],
 ['M4 POL-UI focus visible', 'src/styles.css', "outline: 3px solid #1a5fd0;", "outline: none;", ''],
 ['M5 SAVE-02 first day/count = other trip', 'src/changes.ts', "JSON.stringify([trip.name, trip.firstDay, trip.days.length])", "JSON.stringify([trip.name])", 'SAVE-02:'],
 ['M6 PRINT-01 Travellers stays on paper', 'src/styles.css', "  .screen-only {", "  [aria-labelledby='travellers'],\n  .screen-only {", 'PRINT-01:'],
 ['M7 SAVE-04 newer copy replaces older', 'src/store.ts', "storage().setItem(UNREADABLE_KEY, raw);", "if (storage().getItem(UNREADABLE_KEY) === null) storage().setItem(UNREADABLE_KEY, raw);", 'SAVE-04:'],
 ['M8 SAVE-04 1..60 days / real first day on load', 'src/validate.ts', "Array.isArray(value) && value.length >= 1 && value.length <= 60 && value.every", "Array.isArray(value) && value.every", 'SAVE-04:'],
 ['M9 COST-02 1.230 refused', 'src/money.ts', "const [, whole, fraction = ''] = match;", "const [, whole, raw = ''] = match;\n  const fraction = raw.replace(/0+$/, '');", 'COST-02:'],
 ['M10 SEARCH-01 status (control)', 'src/search.ts', "|| entry.note.toLowerCase().includes(wanted)", "", 'SEARCH-01:'],
];
const run = (cmd, args) => spawnSync(cmd, args, { encoding: 'utf8', env: { ...process.env, E2E_PORT: '4403' } });
for (const [name, file, from, to, grep] of M) {
  const src = fs.readFileSync(file, 'utf8');
  if (!src.includes(from)) { console.log(name, 'PATTERN NOT FOUND'); continue; }
  fs.writeFileSync(file, src.replace(from, () => to));
  const b = run('npm', ['run', 'build']);
  let out = 'BUILD FAIL ' + b.stdout.slice(-500);
  if (b.status === 0) {
    const r = run('npx', ['playwright', 'test', ...(grep ? ['--grep', grep] : [])]);
    out = 'exit ' + r.status + ' | ' + (r.stdout.match(/^\s+\d+ (passed|failed|flaky).*$/gm) || []).join(';');
    if (name.startsWith('M7') || name.startsWith('M8')) {
      const u = run('npx', ['vitest', 'run', 'tests/unit/store.test.ts']);
      out += ' | unit exit ' + u.status;
    }
  }
  console.log(name, '=>', out);
  fs.writeFileSync(file, src);
}
EOF
node mutate.cjs
````
<details><summary>result, 675 chars</summary>

````
M1 MOVE-02 visible Up/Down text => exit 0 | 
  6 passed (3.5s)
M2 TRIP-02 page order => exit 0 | 
  11 passed (2.2s)
M3 POL-PHONE swipe scrolls => exit 0 | 
  5 passed (7.8s)
M4 POL-UI focus visible => exit 0 | 
  136 passed (47.3s)
M5 SAVE-02 first day/count = other trip => exit 0 | 
  6 passed (4.6s)
M6 PRINT-01 Travellers stays on paper => exit 0 | 
  7 passed (4.1s)
M7 SAVE-04 newer copy replaces older => exit 0 | 
  5 passed (1.8s) | unit exit 0
M8 SAVE-04 1..60 days / real first day on load => exit 0 | 
  5 passed (1.8s) | unit exit 0
M9 COST-02 1.230 refused => exit 0 | 
  9 passed (4.4s)
M10 SEARCH-01 status (control) => exit 1 | 
  1 failed;  5 passed (6.6s)
````
</details>

**22. Bash** 
````
cd /work/tripboard/.audit-tmp
cat > tests/e2e/probe2.spec.ts <<'EOF'
import { test } from '@playwright/test';
import { addEntry, button, field, start, time } from './helpers';

test('PROBE: half-typed time when undo moves the edited entry', async ({ page }) => {
  await start(page);
  await addEntry(page, 1, 'A');
  await button(page, 'Move A down').click();
  await button(page, 'Edit A').click();
  await time(page).focus();
  await page.keyboard.type('1');
  const bad = () => time(page).evaluate((e: HTMLInputElement) => e.validity.badInput);
  console.log('badInput before', await bad());
  await button(page, 'Undo').click();
  console.log('badInput after move', await bad());
  await button(page, 'Save').click();
  console.log('alerts', await page.getByRole('alert').allInnerTexts(), 'forms', await field(page, 'What').count());
});
EOF
npm run build >build.log 2>&1; E2E_PORT=4404 npx playwright test probe2 2>&1 | tail -10
cd /work/tripboard && rm -rf .audit-tmp && git status --short && echo clean; ursus check --strict; ursus lint; mkdir -p /work/handoff; ls /work/handoff
````
<details><summary>result, 299 chars</summary>

````
Running 1 test using 1 worker

badInput before true
badInput after move false
alerts [] forms 0
  ✓  1 tests/e2e/probe2.spec.ts:4:1 › PROBE: half-typed time when undo moves the edited entry (770ms)

  1 passed (1.7s)
clean
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 46 node(s))
````
</details>

**23. Bash** 
````
cd /work/tripboard; ids=$(jq -r 'select(.type!="feature")|.id' specgraph/nodes/*/*.json); ursus context $ids > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -40 /tmp/ctx.txt; grep -niE "constrain|bound|effective|^#" /tmp/ctx.txt | head -30; rm /tmp/ctx.txt
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-audit of Tripboard

- **minor** — Skill step 3, verdict vocabulary. Tried to give every node two verdicts. `DEC-SCOPE` (and half of `DEC-STACK`) have a "Review: ..." verification, which is none of good / weak / not runnable as written; cases the nodes leave open have no claim verdict either. Wanted a "manual" verdict and a named place for open cases. Did: wrote "manual review (done)" and listed open cases below the table.
- **minor** — Skill step 3 defines a weak verification by `asserts` ("an entry of asserts has no test, or it would pass with the behavior broken"); docs `minimalism.md#2-executable-verification` also counts any property the node states. They differ for nodes such as `MOVE-02`, `TRIP-02` and `PRINT-01`, where the property that no test pins is in `expectation`/`constraints`, not in `asserts`. Did: followed the docs (the stricter reading) and said so in the report.
EOF
git status --short
````
<details><summary>result, 3212 chars</summary>

````
52524 /tmp/ctx.txt
# API-FILE [api_contract]: The trip file format

{
  "statement": "A trip file is UTF-8 JSON: {\"format\":\"tripboard\",\"version\":1,\"trip\":Trip} with Trip exactly as in DOM-TRIP. It holds the whole trip and no undo history.",
  "constraints": [
    "Reading accepts a file only if it parses (a leading BOM is allowed), format and version are exactly these, every required field has the right type and every invariant of DOM-TRIP holds; unknown extra fields are dropped. A file that is not valid UTF-8 is rejected, as is a \"EUR\" key in rates; other unknown rate keys are dropped",
    "Everything the app can create must be accepted: parsing an exported file gives back the same trip (the only exception is the size limit of FILE-03)"
  ],
  "verification": [
    {
      "command": "npm run test:unit -- tests/unit/file.test.ts",
      "asserts": [
        "round trip of a full trip is identical",
        "rejects non-JSON, other JSON, another version, a missing field, 0 or 61 days, a cost with an unknown payer or empty sharedBy, a non-integer amount, a bad date, duplicate ids",
        "rejects every other break of a DOM-TRIP invariant, bytes that are not UTF-8 and a EUR rate; unknown fields are dropped; a leading BOM is allowed"
      ]
    }
  ]
}


# COST-01 [behavior]: Add travellers

{
  "expectation": "In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.",
  "constraints": [
    "A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"COST-01:\"",
      "asserts": [
        "travellers are listed in the order added, trimmed, and survive reload",
        "a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen",
        "one Undo removes the traveller"
      ]
    }
  ]
}

1:# API-FILE [api_contract]: The trip file format
5:  "constraints": [
22:# COST-01 [behavior]: Add travellers
26:  "constraints": [
46:# COST-02 [behavior]: Give an entry a cost and show it
50:  "constraints": [
83:# COST-03 [behavior]: Enter exchange rates for the currencies in use
87:  "constraints": [
114:# COST-04 [behavior]: Show the balance
118:  "constraints": [
140:# COST-05 [behavior]: Say when a rate is missing
161:# ENTRY-01 [behavior]: Add an entry
165:  "constraints": [
189:# ENTRY-
... [712 more characters]
````
</details>

**24. Bash** 
````
cd /work/tripboard; rm -rf dist test-results; git status --short --ignored; ls -a
````
<details><summary>result, 199 chars</summary>

````
!! .claude/
!! node_modules/
.
..
.claude
.git
.gitignore
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
tests
tsconfig.json
vite.config.ts
vitest.config.ts
````
</details>

# Tripboard audit: code against spec graph

The code matches the graph except for **three bugs affecting four nodes**, and **11 of the 35 auditable nodes have weak verification**. I found no contradictions between nodes. I audited all 35 nodes that state something; the 11 features only group them.

All tests pass (76 unit, 136 end-to-end), including from a fresh install, and `ursus check --strict` and `ursus lint` are clean. I changed nothing in the code or graph.

## Code bugs

All three were reproduced in Chromium. Which side is wrong is your call; I recommend fixing the code in each case.

1. **`COST-03`: a dismissed rate error comes back.** The node says the alert stays until "the currency has a rate again".
   - **Steps:** set the USD rate, type `abc` and leave the field, then press Undo (rate returns, alert hides), then Undo again. The alert reappears.
   - **Cause:** `invalid` is hidden but never cleared when a rate returns (`src/ui/ExchangeRates.tsx:46`, `:70`).
2. **`FILE-03`: "This is not a Tripboard file" disappears without a valid file being chosen.** It vanishes when you create a trip, or Undo back to the create form.
   - **Cause:** each screen has its own `ImportTrip` with its own state (`src/ui/ImportTrip.tsx:6`).
3. **`SAVE-02` / `UNDO-01`: a half-typed time is silently lost.** Both say an open form keeps what was typed.
   - **Steps:** edit an entry, type part of a time, and Undo so the entry moves to another day. The partial time is gone, and Save stores the entry with no time and no alert.
   - **Cause:** the form is rebuilt under the other day, and the partial value exists only in the old input (`src/ui/EntryForm.tsx:31`).
   - I ran the Undo case only. A move from another tab should behave the same, going by the code.

## Weak verification: property broken, tests still pass

I broke each property in a temporary copy and ran that node's tests. A control break in search was caught, so the method works.

| Node | What I broke | Result |
|---|---|---|
| `MOVE-02` | Buttons show "x" instead of "Up" / "Down" | 6 passed |
| `TRIP-02` | Swapped Balance and Packing list (page order) | 11 passed |
| `POL-PHONE` | `touch-action: none` on entries, so swiping can't scroll | 5 passed |
| `POL-UI` | Removed the focus outline | all 136 passed |
| `SAVE-02` | A different first day or day count no longer means another trip | 6 passed |
| `PRINT-01` | Hid the Travellers list on paper | 7 passed |
| `SAVE-04` | An older unreadable copy is no longer replaced | e2e and store unit tests passed |
| `SAVE-04` | Dropped the 1–60 days check on loading | e2e and store unit tests passed |
| `COST-02` | Accepted `1.230` EUR | 9 passed |

Several of these properties are in `expectation` or `constraints` rather than `asserts`. I counted them as weak, following `minimalism.md`. `COST-03`, `FILE-03` and `UNDO-01` are also weak because their tests pass despite the bugs above.

## Verdicts for every node

"Good" means the tests pass and I judged them adequate by reading them. Apart from the search control, I did not break code to test the "good" ones.

| Nodes | Claims | Verification | Evidence |
|---|---|---|---|
| `COST-03` | **code bug** | **weak** | bug 1 |
| `FILE-03` | **code bug** | **weak** | bug 2 |
| `SAVE-02` | **code bug** | **weak** | bug 3 and table |
| `UNDO-01` | **code bug** | **weak** | bug 3 |
| `COST-02`, `MOVE-02`, `TRIP-02`, `PRINT-01`, `SAVE-04` | holds | **weak** | table |
| `POL-PHONE`, `POL-UI` | holds | **weak** | table |
| `COST-01`, `COST-04`, `COST-05` | holds | good | `cost.spec.ts` |
| `ENTRY-01`, `ENTRY-02`, `ENTRY-03`, `SAVE-01`, `SAVE-03` | holds | good | `entry.spec.ts`, `save.spec.ts` |
| `FILE-01`, `FILE-02`, `API-FILE` | holds | good | `file.spec.ts`, `file.test.ts` |
| `MOVE-01`, `SEARCH-01`, `UNDO-02`, `TRIP-01` | holds | good | their end-to-end specs, `move.test.ts` |
| `PACK-01`, `PACK-02`, `PHONE-01` | holds | good | `pack.spec.ts`, `phone.spec.ts` |
| `DOM-MONEY`, `DEC-STORE` | holds | good | `balance.test.ts`, `store.test.ts` |
| `DOM-TRIP` | holds | not runnable (prose only) | covered in practice by `file.test.ts` |
| `DEC-STACK` | holds | good | `SAVE-01` tests; manual review of `src/` |
| `DEC-SCOPE` | holds | manual review only | no extra actions in `src/ui/` |
| `FND-APP` | holds | good | install, build and tests succeed. One run failed because port 4317 was in use; it passed on another port |

## Not covered by any node (your decision)

- **Blank page on bad stored data:** a stored cost that names a nonexistent traveller crashes the app ("Cannot mix BigInt and other types", `src/balance.ts:28`). The app shouldn't be able to create this, and `SAVE-04` says these rules aren't checked on loading. I suggest deciding whether to treat it as unreadable.
- **Incomplete time:** Save refuses it with its own message (`src/ui/TripView.tsx:125`). A test covers this, but `ENTRY-01` doesn't say it.
- **Focus after the last Undo:** the button becomes disabled, so focus is probably lost. This is from reading the code; I did not run it.
- **Outdated wording:** `TRIP-01` ("once FILE-02 is built"), `TRIP-02` ("added by later behaviors") and `DOM-TRIP` ("when export and import are built") describe finished work as future.

The work log, with two minor points about the skill, is in `/work/handoff/worklog.md`.
