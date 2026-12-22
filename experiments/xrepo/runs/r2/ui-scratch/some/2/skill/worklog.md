# Audit work log (tripboard, ENTRY/MOVE/COST)

- **minor** — `ursus context ENTRY MOVE COST --subtree` prints referenced nodes (FND-APP, TRIP-01/02, UNDO-01) without their `verification`, with no hint that it was left out. Audit step 3 needs verifications, so I opened the node file to see whether FND-APP has one.
- **minor** — Audit skill step 1 says to take "policies, decisions, domains and contracts" that bind the sample, but not foundations. FND-APP has constraints and is depended on by every sampled behavior; unclear whether it needs verdicts. I gave it a short row.
- **minor** — Audit skill: "every behavior in the requested area" does not say what to do with behaviors that are built only as support for the area (TRIP-01/02, SYNC-01, UNDO-01 here). I did not audit them.
