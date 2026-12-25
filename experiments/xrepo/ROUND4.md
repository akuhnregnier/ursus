# Round four: another repository

Until now all chains ran in two projects (FastAPI template, bulletproof-react). This round asks whether what we saw there holds elsewhere, and whether the last two changes to ursus do what they are for.

## Design

- **Project:** mealie (FastAPI recipe manager, `mealie-recipes/mealie @210623ee`) with "copy a stretch of the meal plan" already built in. Backend only.
- **Chain:** five requests in a row on the same code (`cases/mealie-api-chain/{1..5}.md`), each done by a new agent that remembers nothing: suggested meals, shopping for the plan, closing the plan and a summary, bin and clearing, templates and swapping. Later requests don't mention what earlier ones laid down.
- **Three ways:** `graph` (spec graph, ursus with its skills; 3 chains), `notes` (`docs/product.md` that is kept up to date; 3 chains), `none` (code only; 2 chains).
- **Same knowledge at the start:** an agent that knew neither this experiment nor the five requests wrote the graph from the code and the request that the starting code was built from (`prompts/r3/graph-base.md`). The notes are that graph retold as ordinary prose (`prompts/r3/notes-base.md`).
- **ursus:** `be65b8d`.
- **Hidden tests:** `cases/mealie-api-chain/accept/test_accept.py`. `s2_…` tests what request 2 says; `s4x1_…` tests an agreement of request 1 at a place that request 4 added; `x0` is a rule the project had before. After the two `none` chains a test may be changed only where it asks for more than the request says; then it is frozen (`FROZEN`), before the first graph or notes chain starts.
- "Only said" are the agreements where the code at that place suggests the opposite or nothing: the sentence in `detail.message`, and `mealCount`. The others can be read off the code.

## What we want to know, written down before the runs

1. **Agreements:** how many `x` tests hold at the end, per way? In round three notes were level with or ahead of the graph. With 3 chains per way a difference of one or two tests means nothing. Claim a difference only if every chain of one way beats every chain of the other.
2. **Lost again:** a test that passed right after its step and fails at the end. Graph chains: at most 1 of 3 loses any.
3. **Rules reach new nodes (first fix):** at the end no graph has a policy that binds nothing, and at most one per graph is linked to features one by one where it holds for the whole plan. In every graph the agreements M2, M3, M7 and M8 of `rules.md` are linked so that nodes added in later steps get them.
4. **Conflicts between rules (second fix):** did agents see the lines "Other rules on the nodes that these bind", and did anyone change something because of them?
5. **Handling:** refused `ursus` calls at most 2 % of all; look at new nodes with `context` in at least 13 of 15 sessions.
6. **Cost:** USD and minutes per chain. The graph has been the dearest way every time.

## Calibration

Both `none` chains ran before the freeze. Two checks asked for more than the requests say and were corrected: the reorder that two tests of step 5 use as preparation may answer 200 instead of 204 (both chains return `mealCount` there, as request 2 asks), and swapping may send no notification at all (the project's rule is at most one per action; reordering sends none). Everything else stayed. In both chains the same three agreements were missed: the sentence in the 404 for an unknown shopping list, the 31 days for the summary, `mealCount` when a template is applied. The code alone already carries most agreements in this project, so there is little room above `none`: a gain can show only in those three.
