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
- Batch c1 (track C, implement, sonnet, v0): tasks c01 (`degree` filter op) and c02 (text filter ignores diacritics), x2.
  All 4: one commit, all mechanical checks PASS (ursus check/fmt/lint/sync, cargo fmt/test/clippy), $0.20-0.41, 12-24 turns.
  Reviewed by coherence v0 (batch i1): all coherent, only nits. Real issue found by reviewers: c02 both runs silently
  hand-rolled a diacritic table, in tension with POL-DEPS-01 ("prefer reusing a mature crate") -> a decision for a person
  taken silently (skill says "stop and ask", impossible headless). Idea v3-implement: record such choices visibly
  ("Decisions not in the graph:" section in commit/report, or propose a decision node) so review/person sees them.
- Batch c3 (implement, sonnet, v3 = Open decisions rule): all 4 pass mechanical checks. Open decisions listed in 2/4
  (c01r: self-loop/min>max semantics; c02: chose icu crates per POL-DEPS-01 reuse, flagged unverified 6-month age).
  c02r added icu_normalizer silently (no Open decisions line). Behaviour shift: v0 both hand-rolled a fold table,
  v3 both reused a crate (the "re-read reuse policies" nudge works). Compliance with the listing rule only 50%: the rule
  sits mid-step-3; candidate v4: make it a required commit-message checklist item at step 5 (Record).
- Batch a2 (track A HARD a13-a22: evidence outside diff; sonnet): v0 AND v3 both 10/10 verdicts, 100% recall.
  Sonnet + vanilla skills saturate even these. Next lever: make the workflow reliable on haiku (cost), batch a3h.
- Batch a3h (haiku, all 22 track-A cases): v0 verdict 97.7%, recall 97%, extras 17 valid/9 dubious/0 false, $0.34 total
  (sonnet ~$2.9 for the same 22) => haiku is a viable reviewer at ~1/8 cost. v3 (silent-decision kind) 95.5%, recall
  100%, but 29 dubious + 2 false and a control failed => v3 coherence edit is net negative for review; keep its
  implement edit only. Next: v4 = v0 + evidence-only/no-speculation rule; v5 = v0 + new CLI `ursus review RANGE`.
- Relabelled a01, a02 (builder "coherent" controls) as weak-verification/incoherent: confirmed real by grader mutation.
  Controls left: a03, a20, a21, a22 (+ a-cases verdicts must be regraded with new labels).
- Batch a4h (haiku, 22 cases, corrected labels): v4 (evidence-only) regex verdict 22/22, recall 17/17, extras 9 valid/
  6 dubious, $0.32, 217 turns (best). v0 repeat 22/22 regex, 21 valid/10 dubious, $0.34. v5 (`ursus review` cmd)
  20/22 (a01 missed, 2x unsure), 16 valid/7 dubious, $0.37, 244 turns => the one-call review command did NOT help
  (long affected/verification-hit lists dilute; heuristic hits noisy). Kept as patch only; not proposed.
  Note: per-variant differences of 1-2 cases are within run-to-run noise (v0 haiku: 20.5/22 then 22/22).
