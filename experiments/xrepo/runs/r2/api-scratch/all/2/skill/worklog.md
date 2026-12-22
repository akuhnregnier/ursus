# Work log: audit

- **minor**: Ran `ursus context` on all seven features with `--subtree`, as a way to do skill step 2 for an unscoped audit. The output was 48 KB and my tool cut it to a preview. Wanted a claims-only or per-node compact form. Dumped the node JSON files directly instead.
- **minor**: Skill step 1 says "every behavior in the requested area, or a spread across features if unscoped". For an unscoped audit this does not say how large the spread should be. With 18 behaviors I took all of them.
- **minor**: Skill step 3 offers the claim verdicts holds / code bug / stale node / contradicts another node. None fits a node that is ambiguous (CALENDAR-FEED: does "logged by the application" include the server's access log?), and the step 4 table has no place for cases no node states. Added an "unclear" verdict and a separate list.
