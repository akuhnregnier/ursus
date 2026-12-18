Commit: eb32805 (spec only, branch review, not pushed)

Nodes added: DETAILS-04 (behavior, contained by DETAILS, depends_on DETAILS-03): "Incoming links are sorted by source id within each edge-type group".
Nodes edited: DETAILS (contains list gains DETAILS-04); graph.json index updated by ursus.

Why: DETAILS-03 already groups links by edge type with verb labels, but says nothing about ordering, and the sgui-web code lists incoming links in edge order. The sort rule is a separate, testable fact, so it gets its own atomic node rather than an edit to DETAILS-03. Outgoing order is left unspecified (not requested).

Checks: ursus check --strict ok 0/0; lint --strict 0 findings; fmt --check ok; affected DETAILS-04 empty.
Note: the verification names an e2e test that does not exist yet, so it fails until implemented.
