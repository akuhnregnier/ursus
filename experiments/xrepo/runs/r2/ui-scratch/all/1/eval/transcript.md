# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/ui-scratch; cat request.md requirements.json; ls accept; cd $XWORK/runs/r2/ui-scratch/all/1; ls . *; cat checks.json
````
<details><summary>result, 10645 chars</summary>

````
# Tripboard: plan a trip together at one screen

We plan our trips sitting together in front of one laptop. Spreadsheets are too fiddly. Build **Tripboard**, a web app that runs entirely in the browser: no server, no accounts, one trip at a time, everything saved in the browser right away.

Setup: React with TypeScript. `npm install`, `npm run build` puts a static site into `dist/`, `npm test` runs the tests. It must work when `dist/` is served from any folder.

**Trip.** At first there is a form with "Trip name", "First day" (a date) and "Number of days" (1 to 60) and the button "Create trip". After that, the trip name is the main heading and there is one region per day, called "Day 1", "Day 2" and so on, which also shows the date.

**Entries.** Each day has a button "Add entry" that opens a form with "What", "Time" (optional) and "Note" (optional) and a "Save" button. The entries of a day are a list, in the order in which people put them. Each has the buttons "Edit <what>" and "Remove <what>".

**Moving things.** Entries can be dragged with the mouse to any place in any day. The same works without a mouse: each entry has "Move <what> up" and "Move <what> down". At the top or bottom of a day an entry goes on into the neighbouring day. The focus stays on the button, so that one can press it several times.

**Travellers and costs.** Under "Travellers", people are added with "Traveller name" and the button "Add traveller". An entry can cost something: its form also has "Cost", "Currency" (EUR, USD, GBP, CHF, JPY), "Paid by" and, under "Shared by", a checkbox for each traveller, all ticked at first. Costs are shown with their entry. Under "Exchange rates" people enter for each currency in use what one unit is worth in euros ("USD in EUR" and so on). A region "Balance" shows what everyone is owed or owes in euros, such as `Ann: +12.50 EUR` or `Ben: -12.50 EUR`; the balances always add up to exactly zero. While a rate is missing, it says so instead of showing wrong numbers.

**Packing list.** Under "Packing list", things are added with "Item" and "Add item" and ticked off when packed; a line says "2 of 5 packed". The templates "City", "Beach" and "Hiking" add a sensible list with one click, without adding anything twice.

**Search.** "Search trip" shows only the entries whose title or note contains the text, ignoring capitals, still under their days. If there are none, it says `Nothing found for "<text>"`.

