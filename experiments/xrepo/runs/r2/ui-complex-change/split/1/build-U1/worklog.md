# Work log (U1)

- SIM-06 vs DEC-SIM-KEYS/DEC-SIM-ACTIONS (`pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx`): SIM-06 asks for no snapshot changes to the menu items, but the snapshots serialize each item's `keyTest`, and `selectSimilar` must lose it. Source: the code (snapshot file). Removed only those `keyTest` lines from the snapshot and reworded SIM-06. Minor.
- SIM-15 rationale vs code (reading `App.onKeyDown`): it says the editor would cancel Enter/Space and delete on Delete, but `onKeyDown` already ignores keys without Ctrl/Cmd inside `aria-modal`; only Ctrl/Cmd shortcuts get through. Source: code. Still stopped propagation as decided, corrected the text. Minor.
- `API.executeAction` (tests/helpers/api.ts), which POL-SIM-CONV points to, takes no `value`, so tests passing criteria silently used the remembered choice. Source: code. Added an optional value argument. Minor.
- `ursus sync --code packages excalidraw-app`: the skill writes `--code PATH...`, but the second path is read as a git range and fails with git usage output. Source: `ursus sync --help` (repeat `--code`). Minor.
