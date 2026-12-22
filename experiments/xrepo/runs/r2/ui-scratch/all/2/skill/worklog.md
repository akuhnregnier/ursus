# Audit work log

- **minor** Skill step 1 lists behaviors, policies, decisions, domains and contracts to sample, not foundations. FND-APP has claims and a verification. I audited it anyway; wanted it named in the list.
- **minor** `ursus context` over all features prints a `depends_on` target (FND-APP) without `verification` (documented in cli.md). I needed `ursus show FND-APP` to audit it. Wanted an audit-oriented way to get every node in full.
- **minor** That `context` call printed 56 KB, over my tool's output limit; I had to read the saved output in slices.
- **minor** Skill step 3 defines a weak verification by its `asserts` entries. Several properties stated only in `constraints` or `expectation` have no `asserts` entry and no test. I counted them as weak, following minimalism.md ("a stated property without one is a gap", written there for code not yet built). Wanted the skill to say so.
- **minor** (project tooling, not ursus) `npm test` failed: port 4317 was already in use by a process not visible to me. Reran with `E2E_PORT=4555`.