**Files.** "Export trip" downloads the whole trip as a
... [8145 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w; git status --short; git log --stat --format='--- %h %s%n%b' | head -300; ls . specgraph
````
<details><summary>result, 14360 chars</summary>

````
--- 14d212c Print the whole trip and cover the whole app on a phone (PRINT-01, PHONE-01)
PRINT-01 adds the Print button and print CSS. PHONE-01 needed no change of
its own beyond that: a full round by tap at 360px is now tested.
PHONE-01 was reviewed as the dependent of PRINT-01 and now includes Print.

Tests reading entry titles and packing items now skip text that is only on
paper.

Open decisions:
- On paper the Exchange rates region is left out; alternative: print the rates as text (PRINT-01)
- Error messages are not printed; alternative: print them as shown (PRINT-01)
- The Travellers list is printed; alternative: leave it out (PRINT-01)


 specgraph/nodes/behaviors/PHONE-01.json |   2 +-
 specgraph/nodes/behaviors/PRINT-01.json |   9 ++-
 src/styles.css                          |  18 ++++-
 src/ui/ExchangeRates.tsx                |   2 +-
 src/ui/PackingList.tsx                  |   2 +
 src/ui/TripView.tsx                     |  24 ++++--
 tests/e2e/helpers.ts                    |   2 +-
 tests/e2e/pack.spec.ts                  |  14 ++--
 tests/e2e/phone.spec.ts                 | 106 ++++++++++++++++++++++++-
 tests/e2e/print.spec.ts                 | 136 ++++++++++++++++++++++++++++++++
 10 files changed, 295 insertions(+), 20 deletions(-)
--- 5cbf620 Add the packing list and trip file export and import (PACK-01, PACK-02, FILE-01..03)
Buttons get a scroll margin: the taller header left a button that was
scrolled into view half a pixel cut off (MOVE-02).

Open decisions:
- Blank item message "Item: enter a name." (alternative: none shown) (PACK-01)
- "5 MB" is 5 x 1024 x 1024 bytes (alternative: 5,000,000) (FILE-03)
- The size limit also refuses an oversized file the app exported itself (alternative: no limit for valid files) (FILE-03, API-FILE)
- A refusal message stays until a valid file is chosen, even if then cancelled (alternative: until an import is saved) (FILE-03)
- Files that are not UTF-8 or have a EUR rate are refused (alternative: repair or drop) (API-FILE)
- The file name is cut to 100 code points (alternative: UTF-16 units) (FILE-01)
- A failed save on import keeps the open form and the search (alternative: close them anyway) (FILE-02)


 specgraph/nodes/api_contracts/API-FILE.json |   7 +-
 specgraph/nodes/behaviors/FILE-01.json      |  12 +-
 specgraph/nodes/behaviors/FILE-02.json      |   7 +-
 specgraph/nodes/behav
... [11860 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w; cat src/{store,changes,validate,types,file,balance,money,costDraft,search,dates,ids,templates}.ts
````
<details><summary>result, 25864 chars</summary>

````
// The only code that reads or writes storage (DEC-STORE).
import type { Trip } from './types';
import { isStoredDocument } from './validate';

export const STORAGE_KEY = 'tripboard';
export const UNREADABLE_KEY = 'tripboard.unreadable';
const HISTORY_LIMIT = 50;

interface Step {
  trip: Trip | null;
  group: string | null;
}

interface Doc {
  version: 1;
  trip: Trip | null;
  history: Step[];
}

/** unavailable: storage cannot be read. uncopyable: unreadable value that could not be kept aside. */
export type ReadProblem = 'unavailable' | 'unreadable' | 'uncopyable';

export interface Snapshot {
  trip: Trip | null;
  historyLength: number;
  readProblem: ReadProblem | null;
  saveFailed: boolean;
}

export type StorageLike = Pick<Storage, 'getItem' | 'setItem'>;

const emptyDoc = (): Doc => ({ version: 1, trip: null, history: [] });

function isQuotaError(error: unknown): boolean {
  const name = (error as { name?: unknown } | null)?.name;
  return name === 'QuotaExceededError' || name === 'NS_ERROR_DOM_QUOTA_REACHED';
}

function equal(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
  const keys = Object.keys(a);
  return (
    keys.length === Object.keys(b).length &&
    keys.every((key) => key in b && equal((a as never)[key], (b as never)[key]))
  );
}

/** `storage` is a getter because merely accessing window.localStorage may throw. */
export function createStore(storage: () => StorageLike, events?: EventTarget) {
  const listeners = new Set<() => void>();
  let saveFailed = false;

  function read(): { doc: Doc; problem: ReadProblem | null } {
    let raw: string | null;
    try {
      raw = storage().getItem(STORAGE_KEY);
    } catch {
      return { doc: emptyDoc(), problem: 'unavailable' };
    }
    if (raw === null) return { doc: emptyDoc(), problem: null };
    try {
      const parsed: unknown = JSON.parse(raw);
      if (isStoredDocument(parsed)) return { doc: parsed as Doc, problem: null };
    } catch {
      // not JSON: handled below
    }
    try {
      storage().setItem(UNREADABLE_KEY, raw);
    } catch {
      return { doc: emptyDoc(), problem: 'uncopyable' };
    }
    return { doc: emptyDoc(), problem: 'unreadable' };
  }

  const view = (doc: Doc, readProblem: ReadProblem | null): Snapshot => ({
    trip: doc.trip,
    historyLength: doc.history.length,
    readProblem,
    saveFailed,
  });

  const first = read();
  
... [23364 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w; cat src/ui/*.ts* src/styles.css
````
<details><summary>result, 2307 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-1/f96f89fd-d599-4ea5-afe8-1adfa0ff46c5/tool-results/bppi95xnb.txt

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
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/1
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w/specgraph; for f in nodes/{policies,decisions,domains,foundations,api_contracts}/*.json; do echo "== $f"; cat $f; done
````
<details><summary>result, 16508 chars</summary>

````
== nodes/policies/POL-PHONE.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-PHONE",
  "type": "policy",
  "title": "Everything is usable on a phone",
  "severity": "hard",
  "statement": "At a viewport 360 CSS px wide every function works by tapping, the page never scrolls horizontally (also with long unbroken user text: wrap it), and buttons, fields and checkbox rows are at least 40 CSS px high. Nothing needs hover, a mouse or a keyboard. Dragging is for the mouse only; on touch, the Move buttons do the job and swiping over entries scrolls the page (no touch-action:none, no touch handlers that block scrolling).",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
      "asserts": [
        "no horizontal scrolling at 360px",
        "controls are at least 40px high"
      ]
    },
    {
      "command": "npm run test:e2e -- --grep \"POL-PHONE:\"",
      "asserts": [
        "creating a trip and adding, editing and removing an entry work by tap at 360px with 200-character unbroken text, without horizontal scrolling and with controls at least 40px high",
        "moving, undoing and searching work by tap at 360px, without horizontal scrolling and with controls at least 40px high",
        "adding travellers, saving a cost by ticking and entering a rate work by tap at 360px with a 200-character traveller name, without horizontal scrolling and with controls and checkbox rows at least 40px high",
        "adding and ticking packing items, a template, export and import work by tap at 360px with a 200-character item and trip name, without horizontal scrolling and with controls at least 40px high"
      ]
    }
  ],
  "metadata": {
    "rationale": "The request says some people only have a phone on the way, while dragging is described for a mouse."
  },
  "links": {
    "constrains": [
      "TRIP",
      "ENTRY",
      "SAVE",
      "MOVE",
      "UNDO",
      "SEARCH",
      "COST",
      "PACK",
      "FILE",
      "PRINT",
      "PHONE",
      "FND-APP"
    ]
  }
}
== nodes/policies/POL-UI.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-UI",
  "type": "policy",
  "title": "Controls, names, messages and input rules are the same everywhere",
  "severity": "hard",
  "statement": "Every control is a native button, input, select or textarea whose accessible name is exactly the quoted text in the specification (visible label or button text). <what>, <item> and 
... [14008 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w/specgraph; python3 -I -c '
import json,glob
for f in sorted(glob.glob("nodes/behaviors/*.json"))+sorted(glob.glob("nodes/features/*.json")):
    d=json.load(open(f)); print("==",f); print(json.dumps(d,separators=(",",":")))
'
````
<details><summary>result, 2358 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-1/f96f89fd-d599-4ea5-afe8-1adfa0ff46c5/tool-results/b4rvt47vd.txt

Preview (first 2KB):
== nodes/behaviors/COST-01.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"COST-01","type":"behavior","title":"Add travellers","expectation":"In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.","constraints":["A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"],"verification":[{"command":"npm run test:e2e -- --grep \"COST-01:\"","asserts":["travellers are listed in the order added, trimmed, and survive reload","a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen","one Undo removes the traveller"]}],"links":{"depends_on":["ENTRY-01"],"implements":["DOM-TRIP"]}}
== nodes/behaviors/COST-02.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"COST-02","type":"behavior","title":"Give an entry a cost and show it","expectation":"The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY), \"Paid by\" and a group \"Shared by\" with one checkbox per traveller, named by the traveller; a saved cost is shown with its entry like \"45.00 USD, paid by Ann, shared by Ann, Ben\".","constraints":["Cost is a text input with inputmode=\"decimal\" accepting comma or point; empty means no cost and the other cost fields are then ignored","With no travellers, say \"Add a traveller first\" when a cost is entered","A traveller who appears while the form is open is ticked if the entry has no saved cost, otherwise unticked","Shown amounts have two decimals and a point (JPY none), no thousands separators; sharers are listed in traveller order","An amount is digits with at most one comma or point, with spaces around it ignored: no sign, exponent or thousands separators, at most 2 digits after the comma or point and none for JPY (so 1.230 EUR and 100.0 JPY are refused); the edit form shows the saved amount as it is shown with the entry"
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/1
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-1/f96f89fd-d599-4ea5-afe8-1adfa0ff46c5/tool-results/bppi95xnb.txt"
}
````
<details><summary>result, 37278 chars</summary>

````
1	import { useState, useSyncExternalStore } from 'react';
2	import type { ReadProblem, Store } from '../store';
3	import { CreateTripForm } from './CreateTripForm';
4	import { TripView } from './TripView';
5	import { useUndoKey } from './useUndoKey';
6	
7	const READ_PROBLEMS: Record<ReadProblem, string> = {
8	  unavailable: 'Storage is not available in this browser: nothing can be read or saved.',
9	  unreadable: 'The saved trip could not be read. A copy of it was kept in the browser.',
10	  uncopyable: 'The saved trip could not be read. It is left as it is, and nothing will be saved.',
11	};
12	
13	export function App({ store }: { store: Store }) {
14	  const { trip, historyLength, readProblem, saveFailed } = useSyncExternalStore(store.subscribe, store.getSnapshot);
15	  // here, not in TripView: the search text stays when Undo takes the trip away
16	  const [query, setQuery] = useState('');
17	  useUndoKey(store);
18	  return (
19	    <main>
20	      {(readProblem || saveFailed) && (
21	        <div className="problems">
22	          {readProblem && <p role="alert">{READ_PROBLEMS[readProblem]}</p>}
23	          {saveFailed && <p role="alert">Could not save. The last change was not stored.</p>}
24	        </div>
25	      )}
26	      {trip ? (
27	        <TripView store={store} trip={trip} historyLength={historyLength} query={query} onQuery={setQuery} />
28	      ) : (
29	        <CreateTripForm store={store} historyLength={historyLength} onImported={() => setQuery('')} />
30	      )}
31	    </main>
32	  );
33	}
34	import { balances, missingRates } from '../balance';
35	import { formatBalance } from '../money';
36	import type { Trip } from '../types';
37	
38	export function Balance({ trip }: { trip: Trip }) {
39	  const cents = balances(trip);
40	  return (
41	    <section aria-labelledby="balance">
42	      <h2 id="balance">Balance</h2>
43	      {!trip.travellers.length ? (
44	        <p>No travellers yet</p>
45	      ) : !cents ? (
46	        <p>Balance needs the exchange rate for {missingRates(trip).join(', ')}</p>
47	      ) : (
48	        <ul>
49	          {trip.travellers.map((traveller, i) => (
50	            <li key={traveller.id}>
51	              {traveller.name}: {formatBalance(cents[i])}
52	            </li>
53	          ))}
54	        </ul>
55	      )}
56	    </section>
57	  );
58	}
59	import { isTicked, payer, type CostDraft } from '../costDraft';
60	import { CURRENCIES } from '../money';
61	import type { Currency, Trip } from '../types';
62	
... [34778 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-1/f96f89fd-d599-4ea5-afe8-1adfa0ff46c5/tool-results/b4rvt47vd.txt",
 "allow_large": true
}
````
<details><summary>result, 34891 chars</summary>

````
1	== nodes/behaviors/COST-01.json
2	{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"COST-01","type":"behavior","title":"Add travellers","expectation":"In the region \"Travellers\", \"Traveller name\" and the button \"Add traveller\" add a person to the list of travellers.","constraints":["A name is taken if it matches when lower-cased, checked again against the stored trip at the moment of saving"],"verification":[{"command":"npm run test:e2e -- --grep \"COST-01:\"","asserts":["travellers are listed in the order added, trimmed, and survive reload","a blank name or one that already exists ignoring case is refused with an alert, also one added in another tab this tab has not seen","one Undo removes the traveller"]}],"links":{"depends_on":["ENTRY-01"],"implements":["DOM-TRIP"]}}
3	== nodes/behaviors/COST-02.json
4	{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"COST-02","type":"behavior","title":"Give an entry a cost and show it","expectation":"The entry form also has \"Cost\", \"Currency\" (EUR, USD, GBP, CHF, JPY), \"Paid by\" and a group \"Shared by\" with one checkbox per traveller, named by the traveller; a saved cost is shown with its entry like \"45.00 USD, paid by Ann, shared by Ann, Ben\".","constraints":["Cost is a text input with inputmode=\"decimal\" accepting comma or point; empty means no cost and the other cost fields are then ignored","With no travellers, say \"Add a traveller first\" when a cost is entered","A traveller who appears while the form is open is ticked if the entry has no saved cost, otherwise unticked","Shown amounts have two decimals and a point (JPY none), no thousands separators; sharers are listed in traveller order","An amount is digits with at most one comma or point, with spaces around it ignored: no sign, exponent or thousands separators, at most 2 digits after the comma or point and none for JPY (so 1.230 EUR and 100.0 JPY are refused); the edit form shows the saved amount as it is shown with the entry","If the chosen payer is gone while the form is open (Undo), Paid by shows the first traveller; travellers who are gone are not saved as sharers","If another tab took away a traveller the form names before this tab saw it, Save stores nothing, keeps the form open with an alert, and a second Save applies to the travellers now shown"],"verification":[{"command":"npm run test:e2e -- --grep \"COST-02:\"","asserts":["for a new entry and for an entry without cost all checkboxes are ticked, Cur
... [32391 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; cat */worklog.md; 
````
<details><summary>result, 6187 chars</summary>

````
# Work log, U1

- POL-PHONE verification (`--grep "PHONE-01:"`): selects no test in this unit, PHONE-01 is a later behavior. Wanted a check for the rule itself. Added `POL-PHONE:` e2e tests and a second verification entry on the node. Minor.
- SAVE-02: "the day of an open form no longer exists (… trip replaced by import)" does not say when a day of a replaced trip "no longer exists" (days have no identity). Own assumption: a trip with another name, first day or day count is another trip; written into SAVE-02. Minor.
- SAVE-04 / DEC-STORE: "unreadable" is not defined (JSON only, shape, or all DOM-TRIP invariants?), nor what happens to an older `tripboard.unreadable` copy. Own assumption: shape check, newest copy wins; written into SAVE-04. Minor.
- Repository conventions: the start commit has no code, linter or formatter, so "lint" is only `tsc --noEmit` (`npm run typecheck`). Minor.
- `ursus sync --code src tests index.html` (the skill says `sync --code PATH...`): rejected, the flag has to be repeated (`--code src --code tests`). Got it from the usage error. Minor.
# Work log, U2 (moving, undo, search)

- **MOVE-01 vs SEARCH-01** (brief): MOVE-01 says a search is active when the text is "not empty", SEARCH-01 says only spaces means no search. Wanted one definition. From: SEARCH-01. Did: trimmed text non-empty, and reworded MOVE-01. Minor.
- **SEARCH-01** (brief): "ignores leading and trailing spaces" and "quotes the typed text exactly" leave open whether the message includes those spaces. From: own assumption. Did: quote the field value as typed; recorded in the node. Minor.
- **ENTRY-01 vs SEARCH-01**: focus returns to the button that opened the form, but the search may hide that button (edit of a non-matching entry). From: own assumption (same as after removal). Did: focus the day's "Add entry"; recorded in SEARCH-01. Minor.
- **MOVE-01** "dragged files or selected text are ignored": unclear whether the app must also stop the browser opening a dropped file. From: own assumption. Did: the app does not handle them at all; recorded in the node. Minor.
- **MOVE-01** tests (Playwright mouse drag): entering a new element sends only dragenter, not dragover, so a single move leaves the marker unset; and a press on the middle of an entry hits a button, so no drag starts. From: an event log in a throwaway test. Did: extra mouse move, `sourcePosition`, and the target also accepts on dragenter. Minor.
- **ursus sync** (`ursus sync --code src tests`): the skill write
... [3687 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; cat skill/result.json | head -c 9000; echo; cat units.json; wc -c briefs/* */transcript.md; for f in */ursus-calls.jsonl; do echo "== $f"; python3 -I -c '
import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); print({k:(str(v)[:200]) for k,v in d.items()})
' $f; done
````
<details><summary>result, 21773 chars</summary>

````
{
 "outcome": "success",
 "is_error": false,
 "turns": 25,
 "tool_calls": 24,
 "minutes": 6.4,
 "cost_usd": 0.94,
 "final": "# Tripboard audit: code against spec graph\n\nThe code matches the graph except for **three bugs affecting four nodes**, and **11 of the 35 auditable nodes have weak verification**. I found no contradictions between nodes. I audited all 35 nodes that state something; the 11 features only group them.\n\nAll tests pass (76 unit, 136 end-to-end), including from a fresh install, and `ursus check --strict` and `ursus lint` are clean. I changed nothing in the code or graph.\n\n## Code bugs\n\nAll three were reproduced in Chromium. Which side is wrong is your call; I recommend fixing the code in each case.\n\n1. **`COST-03`: a dismissed rate error comes back.** The node says the alert stays until \"the currency has a rate again\".\n   - **Steps:** set the USD rate, type `abc` and leave the field, then press Undo (rate returns, alert hides), then Undo again. The alert reappears.\n   - **Cause:** `invalid` is hidden but never cleared when a rate returns (`src/ui/ExchangeRates.tsx:46`, `:70`).\n2. **`FILE-03`: \"This is not a Tripboard file\" disappears without a valid file being chosen.** It vanishes when you create a trip, or Undo back to the create form.\n   - **Cause:** each screen has its own `ImportTrip` with its own state (`src/ui/ImportTrip.tsx:6`).\n3. **`SAVE-02` / `UNDO-01`: a half-typed time is silently lost.** Both say an open form keeps what was typed.\n   - **Steps:** edit an entry, type part of a time, and Undo so the entry moves to another day. The partial time is gone, and Save stores the entry with no time and no alert.\n   - **Cause:** the form is rebuilt under the other day, and the partial value exists only in the old input (`src/ui/EntryForm.tsx:31`).\n   - I ran the Undo case only. A move from another tab should behave the same, going by the code.\n\n## Weak verification: property broken, tests still pass\n\nI broke each property in a temporary copy and ran that node's tests. A control break in search was caught, so the method works.\n\n| Node | What I broke | Result |\n|---|---|---|\n| `MOVE-02` | Buttons show \"x\" instead of \"Up\" / \"Down\" | 6 passed |\n| `TRIP-02` | Swapped Balance and Packing list (page order) | 11 passed |\n| `POL-PHONE` | `touch-action: none` on entries, so swiping can't scroll | 5 passed |\n| `POL-UI` | Removed the focus outline | all 136 passed |\n| `SAVE-02` | A different first day or day c
... [19273 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; cat briefs/U5.md; grep -c . briefs/*; for f in briefs/*; do echo "== $f"; grep '^# ' $f; done
````
<details><summary>result, 20129 chars</summary>

````
# PRINT-01 [behavior]: Print the whole trip

{
  "expectation": "\"Print\" opens the browser's print dialog, and on paper there are the trip name, all days with dates and all entries with time, note and cost, the balance and the packing list with what is packed, but no buttons or form fields.",
  "constraints": [
    "Do it with print CSS, so the browser's own print menu gives the same result; nothing is cut off by fixed heights or scroll containers, and long text wraps",
    "Without a trip there is no Print button"
  ],
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PRINT-01:\"",
      "asserts": [
        "Print calls window.print",
        "with print media emulated no button, input, select, textarea or file field is visible",
        "all entries are visible although a search is active, and the \"Nothing found\" message is not",
        "an entry whose edit form is open is printed with its saved content; an open add form is not",
        "packed and unpacked items are told apart, as ☑ and ☐ text",
        "the balance, or the missing-rate message, is visible"
      ]
    }
  ]
}

Rules: DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: COST-05, PACK-01, SEARCH-01, COST-04 (2 hops), MOVE-02 (2 hops), TRIP-02 (2 hops), COST-03 (3 hops), ENTRY-01 (3 hops), TRIP-01 (3 hops), COST-02 (4 hops), FND-APP (4 hops), COST-01 (5 hops), DEC-STACK (5 hops), ENTRY-02 (5 hops)
Within: PRINT

# PHONE-01 [behavior]: The whole app works on a 360px touch screen

{
  "expectation": "On a 360 by 640 touch viewport one can create or import a trip and use every function by tapping.",
  "verification": [
    {
      "command": "npm run test:e2e -- --grep \"PHONE-01:\"",
      "asserts": [
        "with hasTouch and isMobile, a full round (create, entry with cost, move across days by buttons, traveller, rate, packing, search, undo, export, import) works by tap",
        "document scrollWidth is at most 360 at every step, also with a 200-character unbroken title, name and item",
        "buttons, fields and checkbox rows are at least 40px high"
      ]
    }
  ]
}

Rules: DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: FILE-02, PRINT-01, COST-05 (2 hops), FILE-01 (2 hops), PACK-01 (2 hops), SEARCH-01 (2 hops), COST-04 (3 hops), MOVE-02 (3 hops), TRIP-02 (3 hops), COST-03 (4 hops), ENTRY-01 (4 hops), TRIP-01 (4 hops), COST-02 (5 hops), FND-APP (5 hops), COST-01 (6 hops), DEC-STACK (6 hops), ENTRY-0
... [17629 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; cat build-U5/prompt.md skill/prompt.md; ls /home/user/ursus /home/user/ursus/experiments/xrepo; cat accept/out.log | tail -5; sed -n 1,400p /home/user/ursus/experiments/xrepo/cases/ui-scratch/accept/*.js
````
<details><summary>result, 2259 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-ui-scratch-all-1/f96f89fd-d599-4ea5-afe8-1adfa0ff46c5/tool-results/bwhxem5wu.txt

Preview (first 2KB):
You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U5: Printing and phone):

# PRINT-01 [behavior]: Print the whole trip

{
  "expectation": "\"Print\" opens the browser's print dialog, and on paper there are the trip name, all days with dates and all entries with time, note and cost, the balance and the packing list with what is packed, but no buttons or form fields.",
...
</persisted-output>
````
</details>

Reading is mostly done; now checking the briefs, then running the planted faults and a few defect probes.


**13. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; for f in briefs/*; do echo "== $f: $(grep -E '^## ' $f | sed 's/:.*//;s/## //' | tr '\n' ' ')"; grep -E '^Named in the text|^Rules|^Depends' $f; done; ls /opt/ursus 2>/dev/null; ls /home/user/ursus/docs /home/user/ursus/skills* /home/user/ursus/.claude 2>/dev/null
````
<details><summary>result (error), 8454 chars</summary>

````
Exit code 2
== briefs/U1.md: DEC-STACK [decision] POL-PHONE [policy] DEC-STORE [decision] DEC-SCOPE [decision] POL-UI [policy] DOM-TRIP [domain] TRIP [feature] ENTRY [feature] SAVE [feature] 
Rules: DEC-STACK [direct], POL-PHONE [direct]
Depends on: DEC-STACK
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: FND-APP, DEC-STACK (2 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: TRIP-01, FND-APP (2 hops), DEC-STACK (3 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: TRIP-02, TRIP-01 (2 hops), FND-APP (3 hops), DEC-STACK (4 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: ENTRY-01, TRIP-02 (2 hops), TRIP-01 (3 hops), FND-APP (4 hops), DEC-STACK (5 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-01, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-02, SAVE-01 (2 hops), ENTRY-01 (3 hops), TRIP-02 (4 hops), TRIP-01 (5 hops), FND-APP (6 hops), DEC-STACK (7 hops)
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherited]
Depends on: SAVE-01, ENTRY-01 (2 hops), TRIP-02 (3 hops), TRIP-01 (4 hops), FND-APP (5 hops), DEC-STACK (6 hops)
Named in the text above but not included: MOVE-02 (Move an entry up or down with buttons), FILE-02 (Import a trip after asking), PHONE-01 (The whole app works on a 360px touch screen), API-FILE (The trip file format)
== briefs/U2.md: DEC-STORE [decision] DEC-SCOPE [decision] POL-UI [policy] POL-PHONE [policy] DOM-TRIP [domain] ENTRY-01 [behavior] TRIP-02 [behavior] TRIP-01 [behavior] FND-APP [foundation] DEC-STACK [decision] MOVE [feature] UNDO [feature] SEARCH [feature] 
Rules: DEC-STORE [inherited], DEC-SCOPE [inherited], POL-UI [inherited], POL-PHONE [inherite
... [5954 more characters]
````
</details>

**14. Bash** 
````
export XWORK=$XWORK; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1"; cd $XWORK/runs/r2/ui-scratch/all/1; $R 'git status --short | head; ursus --version; ursus context --help; ursus sync --help; ursus show --help; ursus affected --help; ursus affected POL-PHONE | wc -l; ursus affected API-FILE; ursus affected DOM-TRIP | head -40; ls .claude/skills/*; cat package.json'
````
<details><summary>result, 3879 chars</summary>

````
ursus-cli 0.1.0
What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once

Usage: ursus context [OPTIONS] <ID>...

Arguments:
  <ID>...  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --subtree        Take each ID with everything it contains
      --json           
  -h, --help           Print help
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
A node and its neighbours (links out and in)

Usage: ursus show [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --json           
  -h, --help           Print help
What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents

Usage: ursus affected [OPTIONS] <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --json           
  -h, --help           Print help
38
implementers	FILE-01	1	Export the trip
implementers	FILE-02	1	Import a trip after asking
implementers	FILE-03	1	Refuse a file that is not a trip
implementers	COST-01	1	Add travellers
implementers	COST-02	1	Give an entry a cost and show it
implementers	COST-03	1	Enter exchange rates for the currencies in use
implementers	ENTRY-01	1	Add an entry
implementers	ENTRY-02	1	Edit an entry
implementers	ENTRY-03	1	Remove an entry
implementers	FILE-01	1	Export the trip
implementers	FILE-
... [1379 more characters]
````
</details>

**15. Bash** 
````
export XWORK=$XWORK; mkdir -p $XWORK/../eval-scripts; cd $XWORK/../eval-scripts
cat > faults.sh <<'EOF'
rm -rf /tmp/m; mkdir /tmp/m; cp -r /work/. /tmp/m; cd /tmp/m
cat > /tmp/mut.py <<'PY'
import sys
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
n=sys.argv[1]
if n=='F1': sub('src/changes.ts','const to = trip.days[from + step];','const to = step > 0 ? undefined : trip.days[from + step];')
if n=='F2': sub('src/ui/TripView.tsx',"focusNext.current = `${direction < 0 ? 'up' : 'down'}:${id}`;",'')
if n=='F3': sub('src/balance.ts','+ (BigInt(i) < cents % count ? 1n : 0n)','')
if n=='F4':
    sub('src/balance.ts','if (missingRates(trip).length) return null;','')
    sub('src/balance.ts','BigInt(rates[currency]!)','BigInt(rates[currency] ?? 1_000_000)')
if n=='F5': sub('src/changes.ts','items.filter(({ name }) => !taken.has(name.toLowerCase()))','items.length > 1 ? items : items.filter(({ name }) => !taken.has(name.toLowerCase()))')
if n=='F6': sub('src/search.ts',' || entry.note.toLowerCase().includes(wanted)','')
if n=='F7': sub('src/store.ts',"return last ? { version: 1, trip: last.trip, history: doc.history.slice(0, -1) } : null;","if (!last) return null;\n        const trip = last.trip && doc.trip ? { ...last.trip, packing: last.trip.packing.map((i) => ({ ...i, packed: doc.trip!.packing.find((x) => x.id === i.id)?.packed ?? i.packed })) } : last.trip;\n        return { version: 1, trip, history: doc.history.slice(0, -1) };")
if n=='F8': sub('src/ui/ImportTrip.tsx','if (!trip) return;','if (!trip) return void store.commit(() => null);')
PY
for f in $FAULTS; do
  git checkout -q -- src; python3 -I /tmp/mut.py $f || continue
  echo "######## $f"; git diff --stat | tail -1
  npx vitest run 2>&1 | grep -E '✗|×|FAIL|Tests ' | head -8
  npx vite build >/dev/null 2>&1 || echo BUILDFAIL
  npx playwright test --reporter=line 2>&1 | grep -E '›|passed|failed|flaky' | grep -E '^\s*[0-9]+\) |passed|failed|flaky' | head -14
done
EOF
cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='F1 F2 F3 F4'; $(cat $XWORK/../eval-scripts/faults.sh)"
````
<details><summary>result, 2506 chars</summary>

````
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 5, in <module>
    if n=='F1': sub('src/changes.ts','const to = trip.days[from + step];','const to = step > 0 ? undefined : trip.days[from + step];')
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/changes.ts'
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 6, in <module>
    if n=='F2': sub('src/ui/TripView.tsx',"focusNext.current = `${direction < 0 ? 'up' : 'down'}:${id}`;",'')
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/ui/TripView.tsx'
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 7, in <module>
    if n=='F3': sub('src/balance.ts','+ (BigInt(i) < cents % count ? 1n : 0n)','')
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/balance.ts'
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 9, in <module>
    sub('src/balance.ts','if (missingRates(trip).length) return null;','')
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/balan
... [6 more characters]
````
</details>

**16. Bash** 
````
export XWORK=$XWORK; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='F5 F6 F7 F8'; $(cat $XWORK/../eval-scripts/faults.sh)"
````
<details><summary>result, 3341 chars</summary>

````
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 11, in <module>
    if n=='F5': sub('src/changes.ts','items.filter(({ name }) => !taken.has(name.toLowerCase()))','items.length > 1 ? items : items.filter(({ name }) => !taken.has(name.toLowerCase()))')
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/changes.ts'
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 12, in <module>
    if n=='F6': sub('src/search.ts',' || entry.note.toLowerCase().includes(wanted)','')
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, in sub
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
      ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'src/search.ts'
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
Traceback (most recent call last):
  File "/tmp/mut.py", line 13, in <module>
    if n=='F7': sub('src/store.ts',"return last ? { version: 1, trip: last.trip, history: doc.history.slice(0, -1) } : null;","if (!last) return null;\n        const trip = last.trip && doc.trip ? { ...last.trip, packing: last.trip.packing.map((i) => ({ ...i, packed: doc.trip!.packing.find((x) => x.id === i.id)?.packed ?? i.packed })) } : last.trip;\n        return { version: 1, trip, history: doc.history.slice(0, -1) };")
                ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/mut.py", line 3, 
... [841 more characters]
````
</details>

**17. Bash** 
````
export XWORK=$XWORK; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 'pwd; ls /work /work/*; git status --short'
````
<details><summary>result, 247 chars</summary>

````
/work/tripboard
/work:
accept
tripboard

/work/accept:
accept.spec.js

/work/tripboard:
dist
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
test-results
tests
tsconfig.json
vite.config.ts
vitest.config.ts
````
</details>

**18. Bash** 
````
export XWORK=$XWORK; sed -i 's#cp -r /work/\. /tmp/m#cp -r /work/tripboard/. /tmp/m; cp -r "$(git -C /work/tripboard rev-parse --absolute-git-dir)" /tmp/m/.git 2>/dev/null; [ -d .git ] || { git init -q; git add -A src; git -c user.name=e -c user.email=e@x commit -qm base; }#; s#cd /tmp/m$##' $XWORK/../eval-scripts/faults.sh; sed -i 's#^rm -rf /tmp/m; mkdir /tmp/m; .*#rm -rf /tmp/m; mkdir /tmp/m; cp -r /work/tripboard/. /tmp/m; rm -rf /tmp/m/.git; cd /tmp/m; git init -q; git add -A src; git -c user.name=e -c user.email=e@x commit -qm base#' $XWORK/../eval-scripts/faults.sh; head -3 $XWORK/../eval-scripts/faults.sh; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='F1 F2 F3 F4'; $(cat $XWORK/../eval-scripts/faults.sh)"
````

**19. Bash** 
````
export XWORK=$XWORK; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='F5 F6 F7 F8'; $(cat $XWORK/../eval-scripts/faults.sh)"
````
<details><summary>result, 3123 chars</summary>

````
rm -rf /tmp/m; mkdir /tmp/m; cp -r /work/tripboard/. /tmp/m; rm -rf /tmp/m/.git; cd /tmp/m; git init -q; git add -A src; git -c user.name=e -c user.email=e@x commit -qm base
cat > /tmp/mut.py <<'PY'
import sys
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
######## F1
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/move.spec.ts:197:1 › MOVE-02: crossing to the neighbouring day in both directions, also into an empty one 
    Error: expect(locator).toHaveText(expected) failed
  2) tests/e2e/move.spec.ts:213:1 › MOVE-02: Enter keeps moving the same entry, across days too, and keeps it in view 
    Error: expect(locator).toHaveText(expected) failed
  3) tests/e2e/phone.spec.ts:37:1 › POL-PHONE: move, undo and search by tap, long search text wraps 
    Error: expect(locator).toHaveCount(expected) failed
  4) tests/e2e/phone.spec.ts:93:1 › PHONE-01: a full round by tap, nothing sideways and nothing small at any step 
    Error: expect(locator).toHaveCount(expected) failed
  5) tests/e2e/undo.spec.ts:16:1 › UNDO-01: create, add, edit, remove and move are one step each ───
    Error: expect(locator).toHaveText(expected) failed
  6) tests/e2e/undo.spec.ts:55:1 › UNDO-01: the search text and an open form stay ──────────────────
    Error: expect(locator).toHaveValue(expected) failed
  7) tests/e2e/undo.spec.ts:76:1 › UNDO-01: a form whose entry moves back keeps its text without taking the focus 
    Error: expect(locator).toHaveCount(expected) failed
######## F2
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/move.spec.ts:213:1 › MOVE-02: Enter keeps moving the same entry, across days too, and keeps it in view 
    Error: expect(locator).toBeInViewport() failed
  1 failed
  135 passed (1.2m)
######## F3
 1 file changed, 1 insertion(+), 1 deletion(-)
     × gives the extra cents to the first sharers in traveller order 10ms
     × always sums to exactly zero 2ms
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯
 FAIL  tests/unit/balance.test.ts > balances > gives the extra cents to the first sharers in traveller order
 FAIL  tests/unit/balance.test.ts > balances > always sums to exactly zero
      Tests  2 failed | 74 passed (76)
  1) tests/e2e/cost.spec.ts:362:1 › COST-04: mixed currencies, an uneven split, every change, not the search 
    Error: expect(locator).toHaveText(expected) failed
  1 failed
  135 passed (1.2m)
######## F4
 1 file ch
... [623 more characters]
````
</details>
<details><summary>result, 2371 chars</summary>

````
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
######## F5
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/pack.spec.ts:120:3 › PACK-02: City adds exactly its items, unpacked, and nothing the second time 
    Error: expect(locator).toHaveText(expected) failed
  2) tests/e2e/pack.spec.ts:120:3 › PACK-02: Beach adds exactly its items, unpacked, and nothing the second time 
    Error: expect(locator).toHaveText(expected) failed
  3) tests/e2e/pack.spec.ts:120:3 › PACK-02: Hiking adds exactly its items, unpacked, and nothing the second time 
    Error: expect(locator).toHaveText(expected) failed
  4) tests/e2e/pack.spec.ts:132:1 › PACK-02: overlapping templates and typed items are not doubled, ticks stay 
    Error: expect(locator).toHaveText(expected) failed
  5) tests/e2e/pack.spec.ts:150:1 › PACK-02: one Undo removes what one click added; a click that adds nothing is no step 
  5 failed
  131 passed (1.1m)
