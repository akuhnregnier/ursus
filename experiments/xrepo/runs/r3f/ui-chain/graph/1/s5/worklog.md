# Work log

- **ursus new (domain)** (minor): created DOM-HOME without `--verification`; it was refused (domains need one, the ursus-author skill lists what policy and decision need but not domain). The other nodes of the same `set -e`-less script were written and pointed at the missing node. Added it again with a verification.
- **Request vs. API shape** (minor, guessed): the listed `news` fields cannot tell whether a discussion is closed, but closed ones must not offer Reply (POL-CLOSED). Added `closed` to each item.
- **Request wording** (minor, guessed): "who wrote last" could mean the last comment or the last comment by somebody else. Took the last comment; others' comments decide membership and order.
- **POL-DISCARD on an inline form** (major, design): the existing guard and FORM-DISCARD assume modal drawers. An inline form allows signing out from the header with typed text, and react-router allows only one blocker. Used one guard per list and added `confirmLeaving` for sign-out.
- **Mock DB in tests** (minor): it is not reset between tests of a file; my global comment counts failed until scoped to one discussion.
- **Playwright** (minor): the repo's version wants a headless shell build that is not preinstalled. Ran e2e with a temporary config pointing at /opt/pw-browsers/chromium, then deleted it.
- **e2e smoke test** (minor): failed once at smoke.spec.ts:79 (deleted comment's text still visible) with the change; passed once on the base revision and then 4 of 4 times with the change. Treated as intermittent; cause not investigated.