- HARNESS BUG found: shared CARGO_TARGET_DIR across concurrent workspaces of the same crate swapped test binaries
  (c6/c01 "FAIL test-core 9 passed 1 failed" was another checkout's binary; rerun alone: 11 passed). Earlier reviewer
  claims of failing tests (a12 "real extra", grader-confirmed?) may be artifacts. Fixed from batch a6h-rerun on:
  per-workspace target dir ($ws/.target, removed after run). Batches before this: treat test-failure findings as suspect.
- Batch c6 (implement, sonnet, v6): Open decisions listed 4/4 (v3 2/4, v0 0/4); all mechanical checks PASS (c01 FAIL
  was the harness bug). Both c02 runs reuse icu_normalizer (already in Cargo.lock) and say so.
- Batches a5h/a6h (haiku, v6 x2, v4 repeat; a6h with per-workspace target = cold builds) and b5h (graph review v6):
  a5h/v6 19.5/22, a6h/v6 20/22 (dubious 6 each), a6h/v4 19/22 (dubious 11) vs a4h/v4 22/22 => run-to-run variance is
  +-2-3 cases; variant gaps <3 cases are NOT significant. Consistent misses: a01/a02 (subtle weak verification: test
  selects + passes but does not pin the behaviour / parser hole), a07 (extra code demoted to nit), a04/a14 "unsure".
  b5h/v6: recall 8/8, controls b06r/b06s fail again on "FILTER-06 restates DOM-FILTER purity" => doc gap still decisive.
  Robust gains of v6 so far: Open decisions 4/4 (implement), fewer dubious extras than v0/v4 (6 vs 9-11).
- Next: v7 = v6 + (a) before/after check for weak verification (run the node's verification with the code change
  reverted; passing = weak), (b) minimalism: a behavior that `implements` a domain may restate the invariant it makes
  testable (not "a rule stated twice") -- proposal, needs owner confirmation.
- Batch b7h (graph review, haiku, v7): recall 8/8, controls 2/3 clean (v6: 1/3), dubious extras 3 (v6: 12).
- Batch a7h (coherence, haiku, 22 cases): v7 20.5/22, recall 18/19, 11 valid/4 dubious, $0.36; v6 21/22, 18/19,
  9 valid/4 dubious, $0.32. Before/after check run in 12/22 v7 reviews (v6 3/22) but no verdict gain: remaining miss
  a01 (test passes, does not pin the whole-word rule) is not before/after-detectable.
- CHECKPOINT: v7 skills applied to ursus skills/ on the branch (commit 754aef9); docs edits proposed in
  proposals/ (docs owner); domain-restatement clause flagged for owner decision. ursus tests + self check pass.
- Next window plan: (1) track C with harder/ambiguous tasks (several nodes, policy tension), v0 vs v7, graded by
  check_impl + haiku v7 coherence; (2) new a01-type cases (test selects+passes but doesn't pin the stated property)
  and a "mutate the line the node describes" instruction; (3) more control repeats for graph review.
- Batch c7 (implement, sonnet, harder tasks c03 paths shortest-first, c04 false bug report (dup ids already rejected),
  c05 local-drag threshold as param, c06 neighbourhood direction; v0 vs v7): all 8 pass mechanical checks, $0.18-0.30.
  c04: both correctly found the report false and only added regression tests (good). v7 listed concrete Open decisions
  in 4/4 (default direction, f64 param type, no UI control, tie order). Haiku v7 review (i7): v0-c03 incoherent
  (before/after: new test passes on old code -> weak), v0-c05 incoherent (DOM-PARAMS verification extended as grep);
  v7 all coherent BUT v7-c05 extends the same grep (reviewer missed it -> reviewer variance). Pattern: implementers
  copy the pre-existing weak verification style of the node they edit instead of strengthening it (skill step 4 says to).
- Real sgui spec issues seen by reviewers (pre-existing, for the owner): DOM-PARAMS verification is a grep on literals;
  LEGEND-03 `-g` filter possibly selects PANELS-01's test only (b1h/b05 report); PANELS-01 e2e test is shared.
- Batch c8 (implement, sonnet, v8 = v7 + self before/after check + replace-never-extend weak verification), c03/c05 x2:
  all pass mechanical checks; no grep verification added (v0/v7 c05: both extended DOM-PARAMS's grep; v8: 2/2 replaced
  it with a test). Haiku v7 review (i8): c03 2/2 coherent (v0 c03 was incoherent: test passed on old code); c05 1/2
  incoherent because the replacement test checks only some of the listed defaults (valid, partial). => v8 implement
  edit adopted (skills/ursus-implement).
- Mutation cases m01-m06 (+a01): test selects + passes + fails at base, but does not pin the stated property
  (m01-m04), controls m05/m06. Haiku x2: v8 weak caught 3/10, controls 4/4; v9 (+mutation check per stated property)
  weak caught 8/10, controls 4/4, same cost (~$0.11/7 cases). Clear gain. Checking v9 on the 22 general cases (a8h).
- Batch a8h (haiku, v9, 22 general cases): regex verdict 22/22, recall 17/19, 13 valid/4 dubious, $0.36 (v6/v7:
  21/22, 20.5/22). No regression => v9 coherence (mutation check) ADOPTED into skills/.
- Batches b10h/b11h (graph review, haiku, v10 = v9 + evidence-only in ursus-review): verdicts 16/16, controls 6/6
  clean (v0 0/1, v1 1/2, v2 2/3, v6 1/3, v7 2/3), recall 8/8 (b10h graded), 3 dubious, $0.09/8 cases => ADOPTED.
- HARNESS: allowedTools lacked Edit; haiku used Edit, was refused, and (correctly) stopped without working around it.
  Edit added from batch c10h on (sonnet earlier used Write, unaffected).
- Batch c10h/c10s (implement, v10 skills, all 6 tasks): HAIKU implementer: 6/6 one commit, all mechanical checks PASS,
  ~$0.05/task; c04 reproduced on pinned ursus-core, found the report false, added fixture test + mutation check.
  SONNET implementer: $0.18-0.33/task, 5/6 commits (c04: no commit, bug not reproducible, reported instead), all PASS.
  Strict sonnet v10 reviewer (mutation check): haiku impls incoherent 2/6 (c02, c03 weak verification by mutation),
  sonnet impls incoherent 3/5 (c01 unreviewed-affected NLF-02, c02 untested stated letters, c05 params-panel e2e/MODES-06).
  => on these small tasks haiku implements about as well as sonnet at ~1/5 cost. Remaining implementer weakness (both
  models): nodes state more than their tests pin; unreviewed `affected` nodes in other layers (web/e2e).
- Window-3 plan: (1) implement skill: "every clause you add to a node needs an assertion" and "review affected nodes in
  other layers (e2e/web) too" -> v11, test with haiku implementer x2 on c01-c06; (2) larger multi-node tasks;
  (3) ursus-audit / ursus-author skill experiments (untested so far).
- Batch c11h (haiku implementer, v11 = v10 + "every added clause needs a mutation-failing assertion" + "affected in
  all layers"), c01-c06 x2: 12/12 commits, all mechanical PASS, Open decisions 12/12, avg $0.10/task (v10: $0.05-0.09).
  Strict sonnet v10 review: v11 incoherent 2/12; v10 haiku replicate (c10h + c0Nr) incoherent 2/12. => no gain, higher
  cost: v11 NOT adopted. Implementer quality looks capped by task difficulty/reviewer strictness, not by skill wording.
- Track D (ursus-audit, v10 skills): d01-d04 = stale-node cases a05/a13/a18/a19 squashed into history (no diff to
  read), auditor scoped to the feature. Haiku: recall 3/4 (missed d01: saw LOCAL_NODES=160, never compared with
  DEC-LOCALDRAG's "about 220"), 14 valid extras (mostly weak verifications already in sgui's graph), $0.10 total.
  Sonnet: 4/4, 4 valid extras, $0.86. => audit works on both; haiku misses number-vs-node comparisons occasionally.
  Idea v12-audit: step 2 "list every number/limit/name a node states and grep the code for it" (claims checklist).
- Batch d12/d10r (audit, haiku): v12 (claims checklist) recall 7/8, 15 valid/1 dubious; v10 replicate 4/4 (v10 total
  7/8 over two runs). No difference => v12 NOT adopted. d01 (number in a decision vs constant) is the recurring miss.

## Summary after window 2 (2026-12-18 ~08:05 UTC)
Adopted into skills/ (branch commits 754aef9, a90146d, 39ba428, b4d3cbc): v10 = see variants/v10/NOTES chain
(v0 -> v1 severity -> v2 wording -> v4 evidence-only -> v6/v7 combine + domain clause + before/after -> v8 implement
before/after & replace weak verification -> v9 coherence mutation check -> v10 review evidence-only).
Rejected: v3 silent-decision review kind, v5 `ursus review` CLI, v11 implement clause rule, v12 audit claims list.
Key numbers (haiku): coherence 22/22 general, mutation-type 8/10 (v8 3/10); graph review controls 6/6 (v0 0/1);
implement 12/12 pass mechanical, Open decisions 12/12 (v0 0/4); haiku ~1/5-1/8 of sonnet cost at similar quality.
Docs proposals (owner): proposals/docs-v7.patch; domain-restatement clause needs owner decision.

## 2026-12-18 window 3 (from 09:00 UTC)
- Pipeline p1 (pipeline.sh: haiku implement -> haiku v10 coherence review in same ws -> haiku fix/amend if
  incoherent), c01-c06 x2: 12/12 mechanical PASS, 4/12 sent to fix, ~$0.10/task total. Strict sonnet v10 review of
  finals (q1s): incoherent 4/12 (c02 x2: stated letter folds untested; c05 x2: `<=`/`<` boundary untested) vs
  single-pass haiku 2/12 => no gain; the haiku in-loop reviewer passes mutation-level weak verifications.
- Pipeline p2: same, but in-loop reviewer = sonnet (running).
- Pipeline p2 (haiku implement/fix, SONNET in-loop reviewer): 12/12 mechanical PASS, 6/12 sent to fix, ~$0.23/task.
  Strict sonnet review: 2/12 incoherent (p1 4/12, single-pass haiku 2/12, single-pass sonnet 3/5).
- Strict-reviewer test-retest on the same 12 p2 commits: 9/12 agree (flips on c02, c02r, c05) => +-2/12 noise.
  CONCLUSION: implementation quality on these tasks is at the measurement floor; the remaining flagged items are
  borderline judgement calls (untested stated edge cases). Review->fix loops are not worth their cost here; single-pass
  haiku with v10 skills is the cost-efficient choice. Further gains need bigger tasks or a better (multi-vote) grader.
- Majority vote (haiku v9/v10 coherence, 3 independent runs, majority "incoherent" if >=2): general 22 cases
  single-run mean 96.2% -> majority 22/22; mutation m01-m06 single mean 92.6% -> majority 6/6. Cost 3x haiku
  (~$1.1/22) < 1x sonnet (~$1.3/22), and sonnet single has 3/12 test-retest flips. => RECOMMEND: merge gate = 3 cheap
  independent ursus-coherence reviews, majority verdict, union of confirmed findings. (docs/workflow.md proposal.)
- m3h + a9h/a10h on m-cases with v10 coherence: 18/18 individual haiku verdicts correct (all three runs per case).
- Track E (ursus-author, haiku): e1 new behavior, e2 already covered by DEPTH-01, e3 decision replacing DEC-FJADRA;
  v0 and v10 x2. Both variants: e2 no commit 4/4 (correct), e3 supersedes 4/4, all check/fmt clean. 3-vote haiku graph
  review: 8/8 "findings", validly: requests were "spec only, code later", so new nodes' verifications name missing
  tests / assert a future state, and the superseded DEC-FJADRA kept a contradicting grep verification. Authors flagged
  the spec-ahead-of-code conflict in only 2/8. DOC GAPS: (1) spec-ahead-of-code vs one-commit rule; (2) verification of
  superseded decisions (docs keep them "in history", say nothing on their verification).
- v13 = v10 + ursus-author step "Spec ahead of code" (say so, verification = exact test to add, Open decisions; reword
  a superseded decision's verification). e1/e3 x2: Open decisions 4/4 (vs 2/8 flagged), DEC-FJADRA verification
  reworded to a manual note 2/2. ADOPTED (owner to confirm superseded-verification handling; alternative is tooling that
  skips verifications of superseded nodes).
- FINAL regression (skills/ at c7da914 = vfinal, haiku, single runs): coherence 26/28 (a20 control flagged, m02 missed;
  within single-run noise, majority vote fixes such flips), graph review 7/8 (b06 control flagged), implement 6/6 all
  mechanical PASS with Open decisions 6/6. Resume trigger for window 4 deleted at the user's request (out of tokens).
