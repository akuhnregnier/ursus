# Worklog U3

- DISC-PIN-UI: "accessible name is exactly `Pin`/`Unpin`" clashes with "shows a loading state": the repo's `Button isLoading` adds a screen-reader text `Loading` to the name. Source: code (`components/ui/spinner`). Set `aria-label` on the button so the name stays exact; its text content still includes the hidden `Loading` while the request runs.
- DISC-PIN-UI: no header text given for the new Pin/Unpin column ("Pin/Unpin" in the column list could be a header or a description). Source: code (View and Delete columns have empty headers). Left it empty.
- DISC-FRESH: not said whether the old list may show briefly. After an edit on the discussion page, the existing route loader serves the cached (invalidated) list, which then refetches on mount. Source: own assumption that this is acceptable. Loader left as is; the past-last-page redirect waits for the fresh response.
