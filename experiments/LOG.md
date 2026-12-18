# Experiment log

## 2026-12-18 window 1
- Setup: ursus @2785aa6, sgui @b9ec073 (pins ursus-core d4455dd). Plan in PLAN.md.
- Batch b1 (track B, ursus-review v0, sonnet): 6/6 correct verdicts, 8/8 seeded defects, control clean, useful extras
  (e.g. a second near-dup). ~68k tok/run. => vanilla graph review is strong on diff-local defects; cases too easy.
  Observed gaps: reviewers report "-g/test filter matching no test" inconsistently (weak vs unrunnable); b04 reviewer
  skipped `affected`. Idea (code): `ursus verify`-style mechanical check that a verification's test filter selects >=1 test.
- Batch b1h (haiku): 8/8 seeded found; control b06 wrongly "findings" on nits. Skill has no severity/blocking notion,
  so verdict flips on nitpicks. => v1 idea: each finding blocking|nit, verdict clean iff no blocking.
- Batch b2h (haiku, v1 = blocking/nit severity): b03, b05 seeded still blocking-found; control b06 clean once, but rerun
  b06r flagged FILTER-06's *working* cargo filter as blocking "can match nothing" (doc wording invites: any filter "can").
  => v2 = v1 + "selects no test (list what it selects); a filter selecting the asserting test is not weak".
- Batch b3h (haiku, v2): b06 x3 + b02 (must still catch non-matching filter). Running.
- Batch b3h (haiku, v2): b02 both seeded still blocking (recall kept). Control b06 x3: 2 clean, 1 "findings" with a
  single blocking "duplicate rule: FILTER-06 restates DOM-FILTER's 'evaluation is pure'". No filter false alarms (0/3,
  vs 1/2 in v1). Remaining FP source = doc gap: may a behavior restate (and make testable) an invariant of the domain it
  `implements`? minimalism.md "each rule stated once" doesn't say. Candidate v3 clarification (needs owner intent).
  Track B score so far (haiku): v0 control 0/1 clean, v1 1/2, v2 2/3; recall 100% all variants.
- Infra: headless `claude -p` works -> run_batch.sh (parallel, usage JSON per run) + grade.sh (sonnet grader, checks claims).
- Batch a1 (track A, ursus-coherence, sonnet, 12 cases): v0 verdict 12/12 (a02 "control" had a real defect the builder
  missed -> label issue), recall 100%, extras 8 valid/11 dubious, $1.61. v2: verdict 12/12, recall 95% (a07
  code-beyond-spec demoted to nit!), 9 valid/11 dubious, $1.17. => no real difference; severity rule can under-call.
  Benchmark saturates: defects all inside the diff. Next: hard cases (a13+) where evidence is outside the diff.
