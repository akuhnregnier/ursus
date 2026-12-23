# Work log

- minor, request vs. graph: the requested news fields have no `closed`, but DOM-DISC-CLOSED says the app offers nothing the API refuses, so a Reply button needs to know. Added `closed` to the news items.
- minor, request vs. graph: "what is new" for muted discussions is not mentioned in the request; POL-MUTE-QUIET covers it but named only the activity. Muted ones are left out of the news and the policy text now names GET /home.
- minor, graph: FORMS-DISCARD said every closable form is shown in FormDrawer, which an inline reply form cannot be. Reworded it; the reply forms share one DiscardDialog (a router takes one blocker).
- minor, ursus: `affected --since HEAD` listed 29 nodes after only adding `constrains` links to a new feature (policy texts unchanged), which buries the ones that need reading. Wanted: separate "rule text changed" from "rule got a new target".
- minor, e2e: the first `playwright test` run timed out waiting for "Get started" (most likely a cold Vite start); the second run passed 3 of 3 unchanged.
- minor, own slip: put two throwaway helper scripts in /tmp, outside the work directory; deleted them.
