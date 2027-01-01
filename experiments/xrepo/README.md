# Cross-repository experiment

Question: where does ursus fall short when agents use it on repositories that are nothing like ursus or sgui?
Earlier experiments (`../LOG.md`) tuned the skills on sgui with small tasks; here ursus itself is under test, on
FastAPI servers and React frontends of three sizes.

## Cases

| Case | Start | Repository (pinned) | Task |
|---|---|---|---|
| `api-small` | from scratch | none | Kitpool, a lending service |
| `api-medium` | edit | fastapi/full-stack-fastapi-template @7578e890 (backend, 2.7k lines Python) | share items with other users |
| `api-complex` | edit | mealie-recipes/mealie @210623ee (backend, 46k lines Python) | copy a stretch of the meal plan |
| `ui-small` | from scratch | none | reading queue |
| `ui-medium` | edit | alan2207/bulletproof-react @9506629e (`apps/react-vite`, 7k lines TS) | find, sort and pin discussions |
| `ui-complex` | edit | excalidraw/excalidraw @9743fa54 (268k lines TS) | "Select similar" action |

None of the existing repositories has a spec graph, so the author also introduces one.

`cases/<case>/` holds `request.md` (what the product owner says; the only input), `requirements.json` (hidden list: `R*`
checkable, `V*` left vague on purpose) and `accept/` (hidden acceptance tests, named after the requirement).
Agents never see the last two.

## Flow

    request -> author -> graph -> `ursus context` -> brief -> implementer(s) -> code -> hidden tests + evaluator

1. **author**: gets the request, the repository, the ursus CLI, skills and docs. Writes the graph and a list of
   one to three units (`units.json`) with the nodes of each. No product code.
2. **briefs**: the harness runs `ursus context` on those nodes, mechanically, and concatenates the output.
3. **impl**, two arms from the same graph, one fresh agent per unit:
   - `sealed`: brief and code only; no graph, no ursus. Shows what the brief is missing.
   - `open`: same brief, plus graph, CLI and skills (`ursus-implement`). Shows what graph access is worth.
4. **check**: hidden acceptance tests, the repository's own tests, linters and types, `ursus check/lint/fmt/sync`.
5. **skills**: one fresh agent each runs `ursus-review` on the author's graph, `ursus-coherence` on the open result and
   `ursus-audit` on the sealed result (code written without the graph, next to that graph). `checks.json` is the ground truth.
6. **eval**: an independent agent traces every requirement (request, graph, brief, code), runs the nodes' verifications in
   both trees, judges the skills and docs, and writes `eval.json`. Its claims about ursus are checked by hand before they go into the report.

ursus is frozen during a round.

## Blinding

The working agents must not know that they are part of an experiment. Each runs in its own mount and process namespace
(`ns()` in `run.py`) and sees an ordinary checkout at `/work/<project>`, ursus in `/opt/ursus` (not at all in the sealed arm) and a
folder for its work log. This repository, the hidden tests, other checkouts, other sessions and their processes are not there, and
no path, variable, database or commit is named after a stage or an arm. Prompts read like ordinary assignments. Only the evaluator
knows the setup; it is not a subject. `blindcheck` greps every transcript for signs that an agent saw through it.

Results of round one: [REPORT.md](REPORT.md). Its finished code and graphs, as patches on the pinned originals: `bases/`. 

Round two (changes to an existing graph, products from scratch, and the same tasks without ursus): design and predictions in
[ROUND2.md](ROUND2.md), results in [REPORT2.md](REPORT2.md). Its cases are `cases/*-change` and `cases/*-scratch`, its prompts `prompts/r2/`,
its harness `run2.py`, its records `runs/r2/<case>/<way>/<run>/` (`quality-<run>/` holds the ranking by a reviewer who does not know the ways; `key.json` says which was which):

    XWORK=<scratch dir> python3 run2.py r2 work,check,review,eval ui-medium-change/one/1 ...
    XWORK=<scratch dir> python3 run2.py r2 quality ui-medium-change/1/none+one+split ...

Round three (chains of five requests, each by a new agent: without a record, with ordinary notes, with a graph): design in [ROUND3.md](ROUND3.md),
results in [REPORT3.md](REPORT3.md). Its cases are `cases/*-chain`, its prompts `prompts/r3/`, its harness `run3.py`, its tables `summary3.py`, its records
`runs/r3/<case>/<way>/<run>/` (`s1`-`s5`: the sessions, `accept*`: hidden tests, `record`: how true the notes or graph are, `judge*`: blind review); checks across
all chains are in `probes/r3/`:

    XWORK=<scratch dir> python3 run3.py r3 work,check,record,judge api-chain/graph/1 ...

`runs/r3b/` is a second run of the six graph chains after ursus was changed (end of ROUND3.md and "The graph chains again" in REPORT3.md). `runs/r3c/` is a third one, on how agents use `ursus context` ("A third time" in REPORT3.md). `runs/r3d/` is a fourth one, on `ursus edit` and on text read twice ("A fourth time"; its scripts are in `probes/r3d/`). `runs/r3e/` is a fifth one, after six obstacles in `new`, `edit` and `--checks` were removed ("A fifth time"; `probes/r3e/`). `runs/r3f/` is a sixth one, on whether agents check which rules reach their new nodes ("A sixth time"; `probes/r3e/new_nodes.py`, `rule_reach.py`). `runs/r3g/` is a seventh one, a repetition with four more obstacles removed ("A seventh time").