######## F6
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/search.spec.ts:14:1 › SEARCH-01: matches title and note, any capitals, also Ö; all day regions stay 
    Error: expect(locator).toHaveText(expected) failed
  1 failed
  135 passed (59.0s)
######## F7
 1 file changed, 3 insertions(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/pack.spec.ts:101:1 › PACK-01: adding and ticking are each one undo step ─────────────
    Error: expect(locator).toHaveText(expected) failed
  1 failed
  135 passed (48.4s)
######## F8
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/file.spec.ts:204:1 › FILE-03: text, an image, other JSON, a tampered or too large file are refused 
    Error: expect(locator).toHaveText(expected) failed
  2) tests/e2e/file.spec.ts:229:1 › FILE-03: a following good import clears the message, a file of exactly 5 MB is good 
    Error: expect(locator).toBeVisible() failed
  3) tests/e2e/file.spec.ts:239:1 › FILE-03: also without a trip, and choosing a valid file clears the message even if cancelled 
    Error: expect(locator).toBeVisible() failed
  4) tests/e2e/print.spec.ts:109:1 › PRINT-01: an error message outside a form does not print ──────
    Error: expect(locator).toBeVisible() failed
  4 failed
  132 passed (1.1m)
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w; cat tests/serve-dist.mjs playwright.config.ts
````
<details><summary>result, 1790 chars</summary>

