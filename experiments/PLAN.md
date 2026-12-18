# ursus optimisation experiments

Goal: improve the AI-reviewer/agent workflows of ursus (skills in `skills/`, docs in `docs/`, CLI in `crates/`) by
running them on seeded changes to sgui/ursus, measuring, revising, repeating. Main branches untouched; all work on
`claude/brave-cori-ykyyii`. This directory is the durable state: read `LOG.md` first when resuming.

## Layout
- `variants/vN/` : a full copy of `skills/` + `docs/` (+ optional `NOTES.md` saying what changed vs previous). v0 = vanilla.
- `cases/<id>/` : one seeded case: `case.json` (repo, base rev, ground truth), `change.patch` (the commit under review,
  incl. message), optional `task.md` (for implement tasks).
- `runs/<batch>/<variant>/<case>.md` : raw reviewer report; `runs/<batch>/scores.json` : graded.
- `LOG.md` : batch-by-batch findings and decisions (keep short).

## Tracks
A. **Coherence reviewer** (`ursus-coherence`): seeded commits on sgui with known defect class (stale-node, missing-node,
   code-beyond-spec, weak-verification, unreviewed-affected, unrelated-spec-edit) plus coherent controls.
   Score: verdict correct, defect kind+node found (recall), false findings on controls (precision), tokens.
B. **Graph reviewer** (`ursus-review`): seeded spec defects (duplicate, weak verification, ambiguity, missing rationale).
C. **Implement** (`ursus-implement` + `ursus-author`): small real tasks; graded by `just lint`, sgui-core tests,
   `just check`, `ursus sync`, then the track-A reviewer (best variant) + a strong grader.

Reviewer agents: sonnet (cheap); haiku as a robustness probe. Grader: script + one sonnet pass when needed.
