Commit: 5f98c78 (spec only, branch `review`, not pushed)

Added: DETAILS-04 "Incoming links are sorted by source id within each edge type" (behavior, contained by DETAILS, depends_on DETAILS-03).
Edited: DETAILS feature (contains DETAILS-04). DETAILS-03 unchanged.

Why: DETAILS-03 already groups links by edge type but does not say how incoming items are ordered. DETAILS-04 states the ordering as a separate atomic behavior: links-in, one link-group per edge type, items sorted by source id ascending in plain string order (so DETAILS-02 precedes DETAILS-10). Outgoing links are not covered.

Its verification names an e2e test that does not exist yet, so it fails until implemented. Listed under Open decisions in the commit body.

`ursus check --strict`, `fmt --check` and `lint` pass.
