You are an independent evaluator. {SETUP} Judge the result, and above all what it says about ursus where ursus was used. You leave every checkout as you found it.

Inputs:
- request: {CASE}/request.md ; hidden requirement list: {CASE}/requirements.json (R: wishes, K: must not change, V: deliberately vague, `_affected`: nodes expected to be concerned, `_faults`: faults to plant) ; hidden acceptance tests: {CASE}/accept/
- records of this run: {RUN} (*/worklog.md, */transcript.md, */result.json, */ursus-calls.jsonl and briefs/ where ursus was used, checks.json with acceptance and suite results)
- the result: {TREE} (git repository; `git log`, `git diff`). The start is the first commit.
- To run anything there use `{INTREE} 'command'`: it runs the command in the checkout with its environment (project under /work, hidden tests in /work/accept{URSUS}). Reading files directly is fine; use this for running, never plain shell commands in the checkout.

{ENV}

Do this:
1. For each R and K: `met`, `partly` or `missed`. Use the acceptance results, but judge every failing test yourself: if it asks for more than the request says or fails for a reason of its own, judge by the request and report it in `test_problems`. Passing tests do not prove everything: read the code for what they do not cover.
2. For each V, and for contradictions in the request: `recorded` (in a node or, without ursus, in code comments or docs of the repository), `commit-only`, `silent` or `missed`.
3. Planted faults: for each entry of `_faults`, make the smallest change of the product code that causes this effect, run the project's own tests that concern it (not the hidden ones), note `caught` (a test fails because of it), `survived`, or `not-applicable` with the reason, and restore the code at once. If the fault is already there, say `present`.
{GRAPH}
Write `{RUN}/eval.json`, valid JSON:
{"requirements":[{"id":"R1","result":"met|partly|missed","evidence":"..."}],
"vague":[{"id":"V1","handling":"recorded|commit-only|silent|missed","where":"..."}],
"faults":[{"id":"F1","result":"caught|survived|not-applicable|present","by":"test name or reason"}],
"test_problems":[{"test":"...","why":"..."}],
"defects":[{"what":"...","where":"file:line","severity":"major|minor","evidence":"..."}]{JSON}}
At the end `git status --short` in the checkout must be what it was at the start. End with a five-line summary.
