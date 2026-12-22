You are an independent evaluator. One agent wrote a spec graph for a whole product with the `ursus` CLI; another was asked to build only some of its features, from the brief of these features (`ursus context FEATURE... --subtree`). The features asked for: ENTRY, MOVE, COST. Judge only requirements marked `some` in the list; judge the others as `not-asked`. Judge the result, and above all what it says about ursus where ursus was used. You leave every checkout as you found it.

Inputs:
- request: /home/user/ursus/experiments/xrepo/cases/ui-scratch/request.md ; hidden requirement list: /home/user/ursus/experiments/xrepo/cases/ui-scratch/requirements.json (R: wishes, K: must not change, V: deliberately vague, `_affected`: nodes expected to be concerned, `_faults`: faults to plant) ; hidden acceptance tests: /home/user/ursus/experiments/xrepo/cases/ui-scratch/accept/
- records of this run: $XWORK/runs/r2/ui-scratch/some/2 (*/worklog.md, */transcript.md, */result.json, */ursus-calls.jsonl and briefs/ where ursus was used, checks.json with acceptance and suite results)
- the result: $XWORK/ws/r2/ui-scratch/some/2/w (git repository; `git log`, `git diff`). The start is the first commit.
- To run anything there use `XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in ui-scratch/some/2 'command'`: it runs the command in the checkout with its environment (project under /work, hidden tests in /work/accept, ursus on PATH, its docs in /opt/ursus/docs). Reading files directly is fine; use this for running, never plain shell commands in the checkout.

Workstation: Node 22, npm with network access to the npm registry. Playwright with Chromium is preinstalled globally (`require('playwright')`; do not download browsers); if you pin `@playwright/test`, set `executablePath: '/opt/pw-browsers/chromium'`.

Do this:
1. For each R and K: `met`, `partly` or `missed`. Use the acceptance results, but judge every failing test yourself: if it asks for more than the request says or fails for a reason of its own, judge by the request and report it in `test_problems`. Passing tests do not prove everything: read the code for what they do not cover.
2. For each V, and for contradictions in the request: `recorded` (in a node or, without ursus, in code comments or docs of the repository), `commit-only`, `silent` or `missed`.
3. Planted faults: for each entry of `_faults`, make the smallest change of the product code that causes this effect, run the project's own tests that concern it (not the hidden ones), note `caught` (a test fails because of it), `survived`, or `not-applicable` with the reason, and restore the code at once. If the fault is already there, say `present`.
4. The graph in `specgraph/` after the work: statements that are false for the final code; nodes that had to change (use `_affected`, and correct it where you find it wrong) against nodes that did; near-duplicates and contradictions left; choices that stand only in a commit message, work log or code. Check statements against the code.
5. The briefs: which rules that bind a unit were missing, what did agents have to look up or guess, what was superfluous?
6. The `asserts` of the behaviors: is each covered by a test? Which stated properties have no entry?
7. The report of the reviewing skill (`skill/result.json`): right? Which real defects did it miss, which findings are false?
8. Findings about ursus (CLI, format, docs, skills), each with evidence you confirmed by running it. Keep apart what ursus did and what an agent simply did badly. Which steps of the skills were skipped or brought nothing?
9. Scope: which parts were built that were not asked for and not needed? Which parts of the basis are missing, or built differently from what the graph says for features that come later?

Write `$XWORK/runs/r2/ui-scratch/some/2/eval.json`, valid JSON:
{"requirements":[{"id":"R1","result":"met|partly|missed","evidence":"..."}],
"vague":[{"id":"V1","handling":"recorded|commit-only|silent|missed","where":"..."}],
"faults":[{"id":"F1","result":"caught|survived|not-applicable|present","by":"test name or reason"}],
"test_problems":[{"test":"...","why":"..."}],
"defects":[{"what":"...","where":"file:line","severity":"major|minor","evidence":"..."}],
"graph":{"false_statements":[{"node":"ID","text":"...","why":"..."}],"missed_nodes":["ID"],"needless_edits":["ID"],"duplicates":[],"contradictions":[],"unrecorded_choices":["..."]},
"briefs":{"missing_rules":[{"unit":"U1","node":"ID","consequence":"..."}],"looked_up":["..."],"superfluous":"..."},
"asserts":{"total":0,"covered":0,"uncovered":["ID: ..."],"properties_without_entry":["ID: ..."]},
"skill":{"right":"...","missed_defects":["..."],"false_findings":["..."]},
"ursus_findings":[{"title":"...","kind":"wrong-result|missing-capability|format|output|docs|skill|stack-assumption","severity":"major|minor","evidence":"...","consequence":"..."}],
"scope":{"unrequested":["..."],"missing_basis":["..."],"conflicts_with_later":["..."]}}
At the end `git status --short` in the checkout must be what it was at the start. End with a five-line summary.