**Round four** repeats the design on a new repository (mealie, server side), with two more changes to ursus and a starting graph written with today's ursus: design in [ROUND4.md](ROUND4.md), results in [REPORT4.md](REPORT4.md), case `cases/mealie-api-chain`, records `runs/r4/`, tables `summary3.py r4`, scripts `probes/r3e/break_time.py` and `other_rules.py`.

**Round five** looks for a case hard enough to tell whether the graph is worth it: single requests on mealie with a record of the whole product (378 and 1956 entries) and agreements that the code does not show. Agents without a record miss most of them, agents with plain notes none, so the graph was not run: design in [ROUND5.md](ROUND5.md), results in [REPORT5.md](REPORT5.md), case `cases/mealie-large`, agreements `rules5.py`, record in both forms `record5.py`, runner `run5.py`, tables `summary5.py`, records `runs/r5/` and `runs/r5big/`.

## What is recorded (`runs/rN/<case>/`)

- `author/units.json`, `briefs/`, `graph-author/`, `graph-open/`, `graph-open.diff`
- per agent session (`author/`, `sealed-U1/`, `open-U1/`, ..., `eval/`): `prompt.md`, `transcript.md` (every step, long outputs
  cut; the raw streams are not published), `result.json` (turns, minutes, cost), `worklog.md` (what the agent wrote down as it happened: tools
  in the way, things the brief lacked), `ursus-calls.jsonl` (every ursus call: arguments,
  exit code, output size, errors; from `bin/wrapper.rs`)
- `mechanical.json` (what of the graph reached the briefs, what was lost or repeated), `checks.json`, `accept-*.log`,
  `suite-*.log`, `sealed.patch`, `open.patch`, `eval.json`

## Running

    XWORK=<scratch dir> python3 run.py r1 all [CASE...]      # or one stage: prep author briefs impl check eval

**Round six** takes a markdown record of 1956 entries in the manner of lat.md and removes one thing after the other: program, comments in the code, links, checks. It also looks at AI reviewers, drift, finding rules, and what CI can check: design in [ROUND6.md](ROUND6.md), results in [REPORT6.md](REPORT6.md), cases `cases/mealie-md`, record in all forms `record6.py`, runner `run6.py`, reviews and drift `review6.py`, finding rules `find6.py`, the check for CI `speccheck.py`, planted faults `probes/r6/faults.py`, tables `summary6.py`, records `runs/r6/`, `runs/rv6/`, `runs/fd6/`.

`XWORK` needs `src/` (clones at the pinned commits) and `c/`, a mounted filesystem image of its own (a mount table names the
source folder, which would give the setup away) with `opt/ursus/` (`bin/ursus` = compiled `bin/wrapper.rs`, `lib/ursus` = the real binary, `skills/`, `docs/`) and
`opt/pnpm/` (pnpm 11.28.12). PostgreSQL must run on 5432 for `api-medium`; mealie needs `libldap2-dev libsasl2-dev`. A stage that already
has a `result.json` is skipped. Results land in `XWORK/runs/`, away from the hidden tests, and `export.py rN` copies them here without private data.

**Round seven** runs the whole way, from the request to the lines the owner reads, with less and less tooling: rules for several areas in one `general.md`, no references between entries, the review as a page of markdown, and a CI job of ordinary tools: design in [ROUND7.md](ROUND7.md), results in [REPORT7.md](REPORT7.md), runner `run7.py`, planted faults `review7.py` and `score7.py`, tables `summary7.py`, the CI job `ci7/`, prompts `prompts/r7/`, the forms' READMEs `prompts/r6/how/{lean,rich,final}.md`, records `runs/r7*/`, `runs/rv7/`.

**Round eight** asks whether it holds as the project goes on: splitting files that got too large, twelve changes in a row, drift that calls itself refactoring, and changes that start in the record, in the code, or in both: design in [ROUND8.md](ROUND8.md), results and what others found in [REPORT8.md](REPORT8.md), runner `run8.py`, table `summary8.py`, the CI job `ci8/`, prompts `prompts/r8/` (`README-open.md` is the recommended page of instructions), cases `cases/mealie-sync/` and `cases/mealie-audit/`, records `runs/r8*/`.

**Round twelve** asks whether a rule keeps its proof when other areas change, without names of tests, with them, and with one paragraph of instructions instead: design in [ROUND12.md](ROUND12.md), results in [REPORT12.md](REPORT12.md). Harness `run12.py`, faults `mutants12.py` and `quiet12.py`, the planted side proofs `side12.py`, controls `control12.py` and `step12.py`, table `table12.py`, records `runs/r12/` (first series) and `runs/r12h/` (second).

**Round thirteen** stresses the paragraph of round twelve: tests whose names and comments say nothing, proofs that stand on no list, readers who judge bare tests, and a form for seams between parts: design in [ROUND13.md](ROUND13.md), results in [REPORT13.md](REPORT13.md). Harness `run13.py`, planted proofs `side13.py`, readers `audit13.py`, seams `seam13.py`, requests and hidden tests `cases/seams/`, prompts `prompts/r13/` (`gate*`, `terms.md` and `glossary.md` weren't run), records `runs/r13/` and `runs/r13b/`.
