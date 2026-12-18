# Experiment log

## 2026-12-18 window 1
- Setup: ursus @2785aa6, sgui @b9ec073 (pins ursus-core d4455dd). Plan in PLAN.md.
- Batch b1 (track B, ursus-review v0, sonnet): 6/6 correct verdicts, 8/8 seeded defects, control clean, useful extras
  (e.g. a second near-dup). ~68k tok/run. => vanilla graph review is strong on diff-local defects; cases too easy.
  Observed gaps: reviewers report "-g/test filter matching no test" inconsistently (weak vs unrunnable); b04 reviewer
  skipped `affected`. Idea (code): `ursus verify`-style mechanical check that a verification's test filter selects >=1 test.
- Batch b1h (haiku): 8/8 seeded found; control b06 wrongly "findings" on nits. Skill has no severity/blocking notion,
  so verdict flips on nitpicks. => v1 idea: each finding blocking|nit, verdict clean iff no blocking.