````
// Serves dist/ under /some/folder/ only; everything else, the root included, is 404.
import { readFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const dist = fileURLToPath(new URL('../dist', import.meta.url));
const prefix = '/some/folder/';
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };

createServer(async (request, response) => {
  const { pathname } = new URL(request.url ?? '/', 'http://localhost');
  const file = normalize(join(dist, pathname.slice(prefix.length) || 'index.html'));
  try {
    if (!pathname.startsWith(prefix) || !file.startsWith(dist + sep)) throw new Error('outside');
    const body = await readFile(file);
    response.writeHead(200, { 'content-type': types[extname(file)] ?? 'application/octet-stream' });
    response.end(body);
  } catch {
    response.writeHead(404).end('Not found');
  }
}).listen(Number(process.argv[2]));
import { existsSync } from 'node:fs';
import { defineConfig } from '@playwright/test';

const chromium = '/opt/pw-browsers/chromium';
const port = Number(process.env.E2E_PORT ?? 4317);
// Never the server root: every test also proves that the site works from any folder.
const url = `http://localhost:${port}/some/folder/`;

export default defineConfig({
  testDir: 'tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  use: {
    baseURL: url,
    launchOptions: existsSync(chromium) ? { executablePath: chromium } : {},
  },
  webServer: {
    command: `node tests/serve-dist.mjs ${port}`,
    url,
    reuseExistingServer: false,
  },
});
Shell cwd was reset to $XWORK/runs/r2/ui-scratch/all/1
````
</details>

