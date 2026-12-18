# Proposals from the experiments (see ../LOG.md for evidence)

Applied on branch claude/brave-cori-ykyyii (skills/): v7 skills.
Not applied (docs/ has a separate owner): `docs-v7.patch` (minimalism.md):
1. "filter that can match nothing" -> "selects no test; check by listing what it selects; a filter that selects the
   asserting test is not weak for being a filter". Evidence: haiku flagged a working cargo filter as blocking (b2h/b06r);
   0/3 such false alarms after the change (b3h).
2. Before/after check spelled out (revert source, keep new tests, verification must fail). Reviewers then ran it in
   12/22 reviews (vs 3/22); no verdict change on this benchmark (its remaining misses are not before/after-detectable).
3. NEEDS OWNER DECISION: a behavior that `implements` a domain may restate the domain invariant it makes testable;
   not "a rule stated twice". Evidence: the clean control b06 was failed on exactly this in b3h (1/3), b5h (2/3), and
   0/3 after the clause (b7h). If the owner disagrees, drop it from skills/ursus-review too and fix the control instead.
Not proposed: `ursus review RANGE` CLI (patches/v5-ursus-review-cmd.patch): no gain, more turns.

## Proposed addition to docs/workflow.md (section "Keep spec and code in one commit" or a new "Review gate")
Evidence: LOG.md window 3 (majority vote, test-retest, pipelines p1/p2, haiku vs sonnet).

> **Review gate.** Run the `ursus-coherence` skill as three independent reviewers on a small, fast model and take the
> majority verdict; merge the confirmed findings. Three small-model reviews cost less than one large-model review and
> disagree less often (a single review flips its verdict on borderline changes about one time in four). Implementation
> itself runs well on a small model with the skills; an implement -> review -> fix loop did not improve the result
> enough to pay for itself on small changes.

(Model names deliberately omitted: "small, fast model" = the cheapest tier that follows the skills.)

## Owner decisions raised by the author track (LOG.md track E)
- Spec ahead of code: skills/ursus-author now says spec-only requests for unimplemented behaviour conflict with the
  one-commit rule, and asks for `Open decisions:` + the exact test to add. docs/workflow.md could state it too.
- Superseded decisions: what happens to their `verification`? Skill now rewords it to what still holds; alternatively
  `ursus` could skip/flag verifications of superseded nodes (tooling change; not implemented).
