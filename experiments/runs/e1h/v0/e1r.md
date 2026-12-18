Commit: ccecedd

Nodes edited: DETAILS-03 ("Detail links are grouped by edge type with verb labels"). No nodes added.

Why: DETAILS-03 already covered grouping by edge type but did not state the incoming case or any order. The expectation now says the incoming links (edges whose target is the selected node) are grouped by edge type and each group is sorted ascending by source id (case-insensitive, ties case-sensitive, matching the codebase's id_order). Spec only; no code changed.

Open point: DETAILS-03's verification still points to the existing e2e test "links in the details are clickable", which does not assert ordering. The implementer should add an order assertion, or the spec needs a verification that fails on wrong order.

Checks: ursus check --strict ok (0 errors, 0 warnings); fmt --check, lint, affected all clean. Not pushed.