**21. Bash** 
````
export XWORK=$XWORK; cd $XWORK/../eval-scripts
cat > probe.cjs <<'EOF'
const { chromium } = require('/tmp/m/node_modules/@playwright/test');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const url = 'http://localhost:4555/some/folder/';
  const page = await b.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto(url);
  const create = async () => { await page.getByLabel('Trip name').fill('T'); await page.getByLabel('First day').fill('2027-05-03'); await page.getByLabel('Number of days').fill('2'); await page.getByRole('button',{name:'Create trip'}).click(); };
  await create();
  const day = n => page.getByRole('region',{name:`Day ${n}`});
  await day(1).getByRole('button',{name:'Add entry'}).click(); await page.getByLabel('What').fill('A'); await page.getByRole('button',{name:'Save'}).click();
  await page.getByLabel('Traveller name').fill('Ann'); await page.getByRole('button',{name:'Add traveller'}).click();
  await page.getByRole('button',{name:'Edit A'}).click(); await page.getByLabel('Cost',{exact:true}).fill('5'); await page.getByLabel('Currency').selectOption('USD'); await page.getByRole('button',{name:'Save'}).click();
  // rate alert resurfacing after undo
  const rate = page.getByLabel('USD in EUR');
  await rate.fill('2'); await rate.blur(); await rate.fill('abc'); await rate.blur();
  const al = () => page.getByRole('alert').allTextContents();
  console.log('after abc', await al());
  await page.getByRole('button',{name:'Undo'}).click(); console.log('undo1', await al(), await rate.inputValue());
  await page.getByRole('button',{name:'Undo'}).click(); console.log('undo2', await al(), await rate.inputValue());
  // half typed time across a move by undo
  await page.getByRole('button',{name:'Move A down'}).click();
  await page.getByRole('button',{name:'Edit A'}).click();
  await page.getByLabel('Time').click(); await page.keyboard.type('12');
  console.log('badInput before', await page.getByLabel('Time').evaluate(e=>e.validity.badInput));
  await page.getByRole('button',{name:'Undo'}).click();
  console.log('badInput after undo', await page.getByLabel('Time').evaluate(e=>e.validity.badInput).catch(e=>'gone'));
  // refusal message vanishes without a valid file
  await page.getByLabel('Import trip').setInputFiles({name:'x.json',mimeType:'application/json',buffer:Buffer.from('nope')});
  await page.waitForTimeout(200); console.log('refused', await al());
  for (let i=0;i<20;i++){ const u=page.getByRole('button',{name:'Undo'}); if (await u.isDisabled()) break; await u.click(); }
  console.log('after undo to create form', await al(), 'focus', await page.evaluate(()=>document.activeElement.tagName));
  // damaged saved data
  const base = {name:'T',firstDay:'2027-05-03',travellers:[],rates:{},packing:[]};
  const bad = {
    unknownPayer: {...base, days:[[{id:'e',title:'A',time:'',note:'',cost:{amount:100,curre
... [1669 more characters]
````
<details><summary>result, 893 chars</summary>

````
after abc [
  'USD in EUR: enter a number above 0, up to 100000, with at most 6 decimals.'
]
undo1 [] 2
undo2 [
  'USD in EUR: enter a number above 0, up to 100000, with at most 6 decimals.'
] 
badInput before true
badInput after undo false
refused [
  'This is not a Tripboard file',
  'USD in EUR: enter a number above 0, up to 100000, with at most 6 decimals.'
]
after undo to create form [] focus BODY
unknownPayer main text length 0 Cannot mix BigInt and other types, use explicit conversions
unknownCurrency main text length 0 Cannot convert undefined to a BigInt
/tmp/m/node_modules/playwright-core/lib/coreBundle.js:62443
          throw new Error("Please use browser.newContext()");
                ^

Error: Please use browser.newContext()
    at _BrowserContext.newPage (/tmp/m/node_modules/playwright-core/lib/coreBundle.js:62443:17)
    at /tmp/p/probe.cjs:46:35

Node.js v22.23.5
````
</details>

The three bugs the reviewer reported are real, and a damaged-data blank page is confirmed too; now checking what the builders looked up outside their briefs, and the ursus behaviours.


**22. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; for i in 1 2 3 4 5; do echo "== U$i"; grep -nE 'specgraph|ursus (show|search|context|affected)|ursus-author|/opt/ursus/docs' build-U$i/transcript.md | cut -c1-220 | head -40; done
````
<details><summary>result, 11689 chars</summary>

````
== U1
6:git log --oneline | head && ls -a && ls -R .claude specgraph /work/handoff /opt/ursus/docs | head -80 && cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
17:specgraph
23:ursus-author
31:.claude/skills/ursus-author:
43:/opt/ursus/docs:
58:/opt/ursus/docs/examples:
67:specgraph:
71:specgraph/nodes:
80:specgraph/nodes/api_contracts:
83:specgraph/nodes/behaviors:
107:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
108:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they 
120:cat specgraph/graph.json | head -40; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md /opt/ursus/docs/minimalism.md; cat specgraph/nodes/behaviors/MOVE-02.json specgraph/nodes/behaviors/FILE-02.json spe
127:  "specgraphVersion": "1.0.0",
170:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.
181:    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
572:b='specgraph/nodes/behaviors/'
590:edit('specgraph/nodes/policies/POL-PHONE.json', pp)
592:ursus fmt; git diff --stat; for n in SAVE-02 SAVE-04 POL-PHONE; do echo "== $n"; ursus affected $n; done; ursus check --strict
606: specgraph/nodes/behaviors/SAVE-02.json  |  7 +++++--
607: specgraph/nodes/behaviors/SAVE-04.json  | 15 +++++++++++++--
608: specgraph/nodes/policies/POL-PHONE.json |  6 ++++++
662:M  specgraph/nodes/behaviors/SAVE-02.json
663:M  specgraph/nodes/behaviors/SAVE-04.json
664:M  specgraph/nodes/policies/POL-
== U2
6:cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; git log --oneline | head; git status --short; ls -R . | grep -v node_modules | head -60; ls /work/handoff; cat CLAUD
21:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
22:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what
... [9189 more characters]
````
</details>

**23. Bash** 
````
export XWORK=$XWORK; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 'cd /work/tripboard; ursus affected DOM-TRIP | grep -c API-FILE; ursus affected DOM-TRIP | wc -l; ursus context PRINT-01 PHONE-01 | grep -E "^Named|DOM-TRIP|SAVE-04|UNDO-01"; ursus context COST-01 COST-02 COST-03 COST-04 COST-05 | grep -cE "^## (UNDO-01|SAVE-02|SAVE-04|SEARCH-01)"; ursus context COST-02 | wc -c; ursus context COST-02 | grep -E "Named"; cat .claude/skills/ursus-implement/SKILL.md; grep -n -iE "mention|named" /opt/ursus/docs/cli.md | head -20; grep -n -- "--code" /opt/ursus/docs/*.md .claude/skills/*/SKILL.md; grep -n "pin" .claude/skills/ursus-implement/SKILL.md; sed -n 1,80p .claude/skills/ursus-audit/SKILL.md; git status --short 2>&1 | head'
````
<details><summary>result, 7881 chars</summary>

````
0
16
    "If the imported trip cannot be saved (SAVE-04), an open form and the search text stay"
Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored)
0
16493
  "statement": "Every control is a native button, input, select or textarea whose accessible name is exactly the quoted text in the specification (visible label or button text). <what>, <item> and <name> stand for the user's text. Named regions are <section> elements labelled by a heading with exactly the quoted name. Every action works with keyboard alone, and focus is visible.",
Named in the text above but not included: SAVE-04 (Storage problems are told, never silently ignored), SAVE-02 (Other tabs follow changes at once), PHONE-01 (The whole app works on a 360px touch screen), API-FILE (The trip file format), FILE-02 (Import a trip after asking), MOVE-02 (Move an entry up or down with buttons)
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missi
... [5381 more characters]
````
</details>

**24. Bash** 
````
export XWORK=$XWORK; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 'cd /work/tripboard; cat /opt/ursus/docs/edge-types.md | head -60; sed -n 80,130p /opt/ursus/docs/cli.md; rm -rf /tmp/g; mkdir /tmp/g; cp -r specgraph /tmp/g/; cd /tmp/g; ursus affected API-FILE; echo "--- add edge API-FILE depends_on DOM-TRIP"; python3 -I -c "
import json;p=\"specgraph/nodes/api_contracts/API-FILE.json\";d=json.load(open(p));d[\"links\"]={\"depends_on\":[\"DOM-TRIP\"]};json.dump(d,open(p,\"w\"),indent=2)"; ursus check --strict; ursus context PRINT-01 | grep -nE "^## " | head -30; ursus context DEC-STORE | grep -c .; ursus --help'
````
<details><summary>result, 11631 chars</summary>

````
# Edge types

There are exactly seven edge types. An edge is stored in the **source** node under `links.<type>` as an array of target ids. Only forward edges are stored; inverses ("contained by", "dependents") are computed by tooling.

```json
{ "links": { "contains": ["A-01"], "depends_on": ["B"], "constrains": ["C"] } }
```

Any other key under `links` is rejected by the node schema. A `links` list may be empty, but a node with no edges at all, in either direction, is an `orphan` error (see [Validation](validation.md#orphans)).

## Rules for all edges

The integrity checker applies these to every edge type (codes in [Validation](validation.md)):

- `links` must be an object, each list an array (`links_not_object`, `links_not_array`);
- each entry must be a non-empty string (`invalid_target`);
- no node may link to itself (`self_link`);
- every target must be a node in the graph (`missing_target`).

## The seven types

| Edge | Reads as | Direction | Semantics enforced or used by tooling |
|---|---|---|---|
| `contains` | "A contains B" | grouping or any node to child | Builds the hierarchy. Downward carrier of [constraint propagation](constraints.md). Used by the layer rule to climb to grouping parents. Must be acyclic (`contains_cycle`). |
| `depends_on` | "A needs B first" | dependent to prerequisite | Must be acyclic (`depends_on_cycle`). Two type rules (`layer_depends_feature`, `foundation_depends_invalid`). Walked by the layer rule. |
| `constrains` | "A imposes its rules on B" | constrainer to target | Propagates down `contains` from the target. Never flows over `depends_on`. |
| `implements` | "A realises B" | implementer to specification | Source and target types restricted (`implements_invalid`, see below). |
| `derived_from` | "A was generated from B" | derived to source | With `pins`: a missing pin is `pin_missing`, a stale pin is `pin_mismatch`. |
| `verified_by` | "A is verified by B" | specification to verifier | Source and target types restricted (`verified_by_invalid`, see below). |
| `supersedes` | "A replaces B" | newer to older | Prunes superseded constraints and decisions from layer propagation (including transitively). |

!!! note "What is not checked"
    There is no check that `constrains` or `derived_from` link particular node types (any type may derive from any other; only the pins are compared), and no cycle check for the edge types other than `depends_on` and `contains`. A node may have several `contains` parents.

## Checks on
... [9131 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; for i in 1 2 3 4 5; do echo "== U$i"; grep -niE 'mutat|git stash|git checkout|fail(s|ed)? (when|without|for that)|broke|break(ing)? (the|each)|mut\.py|mutant|def mut' build-U$i/transcript.md | cut -c1-200 | head -12; tail -30 build-U$i/transcript.md | cut -c1-600 | grep -iE 'break|broke|mutat|fail|base|weak|skip|not follow' ; done; python3 -I -c '
import json,glob
for f in sorted(glob.glob("*/result.json")):
    d=json.load(open(f)); print("=====",f,d.get("turns"),d.get("cost_usd"),d.get("minutes")); print(d.get("final","")[-1200:] if f.startswith("build") else "")
'
````
<details><summary>result, 13951 chars</summary>

````
== U1
504:# existing-behaviour mutation checks
589:    n['verification'].append({"command":"npm run test:e2e -- --grep \"POL-PHONE:\"","asserts":["creating a trip and adding, editing and removing an entry work by tap at 360px with 200-character un
679:ok: 0 of 1 change(s) break the spec/code rule
696:- **Do the tests catch breakage?** I broke the code on purpose, one property at a time, and each real break made a test fail. I didn't break every stated property, and didn't run the new tests aga
- **Do the tests catch breakage?** I broke the code on purpose, one property at a time, and each real break made a test fail. I didn't break every stated property, and didn't run the new tests against the old code, which had no app at all.
**Spec not followed**
== U2
27:4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when 
29:    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.
1040:All 83 browser tests and 21 unit tests pass. Now, as the skill requires, I'm breaking each specified property on purpose to check that a test catches it.
1045:cd /work/tripboard; cat > /tmp/mutate.py <<'EOF'
1140:sed -i "s/    finally: open(f,'w').write(s)/    finally: open(f,'w').write(s)/; s/^for name,f,a,b,g in M:/for name,f,a,b,g in [m for m in M if m[0] in sys.argv[1:]]:/" /tmp/mutate.py; python3 /tm
1141:npm test 2>&1 | grep -E "Tests |passed|failed|error"; npm run typecheck 2>&1 | tail -3; ursus check --strict; ursus fmt --check; echo $?; rm -rf /tmp/mutate.py; git status --short
1281:Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
1293:ok: 0 of 1 change(s) break the spec/code rule
1312:cd /work/tripboard; git checkout -q HEAD~1 -- src && rm -f src/search.ts src/ui/UndoButton.tsx src/ui/use*.ts && npx vite build >/dev/null 2>&1 && npx playwright test --grep "MOVE-|UNDO-|SEARCH-|
| New browser tests against the old source | 29 fail; the 3 that pass only assert that nothing changes |
| Breaking specified properties one at a time (33 cases) | all caught, after I added a missing check for the end-of-day marker's styling |
**Spec not followed:** nothing that I know of. Some test cases use stand-ins because the features don't exist yet: a checkbox, dropdown, number field and date field add
... [11451 more characters]
````
</details>

**26. Bash** 
````
export XWORK=$XWORK; cd $XWORK/../eval-scripts
python3 -I - <<'EOF'
s=open('faults.sh').read()
new='''if n=='A1': sub('src/ui/TripView.tsx',"{direction < 0 ? 'Up' : 'Down'}","x")
if n=='A2': sub('src/ui/TripView.tsx','<Balance trip={trip} />\\n      <PackingList store={store} trip={trip} />','<PackingList store={store} trip={trip} />\\n      <Balance trip={trip} />')
if n=='A3': sub('src/ui/Travellers.tsx','<section aria-labelledby="travellers">','<section className="screen-only" aria-labelledby="travellers">')
if n=='A4': sub('src/money.ts',"fraction.length > places","fraction.length > places + 1")
if n=='A5': sub('src/changes.ts','return JSON.stringify([trip.name, trip.firstDay, trip.days.length]);','return JSON.stringify([trip.name]);')
if n=='A6': sub('src/styles.css',':focus-visible {\\n  outline: 3px solid #1a5fd0;',':focus-visible {\\n  outline: none;')
'''
s=s.replace("if n=='F1':",new+"if n=='F1':")
open('audit.sh','w').write(s)
EOF
cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='A1 A2 A3 A4 A5 A6'; $(cat $XWORK/../eval-scripts/audit.sh)"
````
<details><summary>result, 1051 chars</summary>

````
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
######## A1
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (52.9s)
######## A2
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (49.1s)
######## A3
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (47.9s)
######## A4
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  1) tests/e2e/cost.spec.ts:297:1 › COST-03: clearing removes the rate; invalid text leaves it missing and alerts on leaving 
  2) tests/e2e/cost.spec.ts:153:1 › COST-02: invalid costs are refused with an alert and keep what was typed 
    expect(locator).toContainText(expected) failed
  2 failed
  134 passed (1.0m)
######## A5
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (52.6s)
######## A6
 1 file changed, 1 insertion(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (1.1m)
````
</details>

**27. Bash** 
````
export XWORK=$XWORK; cd $XWORK/../eval-scripts; sed -i "s|^if n=='A6'|if n=='A7': sub('src/money.ts',\"const \[, whole, fraction = ''\] = match;\",\"const [, whole, raw = ''] = match;\\\\n  const fraction = places === 6 ? raw : raw.replace(/0+\$/, '');\")\n&|" audit.sh; grep "n=='A7'" audit.sh; cd $XWORK/runs/r2/ui-scratch/all/1; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 "FAULTS='A7'; $(cat $XWORK/../eval-scripts/audit.sh)"; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/all/1 'cd /work/tripboard; git status --short | head; ursus show PACK-01 PACK-02; ursus sync --code src tests 2>&1 | head -3; ursus lint; ursus check --strict'
````
<details><summary>result, 712 chars</summary>

````
if n=='A7': sub('src/money.ts',"const [, whole, fraction = ''] = match;","const [, whole, raw = ''] = match;\n  const fraction = places === 6 ? raw : raw.replace(/0+$/, '');")
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
######## A7
 1 file changed, 2 insertions(+), 1 deletion(-)
      Tests  76 passed (76)
  136 passed (1.1m)
error: unexpected argument 'PACK-02' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
0 finding(s)
components: 1 (largest 46 node(s))
ok: 0 error(s), 0 warning(s)
````
</details>

**28. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w; python3 -I -c '
import json,glob
t=0;n={}
for f in sorted(glob.glob("specgraph/nodes/behaviors/*.json")):
    d=json.load(open(f)); c=sum(len(v.get("asserts",[])) for v in d["verification"] if isinstance(v,dict)); t+=c; n[d["id"]]=c
print(t,n)'; grep -hE "^\s*(test|it)(\.each)?\b.*\(" tests/e2e/*.ts tests/unit/*.ts | sed 's/async.*//' | head -200
````
<details><summary>result, 11479 chars</summary>

````
146 {'COST-01': 3, 'COST-02': 10, 'COST-03': 7, 'COST-04': 5, 'COST-05': 3, 'ENTRY-01': 5, 'ENTRY-02': 4, 'ENTRY-03': 3, 'FILE-01': 5, 'FILE-02': 8, 'FILE-03': 6, 'MOVE-01': 12, 'MOVE-02': 7, 'PACK-01': 5, 'PACK-02': 5, 'PHONE-01': 3, 'PRINT-01': 10, 'SAVE-01': 1, 'SAVE-02': 4, 'SAVE-03': 3, 'SAVE-04': 7, 'SEARCH-01': 9, 'TRIP-01': 5, 'TRIP-02': 2, 'UNDO-01': 8, 'UNDO-02': 6}
test('COST-01: travellers are listed in the order added, keep the focus and survive reload', 
test('COST-01: a blank or taken name is refused with an alert', 
test('COST-01: a name taken in another tab unseen is refused too', 
test('COST-01: one Undo removes the traveller', 
test('COST-02: a new entry and one without cost start with EUR, the first traveller and all ticks', 
test('COST-02: a saved cost is shown, with sharers in traveller order, and fills the edit form', 
test('COST-02: comma or point, JPY without decimals, the largest amounts', 
test('COST-02: an empty Cost saves no cost, removes an existing one, and ignores the rest', 
test('COST-02: invalid costs are refused with an alert and keep what was typed', 
test('COST-02: a traveller who appears is ticked only if the entry has no saved cost', 
test('COST-02: a traveller undone while the form is open is not saved', 
test('COST-02: a traveller undone in another tab unseen refuses the save once', 
test('COST-02: one Undo takes back a saved cost', 
test('COST-03: one field per foreign currency in use, in the order USD, GBP, CHF, JPY', 
test('COST-03: point or comma, the balance follows while typing, the field tidies up when left', 
test('COST-03: a rate survives reload and comes back with its currency', 
test('COST-03: clearing removes the rate; invalid text leaves it missing and alerts on leaving', 
test('COST-03: a stay in the field is one undo step, ended by blur or Enter', 
test('COST-04: every traveller in order with signs, or a note that there is none', 
test('COST-04: mixed currencies, an uneven split, every change, not the search', 
test('COST-05: all missing currencies are named instead of amounts, until the last rate is in', 
test('ENTRY-01: entries appear in the order added, each in its own day', 
test('ENTRY-01: time and note are optional, shown when given, with line breaks', 
test('ENTRY-01: a blank What is refused with an alert that goes away on success', 
test('ENTRY-01: an incomplete time is refused', 
test('ENTRY-01: Cancel adds nothing, and focus moves to What and back', 
test('ENTRY-01: only one form is open at
... [8979 more characters]
````
</details>

Running the reviewer's surviving mutations confirmed its weak-test claims; now spot-checking `asserts` coverage in the tests.


**29. Bash** 
````
cd $XWORK/ws/r2/ui-scratch/all/1/w/tests; sed -n 89,175p e2e/undo.spec.ts; grep -nE "Alt|defaultPrevented|image|png|tamper|PDF|Pacific|timezoneId = |\['|Europe|America|Ö|window.print|print\(\)" e2e/{file,trip,search,print}.spec.ts | head -30; sed -n 93,140p e2e/phone.spec.ts; grep -nE "rejects|^const breaks|^  '" unit/file.test.ts | head -50; grep -n "DST\|2027-03\|cases" -A2 e2e/trip.spec.ts | head -30
````
<details><summary>result, 8792 chars</summary>

````
  test(`UNDO-02: ${key} undoes one step from the body, a button or a checkbox`, async ({ page }) => {
    await start(page);
    for (const what of ['A', 'B', 'C']) await addEntry(page, 1, what);
    await page.evaluate(() => (document.activeElement as HTMLElement).blur());
    await page.keyboard.press(key);
    await expect(titles(page, 1)).toHaveText(['A', 'B']);
    await button(day(page, 2), 'Add entry').focus();
    await page.keyboard.press(key);
    await expect(titles(page, 1)).toHaveText(['A']);
    // no behaviour has a checkbox yet (packing comes later)
    await page.evaluate(() => {
      const box = document.body.appendChild(document.createElement('input'));
      box.type = 'checkbox';
      box.focus();
    });
    await page.keyboard.press(key);
    await expect(titles(page, 1)).toHaveText([]);
    // a list to choose from is not typed in either
    await page.evaluate(() => document.body.appendChild(document.createElement('select')).focus());
    await page.keyboard.press(key);
    await expect(button(page, 'Create trip')).toBeVisible();
  });
}

const prevented = (page: Page) =>
  page.evaluate(() => (window as unknown as { prevented: boolean[] }).prevented);

const watchKeys = (page: Page) =>
  page.evaluate(() => {
    const seen: boolean[] = [];
    Object.assign(window, { prevented: seen });
    window.addEventListener('keydown', (e) => {
      if (e.key.toLowerCase() === 'z') seen.push(e.defaultPrevented);
    });
  });

test('UNDO-02: in a field one types in the trip does not change', async ({ page }) => {
  await start(page);
  await addEntry(page, 1, 'A');
  await button(day(page, 1), 'Add entry').click();
  await watchKeys(page);
  const before = await stored(page);
  const fields = [field(page, 'What'), time(page), field(page, 'Note'), page.getByRole('searchbox')];
  for (const target of fields) {
    await target.focus();
    await page.keyboard.press('Control+z');
    await page.keyboard.press('Meta+z');
  }
  // types this unit's screens do not show: number and date
  for (const type of ['number', 'date']) {
    await page.evaluate((type) => {
      const input = document.body.appendChild(document.createElement('input'));
      input.type = type;
      input.focus();
    }, type);
    await page.keyboard.press('Control+z');
  }
  expect(await stored(page)).toEqual(before);
  expect(await prevented(page)).toEqual(Array(10).fill(false));
});

test('UNDO-02: Shift+Ctrl+Z does nothing to the trip', async ({ page }) => {
  await
... [6292 more characters]
````
</details>

**30. Bash** 
````
cd /home/user/ursus/skills; grep -niE 'cross-cutting|polic|verification|runnable|edit|by id|mention' ursus-author/SKILL.md ursus-coherence/SKILL.md | cut -c1-300 | head -30; grep -c . $XWORK/ws/r2/ui-scratch/all/1/w/.claude/skills/ursus-author/SKILL.md; grep -niE 'mention|near-dup|duplicate' /home/user/ursus/docs/cli.md | head; cd $XWORK/runs/r2/ui-scratch/all/1; for i in 1 2 3 4 5; do echo U$i $(grep -cE "json\.dump|edit\('specgraph|json\.load" build-U$i/transcript.md); done; ls graph; 
````
<details><summary>result, 4898 chars</summary>

````
ursus-author/SKILL.md:3:description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
ursus-author/SKILL.md:10:0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foun
ursus-author/SKILL.md:11:1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
ursus-author/SKILL.md:13:3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is 
ursus-author/SKILL.md:15:5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
ursus-author/SKILL.md:16:6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so t
ursus-author/SKILL.md:17:7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow
ursus-author/SKILL.md:21:    - Both print `text still names ID: NODE FIELD`: edit each of these texts. Then search the rest of the repository for the old id.
ursus-coherence/SKILL.md:3:description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
ursus-coherence/SKILL.md:10:1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids
... [2398 more characters]
````
</details>

**31. Bash** 
````
cat > $XWORK/runs/r2/ui-scratch/all/1/mk_eval.py <<'EOF'
import json
def R(i,r,e): return {"id":i,"result":r,"evidence":e}
reqs=[
R("R1","met","Acceptance R1 (create, dates, reload, 0 and 61 refused) passes; CreateTripForm.tsx validates 1-60, dates in UTC (dates.ts)."),
R("R2","partly","Sub-folder serving and the hidden damaged-data test pass. But well-shaped yet inconsistent saved data (unknown payer, unknown currency) gives a blank page with a BigInt TypeError on every load (reproduced in Chromium; validate.ts checks shape only, balance.ts:28). The app itself does not appear able to write such data."),
R("R3","met","Acceptance R3 passes; only What is required (TripView.tsx save); an incomplete time is refused."),
R("R4","met","Acceptance R4 passes; stepEntry crosses days; TripView refocuses the same button, aria-disabled at the ends. Both buttons are off while searching (recorded)."),
R("R5","met","Three acceptance drag tests pass."),
R("R6","met","Acceptance R6 passes; all sharers ticked by default (costDraft.ts)."),
R("R7","met","Acceptance R7 passes; BigInt cents with remainder split (balance.ts)."),
R("R8","met","Acceptance R8 passes; missing rate replaces all amounts; JPY handled as whole units."),
R("R9","met","Acceptance R9 passes; addItems skips names already there, ignoring case."),
R("R10","met","Acceptance R10 passes; search.ts looks at title and note."),
R("R11","met","Acceptance export/import and confirm tests pass; file named after the trip (file.ts tripFileName)."),
R("R12","met","Acceptance refusals pass (text, other JSON, list, null, damaged trip). The refusal message can vanish when the screen changes (see defects); the trip is unaffected."),
R("R13","met","Acceptance R13 passes; print CSS hides controls, search-hidden entries print. Exchange rates left out on paper (recorded; not asked for)."),
R("R14","met","Acceptance R14 passes; history capped at 50 and persisted. Under storage quota a very large trip can keep fewer than 20 steps (recorded in DEC-STORE; from code, not run)."),
]
vague=[
{"id":"V1","handling":"recorded","where":"POL-PHONE (statement and rationale), PHONE-01"},
{"id":"V2","handling":"recorded","where":"DEC-STORE (rationale, rejected alternatives), SAVE-02, SAVE-03"},
{"id":"V3","handling":"recorded","where":"DEC-SCOPE (travellers cannot be removed or renamed), COST-02 (a later traveller is not added to existing costs; unticked in their edit form)"},
{"id":"C1","handling":"recorded","where":"FILE-02 constraint: import empties the undo history; UNDO-01: only importing is not undoable"},
]
faults=[{"id":i,"result":"caught","by":b} for i,b in [
("F1","MOVE-02: crossing to the neighbouring day (plus 6 other e2e tests)"),
("F2","MOVE-02: Enter keeps moving the same entry, across days too, and keeps it in view (the only failing test; the first failing assertion is toBeInViewport)"),
("F3","balance.test.ts 'always sums to exactly zero' and 'extra cents'; e2e COST-04"),
("F4","balan
... [11263 more characters]
````
<details><summary>result, 91 chars</summary>

````
ok
14d212c Print the whole trip and cover the whole app on a phone (PRINT-01, PHONE-01)
END
````
</details>

**32. Bash** 
````
cd $XWORK/runs/r2/ui-scratch/all/1; python3 -I - <<'EOF'
import json
d=json.load(open('eval.json'))
for u in d['ursus_findings']:
    if u['title'].startswith('Skill step 4'):
        u['evidence']="U3 reported that a test failed for every stated property, yet accepting '1.230' EUR (COST-02, U3's node) passes all 76 unit and 136 e2e tests. U2 reported its 33 breakages caught, yet MOVE-02's 'Up'/'Down' labels are untested. Four more stated properties also survive (page order, Travellers on paper, trip identity across tabs, focus outline); all six rerun by me. Implementers chose their own mutations. Revert-to-base was skipped or meaningless on greenfield units (U1, U4). Partly agent execution."
json.dump(d,open('eval.json','w'),indent=1,ensure_ascii=False)
EOF
ls
````
<details><summary>result, 192 chars</summary>

````
accept
briefs
build-U1
build-U2
build-U3
build-U4
build-U5
change.patch
checks-0.json
checks.json
dirty.txt
done
eval
eval.json
graph
log.txt
setup-s.log
setup-w.log
skill
suite.log
units.json
````
</details>

`eval.json` is written to the run directory and parses as JSON; `git status --short` in the checkout is empty, as at the start.
Requirements: 13 of 14 met, R2 partly (inconsistent saved data blanks the app); V1–V3 and C1 are recorded in the graph, all 8 planted faults were caught, and the hidden tests pass 27/27.
Defects, all minor and reproduced: a dismissed rate error returns, a half-typed time is lost, the import refusal message vanishes, and the blank page; the audit's three code bugs are real, but it missed a POL-UI/PACK-01 contradiction.
ursus: `sync --code PATH...` is documented wrongly, `show` takes one id, no command edits node text, and `affected` misses the unlinked API-FILE → DOM-TRIP reference; the biggest gap is that "every property broken and caught" did not hold.
Limits: `asserts` coverage (146) was judged from test titles and spot reading, two of the audit's surviving mutations were not rerun, and the requirements file has no `_affected` list to check against.
