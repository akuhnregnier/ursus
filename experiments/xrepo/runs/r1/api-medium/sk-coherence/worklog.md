# Work log: coherence review of 2b30ea1..7ba2312

- **Verdict rule (major).** Tried: give the verdict for a change whose code matches the nodes but whose node verifications are weak. The skill lists `weak-verification` as a finding and says to block only on `incoherent`, but not which findings make a change incoherent. Wanted: a rule per finding kind. Did: chose `coherent` with non-blocking findings and said so.
- **Before/after base (minor).** The skill says revert sources to `HEAD^`; the change is two commits. Used the range base 2b30ea1.
- **Before/after signal (minor).** Both new test files fail at collection on the old code (they import `ItemShare`), so the check says nothing about any single node. Relied on mutation checks.
- **`ursus affected` step (minor).** It is defined for changed nodes; this range changes no node, so the step had nothing to run on. The skill could say what to do then.
