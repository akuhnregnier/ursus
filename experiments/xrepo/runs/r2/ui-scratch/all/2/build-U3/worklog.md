# Work log: U3 (COST-01..04)

- COST-03 vs POL-UI (hard): POL-UI says refused input "keeps what was typed ... and changes nothing"; COST-03 says invalid rate text removes the stored rate (and after blur the field shows the stored rate). Wanted: one rule. Followed COST-03 (more specific) and said so in COST-03's constraints. minor
- COST-01: no message given for a blank traveller name. Own assumption `Please enter a traveller name`, written into COST-01. minor
- COST-02: "if the chosen payer no longer exists at Save, refuse" gives no message and does not say what Paid by shows meanwhile. Own assumption (`Choose who paid`, select shows nobody), written into COST-02. minor
- COST-02 / DEC-FORMS: not said when the combined cost field counts as "changed" (e.g. ticks touched with no cost text). Own assumption, written into COST-02. minor
- COST-03: "valid" not defined for `1.`, `.5`, more than 8 decimals. Took DOM-TRIP's format with ',' read as '.', written into COST-03. minor
- COST-03: nothing on a visit that ends at the previous rate, or on the window losing focus. Own assumption (no undo step; same visit), written into COST-03. minor
- Existing tests (entry.spec.ts, trip.spec.ts) counted all `form` elements and all regions, so the new Travellers form and regions broke 8 of them. Narrowed the locators to the entry form and the Day regions. minor
- ursus-implement step 4 (run new tests on the base source): `npm run build` type-checks the tests too, so with base source the webServer never starts and the run prints no results. Built with plain `vite build` for that one run. minor
