# Work log: U2

- SIGNUP-01: "POST /shifts/{id}/signup (no body)" does not say what a sent body does. POL-ERRORS
  ("unknown extra fields answer 422") suggested refusing it. Wanted: a stated behaviour. Source:
  own assumption. Accepted none or `{}`, refused the rest, wrote it into SIGNUP-01. Minor.
- SHIFTS-03: silent on changing a shift that has started or is over. Source: own assumption
  (allowed; POL-PROMOTE already forbids promotion there). Wrote it into SHIFTS-03. Minor.
- `ursus sync --code PATH...` (skill ursus-implement, step 6): `--code shiftbook tests` failed with a
  raw `git rev-list` usage error, as the second path was read as a revision range. Wanted: both paths
  taken, or a clear message. Source: trying `--code shiftbook --code tests`, which works. Minor.
