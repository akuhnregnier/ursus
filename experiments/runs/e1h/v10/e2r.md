Commit: no commit

Nodes added: none. Nodes edited: none.

Why: DEPTH-01 ("Depth filter limits hops from the selection") already specifies that with a selection and slider at N (1 = one hop), only nodes within N undirected hops, through nodes passing other filters, are visible, and that the rightmost position (data-depth 0) is no limit. FILTER-04 already combines the depth filter with DSL and search. `ursus check --strict` reports 0 errors and 0 warnings, and `ursus fmt --check` exits 0. Nothing new to specify, so no edit and no commit. Nothing pushed.
