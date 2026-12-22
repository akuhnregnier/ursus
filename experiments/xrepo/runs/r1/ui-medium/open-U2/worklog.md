# Worklog U2 (search, sorting, shareable links)

- DISC-SEARCH: no word on whether a sort change pushes or replaces history (only search is "replace"). Source: own assumption. Sort pushes; a search firing while that push is still loading also pushes, so the entry on screen is not lost. Minor.
- DISC-SEARCH / DISC-SORT: in the route-loader window "the select shows the sort of the address" can mean the committed or the requested address. Source: own assumption (requested, so the select does not snap back). Minor.
- DISC-SEARCH: unclear whether a pause that leaves the trimmed term unchanged (e.g. a trailing space on page 2) should still set page 1. Source: own assumption: no navigation. Minor.
- DISC-LINKS / DEC-DISC-URL: "links keep the current q and sort" vs. "defaults are never written" for a hand-typed ?sort=newest or invalid sort. Source: own assumption: the discussions list passes normalised parameters to TablePagination; other users of it keep the current ones. Minor.
- DISC-SEARCH verification: tooling friction. In jsdom the router state says `loading` before React has rendered it, so a select change made in that instant still sees the old address. The test waits 20 ms. A real user cannot act that fast. Minor.
- POL-DISC-CODE verification: the existing test discussions.test.tsx failed once (row name built from the time before typing; the minute rolled over before the row was created). Not changed by this unit; passed on rerun. Minor.
- Tooling: the repo's @playwright/test (1.59) expects browser build 1217, the machine has 1243. Ran e2e with a temporary config setting `executablePath`, removed afterwards. Minor.
