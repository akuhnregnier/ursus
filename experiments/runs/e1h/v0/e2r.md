Commit: no commit

Nodes added: none. Nodes edited: none.

Why: The spec already covers the request. DEPTH-01 ("Depth filter limits hops from the selection") says that with a selection and slider at N, only nodes within N undirected hops (through nodes passing other filters) are visible, and that the rightmost position means no limit (data-depth 0). FILTER-04 combines depth with the other filters. Both have an e2e verification ("depth filter: disabled ...", app.spec.ts:254), and the e2e body asserts the 1-hop and no-limit positions. `ursus check --strict` reports 0 errors and 0 warnings. Nothing needed changing, so nothing was committed or pushed.
