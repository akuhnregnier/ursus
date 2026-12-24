# Work log

- (minor) `ursus new feature/policy/api_contract --text ...` fails: `new` has no `--text` (only `edit` has); it wants `--description` (feature) or `--statement` (policy, contract). The ursus-author skill shows only a behavior example; `ursus new --help` settled it. Wanted: `--text` accepted by both, or the mapping in the skill. Cost one rerun.
- (minor) Repository: `resetDb()` in `src/testing/setup-tests.ts` only clears localStorage, so the in-memory mock database keeps records from test to test within a file. My first tests failed on leftovers (11 failures). Expected a fresh database per test; cleared the tables I count in `beforeEach`.
- (minor, guess) Graph: POL-CLOSED, POL-ACTIVITY and POL-MUTE ("whatever is added later too") did not foresee reports. Decided that reporting is allowed in closed discussions, is not activity, and that the Reports page lists muted discussions too; amended the three rules and listed it under Open decisions in the commit.
- (minor, guess) Graph: POL-CONFIRM does not say whether sending a report "cannot be taken back". Decided no confirmation for "Send report" (an admin can remove it), confirmation for "Done".
