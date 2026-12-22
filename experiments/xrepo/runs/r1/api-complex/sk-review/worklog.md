# Work log

- **minor**: ursus-review says a test gap counts only when a node's `verification` claims to cover it; minimalism.md says any stated property left unpinned makes a verification weak. In a spec-only graph every verification is a prose description of a future test, so the two rules give different answers (e.g. MPCOPY-01's recipe constraint). Wanted one rule. Used the skill's "when unsure, nit".
- **major**: the skill and minimalism.md describe checking a verification by running or mutating it, but say nothing about spec-only graphs where the tests do not exist. Wanted guidance on how to confirm a weak described test. Wrote a throwaway implementation and tests from the node text, mutated it, then reverted.
