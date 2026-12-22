# Audit work log

1. **`ursus context` leaves out the `constraints` arrays of inherited sources** (major)
   - Tried: listing each node's claims from `ursus context ID`, as skill step 2 says.
   - Happened: for POL-MPCOPY, DOM-MEALPLAN and DEC-MPCOPY-TX, "Effective constraints" shows only the `statement`. Their own `constraints` (e.g. "Backend only", the generator rules, the controller error mapping) do not appear under MPCOPY-01, MPCOPY-09 or API-MPCOPY.
   - Wanted: those lines in the context output, or a note in the skill to open the source nodes.
   - Did: read the node files directly.

2. **The skill is written around behaviors, but the task was the whole graph** (minor)
   - Step 1 says "take every behavior". It does not say how to judge feature, domain, policy or decision nodes (the feature node has nothing to run, and several decisions only say "Review" or "Covered by the tests of ...").
   - Did: gave every node a verdict.

3. **One verdict per node is too few** (minor)
   - A node can hold in code and still have weak verification (MPCOPY-05, MPCOPY-08).
   - Did: reported both.

4. **No method for judging "weak verification", and "read-only until step 4"** (minor)
   - Showing that a test passes with the behavior broken needs a temporary source edit.
   - Did: two temporary mutations and three probe tests, then removed them.

5. **Verification text still says "The implementer adds this test"** (minor)
   - The tests exist now, so the wording reads as if the work were pending.
   - Did: checked that each named test exists.
