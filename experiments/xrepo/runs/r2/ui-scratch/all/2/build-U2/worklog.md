# U2 work log

- **DEC-FORMS vs MOVE-01/02, UNDO-01** (context brief; DEC-FORMS is not in it, found in the existing code and `ursus context DEC-FORMS`). Wanted: what an open edit form does when its entry is moved, and where it stays if the entry is then removed. "Stays where the entry was" and "added at the end of the day it was opened in" can now name different days. Got it from: own assumption. Followed the entry, kept the statement for Save, added a constraint to DEC-FORMS. The existing code also needed changes (form keyed by day, focus grabbed on every remount). Minor.
- **DEC-STORE, UNDO-01**: DEC-STORE says every change is a model command and pushes the previous trip onto history; Undo cannot be that, and UNDO-01 does not say what Undo does to history. Own assumption (pop, no new step), written into UNDO-01. Minor.
- **UNDO-02**: silent on Alt (AltGr), on input types outside the listed ones, and on whether the key is swallowed with nothing to undo. Own assumption, written into UNDO-02. Minor.
- **UNDO-02**: asserts behaviour for checkbox, search, number and select, which the app does not have yet. Tests inject such elements into the page. Minor.
- **`ursus affected A B C`**: rejected ("unexpected argument"), unlike `ursus context`; ran it once per node. Minor.
- **Playwright mouse drag**: entering an element sends `dragenter` but no `dragover` until the next move, and a page that scrolls mid-drag moves the target. The MOVE-02 tests move twice and use a tall viewport. Minor.
- **`ursus sync --code PATH...`** (skill and workflow.md): `--code src tests` reads `tests` as a git range and fails with git usage text; the flag has to be repeated (`--help`). Minor.
