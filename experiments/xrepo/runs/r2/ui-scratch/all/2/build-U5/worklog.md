# Work log U5

- TRIP-01 / tests/e2e/trip.spec.ts: the existing test asserted that the create form has only one button; a file field also has the button role. Wanted: nothing in the spec about this; got it from TRIP-01 ("plus Import trip once files are built"). Updated the test. Minor.
- DOM-FILE: "unknown extra fields are dropped" does not say whether an unknown currency key in `rates` is such a field (the storage validator refuses it). Own assumption: dropped on import; written into DOM-FILE. Minor.
- FILE-02: silent on what happens to open forms and search after an import (the app keyed the view by trip id, which an export/import keeps). Own assumption: reset; written into FILE-02. Minor.
- FILE-03: "other change" does not say whether another tab's change counts, or what declining an import does to the message. Own assumption; written into FILE-03. Minor.
