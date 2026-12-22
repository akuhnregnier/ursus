# Worklog U2

- DISC-SORT: "shows the sort of the address" conflicts with DISC-SEARCH's loader window (address still old for up to 1 s, so a controlled select would jump back). Source: own assumption. The select shows the latest requested sort.
- DISC-SORT: push or replace for a sort change is not specified. Source: own assumption. Push; only search changes and Clear search replace.
- DISC-SEARCH: "search replaces the history entry" does not cover a search that fires while a sort or link navigation (a push) is still loading; replacing then would drop that push. Source: own assumption. That search pushes instead, so Back returns to the view before the sort.
- DISC-SEARCH: a pending pause is only specified for leaving the page, not for another address change on the same page (Back, nav link, pagination). Source: own assumption ("the box shows that q"). The pending search is dropped.
- DISC-LINKS: the shared TablePagination cannot use the feature's parser, so hand-typed defaults (`sort=newest`) would be copied into links, against DEC-DISC-URL. Source: code. Added an optional `searchParams` prop that the list fills with normalised values; without it the current address is used.
- POL-DISC-CODE (tests): not mentioned that the in-memory mock database is not reset between tests of one file (`resetDb` only clears localStorage). Source: code. Each test uses its own team.
